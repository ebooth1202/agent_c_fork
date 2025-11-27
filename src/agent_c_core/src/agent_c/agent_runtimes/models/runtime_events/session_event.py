from pydantic import Field
from typing import Optional

from .base import BaseEvent


class SessionEvent(BaseEvent):
    """
    Session events are generated within a chat session and always include a session_id and role.
    Anything that derives from this base is safe for routing based on the session_id in a multiuser
    environment.
    """
    session_id: str = Field(..., description="The type of the event")
    role: Optional[str] = Field('assistant', description="The role that triggered this event event")
    parent_session_id: Optional[str] = Field(None, description="The parent session ID, if this session is a child session")
    user_session_id: Optional[str] = Field(None, description="The top level user session ID, if this session is a child session")
    interaction_id: Optional[str] = Field(None, description="The interaction ID associated with this event")

