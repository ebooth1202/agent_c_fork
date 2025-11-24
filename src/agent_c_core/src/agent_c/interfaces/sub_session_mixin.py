from typing import Optional, List, TYPE_CHECKING

from ..prompt_rendering.render_variable import render_variable

if TYPE_CHECKING:
    from .chat_session import AbstractChatSession
    from .chat_session_manager import AbstractChatSessionManager


class SubsessionMixin:
    @property
    def chat_session_manager(self) -> 'AbstractChatSessionManager':
        if hasattr(self, '_chat_session_manager'):
            raise ValueError("Chat session manageris not set on this session.")

        return self._chat_session_manager

    @chat_session_manager.setter
    def chat_session_manager(self, csm: 'AbstractChatSessionManager') -> None:
        self._chat_session_manager = csm

    @property
    def parent_session_id(self) -> Optional[str]:
        return self.metadata.get("parent_session_id")

    @render_variable(yes="{name}", no="is_main_session")
    @property
    def is_subsession(self) -> bool:
        return self.parent_session_id is not None

    @property
    def parent_agent_key(self) -> Optional[str]:
        return self.metadata.get("parent_agent_key")

    @property
    def user_session_id(self) -> Optional[str]:
        return self.metadata.get("user_session_id", self.session_id)

    @property
    def sub_session_ids(self) -> List[str]:
        return self.metadata.get("sub_session_ids", [])

    @render_variable(yes="{name}", no="no_subsessions")
    def has_subsessions(self) -> bool:
        return len(self.sub_session_ids) > 0

    @property
    def delegation_type(self) -> Optional[str]:
        return self.metadata.get("delegation_type", "prime")

    @render_variable(yes="{name}", no="is_main_session")
    @property
    def is_clone_session(self) -> bool:
        return self.metadata.get("clone_session", False)

    def remove_sub_session_id(self, session_id: str) -> None:
        ids = self.sub_session_ids
        if session_id in ids:
            ids.remove(session_id)
            self.metadata["sub_session_ids"] = ids
            self.touch()


    async def get_parent_session(self) -> Optional['AbstractChatSession']:
        """
        Loads and returns the parent session if this is a sub-session.
        """
        if not self.is_subsession:
            return None

        return await self.chat_session_manager.get_session(self.parent_session_id, user_or_user_id=self.user_id)

    @property
    def parent_session(self) -> Optional['AbstractChatSession']:
        """
        Synchronous version to load and return the parent session if this is a sub-session.
        """
        if not self.is_subsession:
            return None

        return self.chat_session_manager.get_session_from_cache(self.parent_session_id, user_or_user_id=self.user_id)
