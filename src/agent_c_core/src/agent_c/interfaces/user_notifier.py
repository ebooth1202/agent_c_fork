from abc import ABC, abstractmethod

from agent_c.interfaces.chat_session import ChatSessionOrSessionID

try:
    from agent_c.agent_runtimes.models.runtime_events import BaseEvent
except ImportError:
    from pydantic import BaseModel as BaseEvent


class AbstractUserNotifier(ABC):
    """Interface for notifying users about events during an interaction."""
    @abstractmethod
    async def send_event(self, event: BaseEvent):
        """Send a generic event to the client"""
        pass
