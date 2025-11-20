from typing import Any, Optional

from agent_c.models import BaseModel


class StringSerializer:
    """
    Provides methods to serialize and deserialize data to and from strings.

    Unless force_encoding is set to True, the serialize method will
    first attempt a quick serialization for simple data types that can just use str().

    If will also handle Pydantic BaseModel instances by calling model_dump with mode='json'.
    and recursively serializing the resulting dictionary.
    """

    @classmethod
    def serialize(cls, data: Any, force_encoding: bool = False) -> Optional[str]:
        raise NotImplementedError("Serialize method must be implemented by subclasses.")

    @classmethod
    def _try_quick_serialize(cls, data: Any, force_encoding: bool = False) -> Optional[str]:
        if isinstance(data, BaseModel):
            return cls.serialize(data.model_dump(mode='json'))

        if not force_encoding and isinstance(data, (str, int, float, bool, type(None))):
            return str(data)

        return None

    @classmethod
    def deserialize(cls, input: str) -> Any:
        raise NotImplementedError("Deserialize method must be implemented by subclasses.")