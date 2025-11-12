from typing import Any, Optional, Dict

from ..interfaces.interaction_context import AbstractInteractionContext

try:
    import asyncio
except ImportError:
    asyncio = None  # type: ignore

from agent_c.util.registries.callable_tool import CallableToolRegistry
from .tool_call_result import ToolCallResult
from agent_c.interfaces.callable_tool import AbstractCallableTool


class CallableTool(AbstractCallableTool):
    async def __call__(self, tool_call_id: str, context: AbstractInteractionContext = None,  tool_request: Optional[Dict[str, Any]] = None, *args, **kwargs) -> ToolCallResult:
        """
        Call the tool function, handling both async and sync methods.

        The __call__ method itself is async to work within the async framework,
        but it only awaits if the underlying function is actually async.
        """
        if self.definition.requires_context and not context:
            raise ValueError(f"Tool '{self.definition.name}' requires context but none was provided.")

        if self.definition.requires_context:
            kwargs['context'] = context

        if self.definition.requires_tool_call_id:
            kwargs['tool_call_id'] = tool_call_id

        try:
            if self.definition.is_async:
                content = await self.func(*args, **kwargs)
            else:
                content = self.func(*args, **kwargs)

            if self.definition.requires_context:
                del kwargs['context']

            if self.definition.requires_tool_call_id:
                del kwargs['tool_call_id']

            return ToolCallResult(tool_call_id=tool_call_id, tool_request=tool_request, content=content)
        except Exception as e:
            return ToolCallResult(tool_call_id=tool_call_id, tool_request=tool_request, content=f"This call resulted in an unhandled exception {e.__class__.__name__}: {e}", exception=e)

    def call_sync(self, tool_call_id: str, context: AbstractInteractionContext = None, tool_request: Optional[Dict[str, Any]] = None, *args, **kwargs) -> ToolCallResult:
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
                return ToolCallResult(tool_call_id=tool_call_id, tool_request=tool_request, content=content)
            except Exception as e:
                return ToolCallResult(tool_call_id=tool_call_id, tool_request=tool_request, content=f"This call resulted in an unhandled exception {e.__class__.__name__}: {e}", exception=e)


    def call_as_task(self, tool_call_id: str, context: AbstractInteractionContext = None,  tool_request: Optional[Dict[str, Any]] = None, *args, **kwargs) -> "asyncio.Task":
        """
        Call the tool function as an asyncio Task.

        This allows the caller to manage the task directly.
        """
        if self.definition.requires_context and not context:
            raise ValueError(f"Tool '{self.definition.name}' requires context but none was provided.")

        if self.definition.requires_tool_call_id:
            kwargs['tool_call_id'] = tool_call_id

        return asyncio.create_task(self.__call__(tool_call_id, context, tool_request, *args, **kwargs))

    def register(self):
        CallableToolRegistry.register(self)

