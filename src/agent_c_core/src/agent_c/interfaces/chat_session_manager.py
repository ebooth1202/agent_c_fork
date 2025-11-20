from typing import Optional, List, TYPE_CHECKING
from . import ChatUserOrUserID
from . import ChatSessionOrSessionID

if TYPE_CHECKING:
    from .chat_session import AbstractChatSession

class AbstractChatSessionManager():
    async def delete_session(self, session_or_session_id: ChatSessionOrSessionID, user_or_user_id: ChatUserOrUserID) -> None:
        raise NotImplementedError

    async def add_session(self, session: 'AbstractChatSession'):
        raise NotImplementedError

    async def get_session(self, session_id: str, user_or_user_id: ChatUserOrUserID) -> Optional['AbstractChatSession']:
        raise NotImplementedError

    def get_session_from_cache(self, session_id: str, user_or_user_id: ChatUserOrUserID) -> Optional['AbstractChatSession']:
        raise NotImplementedError

    async def update_session(self, session_or_session_id: ChatSessionOrSessionID, user_or_user_id: ChatUserOrUserID) -> None:
        raise NotImplementedError

    async def release_session(self, session_or_session_id: ChatSessionOrSessionID, user_or_user_id: ChatUserOrUserID):
        raise NotImplementedError

    async def flush(self, session_or_session_id: ChatSessionOrSessionID, user_or_user_id: ChatUserOrUserID) -> None:
        raise NotImplementedError

    async def rename_session(self, session_or_session_id: ChatSessionOrSessionID, user_or_user_id: ChatUserOrUserID, new_name: str):
        raise NotImplementedError

    async def get_user_sessions(self, user_or_user_id: ChatUserOrUserID, offset: int = 0, limit: int = 50) -> List['AbstractChatSession']:
        raise NotImplementedError

    async def get_user_session_ids(self, user_or_user_id: ChatUserOrUserID) -> List[str]:
        raise NotImplementedError

    async def flush_and_release(self, session_or_session_id: ChatSessionOrSessionID, user_or_user_id: ChatUserOrUserID) -> None:
        await self.flush(session_or_session_id, user_or_user_id)
        await self.release_session(session_or_session_id, user_or_user_id)
