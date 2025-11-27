from typing import Union, Any, MutableMapping, Optional

from agent_c.agent_runtimes.models.runtime_events import BaseEvent
from agent_c.agent_runtimes.models.runtime_events.binary import BinaryEvent
from agent_c.util.logging_utils import LoggingManager
from agent_c.util.observable import AsyncObservableMixin
from agent_c.util.registries.event import EventRegistry


class EventStreamAdapter(AsyncObservableMixin):
    def __init__(self, downstream: Optional['EventStreamAdapter'] = None):
        super().__init__()
        self.logger = LoggingManager(self.__class__.__name__).get_logger()
        self.downstream: Optional['EventStreamAdapter'] = downstream

    async def received(self, event: BaseEvent):
        await self.atrigger("event:received", event)
        await self.atrigger( f"event:{event.event_type}:received", event)

    async def send_event(self, event_type: Union[BaseEvent, str, MutableMapping[str, Any], bytes], *args, **kwargs):
        try:
            if isinstance(event_type, str):
                event = EventRegistry.create_event(event_type, *args, **kwargs)
            elif isinstance(event_type, MutableMapping):
                event = EventRegistry.create_event(**event_type, **kwargs)
            elif isinstance(event_type, bytes):
                event_str = event_type.decode("utf-8")
                event = BinaryEvent(content=event_str)
            else:
                event = event_type

            if event is None:
                raise ValueError(f"Could not create event from type: {event_type}")

            await self.atrigger("event:sent", event)
            await self.atrigger(f"event:{event.event_type}:sent", event)

            await self.forward_event(event)
        except Exception as e:
            self.logger.exception(f"Error handling event {event_type}: {e}", exc_info=e)

    async def forward_event(self, event: Union[BaseEvent, str, MutableMapping[str, Any], bytes], **kwargs):
        if self.downstream:
            await self.downstream.send_event(event, **kwargs)
            return

        raise ValueError("Downstream callback is not set for EventStreamAdapter.")
