from typing import Any
from .base import StringSerializer
import json

class JSONStringSerializer(StringSerializer):
    @classmethod
    def serialize(cls, data: Any, force_encoding: bool = False) -> str:
        quick_serialization = cls._try_quick_serialize(data, force_encoding)
        if quick_serialization is not None:
            return quick_serialization

        return json.dumps(data, ensure_ascii=False, indent=2)

    @classmethod
    def deserialize(cls, input: str) -> Any:
        return json.loads(input)