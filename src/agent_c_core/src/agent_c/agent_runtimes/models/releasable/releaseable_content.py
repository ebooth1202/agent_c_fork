from datetime import datetime
from typing import Optional, Any

from agent_c.models.base import BaseModel
from pydantic import Field, field_serializer, field_validator, model_validator

from agent_c.util import MnemonicSlugs


class ReleasableContent(BaseModel):
    content: str = Field(...)
    content_id: str = Field(None)
    tokens_in_content: int = Field(0)
    created_at: datetime = Field(default_factory=lambda: datetime.now())
    updated_at: datetime = Field(default_factory=lambda: datetime.now())
    released_at: datetime | None = Field(None)

    @model_validator(mode='before')
    @classmethod
    def set_content_id_if_missing(cls, data: Any):
        if isinstance(data, dict) and 'content_id' not in data:
            data['content_id'] = MnemonicSlugs.generate_slug(3)

        return data

    @property
    def released(self) -> bool:
        return self.released_at is not None

    @field_serializer('created_at', 'updated_at', 'released_at')
    def serialize_datetime(self, dt: datetime) -> Optional[str]:
        if dt is None:
            return None

        return dt.isoformat()

    @field_validator('created_at', 'updated_at', 'released_at', mode='before')
    @classmethod
    def parse_datetime(cls, value):
        if isinstance(value, str):
            return datetime.fromisoformat(value)

        return value

    def touch(self) -> None:
        """
        Updates the updated_at timestamp to the current time.
        """
        self.updated_at = datetime.now()

    def release(self):
        if self.released:
            return
        self.released_at = datetime.now()
        self.trigger("released")