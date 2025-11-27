from typing import TYPE_CHECKING, Union, MutableMapping, Any, Dict

from agent_c.agent_runtimes.models.runtime_events import BaseEvent
from agent_c.agent_runtimes.models.runtime_events.binary import BinaryEvent
from agent_c.agent_runtimes.stream_adapters.base import EventStreamAdapter
from agent_c.util.registries.event import EventRegistry

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext

class InteractionStreamAdapter(EventStreamAdapter):
    def __init__(self, context: 'InteractionContext', downstream: EventStreamAdapter):
        super().__init__(downstream)
        self.context = context
        self._event_opts: Dict[str, Any] = None

    @property
    def event_opts(self) -> Dict[str, Any]:
        if self._event_opts is None:
            if self.context.parent_context:
                parent_session_id = self.context.parent_context.chat_session.session_id
            else:
                parent_session_id = self.context.chat_session.user_session_id

            self._event_opts = {'session_id': self.context.chat_session.session_id,
                                'role': self.context.runtime_role,
                                'user_session_id': self.context.chat_session.user_session_id,
                                'parent_session_id': parent_session_id,
                                'context': self.context,
                                'interaction_id': self.context.interaction_id
                                }

        self._event_opts['interaction_id'] = self.context.interaction_id
        return self._event_opts

    async def send_event(self, event_type: Union[BaseEvent, str, MutableMapping[str, Any], bytes], *args, **kwargs):
        try:
            if isinstance(event_type, str):
                for field in self.event_opts.keys():
                    if field in kwargs:
                        kwargs.pop(field)
                event = EventRegistry.create_event(event_type, **self.event_opts,  **kwargs)
            elif isinstance(event_type, MutableMapping):
                if event_type['interaction_id'] is None:
                    event_type['interaction_id'] = self.context.interaction_id
                event = EventRegistry.create_event(**event_type)
            elif isinstance(event_type, bytes):
                event_str = event_type.decode("utf-8")
                event = BinaryEvent(content=event_str)
            else:
                event = event_type

            if event is None:
                self.logger.error(f"Could not create event from type: {event_type}")
                return

            await self.atrigger("event:sent", event)
            await self.atrigger(f"event:{event.event_type}:sent", event)

            await self.forward_event(event)
        except Exception as e:
            self.logger.exception(f"Error handling event {event_type}: {e}", exc_info=e)
