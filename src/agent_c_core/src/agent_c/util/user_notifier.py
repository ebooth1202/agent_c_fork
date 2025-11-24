from typing import Optional

from agent_c.agent_runtimes.models.runtime_events import BaseEvent, SystemMessageEvent


class UserNotifier:
    """Interface for notifying users about events during an interaction."""
    async def send_event(self, event: 'BaseEvent'):
        """Send a generic event to the client"""
        await self._send_event(event)


    async def set_chat_session_name(self, session_name: str, session_id: str = None) -> None:
        """Set the name of the chat session"""
        await self._set_chat_session_name(session_name, session_id)

    async def send_tool_error(self, tool_name: str, error: str, role: Optional[str] = None) -> None:
        """Report a tool error to the client"""
        if role is None:
            role = "system"
        await self.send_event(SystemMessageEvent(content=f"# Error using tool '{tool_name}':\n\n```{error}```",
                                                 session_id=self.chat_session.session_id,
                                                 severity="error", role=role))

    async def send_tool_warning(self, tool_name: str, error: str, role: Optional[str] = None) -> None:
        """Report a tool error to the client"""
        if role is None:
            role = "system"
        await self.send_event(SystemMessageEvent(content=f"# Error using tool '{tool_name}':\n\n```{error}```",
                                                 session_id=self.chat_session.session_id, severity="error", role=role))

    async def send_system_message(self, content: str, severity: str = "info", role: Optional[str] = None) -> None:
        """Send a system message to the client"""
        if role is None:
            role = "system"
        await self.send_event(SystemMessageEvent(content=content, session_id=self.chat_session.session_id, severity=severity, role=role))



