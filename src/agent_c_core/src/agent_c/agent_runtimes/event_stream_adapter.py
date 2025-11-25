from functools import singledispatchmethod
from typing import Callable, Awaitable, Union, Any, MutableMapping

from agent_c.agent_runtimes.models.runtime_events import BaseEvent
from agent_c.serializers.json import JSONStringSerializer
from agent_c.util.logging_utils import LoggingManager
from agent_c.util.observable import AsyncObservableMixin
from agent_c.util.registries.event import EventRegistry


class EventStreamAdapter(AsyncObservableMixin):
    def __init__(self, downstream_callback: Callable[[BaseEvent], Awaitable[None]]):
        super().__init__()
        self.downstream_callback = downstream_callback
        self.logger = LoggingManager(self.__class__.__name__).get_logger()

    async def send_event(self, event: Union[BaseEvent, str, MutableMapping[str, Any]], **kwargs):
        try:
            if isinstance(event, str) or isinstance(event, MutableMapping):
                event = EventRegistry.create_event(event, **kwargs)

            await self.atrigger(f"{event.type}", event)
            await self.atrigger(f"event:{event.type}", **event.model_dump())

            await self.handle_event(event)
        except Exception as e:
            self.logger.exception(f"Error handling event {event}: {e}", exc_info=e)

    @singledispatchmethod
    async def handle_event(self, event: BaseEvent):
        await self.forward_event(event)

    async def forward_event(self, event: BaseEvent):
        await self.downstream_callback(event)

    @staticmethod
    def _string_to_event(event_str: str, **kwargs) -> BaseEvent:
        if not event_str.startswith("{"):
            return EventRegistry.create_event(event_str, **kwargs)

        event_data = JSONStringSerializer.deserialize(event_str)
        return EventRegistry.create_event(event_data["type"], **event_data)