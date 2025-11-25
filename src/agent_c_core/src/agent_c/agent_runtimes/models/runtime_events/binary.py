from typing import Optional
from pydantic import field_serializer, field_validator, Field

from agent_c.serializers.base64 import Base64StringSerializer
from .base import BaseEvent

class BinaryEvent(BaseEvent):
    """
    An event representing binary data.

    Attributes:
        content (bytes): The binary data associated with the event.
    """
    content: bytes = Field(..., description="The binary content of the event")

    @property
    def binary(self) -> bool:
        return True


    @field_serializer('content')
    def serialize_content_b64(self, data: bytes) -> Optional[str]:
        if data is None:
            return None

        return Base64StringSerializer.serialize(data)

    @field_validator('content', mode='before')
    @classmethod
    def parse_datetime(cls, value):
        if isinstance(value, str):
            return Base64StringSerializer.deserialize(value)

        return value
