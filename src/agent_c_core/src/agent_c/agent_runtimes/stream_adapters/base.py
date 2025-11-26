from functools import singledispatchmethod
from typing import Callable, Awaitable, Union, Any, MutableMapping, Optional, AsyncIterable

from agent_c.agent_runtimes.models.runtime_events import BaseEvent
from agent_c.agent_runtimes.models.runtime_events.binary import BinaryEvent
from agent_c.serializers.json import JSONStringSerializer
from agent_c.util.logging_utils import LoggingManager
from agent_c.util.observable import AsyncObservableMixin
from agent_c.util.registries.event import EventRegistry


class EventStreamAdapter(AsyncObservableMixin):
    def __init__(self,
                 downstream: Optional['EventStreamAdapter'] = None,
                 upstream:   Optional['EventStreamAdapter'] = None):
        super().__init__()
        self.logger = LoggingManager(self.__class__.__name__).get_logger()

        if downstream is not None:
            self.downstream_callback = downstream.send_event
            self.downstream = downstream
            downstream.upstream = self
        else:
            self.downstream_callback = None
            self.downstream = None

        self.upstream: 'EventStreamAdapter' = upstream
        if upstream is not None:
            upstream.downstream = self
            upstream.downstream_callback = self.send_event

    async def receive_event(self) -> Optional[BaseEvent]:
        if self.upstream:
            event =  await self.upstream.receive_event()
            await self.received(event)
            return event

        raise ValueError("Upstream is not set for EventStreamAdapter.")

    async def received(self, event: BaseEvent):
        await self.atrigger(f"event:{event.type}", event)
        if self.upstream:
            await self.upstream.received(event)

    async def receive(self) -> AsyncIterable[Optional[BaseEvent]]:
        while True:
            event = await self.receive_event()
            yield event
            if event is None:
                break

    async def send_event(self, event_type: Union[BaseEvent, str, MutableMapping[str, Any], bytes], **kwargs):
        try:
            if isinstance(event_type, str) or isinstance(event_type, MutableMapping):
                event = EventRegistry.create_event(event_type, **kwargs)
            elif isinstance(event_type, bytes):
                event_str = event_type.decode("utf-8")
                event = BinaryEvent(content=event_str)
            else:
                event = event_type

            await self.atrigger(f"event:{event.type}", event)

            await self.forward_event(event)
        except Exception as e:
            self.logger.exception(f"Error handling event {event_type}: {e}", exc_info=e)

    async def forward_event(self, event: Union[BaseEvent, str, MutableMapping[str, Any], bytes]):
        if self.downstream:
            await self.downstream.send_event(event)
            return

        if self.downstream_callback:
            await self.downstream_callback(event)

        raise ValueError("Downstream callback is not set for EventStreamAdapter.")
