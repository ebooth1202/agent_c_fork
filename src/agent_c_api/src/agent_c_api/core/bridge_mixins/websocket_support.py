
from typing import  Optional
from fastapi import WebSocket, WebSocketDisconnect
from starlette.websockets import WebSocketState


class WebsocketSupportMixin:
    """Mixin class to add WebSocket support to an agent."""

    @property
    def websocket(self) -> Optional[WebSocket]:
        """Get current websocket connection."""
        return self.transport_adapter.websocket

    async def _set_websocket(self, websocket: Optional[WebSocket]) -> None:
        """
        Internal method to set websocket with proper locking and cleanup.

        Args:
            websocket: New websocket connection, or None to clear
        """
        self.transport_adapter.set_websocket(websocket)

    async def _clear_websocket(self) -> None:
        """
        Clear websocket reference without trying to close it.
        Use this when the websocket is already closed by the client.
        """
        self.transport_adapter.clear_websocket()

    async def reconnect(self, websocket: WebSocket) -> None:
        """
        Reconnect the bridge with a new websocket connection.

        This allows a client to reconnect to an existing session without
        losing bridge state (chat history, agent config, files, etc.).

        Args:
            websocket: New websocket connection to use

        Note:
            If an interaction is currently running, it will continue
            and the new client will receive events once connected.
        """
        self.logger.info(f"Reconnecting UI session {self.ui_session_id}")

        # Accept the new websocket
        await websocket.accept()

        # Replace the old websocket (this handles cleanup)
        await self.transport_adapter.set_websocket(websocket)

        # Reset new bridge flag to false since this is a reconnection
        self._is_new_bridge = False

        await self.send_chat_session()

        # Let client know they can send input (unless interaction is running)
        if not self._active_interact_task or self._active_interact_task.done():
            await self.send_user_turn_start()
        else:
            self.logger.info(f"UI session {self.ui_session_id} reconnected during active interaction")

        self.logger.info(f"UI session {self.ui_session_id} successfully reconnected")