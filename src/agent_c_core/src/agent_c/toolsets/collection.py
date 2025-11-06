from typing import List, Dict, Any, Optional, Callable, Union

from .tool_source import ToolSource
from .provider import ToolProvider


class ToolCollection:
    """
    Provides an interface to a subset of tools from a ToolProvider.
    """

    def __init__(self, toolsets: List[str], tool_provider: ToolProvider, schema_filter_fn: Optional[Callable]):
        self.toolsets = toolsets
        self.tool_provider = tool_provider
        self.instances = tool_provider.get_tool_instances(toolsets)
        self.schema_filter_fn = schema_filter_fn

    async def ensure_initialized(self, tool_opts: Optional[Dict[str, any]] = None):
        await self.tool_provider.instantiate_tools(self.toolsets, tool_opts)
        self.instances = self.tool_provider.get_tool_instances(self.toolsets)

    def have_missing_tools(self) -> bool:
        return len(self.instances) < len(self.toolsets)

    def missing_tools(self) -> List[str]:
        if not self.have_missing_tools():
            return []

        active_names = [instance.__class__.__name__ for instance in self.instances]
        return [name for name in self.toolsets if name not in active_names]

    def get_instance(self, toolset_name: str) -> Optional[ToolSource]:
        for instance in self.instances:
            if instance.__class__.__name__ == toolset_name:
                return instance

        return None

    def tool_schemas(self, vendor: str) -> List[Dict[str, Any]]:
        schemas = []
        for instance in self.instances:
            schemas.extend(instance.tool_schemas(vendor))

        if self.schema_filter_fn:
            return self.schema_filter_fn(schemas)

        return schemas

    @property
    def tool_sections(self) -> List:
        return [toolset.tool_instructions for toolset in self.instances if toolset.tool_instructions is not None]

    async def call_tools(self, tool_calls: List[dict], context, format_type: str = "claude") -> List[Dict[str, Any]]:
        return await self.tool_provider.call_tools(tool_calls, context, format_type)