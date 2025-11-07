from typing import Optional, TYPE_CHECKING
if TYPE_CHECKING:
    from agent_c.models.chat_history import ChatSession


class BlockLoader:
    """Interface for loading instruction blocks by key."""
    async def get_block(self, block_key: str, chat_session: 'ChatSession') -> Optional[str]:
        pass

    def get_cached_block(self, block_key: str, chat_session: 'ChatSession') -> Optional[str]:
        pass