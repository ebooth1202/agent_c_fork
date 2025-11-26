from agent_c.agent_runtimes.stream_adapters.base import EventStreamAdapter
from agent_c.agent_runtimes.models.runtime_events import BaseEvent, ToolCallEvent, CompletionEvent, InteractionEvent
from agent_c.agent_runtimes.stream_adapters.websocket_adapter import WebsocketStreamAdapter


class OldClientStreamAdapter(EventStreamAdapter):

    def __init__(self, client_socket: WebsocketStreamAdapter):
        super().__init__(upstream=client_socket)
        client_socket.upstream = self
        self.client_socket = client_socket

    async def forward_event(self, event: BaseEvent):
        if event.binary:
            translated = event
        else:
            translated = self._translate_event(event).model_dump(mode='json')
            translated["type"] =  translated.pop("event_type", event.type)

        await self.client_socket.send_event(translated)

    def _translate_event(self, event: BaseEvent) -> BaseEvent:
        if event.type == "tool_call_started":
            return ToolCallEvent(
                session_id=event.session_id,
                role=event.role,
                parent_session_id=event.parent_session_id,
                user_session_id=event.user_session_id,
                interaction_id=event.interaction_id,
                active=True,
                vendor=event.vendor,
                tool_calls=event.tool_calls,
                tool_results=None
            )
        elif event.type == "tool_call_ended":
            return ToolCallEvent(
                session_id=event.session_id,
                role=event.role,
                parent_session_id=event.parent_session_id,
                user_session_id=event.user_session_id,
                interaction_id=event.interaction_id,
                active=False,
                vendor=event.vendor,
                tool_calls=event.tool_calls,
                tool_results=event.tool_results
            )
        elif event.type == "completion_started":
            return CompletionEvent(
                session_id=event.session_id,
                role=event.role,
                parent_session_id=event.parent_session_id,
                user_session_id=event.user_session_id,
                interaction_id=event.interaction_id,
                completion_options=event.completion_options,
                running=True
            )
        elif event.type == "completion_ended":
            return CompletionEvent(
                session_id=event.session_id,
                role=event.role,
                parent_session_id=event.parent_session_id,
                user_session_id=event.user_session_id,
                interaction_id=event.interaction_id,
                completion_options=event.completion_options,
                running=False
            )
        elif event.type == 'interaction_started':
            return InteractionEvent(
                session_id=event.session_id,
                started=True,
                role=event.role,
                parent_session_id=event.parent_session_id,
                user_session_id=event.user_session_id,
                id=event.interaction_id
            )
        elif event.type == 'interaction_ended':
            return InteractionEvent(
                session_id=event.session_id,
                started=False,
                role=event.role,
                parent_session_id=event.parent_session_id,
                user_session_id=event.user_session_id,
                id=event.interaction_id
            )
        else:
            return event