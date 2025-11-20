from abc import ABC
from typing import Union,Type

from agent_c.interfaces.tool_provider import AbstractToolProvider
from agent_c.interfaces.tool_def import  AbstractToolDefinition
from agent_c.interfaces.tool_source import AbstractToolSource

class ToolProvider(AbstractToolProvider, ABC):
    @staticmethod
    def _resolve_source(tool_source: Union[str, AbstractToolDefinition, Type[AbstractToolSource]]):
        from agent_c.util.registries.tool_source import ToolSourceRegistry
        if isinstance(tool_source, str):
            source = ToolSourceRegistry.name_registry().get(tool_source)
        elif isinstance(tool_source, AbstractToolDefinition):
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
