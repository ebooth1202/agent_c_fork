from textwrap import dedent
from typing import Optional, Dict, Any, List, TYPE_CHECKING, Mapping

from agent_c.interfaces import UserOrUserID
from agent_c.interfaces.interaction_context import AbstractInteractionContext
from agent_c.interfaces.tool_def import AbstractToolDefinition
from agent_c.tools.dependacy_spec import DependencySpec
from agent_c.util.registries.callable_tool import CallableToolRegistry
from agent_c.util.registries.tool_source import ToolSourceRegistry
from agent_c.util.string import to_snake_case
from agent_c.interfaces.tool_source import AbstractToolSource
from agent_c.interfaces.env_provider import AbstractEnvProvider
from agent_c.tools.tool_decorator import agentc_tool # noqa: F401

class ToolSource(AbstractToolSource):
    """
    Interface for a source of tools that can be called by an agent.
    """
    dependencies: List[DependencySpec] = []
    provider: Optional[str] = "agent_c"
    agent_instructions: Optional[str] = None
    user_instructions: Optional[str] = None
    tool_class_name: Optional[str] = None

    def __init__(self, name: Optional[str] = None,
                 env_provider: Optional[AbstractEnvProvider] = None,
                 agent_instructions: Optional[str] = None,
                 user_instructions: Optional[str] = None,
                 provider: Optional[str] = None,
                 register: bool = False,
                 tool_class_name: Optional[str] = None,
                 dependencies: Optional[List[DependencySpec]] = None,
                 **kwargs):

        self.name = name
        if self.name is None:
            self.name = self.__class__.name

        self.env_provider = env_provider
        if self.env_provider is None:
            try:
                from agent_c.util.os_env_provider import OSEnvProvider
                self.env_provider = OSEnvProvider()
            except ImportError:
                pass

        self.provider = provider
        if self.provider is None:
            self.provider = self.__class__.provider

        self.agent_instructions = agent_instructions
        if self.agent_instructions is None:
            self.agent_instructions = self.__class__.agent_instructions

        self.dependencies = dependencies
        if self.dependencies is None:
            self.dependencies = self.__class__.dependencies

        self.user_instructions = user_instructions
        if self.user_instructions is None:
            self.user_instructions = self.__class__.user_instructions

        if register:
            tool_class_name = tool_class_name or self.name
            ToolSourceRegistry.register(self.__class__, tool_class_name=tool_class_name)


    def populate_render_variables(self, context: 'AbstractInteractionContext', data: Mapping[str, Any]):
        """
        Derived classes can override this method to provide additional variables
        for rendering templates.

        data["context"] will contain the InteractionContext object when running in Agent C

        Args:
           data (Dict[str, Any]): The dictionary to populate with render variables.
        """
        pass

    @property
    def tool_defs(self) -> List[AbstractToolDefinition]:
        return self.get_tool_defs()

    @classmethod
    def get_tool_defs(cls) -> List[AbstractToolDefinition]:
        if hasattr(cls, '_tool_defs_cache'):
            return cls._tool_defs_cache

        cls._tool_defs_cache = []
        for name in dir(cls):
            if name.startswith('_'):
                continue
            try:
                attr = getattr(cls, name)
                if isinstance(attr, AbstractToolDefinition):
                    cls._tool_defs_cache.append(attr)
            except (AttributeError, RecursionError):
                continue

        return cls._tool_defs_cache


    @classmethod
    def ensure_tool_source(cls, target=None) -> True:
        if target is None:
            target = cls

        if 'name' not in target.__dict__:
            if 'tool_class_name' in target.__dict__:
                name = target.tool_class_name
            else:
                name = to_snake_case(target.__name__, remove_suffixes=["tools", "toolset", "source", "tool"])
        else:
            name = target.name

        if name.startswith("base_") or name == '':
            return False

        target.name = name

        if 'provider' not in target.__dict__:
            target.provider = "agent_c"

        if 'user_instructions' not in target.__dict__:
            if target.__doc__:
                target.user_instructions = dedent(target.__doc__)
            else:
                target.user_instructions = f"blocks/tools/{target.provider}/{target.name}/agent_instructions"

        if 'dependencies' not in target.__dict__:
            target.dependencies = [DependencySpec(package="agent_c_tools")]

        if 'agent_instructions' not in target.__dict__:
            target.agent_instructions = f"blocks/tools/{target.provider}/{target.name}/agent_instructions"

        target._is_tool_source = True

        return True

    def __init_subclass__(cls, **kwargs):
        """Auto-register tool sources when they're defined"""
        super().__init_subclass__(**kwargs)

        if cls.ensure_tool_source():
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