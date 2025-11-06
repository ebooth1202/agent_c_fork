from typing import Optional

from agent_c.models.events import BaseEvent


class UserNotifier:
    """Interface for notifying users about events during an interaction."""

    async def send_tool_error(self, tool_name: str, error: str) -> None:
        """Report a tool error to the client"""
        pass

    async def send_tool_warning(self, tool_name: str, error: str) -> None:
        """Report a tool error to the client"""
        pass

    async def send_system_message(self, content: str, severity: str = "info") -> None:
        """Send a system message to the client"""
        pass

    async def send_event(self, event: BaseEvent):
        """Send a generic event to the client"""
        pass

    async def raise_render_media_markdown(self, text: str, sent_by_class: str = "RealtimeBridge", sent_by_function: Optional[str] = None, role: str = "assistant"):
        """Raise a render media event with markdown content to the client"""
        pass

