from collections.abc import Mapping
from typing import Optional, List, Any, Dict, TYPE_CHECKING

from agent_c.interfaces.env_provider import AbstractEnvProvider
from agent_c.interfaces.metadata_provider import MetadataProvider
from ..tools.mixins.tool_config_prodvider import ToolConfigProvider
from ..tools.mixins.tool_memcache_provider import ToolMemcacheProvider
from ..tools.mixins.workspace_provider import WorkspaceProviderMixin

if TYPE_CHECKING:
    from .runtime_factory import AbstractRuntimeFactoryUserAdapter
    from agent_c.interfaces.tool_provider import AbstractToolProvider


class AbstractChatUser(MetadataProvider, AbstractEnvProvider, WorkspaceProviderMixin,
                       ToolMemcacheProvider, ToolConfigProvider):
    """Abstract base class for chat user information."""

    def __init__(
            self,
            user_id: Optional[str] = None,
            user_name: Optional[str] = None,
            email: Optional[str] = None,
            first_name: Optional[str] = None,
            last_name: Optional[str] = None,
            roles: Optional[List[str]] = None,
            groups: Optional[List[str]] = None,
            tool_providers: Optional[Mapping[str, 'AbstractToolProvider']] = None,
            biographic_data: Optional[Dict[str, Any]] = None,
            runtime_factory: Optional['AbstractRuntimeFactoryUserAdapter'] = None,
    ) -> None:
        """Initialize the chat user with optional properties.

        Args:
            user_id: The user's unique identifier
            user_name: The user's display name
            email: The user's email address
            first_name: The user's first name
            last_name: The user's last name
            roles: List of roles assigned to the user
            groups: List of groups the user belongs to
            tool_providers: Mapping of tool provider names to provider instances
            biographic_data: Additional biographical information about the user
        """
        if user_id is not None:
            self.user_id = user_id

        if user_name is not None:
            self.user_name = user_name

        if email is not None:
            self.email = email

        if first_name is not None:
            self.first_name = first_name

        if last_name is not None:
            self.last_name = last_name

        if roles is not None:
            self.roles = roles

        if groups is not None:
            self.groups = groups

        if tool_providers is not None:
            self.tool_providers = tool_providers

        if biographic_data is not None:
            self.biographic_data = biographic_data

        if runtime_factory is not None:
            self.runtime_factory = runtime_factory

    @property
    def runtime_factory(self) -> Optional['AbstractRuntimeFactoryUserAdapter']:
        """Get the runtime cache for this user."""
        if not hasattr(self, '_runtime_factory'):
            self._runtime_factory = None

        return self._runtime_factory

    @runtime_factory.setter
    def runtime_factory(self, value: Optional['AbstractRuntimeFactoryUserAdapter']) -> None:
        """Set the runtime cache for this user."""
        self._runtime_factory = value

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

from . import UserOrUserID
_DUMMY_USER_OBJECTS: dict[str, AbstractChatUser] = {}

def ensure_user_obj(user_or_id: Optional[UserOrUserID]) -> AbstractChatUser:
    if user_or_id is None:
        return _DUMMY_USER_OBJECTS.setdefault("global", AbstractChatUser(user_id="global"))

    if isinstance(user_or_id, str):
        return _DUMMY_USER_OBJECTS.setdefault(user_or_id, AbstractChatUser(user_id=user_or_id))

    if hasattr(user_or_id, 'user_id'):
        return user_or_id

    return _DUMMY_USER_OBJECTS.setdefault(str(user_or_id), AbstractChatUser(user_id=str(user_or_id)))
