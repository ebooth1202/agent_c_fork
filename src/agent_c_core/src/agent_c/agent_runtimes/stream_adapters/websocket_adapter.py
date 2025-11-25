import asyncio
import json
from typing import Optional, AsyncIterable, Union, Callable, Awaitable

from agent_c.agent_runtimes.models.runtime_events import BaseEvent
from agent_c.agent_runtimes.models.runtime_events.binary import BinaryEvent
from agent_c.agent_runtimes.stream_adapters.base import EventStreamAdapter
from fastapi import WebSocket, WebSocketDisconnect
from starlette.websockets import WebSocketState

from agent_c.util.registries.event import EventRegistry


class WebsocketStreamAdapter(EventStreamAdapter):
    def __init__(self,
                 websocket: Optional[WebSocket] = None,
                 upstream_callback:   Union[Callable[[BaseEvent], Awaitable[None]], 'EventStreamAdapter'] = None  ):
        super().__init__(upstream_callback=upstream_callback)
        self.is_connected = websocket is not None
        self._send_lock = asyncio.Lock()
        self._websocket: Optional[WebSocket] = websocket
        self._websocket_lock = asyncio.Lock()

    @property
    def websocket(self) -> Optional[WebSocket]:
        """Get current websocket connection."""
        return self._websocket

    async def set_websocket(self, websocket: Optional[WebSocket]) -> None:
        """
        Internal method to set websocket with proper locking and cleanup.

        Args:
            websocket: New websocket connection, or None to clear
        """
        async with self._websocket_lock:
            # Close old websocket if it exists and is still open
            if self._websocket is not None:
                try:
                    if self._websocket.client_state == WebSocketState.CONNECTED:
                        await self._websocket.close()
                        self.logger.debug("Closed old websocket")
                except Exception as e:
                    self.logger.debug(f"Error closing old websocket: {e}")

            # Set new websocket
            self._websocket = websocket
            self.is_connected = websocket is not None

            if websocket is not None:
                self.logger.info(f"WebSocket connected")
            else:
                self.logger.info(f"WebSocket disconnected")

    async def clear_websocket(self) -> None:
        """
        Clear websocket reference without trying to close it.
        Use this when the websocket is already closed by the client.
        """
        async with self._websocket_lock:
            self._websocket = None
            self.is_connected = False
            self.logger.debug(f"Cleared websocket reference")

    async def send_event(self, event: Union[BaseEvent, bytes, str, dict]) -> None:
        await self.forward_event(event)

    async def forward_event(self, event: Union[BaseEvent, bytes, str, dict]) -> None:
        try:
            async with self._send_lock:
                if isinstance(event, BinaryEvent):
                    await self._websocket.send_bytes(event.content)
                    return
                elif isinstance(event, bytes):
                    await self._websocket.send_bytes(event)
                    return
                elif isinstance(event, str):
                    await self._websocket.send_text(event)
                    return
                elif isinstance(event, dict):
                    event_str = json.dumps(event)
                    await self._websocket.send_text(event_str)
                    return
                elif event.binary:
                    await self._websocket.send_bytes(event.content)
                    return
                event_str = json.dumps(event.model_dump_json())
                await self._websocket.send_text(event_str)

        except RuntimeError as e:
            self.logger.exception(f"RuntimeError sending event {event.type}: {e}", exc_info=e)

    async def receive_event(self) -> Optional[BaseEvent]:
        try:
            message = await self._websocket.receive()
            if message["type"] == "websocket.receive":
                if "text" in message:
                    return EventRegistry.create_event(json.loads(message["text"]))
                elif "bytes" in message:
                    return BinaryEvent(content=message["bytes"])
            elif message["type"] == "websocket.disconnect":
                await self.clear_websocket()
                return None
        except WebSocketDisconnect:
            await self.clear_websocket()
            return None

        return None

    async def receive(self) -> AsyncIterable[Optional[BaseEvent]]:
        while self.is_connected:
            event = await self.receive_event()
            yield event
            if event is None:
                break