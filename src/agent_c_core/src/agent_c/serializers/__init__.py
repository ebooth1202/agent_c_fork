from typing import Optional, TYPE_CHECKING, Type, TypeVar, Dict, Any
from .base import StringSerializer

if TYPE_CHECKING:
    from agent_c.interfaces.env_provider import AbstractEnvProvider
    from agent_c.agent_runtimes.runtimes.base import BaseAgentRuntime

T = TypeVar('T', bound='StringSerializer')

def get_default_serializer(env_provider: Optional['AbstractEnvProvider'] = None) -> Type[T]:
    if env_provider is None:
        from agent_c.interfaces.env_provider import OSEnvProvider
        env_provider = OSEnvProvider()

    default_serializer = env_provider.get_env_variable("AGENT_C_DEFAULT_SERIALIZER", default="yaml").lower()
    if default_serializer == "yaml":
        from agent_c.serializers.yaml import YAMLStringSerializer
        return YAMLStringSerializer
    elif default_serializer == "json":
        from agent_c.serializers.json import JSONStringSerializer
        return JSONStringSerializer
    elif default_serializer == 'toon':
        from agent_c.serializers.toon import TOONStringSerializer
        return TOONStringSerializer
    elif default_serializer == "csv":
        from agent_c.serializers.csv import CSVSerializer
        return CSVSerializer
    else:
        from agent_c.serializers.yaml import YAMLStringSerializer
        return YAMLStringSerializer

def get_serializer_by_name(name: str) -> Type[T]:
    name = name.lower()
    if name == "yaml":
        from agent_c.serializers.yaml import YAMLStringSerializer
        return YAMLStringSerializer
    elif name == "json":
        from agent_c.serializers.json import JSONStringSerializer
        return JSONStringSerializer
    elif name == 'toon':
        from agent_c.serializers.toon import TOONStringSerializer
        return TOONStringSerializer
    elif name == "csv":
        from agent_c.serializers.csv import CSVStringSerializer
        return CSVStringSerializer
    else:
        raise ValueError(f"Unknown serializer name: {name}")

def get_all_serializers() -> Dict[str, Type[StringSerializer]]:
    from agent_c.serializers.json import JSONStringSerializer
    from agent_c.serializers.yaml import YAMLStringSerializer
    from agent_c.serializers.toon import TOONStringSerializer
    from agent_c.serializers.csv import CSVStringSerializer

    return {
        "json": JSONStringSerializer,
        "yaml": YAMLStringSerializer,
        "toon": TOONStringSerializer,
        "csv": CSVStringSerializer,
    }

def serialize_with_all(data: any, force_encoding: bool = False) -> Dict[str, str]:
    serializers = get_all_serializers()
    serialized_data = {}
    for name, serializer in serializers.items():
        serialized_data[name] = serializer.serialize(data, force_encoding)
    return serialized_data

def compare_token_counts_for_all_serializers(data: any, runtime: 'BaseAgentRuntime', force_encoding: bool = False) -> Dict[str, Dict[str, Any]]:
    serialized_data = serialize_with_all(data, force_encoding)
    token_counts = {}
    for name, serialized_str in serialized_data.items():
        token_counts[name] = { 'token_count':  runtime.count_tokens(serialized_str), 'serialized_str': serialized_str }

    return token_counts


__all__ = [
    "StringSerializer",
    "get_default_serializer",
    "get_serializer_by_name",
    "get_all_serializers",
    "serialize_with_all",
    "compare_token_counts_for_all_serializers",
]