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
        return ""

    @session_id.setter
    def session_id(self, value: str) -> None:
        pass

    @property
    def session_name(self) -> str:
        return ""

    @session_name.setter
    def session_name(self, value: str) -> None:
        pass

    @property
    def user_id(self) -> str:
        return ""

    @property
    def agent_config(self) -> Optional[AbstractAgentConfiguration]:
        return None

    @agent_config.setter
    def agent_config(self, value: AbstractAgentConfiguration) -> None:
        pass

    def touch(self):
        pass

