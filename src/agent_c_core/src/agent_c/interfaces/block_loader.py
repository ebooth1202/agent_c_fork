from abc import ABC, abstractmethod
from typing import Optional

from agent_c.interfaces.chat_session import AbstractChatSession
from agent_c.interfaces.jinjalike_template import StringOrTemplate


class AbstractBlockLoader(ABC):
    @abstractmethod
    async def get_block(self, block_key: str, chat_session: AbstractChatSession) -> Optional[StringOrTemplate]:
        pass

    @abstractmethod
    def get_cached_block(self, block_key: str, chat_session: AbstractChatSession) -> Optional[StringOrTemplate]:
        pass