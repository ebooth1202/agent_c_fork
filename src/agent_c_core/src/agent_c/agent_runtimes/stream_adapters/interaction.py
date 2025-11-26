from typing import TYPE_CHECKING, Union, MutableMapping, Any, Dict

from agent_c.agent_runtimes.models.runtime_events import BaseEvent
from agent_c.agent_runtimes.stream_adapters.base import EventStreamAdapter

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

    async def send_event(self, event: Union[BaseEvent, str, MutableMapping[str, Any]], **kwargs):
        """
        Sends a generic event through the runtime callback.

        Args:
            event (Union[BaseEvent, str]): The event to be sent.
        """
        try:
            if isinstance(event, str):
                for field in self.event_opts.keys():
                    if field in kwargs:
                        kwargs.pop(field)

                await self.downstream.send_event(event, **self.event_opts, **kwargs)
                return
            elif hasattr(event, 'interaction_id') and event.interaction_id is None:
                event.interaction_id = self.context.interaction_id

            await self.downstream.send_event(event, **kwargs)
        except Exception as e:
            self.logger.exception(f"Error sending event {event}: {e}")
