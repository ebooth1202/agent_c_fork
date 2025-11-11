from abc import ABC, abstractmethod
from typing import Optional, Union

from agent_c.interfaces.agent_configuration import AbstractAgentConfiguration
from agent_c.interfaces.agent_memory_provider import AbstractAgentMemoryProvider
from agent_c.interfaces.metadata_provider import MetadataProvider


class AbstractChatSession(ABC, MetadataProvider, AbstractAgentMemoryProvider):
    @abstractmethod
    @property
    def session_id(self) -> str:
        pass

    @abstractmethod
    @session_id.setter
    def session_id(self, value: str) -> None:
        pass

    @abstractmethod
    @property
    def session_name(self) -> str:
        return ""

    @abstractmethod
    @session_name.setter
    def session_name(self, value: str) -> None:
        pass

    @abstractmethod
    @property
    def user_id(self) -> str:
        return ""

    @abstractmethod
    @property
    def agent_config(self) -> Optional[AbstractAgentConfiguration]:
        return None

    @abstractmethod
    @agent_config.setter
    def agent_config(self, value: AbstractAgentConfiguration) -> None:
        pass

    @abstractmethod
    def touch(self):
        pass

ChatSessionOrSessionID = Union[AbstractChatSession, str]

def ensure_session_id(session: ChatSessionOrSessionID) -> str:
    if hasattr(session, 'session_id'):
        return session.session_id
    return session
