from typing import Any, Mapping, MutableMapping

from agent_c.agent_runtimes.models.releasable.releaseable_content import ReleasableContent
from pydantic import Field, model_validator


class ReleasableToolResult(ReleasableContent):
    tool_name: str = Field(...)

    @property
    def tool_call_id(self) -> str:
        return self.content_id

    @tool_call_id.setter
    def tool_call_id(self, val: str):
        self.content_id = val

    @model_validator(mode='before')
    @classmethod
    def sync_ids(cls, data: MutableMapping[str, Any]):
        if 'tool_call_id' in data:
            data['content_id'] = data.pop('tool_call_id')

        return data
