from datetime import datetime
from pydantic import Field, field_serializer, field_validator
from typing import Optional, List
from agent_c.models.base import BaseModel



class ChatSessionIndexEntry(BaseModel):
    """
    Represents a lightweight index entry for a chat session.
    """
    session_id: str = Field(..., description="Unique identifier for the chat session")
    session_name: Optional[str] = Field(None, description="The name of the session, if any")
    created_at: datetime = Field(default_factory=lambda: datetime.now().isoformat())
    updated_at: datetime = Field(default_factory=lambda: datetime.now().isoformat())
    user_id: Optional[str] = Field("admin", description="The user ID associated with the session")
    agent_key: Optional[str] = Field(None, description="The key of the agent associated with the session")
    agent_name: Optional[str] = Field(None, description="The name of the agent associated with the session")

    @field_serializer('created_at', 'updated_at')
    def serialize_datetime(self, dt: datetime) -> str:
        return dt.isoformat()

    @field_validator('created_at', 'updated_at', mode='before')
    @classmethod
    def parse_datetime(cls, value):
        if isinstance(value, str):
            return datetime.fromisoformat(value)
        return value

class ChatSessionQueryResponse(BaseModel):
    """
    Response model for paginated chat session queries.
    """
    chat_sessions: List[ChatSessionIndexEntry] = Field(default_factory=list, description="List of chat session index entries")
    total_sessions: int = Field(0, description="Total number of sessions available for the query")
    offset: int = Field(0, description="The offset used in the query")