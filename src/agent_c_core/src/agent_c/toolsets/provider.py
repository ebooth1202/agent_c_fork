from typing import Union, TYPE_CHECKING, Type
from agent_c.toolsets.tool import ToolDefinition


if TYPE_CHECKING:
    from agent_c.models.chat_history import ChatUser
    from .tool_source import ToolSource



class ToolProvider:

    @staticmethod
    def _resolve_source(tool_source: Union[str, ToolDefinition, Type['ToolSource']]):
        from agent_c.util.registries.tool_source import ToolSourceRegistry
        if isinstance(tool_source, str):
            source = ToolSourceRegistry.name_registry().get(tool_source)
        elif isinstance(tool_source, ToolDefinition):
            source = ToolSourceRegistry.classname_registry().get(tool_source.tool_source)
            if source is not None:
                return source
            source = ToolSourceRegistry.name_registry().get(tool_source.tool_source)
        else:
            source = ToolSourceRegistry.classname_registry().get(tool_source.__name__)
            if source is not None:
                return source
            source = ToolSourceRegistry.name_registry().get(tool_source.name)

        if source is None:
            raise ValueError(f"Tool source '{tool_source}' not found in registry")

        return source

    def instantiate_source_for_user(self, user: 'ChatUser', tool_source: Union[str, ToolDefinition, Type['ToolSource']]) -> 'ToolSource':
        pass