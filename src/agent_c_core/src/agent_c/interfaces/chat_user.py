from collections.abc import Mapping
from abc import ABC, abstractmethod
from typing import Optional, List, Any, Union, Dict

from agent_c.interfaces.env_provider import AbstractEnvProvider
from agent_c.interfaces.metadata_provider import MetadataProvider
from agent_c.interfaces.tool_provider import AbstractToolProvider


class AbstractChatUser(ABC, MetadataProvider, AbstractEnvProvider):
    """Abstract base class for chat user information."""

    @property
    def user_id(self) -> str:
        """Get the user ID."""
        return ""

    @property
    def user_name(self) -> Optional[str]:
        """Get the user name."""
        return ""

    @user_name.setter
    def user_name(self, value: str) -> None:
        """Set the user name."""
        pass

    @property
    def tool_configuration(self) -> Mapping[str, Any]:
        return {}


    @property
    def email(self) -> Optional[str]:
        """Get the user email."""
        return ""

    @email.setter
    def email(self, value: str) -> None:
        """Set the user email."""
        pass

    @property
    def first_name(self) -> Optional[str]:
        """Get the user's first name."""
        return ""

    @first_name.setter
    def first_name(self, value: str) -> None:
        """Set the user's first name."""
        pass

    @property
    def last_name(self) -> Optional[str]:
        """Get the user's last name."""
        return ""

    @last_name.setter
    def last_name(self, value: str) -> None:
        """Set the user's last name."""
        pass

    @property
    def roles(self) -> List[str]:
        """Get the user's roles."""
        return []

    @roles.setter
    def roles(self, value: List[str]) -> None:
        """Set the user's roles."""
        pass

    @property
    def groups(self) -> List[str]:
        """Get the user's groups."""
        return []

    @groups.setter
    def groups(self, value: List[str]) -> None:
        """Set the user's groups."""
        pass

    @property
    def tool_providers(self) -> Mapping[str, AbstractToolProvider]:
        """Get the tool providers available to this user."""
        return {}

    @tool_providers.setter
    def tool_providers(self, value: Mapping[str, AbstractToolProvider]) -> None:
        """Set the tool providers available to this user."""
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