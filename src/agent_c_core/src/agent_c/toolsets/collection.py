from typing import List, Dict, Any, Optional, Callable, Union

from .tool_source import ToolSource
from .provider import ToolProvider
from ..util.nested_access import HasProxy
from ..util.registries.tool_source import ToolSourceRegistry


class ToolCollection:
    """
    Provides an interface to a subset of tools from a ToolProvider.
    """
    def __init__(self, toolsets: List[str], tool_provider: ToolProvider, schema_filter_fn: Optional[Callable]):
        self.toolsets = toolsets
        self.tool_provider = tool_provider
        self.instances = tool_provider.get_tool_instances(toolsets)
        self.schema_filter_fn = schema_filter_fn
        self.has_tool = HasProxy(self, yes="{name}_q", no="no_tool_{name}")

    async def ensure_initialized(self, tool_opts: Optional[Dict[str, any]] = None):
        await self.tool_provider.instantiate_tools(self.toolsets, tool_opts)
        self.instances = self.tool_provider.get_tool_instances(self.toolsets)

    def have_missing_tools(self) -> bool:
        return len(self.instances) < len(self.toolsets)

    def missing(self) -> List[str]:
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

    def equipped(self) -> List[str]:
        return [instance.name for instance in self.instances]

    @property
    def tool_sections(self) -> List:
        return [toolset.agent_instructions for toolset in self.instances if toolset.agent_instructions is not None]

    async def call_tools(self, tool_calls: List[dict], context, format_type: str) -> List[Dict[str, Any]]:
        return await self.tool_provider.call_tools(tool_calls, context, format_type)

    async def equip_toolset(self, toolset_name: str) -> bool:
        if toolset_name in self.toolsets:
            return True

        tool_class = ToolSourceRegistry.get_provider_class(toolset_name)
        if not tool_class:
            return False

        self.toolsets.append(toolset_name)
        try:
            await self.ensure_initialized()
        except Exception:
            return False
        return True

    async def did_equip_toolset(self, toolset_name: str) -> str:
        equipped = await self.equip_toolset(toolset_name)
        if not equipped:
            return f"did_not_equip_{toolset_name}"

        return f"equipped_{toolset_name}"

    async def remove_toolset(self, toolset_name: str) -> bool:
        if toolset_name not in self.toolsets:
            return True

        self.toolsets.remove(toolset_name)
        await self.ensure_initialized()
        return True

    async def did_remove_toolset(self, toolset_name: str) -> str:
        removed = await self.remove_toolset(toolset_name)
        if not removed:
            return f"did_not_remove_{toolset_name}"

        return f"removed_{toolset_name}"