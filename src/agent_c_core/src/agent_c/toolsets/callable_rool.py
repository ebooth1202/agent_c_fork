from typing import Dict, Any, Optional, Callable, TYPE_CHECKING, Union, Tuple

from agent_c.util.registries.callable_tool import CallableToolRegistry
from .tool_call_result import ToolCallResult

if TYPE_CHECKING:
    from agent_c.toolsets.tool import ToolDefinition


class CallableTool:
    definition: 'ToolDefinition'
    func: Callable
    source_instance: Any = None
    valid: bool = True

    def __init__(self, definition: 'ToolDefinition', instance: Optional[Any]):
        self.definition = definition
        if definition.tool_source is None:
            self.func = definition.func
        else:
            self.source_instance = instance
            self.func = getattr(self.source_instance, definition.func.__name__)

    async def __call__(self, tool_call_id: str, context = None, *args, **kwargs) -> 'ToolCallResult':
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

    def call_sync(self, tool_call_id: str, context = None, *args, **kwargs) -> 'ToolCallResult':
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

    def _register(self):
        CallableToolRegistry.register(self)

    @property
    def name(self) -> str:
        return self.definition.name

    @property
    def schemas(self) -> Dict[str, Dict[str, Any]]:
        return self.definition.schemas

    @property
    def block(self) -> Optional[str]:
        return self.definition.block
