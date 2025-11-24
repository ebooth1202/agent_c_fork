from typing import Any, Optional, Dict, TYPE_CHECKING

from ..util.logging_utils import LoggingManager

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext

try:
    import asyncio
except ImportError:
    asyncio = None  # type: ignore

from agent_c.util.registries.callable_tool import CallableToolRegistry
from .tool_call_result import ToolCallResult
from agent_c.interfaces.callable_tool import AbstractCallableTool


class CallableTool(AbstractCallableTool):
    async def __call__(self, tool_call_id: Optional[str] = None, context: Optional['InteractionContext'] = None,  tool_request: Optional[Dict[str, Any]] = None, *args, **kwargs) -> ToolCallResult:
        """
        Call the tool function, handling both async and sync methods.

        The __call__ method itself is async to work within the async framework,
        but it only awaits if the underlying function is actually async.
        """
        if self.definition.requires_context and not context:
            raise ValueError(f"Tool '{self.definition.name}' requires context but none was provided.")

        if self.definition.requires_tool_call_id and not tool_call_id:
            raise ValueError(f"Tool '{self.definition.name}' requires tool_call_id but none was provided.")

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

            return ToolCallResult(tool=self, tool_call_id=tool_call_id, tool_request=tool_request, content=content)
        except Exception as e:
            if context is not None:
                await context.send_system_message(f"An internal error occurred while executing a tool. {e.__class__} {e}", severity="error")
            LoggingManager("CallableTool").get_logger().error(f"Error calling tool '{self.definition.name}': {e.__class__.__name__}: {e}", exc_info=True)
            return ToolCallResult(tool=self, tool_call_id=tool_call_id, tool_request=tool_request, content=f"This call resulted in an unhandled exception {e.__class__.__name__}: {e}", exception=e)

    def __repr__(self):
        if self.definition.tool_source:
            return f"CallableTool(name={self.definition.name}, source={self.definition.tool_source})"
        return f"CallableTool(name={self.definition.name})"

    def call_sync(self, tool_call_id: Optional[str] = None, context: Optional[Any] = None,  tool_request: Optional[Dict[str, Any]] = None, *args, **kwargs) -> ToolCallResult:
        """
        Call the tool function.  Async functions will rasise an error.

        """
        if self.definition.requires_context and not context:
            raise ValueError(f"Tool '{self.definition.name}' requires context but none was provided.")

        if self.definition.requires_context:
            kwargs['context'] = context

        if self.definition.requires_tool_call_id:
            kwargs['tool_call_id'] = tool_call_id

        if tool_request is not None:
            kwargs['tool_request'] = tool_request

        if self.definition.is_async:
            raise RuntimeError(f"Tool '{self.definition.name}' is asynchronous and cannot be called synchronously.")
        else:
            try:
                content = self.func(*args, **kwargs)
                return ToolCallResult(tool=self, tool_call_id=tool_call_id, tool_request=tool_request, content=content)
            except Exception as e:
                return ToolCallResult(tool=self, tool_call_id=tool_call_id, tool_request=tool_request, content=f"This call resulted in an unhandled exception {e.__class__.__name__}: {e}", exception=e)


    def call_as_task(self, tool_call_id: Optional[str] = None, context: Optional[Any] = None,  tool_request: Optional[Dict[str, Any]] = None, *args, **kwargs) -> "asyncio.Task":
        """
        Call the tool function as an asyncio Task.

        This allows the caller to manage the task directly.
        """
        if self.definition.requires_context and not context:
            raise ValueError(f"Tool '{self.definition.name}' requires context but none was provided.")

        if self.definition.requires_tool_call_id and not tool_call_id:
            raise ValueError(f"Tool '{self.definition.name}' requires tool_call_id but none was provided.")

        if tool_request is not None:
            kwargs['tool_request'] = tool_request

        return asyncio.create_task(self.__call__(*args, tool_call_id=tool_call_id, context=context, **kwargs))

    def register(self):
        CallableToolRegistry.register(self)

    def register_with_fast_mcp(self, mcp: 'FastMCP', context: Optional[Any] = None) -> None:
        """
        Register this callable tool with FastMCP.

        Note: Tools that require Agent C-specific parameters (context, tool_call_id)
        will have those parameters set to None when called through MCP.
        """
        captured_context = context
        captured_structured_output = self.definition.structured_output

        # Create a wrapper that provides None for Agent C-specific params
        if self.definition.is_async:
            async def mcp_adapter(*args, **kwargs):
                result = await self(
                    tool_call_id='None',
                    context=captured_context,
                    tool_request=None,
                    *args,
                    **kwargs
                )
                # MCP expects the raw result, not wrapped in ToolCallResult
                if result.exception:
                    raise result.exception

                if captured_structured_output:
                    return result.content
                else:
                    return result.content_str
        else:
            def mcp_adapter(*args, **kwargs):
                result = self.call_sync(
                    tool_call_id='None',
                    context=captured_context,
                    tool_request=None,
                    *args,
                    **kwargs
                )

                if result.exception:
                    raise result.exception
                if captured_structured_output:
                    return result.content
                else:
                    return result.content_str

        fn_to_register = mcp_adapter

        # Register with FastMCP using the metadata from your definition
        mcp.add_tool(
            fn=fn_to_register,
            name=self.definition.name,
            title=self.definition.title,
            description=self.definition.description,
            annotations=self.definition.annotations,
            icons=self.definition.icons,
            meta=self.definition.meta,
            structured_output=self.definition.structured_output,
        )