from abc import ABC
from typing import Optional, List, Union

from .render_variable_provider import RenderVariableProvider
from .env_provider import  AbstractEnvProvider

DEFAULT_TOOL_SOURCE_SEPARATOR = "."

class AbstractToolSource(ABC, RenderVariableProvider):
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


SourceNameOrClassName = Optional[Union[str, AbstractToolSource, type[AbstractToolSource]]]