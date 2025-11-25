from .base import StringSerializer
import base64

class Base64StringSerializer(StringSerializer):
    @classmethod
    def serialize(cls, data: bytes, force_encoding: bool = False) -> str:
        if data is None:
            return None

        return base64.b64encode(data).decode('utf-8')

    @classmethod
    def deserialize(cls, input: str) -> bytes:
        return base64.b64decode(input)
