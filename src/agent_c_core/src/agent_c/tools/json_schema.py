from typing import Callable, Dict, Union, Any, Optional

from agent_c.tools.tool_decorator import ToolDescriptor, agentc_tool


def json_schema(description: str,
                params: Union[Dict[str, dict[str, Any]], None],
                block: Optional[str] = None,
                user_description: Optional[str] = None) -> Callable:
    """
    Legacy decorator - wraps new tool decorator for backward compatibility.

    Args:
        description: Tool description for JSON schema
        params: Parameters schema for the tool
        block: Optional block identifier
        user_description: Optional user-facing description

    Returns:
        Decorated function with ToolDescriptor
    """
    return agentc_tool(
        description=description,
        params=params,
        block=block,
        user_description=user_description,

    )