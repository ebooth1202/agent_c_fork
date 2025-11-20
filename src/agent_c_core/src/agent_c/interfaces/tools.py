from typing import Dict, TypeAlias, List, Callable

from .tool_def import AbstractToolDefinition
from .callable_tool import AbstractCallableTool
from .tool_source import AbstractToolSource
from .tool_provider import AbstractToolProvider

ToolProviderDict: TypeAlias = Dict[str, AbstractToolProvider]
ToolSourceDict: TypeAlias = Dict[str, AbstractToolSource]
ToolSourceList: TypeAlias = List[AbstractToolSource]
CallableToolList: TypeAlias = List[AbstractCallableTool]
CallableToolDict: TypeAlias = Dict[str, AbstractCallableTool]
ToolDefinitionList: TypeAlias = List[AbstractToolDefinition]
ToolDefinitionDict: TypeAlias = Dict[str, AbstractToolDefinition]
ToolNameFilterFn = Callable[[str], bool]