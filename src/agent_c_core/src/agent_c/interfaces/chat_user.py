from collections.abc import Mapping
from typing import Optional, List, Any, Dict, TYPE_CHECKING

from agent_c.interfaces.env_provider import AbstractEnvProvider
from agent_c.interfaces.metadata_provider import MetadataProvider

if TYPE_CHECKING:
    from agent_c.interfaces.tool_provider import AbstractToolProvider
    from agent_c.interfaces.agent_runtime import AbstractAgentRuntime


class AbstractChatUser(MetadataProvider, AbstractEnvProvider):
    """Abstract base class for chat user information."""
    @property
    def runtime_cache(self) -> Dict[str, 'AbstractAgentRuntime']:
        """Get the runtime cache for this user."""
        if not hasattr(self, '_runtime_cache'):
            self._runtime_cache = {}

        return self._runtime_cache

    @runtime_cache.setter
    def runtime_cache(self, value: Dict[str, Any]) -> None:
        """Set the runtime cache for this user."""
        self._runtime_cache = value

    @property
    def user_id(self) -> str:
        """Get the user ID."""
        if hasattr(self, '_user_id'):
            return self._user_id

        return ""

    @user_id.setter
    def user_id(self, value: str) -> None:
        """Set the user ID."""
        self._user_id = value

    @property
    def user_name(self) -> Optional[str]:
        """Get the user name."""
        if hasattr(self, '_user_name'):
            return self._user_name
        return ""

    @user_name.setter
    def user_name(self, value: str) -> None:
        """Set the user name."""
        self._user_name = value

    @property
    def tool_configuration(self) -> Mapping[str, Any]:
        if not hasattr(self, '_tool_configuration'):
            self._tool_configuration = {}

        return self._tool_configuration

    @property
    def email(self) -> Optional[str]:
        """Get the user email."""
        if hasattr(self, '_email'):
            return self._email
        return ""

    @email.setter
    def email(self, value: str) -> None:
        """Set the user email."""
        self._email = value

    @property
    def first_name(self) -> Optional[str]:
        """Get the user's first name."""
        if hasattr(self, '_first_name'):
            return self._first_name
        return ""

    @first_name.setter
    def first_name(self, value: str) -> None:
        """Set the user's first name."""
        self._first_name = value

    @property
    def last_name(self) -> Optional[str]:
        """Get the user's last name."""
        if hasattr(self, '_last_name'):
            return self._last_name

        return ""

    @last_name.setter
    def last_name(self, value: str) -> None:
        """Set the user's last name."""
        self._last_name = value

    @property
    def roles(self) -> List[str]:
        """Get the user's roles."""
        if not hasattr(self, '_roles'):
            self._roles = []

        return self._roles

    @roles.setter
    def roles(self, value: List[str]) -> None:
        """Set the user's roles."""
        self._roles = value

    @property
    def groups(self) -> List[str]:
        """Get the user's groups."""
        if not hasattr(self, '_groups'):
            self._groups = []

        return self._groups

    @groups.setter
    def groups(self, value: List[str]) -> None:
        """Set the user's groups."""
        self._groups = value

    @property
    def tool_providers(self) -> Mapping[str, 'AbstractToolProvider']:
        """Get the tool providers available to this user."""
        if not hasattr(self, '_tool_providers'):
            self._tool_providers = {}

        return self._tool_providers

    @tool_providers.setter
    def tool_providers(self, value: Mapping[str, 'AbstractToolProvider']) -> None:
        """Set the tool providers available to this user."""
        self._tool_providers = value

    def tool_cache(self, tool_name: Any) -> Dict:
        if not hasattr(self, '_tool_cache'):
            self._tool_cache = {}

        return self._tool_cache.setdefault(tool_name, {})

    @property
    def workspace_list(self) -> List:
        return []
    
    @workspace_list.setter
    def workspace_list(self, value: List) -> None:
        pass

    @property
    def workspaces(self) -> Dict[str, Any]:
        return {}

    @property
    def biographic_data(self) -> Dict[str, Any]:
        if not hasattr(self, '_biographic_data'):
            self._biographic_data = {}

        return self._biographic_data
    
    @biographic_data.setter
    def biographic_data(self, value: Dict[str, Any]) -> None:
        self._biographic_data = value

    def touch(self):
        pass

    @property
    def is_new_user(self) -> bool:
        return False