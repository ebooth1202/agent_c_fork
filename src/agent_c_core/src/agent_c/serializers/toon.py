from typing import Any
from .base import StringSerializer
try:
    from toon_format import encode, decode
except ImportError:
    def encode(data: Any) -> str:
        raise ImportError("toon_format library is not installed.")
    def decode(data: str) -> Any:
        raise ImportError("toon_format library is not installed.")

class TOONStringSerializer(StringSerializer):
    @classmethod
    def serialize(cls, data: Any, force_encoding: bool = False) -> str:
        quick_serialization = cls._try_quick_serialize(data, force_encoding)
        if quick_serialization is not None:
            return quick_serialization

        return encode(data)

    @classmethod
    def deserialize(cls, input: str) -> Any:
        return decode(input)