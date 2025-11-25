import copy
from typing import List, TYPE_CHECKING
from agent_c.tools import Toolset
from agent_c.util.registries.tool_source import ToolSourceRegistry
from .base_command import Command
from .parsers import FunctionCallParser

if TYPE_CHECKING:
    from agent_c_api.core.realtime_bridge import RealtimeBridge
    from agent_c.models.client_tool_info import ClientToolInfo


class ToggleCommand(Command):
    @property
    def command_strings(self) -> List[str]:
        return ['!toggle', '!t']

    @property
    def help_text(self) -> str:
        return "Toggle the state of supplied toggle(s) - Usage: !toggle [name] [name2]"

    async def execute(self, context: 'RealtimeBridge', **kwargs):
        if 'raw_args' in kwargs and kwargs['raw_args']:
            args = kwargs['raw_args'].split(' ')
        else:
            await context.send_system_message("You must specify at least one toggle name.", severity="error")
            return

        results = [f"- **{arg}**: {context.current_context.toggle_switch(arg)}" for arg in args]
        await context.send_system_message(f"# Toggles switched:\n{"\n".join(results)}", severity="info")

class ToggleOnCommand(Command):
    @property
    def command_strings(self) -> List[str]:
        return ['!toggle_on', '!ton']

    @property
    def help_text(self) -> str:
        return "Set the state of supplied toggle(s) to 'on' - Usage: !ton [name] [name2]"

    async def execute(self, context: 'RealtimeBridge', **kwargs):
        if 'raw_args' in kwargs and kwargs['raw_args']:
            args = kwargs['raw_args'].split(' ')
        else:
            await context.send_system_message("You must specify at least one toggle name.", severity="error")
            return

        results = [f"- **{arg}**: {context.chat_session.toggle_on(arg)}" for arg in args]
        await context.send_system_message(f"# Toggles switched on:\n{"\n".join(results)}", severity="info")

class ToggleOffCommand(Command):
    @property
    def command_strings(self) -> List[str]:
        return ['!toggle_off', '!toff']

    @property
    def help_text(self) -> str:
        return "Set the state of supplied toggle(s) to 'off' - Usage: !toff [name] [name2]"

    async def execute(self, context: 'RealtimeBridge', **kwargs):
        if 'raw_args' in kwargs and kwargs['raw_args']:
            args = kwargs['raw_args'].split(' ')
        else:
            await context.send_system_message("You must specify at least one toggle name.", severity="error")
            return

        results = [f"- **{arg}**: {context.chat_session.toggle_off(arg)}" for arg in args]
        await context.send_system_message(f"# Toggles switched off:\n{"\n".join(results)}", severity="info")
