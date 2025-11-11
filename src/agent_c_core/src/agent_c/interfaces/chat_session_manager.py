from abc import ABC, abstractmethod
from typing import Optional, List
from .chat_session import AbstractChatSession, ChatSessionOrSessionID
from .chat_user import ChatUserOrUserID

class AbstractChatSessionManager(ABC):
    @abstractmethod
    async def delete_session(self, session_or_session_id: ChatSessionOrSessionID, user_or_user_id: ChatUserOrUserID) -> None:
        pass

    @abstractmethod
    async def add_session(self, session: AbstractChatSession):
        pass

    @abstractmethod
    async def get_session(self, session_or_session_id: ChatSessionOrSessionID, user_or_user_id: ChatUserOrUserID) -> Optional[AbstractChatSession]:
        pass

    @abstractmethod
    async def update_session(self, session_or_session_id: ChatSessionOrSessionID, user_or_user_id: ChatUserOrUserID) -> None:
        pass

    @abstractmethod
    async def release_session(self, session_or_session_id: ChatSessionOrSessionID, user_or_user_id: ChatUserOrUserID):
        pass

    @abstractmethod
    async def flush(self, session_or_session_id: ChatSessionOrSessionID, user_or_user_id: ChatUserOrUserID) -> None:
        pass

    @abstractmethod
    async def rename_session(self, session_or_session_id: ChatSessionOrSessionID, user_or_user_id: ChatUserOrUserID, new_name: str):
        pass

    @abstractmethod
    async def get_user_sessions(self, user_or_user_id: ChatUserOrUserID, offset: int = 0, limit: int = 50) -> List[AbstractChatSession]:
        pass

    @abstractmethod
    async def get_user_session_ids(self, user_or_user_id: ChatUserOrUserID) -> List[str]:
        pass

    async def flush_and_release(self, session_or_session_id: ChatSessionOrSessionID, user_or_user_id: ChatUserOrUserID) -> None:
        await self.flush(session_or_session_id, user_or_user_id)
        await self.release_session(session_or_session_id, user_or_user_id)
