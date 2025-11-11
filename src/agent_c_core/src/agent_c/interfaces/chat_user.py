from collections.abc import Mapping
from abc import ABC, abstractmethod
from typing import Optional, List, Any, Union

from agent_c.interfaces.metadata_provider import MetadataProvider
from agent_c.interfaces.tool_provider import AbstractToolProvider


class AbstractChatUser(ABC, MetadataProvider):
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

ChatUserOrUserID = Union[AbstractChatUser, str]