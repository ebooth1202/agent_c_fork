from typing import Optional

from agent_c.interfaces.agent_configuration import AbstractAgentConfiguration
from agent_c.interfaces.agent_memory_provider import AbstractAgentMemoryProvider
from agent_c.interfaces.metadata_provider import MetadataProvider


class AbstractChatSession(MetadataProvider, AbstractAgentMemoryProvider):

    @property
    def messages(self) -> list:
        if not hasattr(self, '_messages'):
            self._messages = []
        return self._messages

    @messages.setter
    def messages(self, value: list) -> None:
        self._messages = value

    @property
    def session_id(self) -> str:
        if hasattr(self, '_session_id'):
            return self._session_id
        return ""

    @session_id.setter
    def session_id(self, value: str) -> None:
        self._session_id = value

    @property
    def session_name(self) -> str:
        if hasattr(self, '_session_name'):
            return self._session_name
        return ""

    @session_name.setter
    def session_name(self, value: str) -> None:
        self._session_name = value

    @property
    def user_id(self) -> str:
        if hasattr(self, '_user_id'):
            return self._user_id
        return ""

    @user_id.setter
    def user_id(self, value: str) -> None:
        self._user_id = value

    @property
    def agent_config(self) -> Optional[AbstractAgentConfiguration]:
        if hasattr(self, '_agent_config'):
            return self._agent_config
        return None

    @agent_config.setter
    def agent_config(self, value: AbstractAgentConfiguration) -> None:
        self._agent_config = value

    def __init__(
            self,
            session_id: Optional[str] = None,
            session_name: Optional[str] = None,
            user_id: Optional[str] = None,
            agent_config: Optional[AbstractAgentConfiguration] = None,
            messages: Optional[list] = None,
    ) -> None:
        """Initialize the chat session with optional properties.

        Args:
            session_id: The session's unique identifier
            session_name: The session's display name
            user_id: The user ID associated with this session
            agent_config: The agent configuration for this session
            messages: List of messages in the session
        """
        if session_id is not None:
            self.session_id = session_id

        if session_name is not None:
            self.session_name = session_name

        if user_id is not None:
            self.user_id = user_id

        if agent_config is not None:
            self.agent_config = agent_config

        if messages is not None:
            self.messages = messages

from . import ChatSessionOrSessionID

_DUMMY_SESSION_OBJECTS: dict[str, AbstractChatSession] = {}

def ensure_session_obj(session: Optional[ChatSessionOrSessionID]) -> 'AbstractChatSession':
    if session is None:
        return _DUMMY_SESSION_OBJECTS.setdefault("None", AbstractChatSession(session_id="None", user_id="None"))

    if hasattr(session, 'session_id'):
        return session

    if isinstance(session, str):
        return _DUMMY_SESSION_OBJECTS.setdefault(session, AbstractChatSession(session_id=session, user_id="None"))

    return  _DUMMY_SESSION_OBJECTS.setdefault(str(session), AbstractChatSession(session_id=str(session), user_id="None"))