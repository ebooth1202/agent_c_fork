from typing import Optional, List, Union

from .context_helper_provider import ContextHelperProvider
from .render_variable_provider import RenderVariableProvider
from .env_provider import  AbstractEnvProvider

DEFAULT_TOOL_SOURCE_SEPARATOR = "_"

class AbstractToolSource(RenderVariableProvider, ContextHelperProvider):
    """
    Interface for a source of tools that can be called by an agent.
    """
    name: str                                   # This will be prefixed on all tools from this source, if prefix_tool_names is True
    valid: bool                                 # Tools can be conditionally valid/invalid based on env, config, etc.
    provider: str                               # Tools which require a special initialization can use a provider to create them
    env_provider: AbstractEnvProvider = None    # Used to get environment variables for tool configuration
    agent_instructions: Optional[str] = None    # Instructions shown to the agent about how/when to use this tool source
    user_instructions: Optional[str] = None     # Instructions shown to the user about how/when this tool source is used
    prefix_tool_names: bool = True              # Add the tool source name as a prefix to all tool names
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