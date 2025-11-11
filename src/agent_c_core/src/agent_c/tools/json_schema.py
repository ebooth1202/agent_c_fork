from typing import Callable, Dict, Union, Any, Optional

from agent_c.tools.tool_decorator import ToolDescriptor


def json_schema(description: str, params: Union[Dict[str, dict[str, Any]], None],
                block: Optional[str] = None, user_description: Optional[str] = None) -> Callable:
    """
    A decorator to attach an OpenAI compatible JSON schema to a function.
    Automatically prefixes the tool name with the parent class's name and tool_sep.
    """
    def decorator(func: Callable) -> ToolDescriptor:
        return ToolDescriptor(func, description=description, params=params, block=block, user_description=user_description, register=False)

    return decorator
