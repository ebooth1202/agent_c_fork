from datetime import datetime
from pydantic import Field, computed_field, field_serializer, field_validator
from typing import Optional, Dict, Any, List, TYPE_CHECKING

from agent_c.models.base import BaseModel, UpdatableModel
from agent_c.util.slugs import MnemonicSlugs
from agent_c.models.agent_config import CurrentAgentConfiguration

if TYPE_CHECKING:
    from agent_c.models.chat_history.user import ChatUser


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


class ChatSession(UpdatableModel):
    """
    Represents a session object with a unique identifier, metadata,
    and other attributes.
    """
    version: int = Field(1, description="Version of the chat session schema")
    session_id: str = Field(default_factory=lambda: MnemonicSlugs.generate_slug(2))
    token_count: int = Field(0, description="The number of tokens used in the session")
    context_window_size: int = Field(0, description="The number of tokens in the context window")
    session_name: Optional[str] = Field(None, description="The name of the session, if any")
    deleted_at: datetime= Field(None, description="Timestamp when the session was deleted")
    user_id: Optional[str] = Field("admin", description="The user ID associated with the session")
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Metadata associated with the session")
    messages: List[dict[str, Any]] = Field(default_factory=list, description="List of messages in the session")
    agent_config: Optional[CurrentAgentConfiguration] = Field(None, description="Configuration for the agent associated with the session")

    __chat_user: Optional['ChatUser'] = None

    @property
    def chat_user(self) -> 'ChatUser':
        if self.__chat_user is not None:
            return self.__chat_user

        from agent_c.config.user_loader import UserLoader
        self.__chat_user =  UserLoader.instance().load_user_id(self.user_id)
        return self.__chat_user

    @field_serializer('deleted_at')
    def serialize_datetime(self, dt: datetime) -> str:
        return dt.isoformat()

    @field_validator('deleted_at', mode='before')
    @classmethod
    def parse_datetime(cls, value):
        if isinstance(value, str):
            return datetime.fromisoformat(value)
        return value

    def get_agent_memory_store(self) -> Dict[str, Any]:
        return self.metadata.get("_agent_memory", {})

    def set_agent_memory_store(self, memory_store: Dict[str, Any]) -> None:
        self.metadata["_agent_memory"] = memory_store
        self.touch()

    def as_index_entry(self) -> ChatSessionIndexEntry:
        """
        Converts the ChatSession to a ChatSessionIndexEntry for lightweight representation.
        """
        name = self.session_name
        if name is None:
            name = self.display_name

        return ChatSessionIndexEntry(
            session_id=self.session_id,
            session_name=name,
            created_at=self.created_at,
            updated_at=self.updated_at,
            user_id=self.user_id,
            agent_key=self.agent_config.key if self.agent_config else None,
            agent_name=self.agent_config.name if self.agent_config else None
        )

    @computed_field
    @property
    def vendor(self) -> str:
        """
        Returns the vendor format of the messages in the session.
        NOTEL The is a temporary hack implementation until this code merges into the context branch
        """
        if self.agent_config is None:
            return "none"

        if self.agent_config.model_id.lower().startswith(("claude", "bedrock")):
            return "anthropic"

        return "openai"

    @computed_field
    @property
    def display_name(self) -> str:
        """
        Returns the display name of the session.
        If session_name is set, it returns that
        """
        if self.session_name:
            return self.session_name

        return f"New chat with {self.agent_config.name}"

