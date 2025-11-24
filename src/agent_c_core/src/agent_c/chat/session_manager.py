from typing import Optional, Dict, List

from agent_c.config.saved_chat import SavedChatLoader
from agent_c.chat.models.chat_session import ChatSession
from agent_c.chat.models.chat_session_index import ChatSessionQueryResponse, ChatSessionIndexEntry
from agent_c.interfaces.chat_session_manager import AbstractChatSessionManager
from agent_c.util.logging_utils import LoggingManager

_singleton_instance = None


class ChatSessionManager(AbstractChatSessionManager):
    """
    Interface for managing chat sessions.

    This is the base interface for chat session management and requires derived classes
    to implement all methods for functionality. On its own, it's purely a blueprint.
    """

    def __init__(self, loader: Optional[SavedChatLoader] = None) -> None:
        """
        Initializes a new instance of ChatSessionManager with default values.
        """
        self.is_new_user: bool = True
        self.is_new_session: bool = True
        self._loader: SavedChatLoader = loader or SavedChatLoader()
        # User-based cache: {user_id: {session_id: ChatSession}}
        self._session_cache: Dict[str, Dict[str, ChatSession]] = {}
        self.logger = LoggingManager(__name__).get_logger()

        global _singleton_instance
        if _singleton_instance is None:
            _singleton_instance = self
        else:
            self.logger.warning("ChatSessionManager instance already exists!")

    @classmethod
    def instance(cls) -> 'ChatSessionManager':
        """
        Get the singleton instance of ChatSessionManager.

        If it doesn't exist, create a new one with default parameters.
        """
        global _singleton_instance
        if _singleton_instance is None:
            _singleton_instance = cls()
        return _singleton_instance

    async def initialize(self) -> dict:
        """
        Initialize the chat session manager and underlying storage.
        
        This should be called during application startup to ensure
        the database is ready and any migrations are handled.
        
        Returns:
            Dictionary with initialization results
        """
        return await self._loader.initialize_with_migration()

    async def delete_session(self, session_id: str, user_id: str) -> None:
        """
        Deletes a chat session by its ID.

        Args:
            session_id (str): The ID of the session to delete.
            user_id (str): The user ID who owns the session.
        """
        # Remove from user's cache if present
        session = await self.get_session(session_id, user_id)
        await session.on_deleted()

        if user_id in self._session_cache and session_id in self._session_cache[user_id]:
            del self._session_cache[user_id][session_id]
            # Clean up empty user cache
            if not self._session_cache[user_id]:
                del self._session_cache[user_id]

        await self._loader.delete_session(session_id, user_id)

    async def new_session(self, session: ChatSession):
        """
        Creates a new session and adds it to the user's cache.
        
        Args:
            session: The ChatSession to create
        """
        user_id = session.user_id
        
        # Ensure user cache exists
        if user_id not in self._session_cache:
            self._session_cache[user_id] = {}
        
        # Add to user's cache
        self._session_cache[user_id][session.session_id] = session
        session.touch()

    def get_session_from_cache(self, session_id: str, user_id: str) -> Optional[ChatSession]:
        """
        Retrieves a chat session from cache by its ID.

        Args:
            session_id (str): The ID of the session to retrieve.
            user_id (str): The user ID who owns the session.
        Returns:
            Optional[ChatSession]: The chat session if found in cache, otherwise None.
        """
        # Check user's cache first
        if user_id in self._session_cache and session_id in self._session_cache[user_id]:
            return self._session_cache[user_id][session_id]

        return None

    def from_data(self, session_data: dict) -> ChatSession:
        """
        Creates a ChatSession instance from raw data.

        Args:
            session_data (dict): The raw session data.
        Returns:
            ChatSession: The created ChatSession instance.
        """
        return ChatSession.model_validate(session_data)


    def stub_session(self, session_id: str, user_id: str, agent_config) -> ChatSession:
        """
        Creates a stub ChatSession instance with minimal data.

        Args:
            session_id (str): The ID of the session.
            user_id (str): The user ID who owns the session.
        Returns:
            ChatSession: The created stub ChatSession instance.
        """
        return ChatSession(user_id=user_id, agent_config=agent_config, session_id=session_id)

    async def get_session(self, session_id: str, user_id: str) -> Optional[ChatSession]:
        """
        Retrieves a chat session by its ID.

        Args:
            session_id (str): The ID of the session to retrieve.
            user_id (str): The user ID who owns the session.

        Returns:
            Optional[ChatSession]: The chat session if found, otherwise None.
        """
        # Check user's cache first
        if user_id in self._session_cache and session_id in self._session_cache[user_id]:
            return self._session_cache[user_id][session_id]

        # Try to load from storage
        try:
            session = self._loader.load_session_id(session_id, user_id)
            
            # Add to user's cache
            if user_id not in self._session_cache:
                self._session_cache[user_id] = {}
            self._session_cache[user_id][session_id] = session
            await session.load_subsessions()
            return session
        except FileNotFoundError:
            return None

    async def update(self) -> None:
        """
        Asynchronously updates the cached session and user. Meant to sync in-memory changes.
        """
        pass

    async def release_session(self, session_id: str, user_id: str):
        if user_id in self._session_cache and session_id in self._session_cache[user_id]:
            session = self._session_cache[user_id][session_id]
            await session.on_released()
            del self._session_cache[user_id][session_id]

    async def flush(self, session_id: str, user_id: str) -> None:
        """
        Flushes a session to storage.
        
        Args:
            session_id: The session ID to flush
            user_id: The user ID who owns the session
        """
        session = None
        if user_id in self._session_cache and session_id in self._session_cache[user_id]:
            session = self._session_cache[user_id][session_id]
            
        if session is None or len(session.messages) == 0:
            self.logger.warning(f"Session {session_id} for user {user_id} is empty or not found, skipping flush.")
            return
            
        await self._loader.save_session(session)

    async def flush_and_release(self, session_id: str, user_id: str) -> None:
        """
        Flushes a session to storage and then releases it from cache.

        Args:
            session_id: The session ID to flush and release
            user_id: The user ID who owns the session
        """
        await self.flush(session_id, user_id)
        await self.release_session(session_id, user_id)

    async def flush_session(self, session: ChatSession, touch: bool = True) -> None:
        """
        Flushes a session to storage.

        Args:
            session: The ChatSession to flush
            touch: Whether to update the session's updated_at timestamp (default True)
        """
        if session.user_id not in self._session_cache:
            self._session_cache[session.user_id] = {}

        self._session_cache[session.user_id][session.session_id] = session

        if  len(session.messages) == 0:
            self.logger.warning(f"Session {session.session_id} for user {session.user_id} is empty or not found, skipping flush.")
            return

        if touch:
            session.touch()

        await self._loader.save_session(session)

    async def flush_and_release_session(self, session: ChatSession, touch: bool = True) -> None:
        """
        Flushes a session to storage and then releases it from cache.

        Args:
            session: The ChatSession to flush and release
            touch: Whether to update the session's updated_at timestamp (default True)
        """
        await self.flush_session(session, touch)
        await self.release_session(session.session_id, session.user_id)

    async def rename_session(self, session_id: str, user_id: str, new_name: str) -> Optional[ChatSessionIndexEntry]:
        """
        Renames a chat session.

        Args:
            session_id: The ID of the session to rename
            user_id: The user ID who owns the session
            new_name: The new name for the session

        Returns:
            The updated ChatSession if found, otherwise None
        """
        session = await self.get_session(session_id, user_id)
        if not session:
            return None

        session.session_name = new_name
        await self.flush_and_release_session(session, touch=False)

        return session.as_index_entry()

    async def get_user_sessions(self, user_id: str, offset: int = 0, limit: int = 50) -> ChatSessionQueryResponse:
        """
        Get paginated chat sessions for a user, sorted by updated_at descending.
        
        Args:
            user_id: The user ID to query sessions for
            limit: Maximum number of sessions to return (default 50)
            offset: Number of sessions to skip for pagination (default 0)
            
        Returns:
            ChatSessionQueryResponse with chat_sessions list and total_sessions count
        """
        return await self._loader.get_user_sessions(user_id, offset, limit)
    
    async def get_user_session_ids(self, user_id: str) -> List[str]:
        """
        Get a list of session IDs for a specific user.
        
        Args:
            user_id: The user ID to get session IDs for
            
        Returns:
            List of session IDs for the user
        """
        return self._loader.get_user_session_ids(user_id)
    
    def get_cached_user_sessions(self, user_id: str) -> Dict[str, ChatSession]:
        """
        Get all cached sessions for a user.
        
        Args:
            user_id: The user ID to get cached sessions for
            
        Returns:
            Dictionary of session_id -> ChatSession for cached sessions
        """
        return self._session_cache.get(user_id, {})
    
    def get_cached_session_count(self, user_id: str) -> int:
        """
        Get the number of cached sessions for a user.
        
        Args:
            user_id: The user ID to count cached sessions for
            
        Returns:
            Number of sessions currently cached for the user
        """
        return len(self._session_cache.get(user_id, {}))
    
    def clear_user_cache(self, user_id: str) -> None:
        """
        Clear all cached sessions for a user.
        
        Args:
            user_id: The user ID to clear cache for
        """
        if user_id in self._session_cache:
            del self._session_cache[user_id]
            self.logger.debug(f"Cleared session cache for user {user_id}")
    
    async def get_all_users_with_sessions(self) -> List[str]:
        """
        Get a list of all user IDs that have chat sessions.
        
        Returns:
            List of user IDs that have sessions
        """
        return await self._loader.get_all_users_with_sessions()
    
    async def get_user_session_count(self, user_id: str) -> int:
        """
        Get the total number of sessions for a specific user.
        
        Args:
            user_id: The user ID to count sessions for
            
        Returns:
            Total number of sessions for the user
        """
        return await self._loader.get_user_session_count(user_id)
    
    async def get_system_session_stats(self) -> Dict[str, int]:
        """
        Get overall statistics about the chat session system.
        
        Returns:
            Dictionary with system-wide session statistics
        """
        return await self._loader.get_system_session_stats()
    
    def get_cache_stats(self) -> Dict[str, int]:
        """
        Get statistics about the current cache usage.
        
        Returns:
            Dictionary with cache statistics
        """
        total_sessions = sum(len(user_sessions) for user_sessions in self._session_cache.values())
        
        return {
            "total_users_cached": len(self._session_cache),
            "total_sessions_cached": total_sessions,
            "users_with_sessions": [user_id for user_id in self._session_cache.keys()],
            "sessions_per_user": {user_id: len(sessions) for user_id, sessions in self._session_cache.items()}
        }


