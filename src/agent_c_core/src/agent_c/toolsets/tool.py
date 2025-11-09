from typing import Dict, Any, Optional, Callable, TYPE_CHECKING, Union, Tuple

from pydantic import Field

from ..models import BaseModel
from ..util import to_snake_case

if TYPE_CHECKING:
    from agent_c.toolsets import ToolProvider
    from .tool_source import ToolSource


class ToolDefinition:
    name: str
    func: Callable
    schemas: Dict[str, Dict[str, Any]]
    tool_source: Any = None
    block: Optional[str]
    description: Optional[str]
    user_description: Optional[str]
    provider: str = "open"  # The tool provider name, or "open" for no provider
    requires_context = False  # Set during schema building, if the tool function has a context parameter
    is_async = False  # Set during initialization, if the tool function is async
    requires_tool_call_id = False  # Set during schema building, if the tool function has a tool_call_id parameter

    def __init__(self, name: Optional[str] = None, func: Optional[Callable] = None,
                 schemas: Optional[Dict[str, Dict[str, Any]]] = None, tool_source: Any = None,
                 block: Optional[str] = None, user_description: Optional[str] = None, provider: str = "agent_c",
                 description: Optional[str] = None):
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

class ToolCallResult(BaseModel):
    tool_call_id: str = Field(..., description="The unique identifier for the tool call")
    content: str = Field(..., description="The result returned by the tool")
    exception: Optional[Any] = Field(None, description="Any exception message if the tool call failed")


class CallableTool:
    definition: ToolDefinition
    func: Callable
    source_instance: Any = None
    valid: bool = True

    def __init__(self, definition: ToolDefinition, instance: Optional[Any]):
        self.definition = definition
        if definition.provider is None:
            self.func = definition.func
        else:
            self.source_instance = instance
            self.func = getattr(self.source_instance, definition.func.__name__)

    async def __call__(self, tool_call_id: str, context = None, *args, **kwargs) -> ToolCallResult:
        """
        Call the tool function, handling both async and sync methods.

        The __call__ method itself is async to work within the async framework,
        but it only awaits if the underlying function is actually async.
        """
        if self.definition.requires_context and not context:
            raise ValueError(f"Tool '{self.definition.name}' requires context but none was provided.")

        if self.definition.requires_tool_call_id:
            kwargs['tool_call_id'] = tool_call_id
        try:
            if self.definition.is_async:
                content = await self.func(*args, **kwargs)
            else:
                content = self.func(*args, **kwargs)

            return ToolCallResult(tool_call_id=tool_call_id, content=content)
        except Exception as e:
            return ToolCallResult(tool_call_id=tool_call_id, content=f"This call resulted in an unhandled exception {e.__class__.__name__}: {e}", exception=e)

    def call_sync(self, tool_call_id: str, context = None, *args, **kwargs) -> ToolCallResult:
        """
        Call the tool function.  Async functions will rasise an error.

        """
        if self.definition.requires_context and not context:
            raise ValueError(f"Tool '{self.definition.name}' requires context but none was provided.")

        if self.definition.requires_tool_call_id:
            kwargs['tool_call_id'] = tool_call_id

        if self.definition.is_async:
            raise RuntimeError(f"Tool '{self.definition.name}' is asynchronous and cannot be called synchronously.")
        else:
            try:
                content = self.func(*args, **kwargs)
                return ToolCallResult(tool_call_id=tool_call_id, content=content)
            except Exception as e:
                return ToolCallResult(tool_call_id=tool_call_id, content=f"This call resulted in an unhandled exception {e.__class__.__name__}: {e}", exception=e)


    def call_as_task(self, tool_call_id: str, context = None, *args, **kwargs) -> "asyncio.Task":
        """
        Call the tool function as an asyncio Task.

        This allows the caller to manage the task directly.
        """
        import asyncio

        if self.definition.requires_context and not context:
            raise ValueError(f"Tool '{self.definition.name}' requires context but none was provided.")

        if self.definition.requires_tool_call_id:
            kwargs['tool_call_id'] = tool_call_id

        return asyncio.create_task(self.__call__(tool_call_id, context, *args, **kwargs))


    @property
    def name(self) -> str:
        return self.definition.name

    @property
    def schemas(self) -> Dict[str, Dict[str, Any]]:
        return self.definition.schemas

    @property
    def block(self) -> Optional[str]:
        return self.definition.block
