from typing import List, Dict, Any, Optional, Set, Tuple
from ..interfaces import UserOrUserID
from ..interfaces.tool_source import AbstractToolSource
from ..interfaces.tools import ToolProviderDict, CallableToolList, CallableToolDict, ToolSourceList, ToolSourceDict, ToolNameFilterFn
from ..prompt_rendering.jinjalike_template import JinjaLikeTemplate
from ..util.registries.callable_tool import CallableToolRegistry
from agent_c.prompt_rendering.template_utils import block


class ToolCollection:
    """
    Manages a collection of callable tools from various tool sources based on a
    list of tool source names and tool names. Supports dynamic loading, filtering,
    and management of tools for a specific user context.
    """
    tool_list: CallableToolList
    tools: CallableToolDict
    tool_source_instance_list: ToolSourceList
    tool_source_instances: ToolSourceDict
    tool_source_list: List[str]
    tool_name_list: List[str]
    tool_providers: ToolProviderDict
    user: UserOrUserID
    tool_filter_fn: Optional[ToolNameFilterFn]

    def __init__(self, tool_source_list: Optional[List[str]] = None, tool_name_list: Optional[List[str]] = None,
                 user: Optional[UserOrUserID] = 'global',
                 tool_providers: Optional[ToolProviderDict] = None,
                 tool_filter_fn: Optional[ToolNameFilterFn] = None, *args, **kwargs):


        self.tool_source_list = tool_source_list if tool_source_list else []
        self.tool_name_list = tool_name_list if tool_name_list else []
        if tool_providers:
            self.tool_providers = tool_providers
        else:
            if hasattr(user, 'tool_providers'):
                self.tool_providers = user.tool_providers
            else:
                self.tool_providers = {}

        self.tool_filter_fn = tool_filter_fn if tool_filter_fn else lambda _: True
        self.user = user
        self.tool_args = args
        self.tool_kwargs = kwargs
        self.tool_block_expressions: Set[str] = set()
        self.tool_instructions: List[str] = []

    def _lookup_tools(self):
        tool_source_instance_list: List[AbstractToolSource] = CallableToolRegistry.instantiate_source(self.tool_source_list,
                                                                                                      self.user,
                                                                                                      self.tool_providers,
                                                                                                      *self.tool_args,
                                                                                                      **self.tool_kwargs)
        self.tool_list = []
        self.tools = {}
        self.tool_source_instance_list =  tool_source_instance_list
        self.tool_source_instances = {}


        for instance in tool_source_instance_list:
            self.tool_source_instances[instance.name] = instance
            source_tools = CallableToolRegistry.get_source_tools(instance.name, self.user)
            if not source_tools:
                continue
            for tool in source_tools:
                if not self.tool_filter_fn(tool.name):
                    continue
                self.tool_list.append(tool)
                self.tools[tool.name] = tool

        for tool_name in self.tool_name_list:
            try:
                if tool_name in self.tools:
                    continue
            except Exception:
                continue
            tool_instance = CallableToolRegistry.get_or_instantiate(tool_name, self.user)
            if tool_instance and self.tool_filter_fn(tool_name):
                self.tool_list.append(tool_instance)
                self.tools[tool_name] = tool_instance

        self._cache_tool_instructions()

    def _cache_tool_instructions(self):
        self.tool_block_expressions = set()
        self.tool_instructions = []
        for source in self.tool_source_instance_list:
            if source.agent_instructions is not None:
                if str(source.agent_instructions).startswith("blocks/"):
                    self.tool_block_expressions.add(str(source.agent_instructions))
                elif len(str(source.agent_instructions).strip()) > 0:
                    self.tool_instructions.append(source.agent_instructions)

    def create_tool_instruction_template(self, used_blocks: Set[str]) -> Tuple[JinjaLikeTemplate, Set[str]]:
        if not len(self.tool_block_expressions) and not len(self.tool_instructions):
            return JinjaLikeTemplate(""), used_blocks

        tool_block_expressions = "\n\n---\n\n".join([block(expr) for expr in self.tool_block_expressions if expr not in used_blocks])
        agent_text_instructions = "\n\n---\n\n".join(self.tool_instructions)

        if len(tool_block_expressions) > 0 and len(agent_text_instructions) > 0:
            full_instructions = f"{tool_block_expressions}\n\n---\n\n{agent_text_instructions}"
            used_blocks.update(self.tool_block_expressions)
        elif len(tool_block_expressions) > 0:
            full_instructions = tool_block_expressions
            used_blocks.update(self.tool_block_expressions)
        else:
            full_instructions = agent_text_instructions

        return JinjaLikeTemplate(f"# Additional Tool Instructions and Information\n\n{full_instructions}"), used_blocks


    def refresh_tools(self):
        self._lookup_tools()

    def have_missing_sources(self) -> bool:
        return len(self.tool_source_instances) < len(self.tool_source_list)

    def missing(self) -> List[str]:
        if not self.have_missing_sources():
            return []

        active_names = [instance.__class__.__name__ for instance in self.tool_source_instances]
        return [name for name in self.tool_source_list if name not in active_names]

    def get_instance(self, toolsource_name: str) -> Optional[AbstractToolSource]:
        return self.tool_source_instances.get(toolsource_name)

    def tool_schemas(self, vendor: str) -> List[Dict[str, Any]]:
        return [tool.schemas[vendor] for tool in self.tool_list]

    def equipped(self) -> List[str]:
        return [instance.name for instance in self.tool_list]

    @property
    def tool_sections(self) -> List:
        return [toolset.agent_instructions for toolset in self.t if toolset.agent_instructions is not None]

    def equip_tool_source(self, toolsource_name: str) -> bool:
        if toolsource_name in self.tool_source_instances:
            return True
        try:
            toolset_instance = CallableToolRegistry.instantiate_source(toolsource_name, self.user)
        except Exception:
            return False

        self.tool_source_list.append(toolsource_name)
        self.tool_source_instances[toolsource_name] = toolset_instance
        return True

    def equip_tool(self, tool_name: str) -> bool:
        if tool_name in self.tools:
            return True
        try:
            tool_instance = CallableToolRegistry.get_or_instantiate(tool_name, self.user)
        except Exception:
            return False

        self.tool_list.append(tool_instance)
        self.tools[tool_name] = tool_instance
        return True

    def remove_tool(self, tool_name: str) -> bool:
        if tool_name not in self.tools:
            return True

        tool_instance = self.tools[tool_name]
        self.tool_list.remove(tool_instance)
        del self.tools[tool_name]
        return True


    def did_equip_tool_source(self, toolsource_name: str) -> str:
        equipped = self.equip_tool_source(toolsource_name)
        if not equipped:
            return f"did_not_equip_{toolsource_name}"

        return f"equipped_{toolsource_name}"

    def remove_tool_source(self, toolsource_name: str):
        if toolsource_name not in self.tool_source_list:
            return True

        self.tool_source_list.remove(toolsource_name)
        for instance in self.tool_source_instance_list:
            if toolsource_name == instance.name or toolsource_name == instance.__class__.__name__:
                self.tool_source_instance_list.remove(instance)
                break

        for tool in self.tool_list:
            if tool.definition.tool_source == toolsource_name:
                self.tool_list.remove(tool)
                if tool.name in self.tools:
                    del self.tools[tool.name]

        return True

    def did_remove_tool_source(self, toolsource_name: str) -> str:
        removed = self.remove_tool_source(toolsource_name)
        if not removed:
            return f"did_not_remove_{toolsource_name}"

        return f"removed_{toolsource_name}"