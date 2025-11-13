from typing import Callable, Any, Optional, Dict, List

from agent_c.interfaces import StringOrTemplate


class AbstractToolDefinition:
    name: str
    func: Callable
    schemas: Dict[str, Dict[str, Any]]
    tool_source: Optional[Any] = None
    block: Optional[StringOrTemplate] = None
    description: Optional[str] = None
    user_description: Optional[str] = None
    provider: str = None  # The tool provider name, or None for no provider
    requires_context = False  # Set during schema building, if the tool function has a context parameter
    is_async = False  # Set during initialization, if the tool function is async
    requires_tool_call_id = False  # Set during schema building, if the tool function has a tool_call_id parameter
    title: Optional[str] = None  # An optional title for the tool
    icons: Optional[List] = None
    meta: Optional[Dict[str, Any]] = None
    structured_output: Optional[bool] = None
    annotations: Optional['ToolAnnotations'] = None