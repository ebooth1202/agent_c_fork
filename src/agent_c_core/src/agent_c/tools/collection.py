from typing import List, Dict, Any, Optional, Set, Tuple, TYPE_CHECKING, Union

from .callable_rool import CallableTool
from ..interfaces import UserOrUserID
from ..interfaces.tool_source import AbstractToolSource
from ..interfaces.tools import ToolProviderDict,  CallableToolDict,  ToolSourceDict, ToolNameFilterFn
from ..prompt_rendering.jinjalike_template import JinjaLikeTemplate
from ..util.registries.callable_tool import CallableToolRegistry
from agent_c.prompt_rendering.template_utils import block
from ..util.registries.tool_source import ToolSourceRegistry
from .tool_source import ToolSource


class RenderWrapper:
    def __init__(self,
                 tool_name: str,
                 collection: 'ToolCollection',
                 wrapped_obj: Optional[Union[CallableTool, ToolSource]]):
        self.tool_name = tool_name
        self.collection = collection
        self.wrapped_obj = wrapped_obj

    @property
    def active(self) -> bool:
        return any(self.tool_name in [tool.name, tool.source_name ] for tool in self.collection.tools.values())

    @property
    def inactive(self) -> bool:
        return any(self.tool_name in [tool.name, tool.source_name] for tool in self.collection.tools.values())

    def activate(self) -> Any:
        if self.active:
            return self.wrapped_obj

        self.collection.activate_tool_or_source(self.tool_name)
        if self.active:
            self.wrapped_obj = self.collection.tools.get(self.tool_name) or self.collection.tool_source_instances.get(self.tool_name)

        return self.wrapped_obj

    def deactivate(self) -> Optional[Union[CallableTool, ToolSource]]:
        if self.active:
            self.collection.deactivate_tool_or_source(self.tool_name)

        return self.wrapped_obj

    def __getattr__(self, name: str) -> Any:
        if name.startswith("__") and name.endswith("__"):
            raise AttributeError(name)

        return getattr(self.wrapped_obj, name)

    async def __call__(self, *args, **kwargs):
        if not self.wrapped_obj:
            raise ValueError(f"Tool '{self.tool_name}' is not active in the collection.")

        return await self.wrapped_obj(*args, **kwargs)

    def __format__(self, format_spec):
        return format(self.wrapped_obj, format_spec)


