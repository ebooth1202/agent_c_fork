import os
from typing import Optional, Dict, Any, List, Annotated, TYPE_CHECKING
from pydantic import Field, model_validator, BeforeValidator

from agent_c.agent_runtimes.agent_memory_provider import AgentMemoryProvider
from agent_c.interfaces.env_provider import AbstractEnvProvider
from agent_c.interfaces.metadata_provider import MetadataProvider
from agent_c.interfaces.tools import ToolProviderDict
from agent_c.tools.mixins.tool_config_prodvider import ToolConfigProvider
from agent_c.tools.mixins.tool_memcache_provider import ToolMemcacheProvider
from agent_c.tools.mixins.workspace_provider import WorkspaceProviderMixin
from agent_c.util import MnemonicSlugs
from agent_c.models.base import UpdatableModel

if TYPE_CHECKING:
    from agent_c.agent_runtimes.runtimes.runtime_factory  import RuntimeFactoryUserAdapter


class ChatUser(UpdatableModel, AgentMemoryProvider, AbstractEnvProvider, MetadataProvider,
               WorkspaceProviderMixin, ToolMemcacheProvider, ToolConfigProvider):
    version: int = Field(1, description="The version of the user model. This is used to track changes in the user model.")
    user_id: str = Field(
        default_factory=lambda: MnemonicSlugs.generate_slug(2),
        description=("The ID of the user, in slug format. This is the core ID for the user. "
                     "If not provided, it will be generated based on the user name.")
    )
    user_name: str = Field("agent_c_user", description="The user name associated with the user from the application auth")
    email: Optional[str] = Field("UNKNOWN use `user_update_info` to set.", description="The email of the user, used for notifications and account management.")
    first_name: Optional[str] = Field("UNKNOWN use `user_update_info` to set.", description="The first name of the user, used for personalization.")
    last_name: Optional[str] = Field("UNKNOWN use `user_update_info` to set.", description="The last name of the user, used for personalization.")
    roles: List[str] = Field(default_factory=list, description="Roles associated with the user.")
    groups: List[str] = Field(default_factory=list, description="Groups associated with the user.")
    meta: Dict[str, Any] = Field(default_factory=dict, description="Arbitrary user metadata.")
    tool_configuration: Dict[str, Dict] = Field(default_factory=dict, description="User-specific tool configuration settings.")

    __password_hash: Optional[str] = None  # Internal use only, not serialized

    _workspace_list: List = []
    _workspaces: Dict[str, Any] = {}
    _tool_memcache: Dict[str, Dict[str, Any]] = {}
    _tool_provider_cache: Dict[str, Any] = {}

    @property
    def runtime_factory(self) -> Optional['RuntimeFactoryUserAdapter']:
        """Get the runtime factory for this user."""
        if not hasattr(self, '_runtime_factory'):
            self._runtime_factory = None

        return self._runtime_factory

    @runtime_factory.setter
    def runtime_factory(self, value: Optional['RuntimeFactoryUserAdapter']) -> None:
        """Set the runtime cache for this user."""
        self._runtime_factory = value

    @property
    def metadata(self) -> Dict[str, Any]:
        """
        Get the user metadata dictionary.
        This is an alias for the `meta` field for compatibility with AbstractChatUser.
        """
        return self.meta

    @metadata.setter
    def metadata(self, value: Dict[str, Any]) -> None:
        """
        Set the user metadata dictionary.
        This is an alias for the `meta` field for compatibility with AbstractChatUser.
        """
        self.meta = value
        self.touch()

    @property
    def tool_providers(self) -> ToolProviderDict:
        """
        Get the tool provider cache dictionary for the user.
        This allows caching of tool provider instances specific to the user.
        The key is the provider name.  i.e. "agent_c", "custom_tools", etc.
        """
        return self._tool_provider_cache

    def tool_config(self, tool_name: str) -> Dict[str, Any]:
        return self.tool_configuration.setdefault(tool_name, {})

    @property
    def biographic_data(self) -> Dict[str, Any]:
        """
        Returns a dictionary of user biographic  information stored in the user's metadata.
        """
        if 'user_biodata' not in self.meta:
            self.metadata['user_biodata'] = {}

        return self.metadata['user_biodata']

    @biographic_data.setter
    def biographic_data(self, value: Dict[str, Any]) -> None:
        """
        Sets the user biographic information in the user's metadata.
        """
        self.metadata['user_biodata'] = value
        self.touch()

    @property
    def env_keys(self) -> Dict[str, Any]:
        """
        Returns a dictionary of environment keys stored in the user's metadata.
        """
        if 'env_keys' not in self.metadata:
            self.metadata['env_keys'] = {}

        return self.metadata['env_keys']

    def get_env(self, key_name: str, default: str = None) -> Optional[str]:
        """
        EnvProvider method to get an environment key value for the user.
        """
        return self.env_keys.get(key_name, os.environ.get(key_name, default))

    def set_env_key(self, key_name: str, key_value: str) -> None:
        """
        EnvProvider method to set an environment key value for the user.
        """
        self.env_keys[key_name] = key_value
        self.touch()


    @property
    def password_hash(self) -> Optional[str]:
        return self.__password_hash

    @password_hash.setter
    def password_hash(self, value: str) -> None:
        self.__password_hash = value

    @model_validator(mode='after')
    def post_init(self):
        if not self.user_id:
            self.user_id = MnemonicSlugs.generate_id_slug(2, self.user_name)
        return self

    @property
    def is_new_user(self) -> bool:
        return self.user_name == self.model_fields['user_name'].default

    def save(self):
        from agent_c.config.user_loader import UserLoader
        UserLoader.instance().save_user(self)

    def changed_on_disk(self) -> bool:
        from agent_c.config.user_loader import UserLoader
        return UserLoader.instance().user_changed_on_disk(self)


def _ensure_chat_user(v):
    """BeforeValidator function to coerce inputs to ChatUser."""
    if isinstance(v, ChatUser) or v is None:
        return v
    if isinstance(v, dict):
        return ChatUser(**v)
    if isinstance(v, str):
        from agent_c.config.user_loader import UserLoader
        return UserLoader.instance().load_user_id(v)
    raise TypeError(f"Expected ChatUser, dict, or str, got {type(v)}")


# Type annotation for ChatUser-like inputs
ChatUserLike = Annotated[ChatUser, BeforeValidator(_ensure_chat_user)]


