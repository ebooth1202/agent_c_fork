from typing import Dict, Type, Optional, TYPE_CHECKING, Union, MutableMapping, Any

from agent_c.serializers.json import JSONStringSerializer
from agent_c.util import to_snake_case
if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.runtime_events import BaseEvent


class EventRegistry:
    _registry: Dict[str, Type['BaseEvent']] = {}

    @classmethod
    def register(cls, event_class: Type['BaseEvent']):
        event_type = to_snake_case(event_class.__name__.removesuffix('Event'))
        cls._registry[event_type] = event_class

    @classmethod
    def get_class(cls, event_type: str) -> Optional[Type['BaseEvent']]:
        return cls._registry.get(event_type)

    @classmethod
    def list_types(cls) -> list:
        return list(cls._registry.keys())

    @classmethod
    def create_event(cls, event_type: Union[str, MutableMapping[str, Any]], *args, **kwargs) -> Optional['BaseEvent']:
        if isinstance(event_type, MutableMapping):
            event_type_str = event_type.get("event_type", event_type.get("type"))
            if not event_type_str:
                return None

            return cls.create_event(event_type_str, **event_type)
        elif event_type.startswith("{"):
            event_data = JSONStringSerializer.deserialize(event_type)
            return cls.create_event(event_data, *args, **kwargs)

        event_class = cls.get_class(event_type)
        if event_class:
            return event_class(*args, **kwargs)

        return None