class ToolCollection:
    """
    Manages a collection of callable tools from various tool sources based on a
    list of tool source names and tool names. Supports dynamic loading, filtering,
    and management of tools for a specific user context.
    """
    def __init__(self,
                 tool_source_list: Optional[Set[str]] = None,
                 tool_name_list: Optional[Set[str]] = None,
                 user: Optional[UserOrUserID] = 'global',
                 tool_providers: Optional[ToolProviderDict] = None,
                 tool_filter_fn: Optional[ToolNameFilterFn] = None, *args, **kwargs):

        # Tool sources that should be included in the collection
        self.tool_source_names: Set[str] = tool_source_list if set(tool_source_list) else set()

        # Instances of the tool sources that ARE in the collection
        self.tool_source_instances: ToolSourceDict = {}

        # Specific tool names that should be included in the collection
        self.tool_names: Set[str] = tool_name_list if set(tool_name_list) else set()

        # All callable tool instances in the collection
        self.tools: CallableToolDict = {}

        if tool_providers:
            self.tool_providers: ToolProviderDict = tool_providers
        else:
            if hasattr(user, 'tool_providers'):
                self.tool_providers: ToolProviderDict = user.tool_providers
            else:
                self.tool_providers: ToolProviderDict = {}

        self.tool_filter_fn: ToolNameFilterFn = tool_filter_fn if tool_filter_fn else lambda _: True
        self.user = user
        self.tool_args = args
        self.tool_kwargs = kwargs
        self.tool_block_expressions: Set[str] = set()
        self.tool_instructions: List[str] = []

    def refresh_tools(self):
        new_sources = [name for name in self.tool_source_names
                       if name not in self.tool_source_instances]


        new_source_instances: List[AbstractToolSource] = CallableToolRegistry.instantiate_source(new_sources,
                                                                                                 self.user,
                                                                                                 self.tool_providers,
                                                                                           *self.tool_args,
                                                                                                 **self.tool_kwargs)

        for instance in new_source_instances:
            source_tools = CallableToolRegistry.get_source_tools(instance.name, self.user)
            if not source_tools:
                continue

            self.tool_source_instances[instance.name] = instance

            for tool in source_tools:
                if not self.tool_filter_fn(tool.name):
                    continue

                self.tool_names.add(tool.name)
                self.tools[tool.name] = tool

        new_tools = [name for name in self.tool_names
                     if name not in self.tools]

        for tool_name in new_tools:
            tool_instance = CallableToolRegistry.get_or_instantiate(tool_name, self.user)
            if tool_instance and self.tool_filter_fn(tool_name):
                self.tools[tool_name] = tool_instance

        self._cache_tool_instructions()

    def _cache_tool_instructions(self):
        self.tool_block_expressions = set()
        self.tool_instructions = []
        for source in self.tool_source_instances.values():
            if source.agent_instructions is not None:
                if str(source.agent_instructions).startswith("blocks/"):
                    self.tool_block_expressions.add(str(source.agent_instructions))
                elif len(str(source.agent_instructions).strip()) > 0:
                    self.tool_instructions.append(source.agent_instructions)

    def create_tool_instruction_template(self, used_blocks: Set[str]) -> Tuple[JinjaLikeTemplate, Set[str]]:
        if not len(self.tool_block_expressions) and not len(self.tool_instructions):
            return JinjaLikeTemplate(""), used_blocks

        new_blocks = self.tool_block_expressions.difference(used_blocks)
        tool_block_expressions = "\n\n---\n\n".join([block(expr) for expr in new_blocks])
        agent_text_instructions = "\n\n---\n\n".join(self.tool_instructions)

        if len(tool_block_expressions) > 0 and len(agent_text_instructions) > 0:
            full_instructions = f"{tool_block_expressions}\n\n---\n\n{agent_text_instructions}"
        elif len(tool_block_expressions) > 0:
            full_instructions = tool_block_expressions
        else:
            full_instructions = agent_text_instructions

        return JinjaLikeTemplate(f"# Additional Tool Instructions and Information\n\n{full_instructions}"), new_blocks

    def have_missing_sources(self) -> bool:
        return len(self.tool_source_instances) < len(self.tool_source_names)

    def missing_sources(self) -> List[str]:
        if not self.have_missing_sources():
            return []

        active_names = [instance.__class__.__name__ for instance in self.tool_source_instances.values()]
        return [name for name in self.tool_source_names if name not in active_names]

    def get_instance(self, toolsource_name: str) -> Optional[AbstractToolSource]:
        return self.tool_source_instances.get(toolsource_name)

    def tool_schemas(self, vendor: str) -> List[Dict[str, Any]]:
        return [tool.schemas[vendor] for tool in self.tools.values()]

    def active(self) -> List[str]:
        return [instance.name for instance in self.tools.values()]

    def activate_tool(self, tool_name: str) -> bool:
        if tool_name in self.tools:
            return True
        try:
            tool_instance = CallableToolRegistry.get_or_instantiate(tool_name,
                                                                    self.user,
                                                                    *self.tool_args,
                                                                    **self.tool_kwargs)
        except Exception:
            return False

        self.tools[tool_name] = tool_instance
        return True

    def activate_tool_source(self, toolsource_name: str) -> bool:
        if toolsource_name in self.tool_source_instances:
            return True

        if toolsource_name not in self.tool_source_names:
            self.tool_source_names.add(toolsource_name)

        self.refresh_tools()
        return toolsource_name in self.tool_source_instances

    def deactivate_tool(self, tool_name: str) -> bool:
        if tool_name not in self.tools:
            return True
        self.tool_names.remove(tool_name)
        del self.tools[tool_name]
        return True

    def deactivate_tool_source(self, toolsource_name: str):
        if toolsource_name not in self.tool_source_instances:
            return True

        self.tool_source_names.remove(toolsource_name)
        del self.tool_source_instances[toolsource_name]

        for tool in self.tools.values():
            if tool.definition.tool_source == toolsource_name:
                    del self.tools[tool.name]

        return True

    def activate_tool_or_source(self, name: str) -> bool:
        if ToolSourceRegistry.has(name):
            return self.activate_tool_source(name)

        return self.activate_tool(name)

    def deactivate_tool_or_source(self, name: str) -> bool:
        if ToolSourceRegistry.has(name):
            return self.deactivate_tool_source(name)

        return self.deactivate_tool(name)

    def __getattr__(self, item):
        if item.startswith("__") and item.endswith("__"):
            raise AttributeError(item)

        tool = self.tools.get(item, self.tool_source_instances.get(item))
        if tool:
            return RenderWrapper(item, self, tool)

        raise AttributeError(item)
