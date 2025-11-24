from typing import Optional, Any, List

from pydantic import Field

from . import BaseEvent

from agent_c.chat.models import ChatSession, ChatUser
from agent_c.chat.models.chat_session_index import ChatSessionQueryResponse, ChatSessionIndexEntry

class NewChatSessionEvent(BaseEvent):
    """
    Event to request a new chat session.

    This event does not require any additional data.
    """
    agent_key: Optional[str] = None

class ResumeChatSessionEvent(BaseEvent):
    """
    Event to request resuming a chat session.

    Attributes:
        session_id (str): The ID of the session to resume.
    """
    session_id: str

class ChatSessionChangedEvent(BaseEvent):
    """
    Event to notify that the chat session has changed.

    Attributes:
        chat_session (ChatSession): The updated chat session.
    """
    chat_session: ChatSession

class SetChatSessionNameEvent(BaseEvent):
    """
    Event to set the name of the current chat session.

    Attributes:
        session_name (str): The new name for the chat session.
        session_id (Optional[str]): The ID of the session to rename, if not set the current session is used.
    """
    session_name: str
    session_id: Optional[str] = None

class ChatSessionNameChangedEvent(BaseEvent):
    """
    Event to notify that the chat session name has changed.

    Attributes:
        session_name (str): The updated name of the chat session.
        session_id (Optional[str]): The ID of the session to rename, if not set the current session is used.
    """
    session_name: str
    session_id: Optional[str] = None

class GetUserSessionsEvent(BaseEvent):
    """
    Event to request a list of user chat sessions.

    This event does not require any additional data.
    """
    offset: int = 0
    limit: int = 50

class GetUserSessionsResponseEvent(BaseEvent):
    """
    Event to send a list of user chat sessions.

    Attributes:
        sessions (ChatSessionQueryResponse): A model with a list of user chat session, total count, offset
    """
    sessions: ChatSessionQueryResponse

class SetSessionMetadataEvent(BaseEvent):
    """
    Event to set metadata for the current chat session.
    """
    meta: dict

class SessionMetadataChangedEvent(BaseEvent):
    """
    Event to notify that the chat session metadata has changed.

    Attributes:
        meta (dict): The updated metadata of the chat session.
    """
    meta: dict

class SetSessionMessagesEvent(BaseEvent):
    """
    Event to set messages for the current chat session.
    """
    messages: List[dict[str, Any]] = Field(default_factory=list, description="New list of messages in the session")

class ChatUserDataEvent(BaseEvent):
    """
    Event to send user-specific data.

    Attributes:
        user (ChatUser): The user data.
    """
    user: ChatUser

class ChatSessionAddedEvent(BaseEvent):
    """
    Event to notify that a new chat session has been added.
    New chat sessions are don't get indexed and added to the list of user sessions until there's been at least one message in the session.

    Attributes:
        chat_session (ChatSessionIndexEntry): The index for the new chat session.
    """
    chat_session: ChatSessionIndexEntry

class DeleteChatSessionEvent(BaseEvent):
    """
    Event sent by the client to delete a chat session belonging to the user

    Attributes:
        session_id (Optional[str]): The ID of the session to rename, if not set the current session is used.
    """
    session_id: Optional[str] = None

class ChatSessionDeletedEvent(BaseEvent):
    """
    Event sent by the server when a chat session has been deleted

    Attributes:
        session_id (Optional[str]): The ID of the session to rename, if not set the current session is used.
    """
    session_id: Optional[str] = None

class TextInputEvent(BaseEvent):
    """
    Event to send text input to the avatar.

    Attributes:
        text (str): The text input to send.
    """
    text: str
    file_ids: List[str] =  Field(default_factory=list)
