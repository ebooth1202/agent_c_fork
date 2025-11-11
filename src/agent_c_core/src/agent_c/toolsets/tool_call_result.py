from typing import Dict, Any, Optional

import yaml
from pydantic import Field

from agent_c.models.base import BaseModel
from agent_c.util.markdown_utils import as_markdown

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



class ToolCallResult(BaseModel):
    tool_call_id: str = Field(..., description="The unique identifier for the tool call")
    content: Any = Field(..., description="The result returned by the tool")
    exception: Optional[Any] = Field(None, description="Any exception message if the tool call failed")

    @property
    def content_str(self):
        if isinstance(self.content, str):
            return self.content
        else:
            return as_tool_result(self.content)

    def __format__(self, format_spec):
        return self.content_str

    def as_result_message(self, vendor: str) -> Dict[str, Any]:
        if vendor == "openai":
            return {
                "type": "function_result",
                "function_call_id": self.tool_call_id,
                "content": as_tool_result(self.content)
            }
        elif vendor == "claude":
            return {
                "type": "tool_result",
                "tool_call_id": self.tool_call_id,
                "tool_result": as_tool_result(self.content)
            }
        else:
            raise ValueError(f"Unsupported vendor '{vendor}' for ToolCallResult message formatting.")

