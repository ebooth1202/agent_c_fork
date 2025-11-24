from copy import copy
from typing import Optional, List, Type

from agent_c.interfaces.sub_session_mixin import SubsessionMixin
from agent_c.state_machines.orchestrator import StateMachineOrchestrator
from agent_c.util import MnemonicSlugs


class ChatSubsessionMixin(SubsessionMixin):
    async def get_sub_session(self, session_id: str) -> Optional['ChatSession']:
        """
        Loads and returns the parent session if this is a sub-session.
        """
        return await self.csm.get_session(session_id, user_id=self.user_id)

    async def load_subsessions(self) -> List['ChatSession']:
        """
        Loads and returns all sub-sessions linked to this session.
        """
        subsessions = []
        for sub_id in self.sub_session_ids:
            sub_session = await self.csm.get_session(sub_id, user_id=self.user_id)
            if sub_session:
                await sub_session.load_subsessions()
                subsessions.append(sub_session)

        return subsessions

    @property
    def sub_sessions(self) -> List['ChatSession']:
        """
        Synchronous version to load and return all sub-sessions linked to this session.
        """
        subsessions = []
        for sub_id in self.sub_session_ids:
            sub_session = self.csm.get_session_from_cache(sub_id, user_id=self.user_id)
            if sub_session:
                subsessions.append(sub_session)

        return subsessions

    def sub_session_of_type(self, sub_session_type: str) -> List['ChatSession']:
        """
        Returns all sub-sessions of a specific type linked to this session.
        """
        return [s for s in self.sub_sessions if s.sub_session_type == sub_session_type]

    @property
    def csm(self) -> 'ChatSessionManager':
        from agent_c.chat.session_manager import ChatSessionManager
        return ChatSessionManager.instance()

    @property
    def session_class(self) -> Type['ChatSession']:
        """So that the subsession mixin can get the correct class type"""
        return self.__class__


    def new_subsession(self,
                       sub_session_type: str,
                       new_agent_config: Optional['CurrentAgentConfiguration'] = None,
                       session_id: Optional[str] = None,
                       new_session_name: Optional[str] = None) -> 'ChatSession':
        """
        Creates a new sub-session linked to this session.
        """
        if new_agent_config is None:
            new_agent_config = copy(self.agent_config)

        if session_id is None:
            session_id = f"{self.user_id}-sub-{MnemonicSlugs.generate_slug(2)}"

        if new_session_name is None:
            new_session_name = f"Chat with {new_agent_config.name if new_agent_config else 'Clone'}"

        new_meta = copy(self.metadata)
        new_meta["parent_session_id"] = self.session_id
        new_meta["parent_agent_key"] = self.agent_config.key if self.agent_config else None
        new_meta["user_session_id"] = self.user_session_id
        new_meta["sub_session_type"] = sub_session_type

        templates = copy(self.machines.templates)
        instance = copy(self.machines.instances)

        sub_session = self.session_class(session_id=session_id,
                                         session_name=new_session_name,
                                         user_id=self.user_id,
                                         agent_config=new_agent_config,
                                         metadata=new_meta,
                                         state_machine_templates=templates,
                                         state_machine_instances=instance
        )

        self.trigger("subsession_created", sub_session)
        return sub_session

    def on_subsession_saved(self, subsession: 'ChatSession') -> None:
        """
        Callback when a sub-session is saved to update the parent session's sub-session list.
        """
        ids = self.sub_session_ids
        if subsession.session_id not in ids:
            ids.append(subsession.session_id)
            self.metadata["sub_session_ids"] = ids
            self.touch()
            self.trigger('subsession_saved', subsession)

    async def on_released(self) -> None:
        self.trigger("session_being_released", self)
        for session in self.sub_sessions:
            await self.csm.release_session(session.session_id, user_id=session.user_id)

        self.trigger("session_released", self)

    async def on_delete(self) -> None:
        self.trigger("session_being_deleted", self)
        for session in self.sub_sessions:
            await self.csm.delete_session(session.session_id, user_id=session.user_id)

        self.parent_session.remove_sub_session_id(self.session_id)
