from typing import List, Dict, Any, Optional, Callable, TYPE_CHECKING

from ..interfaces.callable_tool import AbstractCallableTool
from ..interfaces.tool_provider import AbstractToolProvider
from ..util.nested_access import HasProxy
from ..util.registries.callable_tool import CallableToolRegistry

if TYPE_CHECKING:
    from .callable_rool import CallableTool
    from .provider import ToolProvider
    from .tool_source import ToolSource



class ToolCollection:
    """
    Provides an interface to a subset of tools from a ToolProvider.
    """
    def __init__(self, tool_source_list: List[str], tool_providers: Dict[str, AbstractToolProvider], user: 'ChatUser', tool_filter_fn: Optional[Callable]):
        self.tool_source_list: List[str] = tool_source_list
        self.tool_source_instances: List['ToolSource'] = []
        self.tools: List[AbstractCallableTool] = []
        self.tool_providers: Dict[str, AbstractToolProvider] = tool_providers
        self.tool_filter_fn: Callable = tool_filter_fn
        self.has_tool = HasProxy(self, yes="{name}_q", no="no_tool_{name}")
        self.user = user
        self._lookup_tools()

    def _lookup_tools(self):
        self.tool_source_instances = CallableToolRegistry.instantiate_source(self.tool_source_list, self.user)
        self.tools = CallableToolRegistry.get_or_instantiate_for_source(self.tool_source_list, self.user)
        if self.tool_filter_fn:
            self.tools = self.tool_filter_fn(self.tools)


    def refresh_tools(self):
        self._lookup_tools()

    def have_missing_sources(self) -> bool:
        return len(self.tool_source_instances) < len(self.tool_source_list)

    def missing(self) -> List[str]:
        if not self.have_missing_sources():
            return []

        active_names = [instance.__class__.__name__ for instance in self.tool_source_instances]
        return [name for name in self.tool_source_list if name not in active_names]

    def get_instance(self, toolset_name: str) -> Optional['ToolSource']:
        for instance in self.tool_source_instances:
            if instance.__class__.__name__ == toolset_name:
                return instance

        return None

    def tool_schemas(self, vendor: str) -> List[Dict[str, Any]]:
        return [tool.schemas[vendor] for tool in self.tools]

    def equipped(self) -> List[str]:
        return [instance.name for instance in self.tool_source_instances]

    @property
    def tool_sections(self) -> List:
        return [toolset.agent_instructions for toolset in self.t if toolset.agent_instructions is not None]

    def equip_tool_source(self, toolset_name: str) -> bool:
        for instance in self.tool_source_instances:
            if toolset_name == instance.name or toolset_name == instance.__class__.__name__:
                return True
        try:
            toolset_instance = CallableToolRegistry.instantiate_source(toolset_name, self.user)
        except Exception:
            return False

        self.tool_source_list.append(toolset_name)
        self.tool_source_instances.append(toolset_instance)
        return True

    def did_equip_tool_source(self, toolset_name: str) -> str:
        equipped = self.equip_tool_source(toolset_name)
        if not equipped:
            return f"did_not_equip_{toolset_name}"

        return f"equipped_{toolset_name}"

    def remove_tool_source(self, toolset_name: str):
        if toolset_name not in self.tool_source_list:
            return True

        self.tool_source_list.remove(toolset_name)
        for instance in self.tool_source_instances:
            if toolset_name == instance.name or toolset_name == instance.__class__.__name__:
                self.tool_source_instances.remove(instance)
                break
        return True

    def did_remove_tool_source(self, toolset_name: str) -> str:
        removed = self.remove_tool_source(toolset_name)
        if not removed:
            return f"did_not_remove_{toolset_name}"

        return f"removed_{toolset_name}"