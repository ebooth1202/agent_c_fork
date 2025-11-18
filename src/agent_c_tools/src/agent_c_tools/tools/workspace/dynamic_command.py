from typing import Dict, Any, Optional

from agent_c.agent_runtimes.models.interaction_context import InteractionContext
from agent_c.tools import Toolset
from agent_c.tools.tool_decorator import tool
from agent_c.util.uncish_path import UNCishPath

from .executors.local_storage.secure_command_executor import CommandExecutionResult
from ..workspace.tool import WorkspaceTools
from ...helpers.validate_kwargs import validate_required_fields
from .executors.local_storage.yaml_policy_provider import YamlPolicyProvider


class DynamicCommandTools(Toolset):
    """
    Exposes per-command tools (run_git, run_npm, …) that forward to Workspace.run_command
    so the secure pipeline (policies/validators/env/timeouts/output-capping) remains intact.

    Tools are dynamically created based on whitelisted commands from the policy provider.
    """

    # ToolSource configuration
    name = "commands"
    prefix_tool_names = False  # Don't prefix with 'commands_'

    def __init__(self, **kwargs: Any):
        super().__init__(**kwargs)
        self.policy_provider = YamlPolicyProvider()

        # Load policies and create tools
        self._initialize_dynamic_tools()

    def _initialize_dynamic_tools(self) -> None:
        """Create dynamic tools based on policy configuration"""
        policies: Dict[str, Dict[str, Any]] = self.policy_provider.get_all_policies() or {}

        for base_cmd, spec in sorted(policies.items()):
            try:
                description = self.policy_provider.build_command_instructions(base_cmd, spec)
                self._create_command_tool(base_cmd, description)
            except Exception as e:
                self.logger.error(f"Failed to load policy for command '{base_cmd}': {e}")
                continue

    def _create_command_tool(self, base_cmd: str, description: str) -> None:
        """
        Create a dynamic tool for a specific command.

        Args:
            base_cmd: The base command name (e.g., 'git', 'npm')
            description: Human-readable description of what the command does
        """

        # Create the tool function with proper closure over base_cmd
        def make_tool_impl(cmd: str, desc: str):
            @tool(
                name=f"run_{cmd}",
                description=f"{desc} (secured via Workspace).",
                use_prefix=False,  # Don't prefix these tools
                params={
                    "path": {
                        "type": "string",
                        "description": "UNC working directory, e.g., //ALPHA/project or //ALPHA/project/subdir",
                        "required": True,
                    },
                    "args": {
                        "type": "string",
                        "description": f"Arguments to pass after '{cmd}'. No pipes/redirection/globbing.",
                        "required": False,
                        "default": "",
                    },
                    "timeout": {
                        "type": "integer",
                        "description": "Requested timeout (seconds). May be lowered by policy/validator.",
                        "required": False,
                    },
                    "max_tokens": {
                        "type": "integer",
                        "description": "Max tokens to return to the LLM (output is smart-trimmed).",
                        "required": False,
                        "default": 1000,
                    },
                    "suppress_success_output": {
                        "type": "boolean",
                        "description": "Override policy setting and suppress or do not suppress full output if command is successful. None = follow policy.",
                        "required": False,
                    },
                }
            )
            async def tool_impl(
                    context: 'InteractionContext',
                    path: str,
                    args: str = "",
                    timeout: Optional[int] = None,
                    max_tokens: int = 1000,
                    suppress_success_output: Optional[bool] = None,
                    tool_context: Optional[Dict[str, Any]] = None
            ) -> str:
                """Execute a whitelisted command through the secure workspace pipeline"""
                # Validate required fields
                success, message = validate_required_fields(
                    kwargs={"path": path},
                    required_fields=['path']
                )
                if not success:
                    return message

                unc_path = UNCishPath(path)
                if unc_path.source not in context.chat_user.workspaces:
                    return f"ERROR: User does not have a workspace source named: {unc_path.source}"

                workspace = context.chat_user.workspaces[unc_path.source]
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
                    if tool_context and 'bridge' in tool_context:
                        await tool_context['bridge'].send_tool_warning(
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

                    if tool_context and 'bridge' in tool_context:
                        await tool_context['bridge'].raise_render_media_markdown(result_message)

                # Return YAML output, capped by tokens if available
                counter = None
                if tool_context and 'agent_runtime' in tool_context:
                    counter = tool_context['agent_runtime'].count_tokens

                return result.to_yaml_capped(max_tokens, counter) if counter else result.to_yaml()

            return tool_impl

        # Create and bind the tool to this instance
        tool_method = make_tool_impl(base_cmd, description)
        setattr(self, f"run_{base_cmd}", tool_method)

        self.logger.info(f"Registered dynamic tool: run_{base_cmd}")

