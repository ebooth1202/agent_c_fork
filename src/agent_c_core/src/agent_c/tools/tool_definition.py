from typing import Dict, Any, Optional, Callable, List

from agent_c.interfaces.tool_def import AbstractToolDefinition
from agent_c.util.registries.tool_defs import ToolDefRegistry
from .dependacy_spec import DependencySpec

class ToolDefinition(AbstractToolDefinition):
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
    dependencies: List[DependencySpec] = None
    # MCP support fields
    title: Optional[str] = None  # An optional title for the tool
    icons: Optional[List['Icon']] = None
    meta: Optional[Dict[str, Any]] = None
    structured_output: Optional[bool] = None
    annotations: Optional['ToolAnnotations'] = None

    def __init__(self, name: Optional[str] = None, func: Optional[Callable] = None,
                 schemas: Optional[Dict[str, Dict[str, Any]]] = None, tool_source: Any = None,
                 block: Optional[str] = None, user_description: Optional[str] = None, provider: str = "agent_c",
                 description: Optional[str] = None, title: Optional[str] = None, icons: Optional[List['Icon']] = None,
                 meta: Optional[Dict[str, Any]] = None, structured_output: Optional[bool] = None,
                 annotations: Optional['ToolAnnotations'] = None, register: bool = True,
                 is_async: Optional[bool] = None, requires_context: Optional[bool] = None,
                 dependencies: List[DependencySpec] = None,
                 requires_tool_call_id: Optional[bool] = None):
        if name is not None:
            self.name = name
        if func is not None:
            self.func = func
        if schemas is not None:
            self.schemas = schemas
        if tool_source is not None:
            self.tool_source = tool_source
        if block is not None:
            self.block = block
        if user_description is not None:
            self.user_description = user_description
        if provider is not None:
            self.provider = provider
        if description is not None:
            self.description = description
        if is_async is not None:
            self.is_async = is_async
        if requires_context is not None:
            self.requires_context = requires_context
        if requires_tool_call_id is not None:
            self.requires_tool_call_id = requires_tool_call_id

        self.dependencies = dependencies or []

        self.title = title
        self.icons = icons
        self.meta = meta
        self.structured_output = structured_output
        self.annotations = annotations
        if register:
            ToolDefRegistry.register(self)

    def __format__(self, format_spec):
        if format_spec == "md":
            return self._to_md()

        return f"{self.name}: {self.description}"

    def _to_md(self) -> str:
        md = f"## `{self.name}`\n"
        if self.user_description:
            md += f"{self.user_description}\n\n"

        md += f"### Parameters:\n"
        for prop_name, val in self.schemas['claude'].get('input_schema', {}).get('properties', {}).items():
            md += f"- **{prop_name}** ({val.get('type', 'unknown')}): {val.get('description', '')}\n"

        md += "\n### Flags\n"
        md += f"- requires_context: {self.requires_context}\n"
        md += f"- is_async: {self.is_async}\n"
        if self.block:
            md += f"- Instruction Block: {self.block}\n"
        md += "\n"
        return md
