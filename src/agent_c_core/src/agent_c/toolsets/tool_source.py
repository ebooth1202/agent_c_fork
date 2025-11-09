from textwrap import dedent
from typing import Optional, Dict, Any, List, Union, TYPE_CHECKING

from agent_c.util.env_provider import EnvProvider, OSEnvProvider

from agent_c.util.string import to_snake_case
from agent_c.toolsets.tool import ToolDefinition

if TYPE_CHECKING:
    from agent_c.util.string import JinjaLikeTemplate, to_snake_case
    from agent_c.prompting import PromptSection
    from agent_c.models.instruction_block import BaseToolInstructionBlock, BaseInstructionBlock
    from .tool import CallableTool

DEFAULT_TOOL_SOURCE_SEPARATOR = "."

class ToolSource:
    """
    Interface for a source of tools that can be called by an agent.
    """
    name: str  = None
    valid: bool  = True
    provider: str  = "agent_c"
    env_provider: EnvProvider = None
    agent_instructions: Optional[Union[str, 'PromptSection',  'JinjaLikeTemplate', 'BaseInstructionBlock']] = None
    user_instructions: Optional[Union[str, 'PromptSection',  'JinjaLikeTemplate', 'BaseInstructionBlock']] = None
    required_tools: Optional[List[str]] = []
    prefix_tool_names: bool = True
    tool_sep: str = DEFAULT_TOOL_SOURCE_SEPARATOR # Used when prefixing tool names

    def __init__(self, name: Optional[str] = None, env_provider: Optional[EnvProvider] = None):
        if self.name is None:
            self.name = name
        if self.name is None:
            self.name = to_snake_case(self.__class__.__name__, remove_suffixes=["tools", "toolset", "source", "tool"])

        if self.env_provider is None:
            self.env_provider = env_provider if env_provider is not None else OSEnvProvider()

        if self.agent_instructions is None:
            self.agent_instructions = f"blocks/tools/{self.provider}/{self.name}_agent_instructions"

        if self.agent_instructions is None:
            self.agent_instructions = f"blocks/tools/{self.provider}/{self.name}_user_instructions"

        if self.user_instructions is None:
            self.user_instructions = dedent(self.__class__.__doc__)

    def populate_render_variables(self, data: Dict[str, Any]):
        """
        Derived classes can override this method to provide additional variables
        for rendering templates.

        data["context"] will contain the InteractionContext object when running in Agent C

        Args:
           data (Dict[str, Any]): The dictionary to populate with render variables.
        """
        pass

    @property
    def tool_defs(self) -> List['ToolDefinition']:
        return self.get_tool_defs()

    @classmethod
    def get_tool_defs(cls) -> List['ToolDefinition']:
        if hasattr(cls, '_tool_defs_cache'):
            return cls._tool_defs_cache

        cls._tool_defs_cache = []
        for name in dir(cls):
            if name.startswith('_'):
                continue
            try:
                attr = getattr(cls, name)
                if isinstance(attr, ToolDefinition):
                    cls._tool_defs_cache.append(attr)
            except (AttributeError, RecursionError):
                continue

        return cls._tool_defs_cache

    def __init_subclass__(cls, **kwargs):
        """Auto-register tool sources when they're defined"""
        super().__init_subclass__(**kwargs)
        if cls.name is None:
            cls.name = to_snake_case(cls.__name__, remove_suffixes=["tools", "toolset", "source", "tool"])

        if cls.name.startswith("base_"):
            return  # Don't register base classes
        from agent_c.util.registries.tool_source import ToolSourceRegistry
        ToolSourceRegistry.register(cls)

    def __format__(self, format_spec):
        if format_spec == "md":
            return self._to_md()

        return f"{self.name}: {self.user_instructions}"

    def _to_md(self) -> str:
        md = f"# {self.name.title()} Tools\n"
        if self.user_instructions:
            md += f"{self.user_instructions}\n"

        md += f"Protides:\n\n"
        for tool_def in self.tool_defs:
            md += f"{tool_def:md}\n"

        return md