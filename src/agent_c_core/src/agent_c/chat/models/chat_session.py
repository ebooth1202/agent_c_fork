from copy import copy
from datetime import datetime
from pydantic import Field, computed_field, field_serializer, field_validator, ConfigDict
from typing import Optional, Dict, Any, List, TYPE_CHECKING, Union

from agent_c.interfaces.sub_session_mixin import SubsessionMixin
from agent_c.models.base import UpdatableModel
from agent_c.state_machines.models.base import StateMachineTemplate
from agent_c.state_machines.orchestrator import StateMachineOrchestrator
from agent_c.util.slugs import MnemonicSlugs
from agent_c.agent_runtimes.models.agent_config import CurrentAgentConfiguration

from .chat_session_index import ChatSessionIndexEntry, ChatSessionQueryResponse


if TYPE_CHECKING:
    from agent_c.chat.models.user import ChatUser
    from agent_c.chat.session_manager import ChatSessionManager
    from agent_c.tools.base_workspace import BaseWorkspace


class ChatSession(UpdatableModel, SubsessionMixin):
    """
    Represents a session object with a unique identifier, metadata,
    and other attributes.

    Events Emitted:
    - Can emit events via UpdatableModel for any field assignments. i.e. 'session_name_changed(old_val, new_val)'-
    - state_machine_added(name, template, machine) - Emitted when a state machine is added to the session.
    - active_workspace_changed(old_workspace, new_workspace) - Emitted when the active workspace is changed.
    - subsession_created(subsession) - Emitted when a new sub-session is created.
    - subsession_saved(subsession) - Emitted when a sub-session is saved.
    - session_being_released(session) - Emitted when the session is about to be released.
    - session_being_deleted(session) - Emitted when the session is about to be deleted.
    - session_saved(session) - Emitted when the session has been saved.
    - chat_user_changed(user) - Emitted when the chat user is changed.
    """
    model_config = ConfigDict(ignored_types=(type,))
    version: int = Field(1, description="Version of the chat session schema")
    session_id: str = Field(default_factory=lambda: MnemonicSlugs.generate_slug(2))
    token_count: int = Field(0, description="The number of tokens used in the session")
    context_window_size: int = Field(0, description="The number of tokens in the context window")
    session_name: Optional[str] = Field(None, description="The name of the session, if any")
    deleted_at: Optional[datetime] = Field(None, description="Timestamp when the session was deleted")
    user_id: Optional[str] = Field("admin", description="The user ID associated with the session")
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Metadata associated with the session")
    messages: List[Dict[str, Any]] = Field(default_factory=list, description="List of messages in the session")
    agent_config: Optional[CurrentAgentConfiguration] = Field(None, description="Configuration for the agent associated with the session")
    __chat_user: Optional['ChatUser'] = None
    state_machine_templates: Dict[str, StateMachineTemplate] = Field(default_factory=dict, description="List of state machine templates associated with the session")
    machine_orchestrator: Optional[StateMachineOrchestrator] = Field(None, description="Orchestrator managing state machines for the session", exclude=True)

    def model_post_init(self, __context: Any) -> None:
        super().model_post_init(__context)
        active_workspace_name = self.metadata.get('active_workspace')
        if self.agent_config is not None:
            for template in self.agent_config.state_machine_templates.values():
                if not isinstance(template, str):
                    if template.name not in self.state_machine_templates:
                        self.state_machine_templates[template.name] = template
                else:
                    # TODO: Registry lookup for state machine template by string name
                    continue
            if active_workspace_name is None:
                active_workspace_name = self.agent_config.metadata.get("default_workspace")

        if active_workspace_name is not None:
            self.active_workspace = active_workspace_name

        self.machine_orchestrator = StateMachineOrchestrator(templates=self.state_machine_templates)

    def update_agent_config(self, new_config: CurrentAgentConfiguration) -> None:
        """
        Updates the agent configuration for the session and syncs state machine templates.
        """
        self.agent_config = new_config

        # Sync state machine templates from the new agent config
        for name, template in new_config.state_machine_templates.values():
            self.on_machine_added(template)

        agent_default_ws = self.agent_config.metadata.get("default_workspace")
        if agent_default_ws:
            self.active_workspace = agent_default_ws

    @property
    def machines(self) -> StateMachineOrchestrator:
        """
        Returns the state machine orchestrator for this session,
        creating one if it doesn't exist.
        """
        if self.machine_orchestrator is None:
            self.machine_orchestrator = StateMachineOrchestrator(templates=self.machine_templates)

            for template in self.machine_templates:
                self.machine_orchestrator.add_machine(template.name, template)

        return self.machine_orchestrator

    @property
    def csm(self) -> 'ChatSessionManager':
        from agent_c.chat.session_manager import ChatSessionManager
        return ChatSessionManager.instance()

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

    def new_subsession(self, sub_session_type: str, new_agent_config: Optional[CurrentAgentConfiguration] = None, session_id: Optional[str] = None,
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

        sub_session = ChatSession(
            session_id=session_id,
            session_name=new_session_name,
            user_id=self.user_id,
            agent_config=new_agent_config,
            metadata=new_meta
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

    def set_saved(self) -> None:
        super().set_saved()
        self.trigger("session_saved", self)
        if self.is_subsession:
            parent = self.parent_session
            if parent:
                parent.on_subsession_saved(self)

    @property
    def chat_user(self) -> 'ChatUser':
        if self.__chat_user is not None:
            return self.__chat_user

        from agent_c.config.user_loader import UserLoader
        self.__chat_user =  UserLoader.instance().load_user_id(self.user_id)
        return self.__chat_user

    @chat_user.setter
    def chat_user(self, user: 'ChatUser') -> None:
        self.__chat_user = user
        self.trigger("chat_user_changed", user)

    @field_serializer('deleted_at')
    def serialize_datetime(self, dt: datetime) -> Optional[str]:
        if dt is None:
            return None

        return dt.isoformat()

    @field_validator('deleted_at', mode='before')
    @classmethod
    def parse_datetime(cls, value):
        if isinstance(value, str):
            return datetime.fromisoformat(value)
        return value

    def as_index_entry(self) -> ChatSessionIndexEntry:
        """
        Converts the ChatSession to a ChatSessionIndexEntry for lightweight representation.
        """
        name = self.session_name
        if name is None:
            name = self.display_name

        return ChatSessionIndexEntry(
            session_id=self.session_id,
            session_name=name,
            created_at=self.created_at,
            updated_at=self.updated_at,
            user_id=self.user_id,
            agent_key=self.agent_config.key if self.agent_config else None,
            agent_name=self.agent_config.name if self.agent_config else None
        )

    @property
    def vendor(self) -> str:
        """
        Returns the vendor format of the messages in the session.
        NOTEL The is a temporary hack implementation until this code merges into the context branch
        """
        if self.agent_config is None:
            return "none"

        if self.agent_config.model_id.lower().startswith(("claude", "bedrock")):
            return "anthropic"

        return "openai"

    @computed_field
    @property
    def display_name(self) -> str:
        """
        Returns the display name of the session.
        If session_name is set, it returns that
        """
        if self.session_name:
            return self.session_name

        return f"New chat with {self.agent_config.name}"

    @property
    def active_workspace(self) -> Optional['BaseWorkspace']:
        """
        Returns the active workspace for the session, if any.
        """
        if not hasattr(self, '_active_workspace'):
            session_active = self.metadata.get("active_workspace")
            agent_default = self.agent_config.metadata.get("default_workspace") if self.agent_config else None
            if session_active:
                self._active_workspace = self.chat_user.workspaces.get(session_active, self.chat_user.workspace_list[0])
            elif agent_default:
                self._active_workspace = self.chat_user.workspaces.get(agent_default, self.chat_user.workspace_list[0])
            else:
                return self.chat_user.workspace_list[0]

        return self._active_workspace

    @active_workspace.setter
    def active_workspace(self, workspace: Union['BaseWorkspace', str]) -> None:
        """
        Sets the active workspace for the session.
        """
        if isinstance(workspace, str):
            workspace = self.chat_user.workspaces.get(workspace, self.chat_user.workspace_list[0])

        if self.metadata.get("active_workspace") == workspace.name:
            return

        old_ws = self.active_workspace if hasattr(self, '_active_workspace') else None
        self._active_workspace = workspace
        self.metadata["active_workspace"] = workspace.name

        self.trigger("active_workspace_changed", old_ws, workspace)

    def on_machine_added(self, template: StateMachineTemplate, name: Optional[str] = None) -> None:
        """
        Callback for when a state machine is added to the orchestrator by an external source.
        This ensures that we store it in our model collection
        """
        if name is None:
            name = template.name

        if name in self.state_machine_templates and name in self.machine_orchestrator.machines:
            return

        if name not in self.state_machines:
            self.state_machines[name] = template

        if name not in self.machine_orchestrator.machines:
            self.machine_orchestrator.add_machine(name, template)

        self.trigger("state_machine_added", name, template, self.machine_orchestrator.machines[name])
