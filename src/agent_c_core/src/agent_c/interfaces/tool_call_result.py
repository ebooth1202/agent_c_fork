from typing import Any, Optional, Dict, TYPE_CHECKING

if TYPE_CHECKING:
    from agent_c.interfaces.callable_tool import AbstractCallableTool


class AbstractToolCallResult:

    def __init__(self,
                 tool: 'AbstractCallableTool',
                 tool_call_id: str,
                 content: Any = None,
                 exception: Optional[Any] = None,
                 tool_request: Optional[Dict[str, Any]] = None):

        self.tool: 'AbstractCallableTool' = tool
        self.tool_call_id = tool_call_id
        self.content = content
        self.exception = exception
        self.tool_request = tool_request

    @property
    def content_str(self) -> str:
        return str(self.content) if self.content is not None else ""

    def as_result_message(self, vendor: str) -> Dict[str, Any]:
        pass

    def __format__(self, format_spec):
        return self.content_str