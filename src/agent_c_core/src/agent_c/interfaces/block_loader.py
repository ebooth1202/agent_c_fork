from typing import Optional, TYPE_CHECKING
from . import StringOrTemplate

if TYPE_CHECKING:
    from .chat_session import AbstractChatSession

class AbstractBlockLoader:
    async def get_block(self, block_key: str, chat_session: 'AbstractChatSession') -> Optional[StringOrTemplate]:
        raise NotImplementedError

    def get_cached_block(self, block_key: str, chat_session: 'AbstractChatSession') -> Optional[StringOrTemplate]:
        raise NotImplementedError