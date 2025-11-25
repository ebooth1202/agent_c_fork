from functools import singledispatchmethod
from typing import Callable, Awaitable, Union, Any, MutableMapping, Optional

from agent_c.agent_runtimes.models.runtime_events import BaseEvent
from agent_c.agent_runtimes.models.runtime_events.binary import BinaryEvent
from agent_c.serializers.json import JSONStringSerializer
from agent_c.util.logging_utils import LoggingManager
from agent_c.util.observable import AsyncObservableMixin
from agent_c.util.registries.event import EventRegistry


class EventStreamAdapter(AsyncObservableMixin):
    def __init__(self,
                 downstream_callback: Union[Callable[[BaseEvent], Awaitable[None]], 'EventStreamAdapter'] = None,
                 upstream_callback:   Union[Callable[[BaseEvent], Awaitable[None]], 'EventStreamAdapter'] = None):
        super().__init__()
        self.logger = LoggingManager(self.__class__.__name__).get_logger()
        if callable(downstream_callback):
            self.downstream_callback = downstream_callback
        elif downstream_callback is not None:
            self.downstream_callback = getattr(downstream_callback, 'send_event', None)
        else:
            self.downstream_callback = None

        if callable(upstream_callback):
            self.upstream_callback = upstream_callback
        elif upstream_callback is not None:
            self.upstream_callback = upstream_callback.receive_event
        else:
            self.upstream_callback = None

    async def receive_event(self) -> Optional[BaseEvent]:
        if self.upstream_callback:
            return await self.upstream_callback()

        raise ValueError("Upstream callback is not set for EventStreamAdapter.")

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
            await self.atrigger(f"{event.type}", **event.model_dump())

            await self.forward_event(event)
        except Exception as e:
            self.logger.exception(f"Error handling event {event_type}: {e}", exc_info=e)

    async def forward_event(self, event: Union[BaseEvent, str, MutableMapping[str, Any], bytes]):
        if self.downstream_callback:
            await self.downstream_callback(event)

        raise ValueError("Downstream callback is not set for EventStreamAdapter.")
