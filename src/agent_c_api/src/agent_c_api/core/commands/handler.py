from typing import TYPE_CHECKING, List

from .agents import ReloadAgentsCommand
from .base_command import Command
from .blocks import ReloadBlocksCommand
from .help import HelpCommand
from .history import ForkCommand, RewindCommand
from .prompt import PreviewPromptCommand, ShowRenderVariablesCommand
from .set_env import SetEnvCommand
from .toggles import ToggleCommand, ToggleOffCommand, ToggleOnCommand
from .tools import EquipToolCommand, RemoveToolCommand, CallToolCommand, ToolInfoCommand
from .workspace import AddLocalWorkspaceCommand

if TYPE_CHECKING:
    from agent_c_api.core.realtime_bridge import RealtimeBridge


class ChatCommandHandler:
    def __init__(self):
        self.commands: List[Command] = []
        self.command_map: dict[str, Command] = {}
        self._register_commands([
            HelpCommand(),
            SetEnvCommand(),
            ForkCommand(),
            RewindCommand(),
            ToggleCommand(),
            ToggleOffCommand(),
            ToggleOnCommand(),
            AddLocalWorkspaceCommand(),
            ReloadAgentsCommand(),
            ReloadBlocksCommand(),
            PreviewPromptCommand(),
            ShowRenderVariablesCommand(),
            ToolInfoCommand(),
            EquipToolCommand(),
            RemoveToolCommand(),
            CallToolCommand(),
        ])

    def _register_commands(self, commands: List[Command]):
        """Register commands and build the lookup map"""
        for cmd in commands:
            self.commands.append(cmd)
            for cmd_str in cmd.command_strings:
                self.command_map[cmd_str.lower()] = cmd

    @staticmethod
    def _normalize_quotes(text: str) -> str:
        """Normalize various quote characters to standard ASCII quotes."""
        # Single quotes
        text = text.replace("\u2018", "'")  # '
        text = text.replace("\u2019", "'")  # '
        text = text.replace("\u201a", "'")  # ‚
        text = text.replace("\u201b", "'")  # ‛

        # Double quotes
        text = text.replace("\u201c", '"')  # "
        text = text.replace("\u201d", '"')  # "
        text = text.replace("\u201e", '"')  # „
        text = text.replace("\u201f", '"')  # ‟

        # Backticks (if we want to in the future)
        # text = text.replace("`", "'")

        return text

    async def handle_command(self, user_message, context: 'RealtimeBridge') -> bool:
        user_message = user_message.strip()

        if user_message == "":
            return True

        if not user_message.startswith("!"):
            return False

        if "\n" in user_message:
            return False

        # Normalize quotes before parsing
        user_message = self._normalize_quotes(user_message)

        # Split into command and args
        parts = user_message.split(None, 1)
        command_name = parts[0].lower()
        args_string = parts[1] if len(parts) > 1 else ""

        if command_name not in self.command_map:
            await context.send_system_message(f"Unknown command: {command_name}", severity="error")
            return True # Unknown command, ignore

        command = self.command_map[command_name]

        try:
            # Parse arguments using command's parser
            parsed_args = command.parser.parse(args_string)
            # Also pass raw args in case command wants them (for !help)
            parsed_args['raw_args'] = args_string
            # Execute with parsed args
            await command.execute(context, **parsed_args)
        except Exception as e:
            await context.send_system_message(f"Error executing {command_name}: {str(e)}", severity="error")

        return True