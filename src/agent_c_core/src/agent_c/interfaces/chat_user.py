from collections.abc import Mapping
from abc import ABC, abstractmethod
from typing import Optional, List, Any, Union, Dict

from agent_c.interfaces.env_provider import AbstractEnvProvider
from agent_c.interfaces.metadata_provider import MetadataProvider
from agent_c.interfaces.tool_provider import AbstractToolProvider


class AbstractChatUser(ABC, MetadataProvider, AbstractEnvProvider):
    """Abstract base class for chat user information."""

    @property
    @abstractmethod
    def user_id(self) -> str:
        """Get the user ID."""
        pass

    @property
    @abstractmethod
    def user_name(self) -> Optional[str]:
        """Get the user name."""
        pass

    @property
    @abstractmethod
    def tool_configuration(self) -> Mapping[str, Any]:
        pass


    @property
    @abstractmethod
    def email(self) -> Optional[str]:
        """Get the user email."""
        pass

    @property
    @abstractmethod
    def first_name(self) -> Optional[str]:
        """Get the user's first name."""
        pass

    @property
    @abstractmethod
    def last_name(self) -> Optional[str]:
        """Get the user's last name."""
        pass

    @property
    @abstractmethod
    def roles(self) -> List[str]:
        """Get the user's roles."""
        pass

    @property
    @abstractmethod
    def groups(self) -> List[str]:
        """Get the user's groups."""
        pass

    @property
    @abstractmethod
    def tool_providers(self) -> Mapping[str, AbstractToolProvider]:
        pass

    @abstractmethod
    def tool_cache(self, tool_name: Any) -> Dict:
        pass

    @property
    @abstractmethod
    def workspace_list(self) -> List:
        pass

    @abstractmethod
    @workspace_list.setter
    def workspace_list(self, value: List) -> None:
        pass

    @abstractmethod
    @property
    def workspaces(self) -> Dict[str, Any]:
        pass

    @abstractmethod
    @property
    def biographic_data(self) -> Dict[str, Any]:
        pass

    @abstractmethod
    @biographic_data.setter
    def biographic_data(self, value: Dict[str, Any]) -> None:
        pass

    @abstractmethod
    def touch(self):
        pass

    @abstractmethod
    @property
    def is_new_user(self) -> bool:
        pass

    @abstractmethod
    @property
    def agent_memory_store(self) -> Dict[str, Any]:
        pass


ChatUserOrUserID = Union[AbstractChatUser, str]

def ensure_user_id(chat_user: ChatUserOrUserID) -> str:
    """Get the user ID from a ChatUserOrUserID."""
    if hasattr(chat_user, 'user_id'):
        return chat_user.user_id
    return chat_user