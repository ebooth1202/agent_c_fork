from typing import Any
from .base import StringSerializer
import yaml

class YAMLStringSerializer(StringSerializer):
    @classmethod
    def serialize(cls, data: Any, force_encoding: bool = False) -> str:
        quick_serialization = cls._try_quick_serialize(data, force_encoding)
        if quick_serialization is not None:
            return quick_serialization

        return yaml.dump(data, allow_unicode=True, sort_keys=False, indent=2,
                         default_flow_style=False)

    @classmethod
    def deserialize(cls, input: str) -> Any:
        return yaml.load(input, Loader=yaml.FullLoader)