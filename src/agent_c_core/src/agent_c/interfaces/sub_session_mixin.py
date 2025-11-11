from abc import ABC
from typing import Optional, List

from agent_c.chat.models.chat_session import AbstractChatSession
from agent_c.interfaces.metadata_provider import MetadataProvider


class SubsessionMixin(ABC, MetadataProvider):
    @property
    def parent_session_id(self) -> Optional[str]:
        return self.metadata.get("parent_session_id")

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

    @property
    def delegation_type(self) -> Optional[str]:
        return self.metadata.get("delegation_type", "prime")

    def remove_sub_session_id(self, session_id: str) -> None:
        ids = self.sub_session_ids
        if session_id in ids:
            ids.remove(session_id)
            self.metadata["sub_session_ids"] = ids
            self.touch()

    async def get_parent_session(self) -> Optional[AbstractChatSession]:
        """
        Loads and returns the parent session if this is a sub-session.
        """
        if not self.is_subsession:
            return None

        return await self.csm.get_session(self.parent_session_id, user_id=self.user_id)

    @property
    def parent_session(self) -> Optional[AbstractChatSession]:
        """
        Synchronous version to load and return the parent session if this is a sub-session.
        """
        if not self.is_subsession:
            return None

        return self.csm.get_session_from_cache(self.parent_session_id, user_id=self.user_id)
