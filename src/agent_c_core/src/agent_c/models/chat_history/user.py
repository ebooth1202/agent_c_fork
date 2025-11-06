import os
from typing import Optional, Dict, Any, List, Annotated
from pydantic import Field, model_validator, BeforeValidator, field_serializer
from agent_c.util import MnemonicSlugs
from agent_c.models.base import UpdatableModel
from agent_c_api.core.util.env_provider import EnvProvider


class ChatUser(UpdatableModel, EnvProvider):
    version: int = Field(1, description="The version of the user model. This is used to track changes in the user model.")
    user_id: Optional[str] = Field(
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

    __password_hash: Optional[str] = None  # Internal use only, not serialized

    _workspaces: List = []

    @property
    def workspaces(self) -> List:
        return self._workspaces

    @workspaces.setter
    def workspaces(self, value: List) -> None:
        self._workspaces = value

    @property
    def biodata(self) -> Dict[str, Any]:
        if 'user_biodata' not in self.meta:
            self.meta['user_biodata'] = {}

        return self.meta['user_biodata']

    @biodata.setter
    def biodata(self, value: Dict[str, Any]) -> None:
        self.meta['user_biodata'] = value
        self.touch()

    @property
    def env_keys(self) -> Dict[str, Any]:
        if 'env_keys' not in self.meta:
            self.meta['env_keys'] = {}

        return self.meta['env_keys']

    def get_env_key(self, key_name: str, default: str = None) -> Optional[str]:
        return self.env_keys.get(key_name, os.environ.get(key_name, default))

    def set_env_key(self, key_name: str, key_value: str) -> None:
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

    def is_new_user(self) -> bool:
        return self.user_name == self.model_fields['user_name'].default

    def get_agent_memory_store(self) -> Dict[str, Any]:
        return self.meta.get("_agent_memory", {})

    def set_agent_memory_store(self, memory_store: Dict[str, Any]) -> None:
        self.meta["_agent_memory"] = memory_store
        self.touch()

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


