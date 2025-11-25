from functools import singledispatchmethod
from typing import Callable, Awaitable, Union, Any, MutableMapping

from agent_c.agent_runtimes.models.runtime_events import BaseEvent
from agent_c.agent_runtimes.models.runtime_events.binary import BinaryEvent
from agent_c.serializers.json import JSONStringSerializer
from agent_c.util.logging_utils import LoggingManager
from agent_c.util.observable import AsyncObservableMixin
from agent_c.util.registries.event import EventRegistry


class EventStreamAdapter(AsyncObservableMixin):
    def __init__(self,
                 downstream_callback: Union[Callable[[BaseEvent], Awaitable[None]], 'EventStreamAdapter']):
        super().__init__()
        self.logger = LoggingManager(self.__class__.__name__).get_logger()
        if isinstance(downstream_callback, EventStreamAdapter):
            self.downstream_callback = downstream_callback.send_event
        else:
            self.downstream_callback = downstream_callback

    async def send_event(self, event: Union[BaseEvent, str, MutableMapping[str, Any], bytes], **kwargs):
        try:
            if isinstance(event, str) or isinstance(event, MutableMapping):
                event = EventRegistry.create_event(event, **kwargs)
            elif isinstance(event, bytes):
                event_str = event.decode("utf-8")
                event = BinaryEvent(content=event_str)

            await self.atrigger(f"event:{event.type}", event)
            await self.atrigger(f"{event.type}", **event.model_dump())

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