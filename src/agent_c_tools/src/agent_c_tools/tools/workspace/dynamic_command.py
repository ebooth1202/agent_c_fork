from typing import Dict, Any, Optional

from agent_c.agent_runtimes.models.interaction_context import InteractionContext
from agent_c.tools import Toolset
from agent_c.tools.base_workspace import WorkspacePath
from agent_c.tools.tool_decorator import tool, agentc_tool
from agent_c.util.logging_utils import LoggingManager
from agent_c.util.uncish_path import UNCishPath

from .executors.local_storage.secure_command_executor import CommandExecutionResult
from ...helpers.validate_kwargs import validate_required_fields
from .executors.local_storage.yaml_policy_provider import YamlPolicyProvider


class DynamicCommandTools(Toolset):
    """
    Exposes per-command tools (run_git, run_npm, …) that forward to Workspace.run_command
    so the secure pipeline (policies/validators/env/timeouts/output-capping) remains intact.

    Tools are dynamically created based on whitelisted commands from the policy provider.
    """

    # ToolSource configuration
    prefix_tool_names = False  # Don't prefix with 'commands_'

    @classmethod
    def create_tools(cls):
        cls.policy_provider = YamlPolicyProvider()
        cls._initialize_dynamic_tools()

    @classmethod
    def _initialize_dynamic_tools(cls) -> None:
        """Create dynamic tools based on policy configuration"""
        policies: Dict[str, Dict[str, Any]] = cls.policy_provider.get_all_policies() or {}

        for base_cmd, spec in sorted(policies.items()):
            try:
                description = cls.policy_provider.build_command_instructions(base_cmd, spec)
                cls._create_command_tool(base_cmd, description)
            except Exception as e:
                LoggingManager(cls.__name__).get_logger().error(f"Failed to load policy for command '{base_cmd}': {e}")
                continue

    @classmethod
    def _create_command_tool(cls, base_cmd: str, description: str) -> None:
        """
        Create a dynamic tool for a specific command.
        
        This uses a closure pattern to dynamically generate tools at class initialization time.
        Each tool is a proper @agentc_tool decorated function that gets attached to the class
        via setattr. Because setattr doesn't trigger __set_name__, we must manually call it
        to ensure the tool gets registered in ToolDefRegistry.

        Args:
            base_cmd: The base command name (e.g., 'git', 'npm')
            description: Human-readable description of what the command does
        """

        # Create the tool function with proper closure over base_cmd
        def make_tool_impl(cmd: str, desc: str):

            @agentc_tool(name=f"run_{cmd}",
                  description=f"{desc} (secured via Workspace).",
                  tool_source=cls,
                  use_prefix=False)
            async def tool_impl(self,
                    context: 'InteractionContext',
                    path: str,
                    args: str = "",
                    timeout: Optional[int] = None,
                    max_tokens: int = 1000,
                    suppress_success_output: Optional[bool] = None
            ) -> str:
                """
                Execute a command within the user's workspace securely.

                Args:
                    path (str): UNCish path to working directory
                    args (str): Arguments to pass to the command
                    timeout (int): Timeout in seconds
                    max_tokens (int): Max tokens for output capping
                    suppress_success_output (bool): Whether to suppress output on success
                Returns:
                    str: YAML-formatted command execution result or error message

                """
                unc_path = WorkspacePath(path, context)
                if unc_path.error_message:
                    return f"ERROR: Invalid path: {unc_path.error_message}"

                workspace = unc_path.workspace
                rel_path = unc_path.path

                # Verify workspace supports commands
                if not workspace or not hasattr(workspace, 'run_command'):
                    ws_name = workspace.name if workspace else 'None'
                    return f"ERROR: Workspace: {ws_name} does not support OS level run commands"

                # Get OS filesystem path for working directory
                try:
                    abs_path = workspace.full_path(rel_path or "", mkdirs=False)
                    if not abs_path:
                        return f"Invalid path: {rel_path!r}"
                except Exception as e:
                    return f"Failed to resolve path: {e}"

                # Build full command
                full_command = f"{cmd} {args}".strip()

                # Execute through secure pipeline
                result: CommandExecutionResult = await workspace.run_command(
                    command=full_command,
                    working_directory=abs_path,
                    timeout=timeout,
                    suppress_success_output=suppress_success_output
                )

                # Handle blocked commands
                if result.status == "blocked":
                    self.logger.warning(f"Agent run command blocked: {full_command}")
                    await context.send_tool_warning(
                            __name__,
                            f"Command blocked by policy or validator: {full_command}"
                        )
                else:
                    # Send UI feedback for successful/failed execution
                    status = "succeeded" if result.return_code == 0 else "failed"
                    result_message = (
                        f"**{full_command}** - *{status}* in {result.duration_ms} ms "
                        f"with return code {result.return_code}\n"
                        f"<details>\n\n<summary>STDOUT</summary>\n\n"
                        f"```shell\n{result.stdout or '(no output)'}\n```\n\n</details>\n\n"
                        f"<details>\n\n<summary>STDERR</summary>\n\n"
                        f"```shell\n{result.stderr or '(no output)'}\n```\n\n</details>\n"
                    )

                    await context.render_media_markdown(result_message)

                # Return YAML output, capped by tokens if available

                counter = context.agent_runtime.count_tokens

                return result.to_yaml_capped(max_tokens, counter) if counter else result.to_yaml()

            return tool_impl

        # Create and bind the tool to this instance
        tool_method = make_tool_impl(base_cmd, description)
        setattr(cls, f"run_{base_cmd}", tool_method)
        
        LoggingManager(cls.__name__).get_logger().info(f"Registered dynamic tool: run_{base_cmd}")

DynamicCommandTools.create_tools()
