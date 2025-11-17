from typing import Optional, List, Union

from .context_helper_provider import ContextHelperProvider
from .render_variable_provider import RenderVariableProvider
from .env_provider import  AbstractEnvProvider

DEFAULT_TOOL_SOURCE_SEPARATOR = "."

class AbstractToolSource(RenderVariableProvider, ContextHelperProvider):
    """
    Interface for a source of tools that can be called by an agent.
    """
    name: str
    valid: bool
    provider: str
    env_provider: AbstractEnvProvider = None
    agent_instructions: Optional[str] = None
    user_instructions: Optional[str] = None
    required_tools: Optional[List[str]] = []
    prefix_tool_names: bool = True
    tool_sep: str = DEFAULT_TOOL_SOURCE_SEPARATOR # Used when prefixing tool names

    def __init__(self, name: Optional[str] = None,
                 env_provider: Optional[AbstractEnvProvider] = None,
                 agent_instructions: Optional[str] = None,
                 user_instructions: Optional[str] = None,
                 provider: Optional[str] = None,
                 tool_class_name: Optional[str] = None,
                 **kwargs):

        if tool_class_name is not None:
            self.name = tool_class_name
        else:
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

        self.user_instructions = user_instructions
        if self.user_instructions is None:
            self.user_instructions = self.__class__.user_instructions


SourceNameOrClassName = Optional[Union[str, AbstractToolSource, type[AbstractToolSource]]]