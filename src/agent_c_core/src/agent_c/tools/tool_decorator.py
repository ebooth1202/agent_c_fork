from typing import Callable, Optional, List, Dict, Any

from .tool_descriptor import ToolDescriptor

def agentc_tool(
        user_description: Optional[str] = None,
        block: Optional[str] = None,
        skip_params: Optional[List[str]] = None,
        name_prefix: Optional[str] = None,
        name_sep: Optional[str] = None,
        use_prefix: Optional[bool] = None,
        provider: Optional[str] = None,
        name: Optional[str] = None,
        force_schema: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None,
        description: Optional[str] = None,
        title: Optional[str] = None,
        icons: Optional[List['Icon']] = None,
        meta: Optional[Dict[str, Any]] = None,
        structured_output: Optional[bool] = None,
        annotations: Optional['ToolAnnotations'] = None,
        tool_source: Any = None
) -> Callable:
    """
    A decorator that automatically generates JSON schema from function signature and docstring.

    When used on class methods, automatically prefixes tool name with parent class's
    name and tool_sep attributes (unless overridden).

    Args:
        block: Optional block identifier
        skip_params: List of parameter names to exclude from schema (e.g., internal context params)
        name_prefix: Optional explicit name prefix (overrides class 'name' attribute)
        name_sep: Optional explicit separator (overrides class 'tool_sep' attribute)
        use_prefix: Optional flag to force prefixing (overrides class 'prefix_tool_names' attribute)

    Returns:
        The decorated function with attached schema.
    """
    def decorator(func: Callable) -> ToolDescriptor:
        return ToolDescriptor(func,
                              user_description,
                              block,
                              skip_params,
                              name_prefix,
                              name_sep,
                              use_prefix,
                              provider,
                              name,
                              register=False,
                              force_schema=force_schema,
                              params=params,
                              description=description,
                              title=title,
                              icons=icons,
                              meta=meta,
                              structured_output=structured_output,
                              annotations=annotations,
                              tool_source=tool_source)

    return decorator

def tool(
        user_description: Optional[str] = None,
        block: Optional[str] = None,
        skip_params: Optional[List[str]] = None,
        name_prefix: Optional[str] = None,
        name_sep: Optional[str] = None,
        use_prefix: Optional[bool] = None,
        provider: Optional[str] = None,
        name: Optional[str] = None,
        params: Optional[Dict[str, Any]] = None,
        description: Optional[str] = None,
        force_schema: Optional[Dict[str, Any]] = None,
        title: Optional[str] = None,
        icons: Optional[List['Icon']] = None,
        meta: Optional[Dict[str, Any]] = None,
        structured_output: Optional[bool] = None,
        annotations: Optional['ToolAnnotations'] = None,
        tool_source: Any = None
) -> Callable:
    """
    A decorator that automatically generates JSON schema from function signature and docstring.

    When used on class methods, automatically prefixes tool name with parent class's
    name and tool_sep attributes (unless overridden).

    Args:
        user_description: Optional description override. If not provided, uses function docstring.
        block: Optional block identifier
        skip_params: List of parameter names to exclude from schema (e.g., internal context params)
        name_prefix: Optional explicit name prefix (overrides class 'name' attribute)
        name_sep: Optional explicit separator (overrides class 'tool_sep' attribute)
        use_prefix: Optional flag to force prefixing (overrides class 'prefix_tool_names' attribute)

    Returns:
        The decorated function with attached schema.
    """
    def decorator(func: Callable) -> ToolDescriptor:
        return ToolDescriptor(func,
                              user_description,
                              block,
                              skip_params,
                              name_prefix,
                              name_sep,
                              use_prefix,
                              provider,
                              name,
                              force_schema=force_schema,
                              params=params,
                              description=description,
                              title=title,
                              icons=icons,
                              meta=meta,
                              structured_output=structured_output,
                              annotations=annotations,
                              tool_source=tool_source)

    return decorator

