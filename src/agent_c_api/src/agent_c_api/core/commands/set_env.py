from typing import List, TYPE_CHECKING

from agent_c_api.core.commands.base_command import Command
from agent_c_api.core.commands.parsers import JsonStyleParser

if TYPE_CHECKING:
    from agent_c_api.core.realtime_bridge import RealtimeBridge

class SetEnvCommand(Command):
    @property
    def command_strings(self) -> List[str]:
        return ['!set_env', '!env']

    @property
    def help_text(self) -> str:
        return "Set a 'environment' variable on your user record. For API keys and tool configuration  - Usage: !env KEY VALUE\n\n"

    async def execute(self, context: 'RealtimeBridge', raw_args: List[str], **kwargs):
        if len(raw_args) < 2:
            await context.send_system_message("Usage: !env KEY VALUE", "error")
            return

        context.chat_user.set_env_key(raw_args[0], raw_args[1])
        await context.send_system_message(f"User environment variable '{raw_args[0]}' set.")

