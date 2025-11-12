from typing import Dict, Any, List, Union

import yaml
from agent_c.interfaces.tool_call_result import AbstractToolCallResult
from agent_c.models.base import BaseModel

def as_tool_result(v: Any) -> str:
    """Convert the input to a markdown string representation."""
    if isinstance(v, str):
        return v
    elif isinstance(v, BaseModel):
        return as_tool_result(v.model_dump(mode='json'))
    elif isinstance(v, dict) or isinstance(v, list) or isinstance(v, set):
        return yaml.dump(v, allow_unicode=True, sort_keys=True, indent=2)
    else:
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

    def as_result_message(self, vendor: str) -> Union[Dict[str, Any], List[Dict[str, Any]]]:
        if vendor == "openai":
            result_message = {
                "type": "function_result",
                "function_call_id": self.tool_call_id,
                "content": as_tool_result(self.content)
            }
        elif vendor == "claude":
            result_message = {
                "type": "tool_result",
                "tool_call_id": self.tool_call_id,
                "tool_result": as_tool_result(self.content)
            }
        else:
            raise ValueError(f"Unsupported vendor '{vendor}' for ToolCallResult message formatting.")

        if self.tool_request is not None:
            return [self.tool_request, result_message]
        else:
            return result_message
