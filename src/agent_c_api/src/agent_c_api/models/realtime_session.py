from typing import TYPE_CHECKING
from agent_c.interfaces import UserOrUserID, ensure_user_id
from agent_c.util.slugs import MnemonicSlugs
from agent_c_api.core.realtime_bridge import RealtimeBridge
if TYPE_CHECKING:
    from agent_c.chat import ChatSessionManager
    from agent_c.chat.models.user import ChatUser
    from agent_c_api.core.realtime_session_manager import RealtimeSessionManager


class RealtimeSession:
    """
    Represents a real-time session for a user.
    """

    def __init__(self, session_id: str, chat_user: 'ChatUser', session_manager: 'RealtimeSessionManager',
                 chat_session_manager: 'ChatSessionManager'):
        self.session_id: str = session_id
        self.user_id: str = chat_user.user_id
        self.chat_user: 'ChatUser' = chat_user
        self.ui_session_manager: 'RealtimeSessionManager' = session_manager
        self.bridge: 'RealtimeBridge' = RealtimeBridge(self, chat_session_manager)


    @classmethod
    def generate_session_id(cls, user_id_or_user: UserOrUserID) -> str:
        """
        Generate a unique session ID based on the user ID.

        Args:
            user_id_or_user: The user ID, or user object  to base the session ID on.

        Returns:
            A unique session ID string.
        """
        user_id: str = ensure_user_id(user_id_or_user)
        return f"UI-{user_id}-{MnemonicSlugs.generate_slug(2)}"