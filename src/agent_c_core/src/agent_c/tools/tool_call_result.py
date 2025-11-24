from typing import Dict, Any, List, Union

import yaml
from agent_c.interfaces.tool_call_result import AbstractToolCallResult
from agent_c.models.base import BaseModel
from agent_c.serializers import get_default_serializer


def as_tool_result(v: Any) -> str:
    """Convert the input to a markdown string representation."""
    try:
        if isinstance(v, str):
            return v
        elif isinstance(v, BaseModel):
            return as_tool_result(v.model_dump(mode='json'))
        elif isinstance(v, dict) or isinstance(v, list) or isinstance(v, set):
            return get_default_serializer().serialize(v)
        else:
            return str(v)
    except Exception as e:
        return str(v)

class ToolCallResult(AbstractToolCallResult):
    @property
    def content_str(self):
        if isinstance(self.content, str):
            return self.content
        else:
            return as_tool_result(self.content)

    def __format__(self, format_spec):
        return self.content_str

    def __repr__(self):
        return f"ToolCallResult(tool_call_id={self.tool_call_id}, tool={self.tool.name}, has_exception={self.exception is not None})"

    def as_result_content(self, vendor: str) -> Dict[str, Any]:
        if vendor == "openai":
            result_message = {
                "type": "function_result",
                "function_call_id": self.tool_call_id,
                "content": as_tool_result(self.content)
            }
        elif vendor == "claude":
            result_message = { "type": "tool_result",
                               "tool_use_id": self.tool_call_id,
                                "content": as_tool_result(self.content)
                               }

        else:
            raise ValueError(f"Unsupported vendor '{vendor}' for ToolCallResult message formatting.")

        return result_message
