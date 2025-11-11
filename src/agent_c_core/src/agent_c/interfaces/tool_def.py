from abc import ABC, abstractmethod
from typing import Callable, Any, Optional, Dict


class AbstractToolDefinition(ABC):
    name: str
    func: Callable
    schemas: Dict[str, Dict[str, Any]]
    tool_source: Any
    block: Optional[str]
    description: Optional[str]
    user_description: Optional[str]
    provider: str = None  # The tool provider name, or None for no provider
    requires_context = False  # Set during schema building, if the tool function has a context parameter
    is_async = False  # Set during initialization, if the tool function is async
    requires_tool_call_id = False  # Set during schema building, if the tool function has a tool_call_id parameter

