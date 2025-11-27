from datetime import datetime

from agent_c.util.string import convert_timestamp, platform_timestamp
from pydantic import Field, computed_field, field_serializer, field_validator, ConfigDict
from typing import Optional, Dict, Any, List, TYPE_CHECKING, Union, Type, Literal
from agent_c.models.base import UpdatableModel
from agent_c.state_machines.models.base import StateMachineTemplate
from agent_c.state_machines.orchestrator import StateMachineOrchestrator
from agent_c.util.slugs import MnemonicSlugs
from agent_c.agent_runtimes.models.agent_config import CurrentAgentConfiguration

from .chat_session_index import ChatSessionIndexEntry
from .chat_session_mixins.sub_sessions import ChatSubsessionMixin
from ...agent_runtimes.agent_memory_provider import AgentMemoryProvider
from agent_c.agent_runtimes.stream_adapters.base import EventStreamAdapter
from ...agent_runtimes.models.runtime_events.chat import CompletionStartedEvent
from ...interfaces.render_logic import RenderLogicInterface
from ...state_machines.models.toggle_machine import ToggleMachine
from ...state_machines.registry import StateMachineRegistry
from ...util.logging_utils import LoggingManager

if TYPE_CHECKING:
    from agent_c.chat.models.user import ChatUser
    from agent_c.tools.base_workspace import BaseWorkspace
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext



class ChatSession(UpdatableModel, ChatSubsessionMixin, AgentMemoryProvider, RenderLogicInterface):
    """
    Represents a session object with a unique identifier, metadata,
    and other attributes.

    Observable Events Emitted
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
    last_input_token_count: int = Field(0, description="The number of tokens in the last input")
    last_output_token_count: int = Field(0, description="The number of tokens in the last output")
    total_input_token_count: int = Field(0, description="The total number of input tokens in the session")
    total_output_token_count: int = Field(0, description="The total number of output tokens in the session")
    session_name: Optional[str] = Field(None, description="The name of the session, if any")
    deleted_at: Optional[datetime] = Field(None, description="Timestamp when the session was deleted")
    user_id: Optional[str] = Field("admin", description="The user ID associated with the session")
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Metadata associated with the session")
    messages: List[Dict[str, Any]] = Field(default_factory=list, description="List of messages in the session")
    agent_config: Optional[CurrentAgentConfiguration] = Field(None, description="Configuration for the agent associated with the session")
    __chat_user: Optional['ChatUser'] = None
    state_machine_templates: Dict[str, StateMachineTemplate] = Field(default_factory=dict, description="List of state machine templates associated with the session")
    machine_orchestrator: Optional[StateMachineOrchestrator] = Field(None, description="Orchestrator managing state machines for the session", exclude=True)
    machine_instances: Dict[str, Any] = Field(default_factory=dict, description="Instances of state machines in the session", exclude=True)
    _global_helper_list: List[str] = ["clone_prime_block",
                                      "collapsible",
                                      "collapsible_block",
                                      "expandable_block",
                                      'if_block',
                                      'if_block_else',
                                      'if_clone_block',
                                      'if_prime_block',
                                      'get_toggle_state',
                                      'unless_block',
                                      'toggle',
                                      "machine_if_else_block",
                                      "machine_state_block",
                                      'machine_states_is',
                                      "machine_when_block",
                                      "unless_machine_when_block",
                                      "get_machine_state",
                                      "when_block",
                                      "when",
                                      "set_toggle_open",
                                      "set_toggle_closed",
                                      "toggle_open",
                                      "toggle_closed",
                                      "toggle_switch",
                                      "if_not",
                                      "include_for_state",
                                      "include_for_toggle"]

    @property
    def current_context(self) -> 'InteractionContext':
        """
        Returns the current interaction context from the event stream.
        """
        return self._current_context

    @current_context.setter
    def current_context(self, context: 'InteractionContext') -> None:
        self._current_context = context

    @property
    def event_stream(self) -> Optional[EventStreamAdapter]:
        """
        Returns the event stream adapter from the current context.
        """
        if self.current_context is not None:
            return self.current_context.event_stream
        return None

    def info_dict(self):
        return {
            "session_id": self.session_id,
            "session_name": self.session_name,
            "tokens_in_context_window": self.context_window_size,
            "last_input_token_count": self.last_input_token_count,
            "last_output_token_count": self.last_output_token_count,
            "total_input_token_count": self.total_input_token_count,
            "total_output_token_count": self.total_output_token_count,
            "total_token_count": self.token_count,
            "user_id": self.user_id,
            "message_count": len(self.messages),
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "agent_key": self.agent_config.key if self.agent_config else None,
            "agent_name": self.agent_config.name if self.agent_config else None,
            "metadata": self.metadata,
        }

    def render(self, mode: Literal['md', 'line', 'overview'] = 'md') -> str:
        return f"{self:{mode}}"

    def to_md(self):
        return f"{self:md}"

    def __format__(self, format_spec):
        if format_spec == 'line':
            return f"Chat session `{self.session_id}`: \"{self.display_name}\" (User: {self.chat_user.user_name}, Messages: {len(self.messages)})"
        elif format_spec == 'md' or format_spec == 'overview':
            return f"### Chat session `{self.session_id}` information\n- **Session name**: \"{self.name_instruction}\"\n- **User**: {self.chat_user.user_name} ({self.chat_user.first_name} {self.chat_user.last_name})\n- **Messages**: {len(self.messages)}\n- **Created at**: {convert_timestamp(self.created_at)}\n- **Updated at**: {convert_timestamp(self.updated_at)}\n- **Current Time**: {platform_timestamp()}\n"
        else:
            return super().__format__(format_spec)

    def populate_render_variables(self, context: 'InteractionContext', data: Dict[str, Any]):
        data['chat_session_info'] = f"{self:line}"
        data['active_workspace'] = self.active_workspace.name if self.active_workspace else "None"

    async def on_interaction_ended(self, source, event: 'CompletionStartedEvent'):
        if event.session_id != self.session_id or self.is_subsession:
            return
        if self.context_window_size < 50000:
            severity = "info"
        elif self.context_window_size < 100000:
            severity = "warning"
        else:
            severity = "error"
        await self.current_context.send_system_message(f"Context tokens: **{self.context_window_size:,}** (*Input*: {self.last_input_token_count:,}, *Output*: {self.last_output_token_count:,}). Chat Session Total: **{self.token_count:,}**",
                                                       severity=severity)


    async def on_completion_ended(self, source, event: 'CompletionStartedEvent'):

        if not self.is_subsession:
            self.token_count += event.input_tokens + event.output_tokens
            self.total_input_token_count += event.input_tokens
            self.total_output_token_count += event.output_tokens

        if event.session_id != self.session_id:
            return

        self.last_input_token_count = event.input_tokens
        self.last_output_token_count = event.output_tokens
        self.context_window_size = event.input_tokens + event.output_tokens


    def extend_context(self, interaction_context: 'InteractionContext', globals: Dict[str, Any]) -> None:
        if 'sess' in globals:
            return  # Already extended
        self.current_context = interaction_context
        try:
            self.current_context.on('event:completion_ended:sent', self.on_completion_ended)
            self.current_context.on('event:interaction_ended:sent', self.on_interaction_ended)
        except Exception as e:
            LoggingManager(self.__class__.__name__).get_logger().exception(f"Error attaching event handlers to context: {e}", exc_info=e)

        ns = interaction_context.get_or_create_namespace("sess")
        for method in self._global_helper_list:
            if hasattr(self, method):
                func = getattr(self, method)
                ns_method_name = method
                setattr(ns, ns_method_name, func)
                globals[ns_method_name] = func

        globals['sess'] = ns


    @property
    def name_instruction(self) -> str:
        """
        Returns the session name if set, otherwise a directive string.
        """
        if self.session_name:
            return self.session_name

        return "ALERT! This session has no name!  Use `set_session_name` to set a name once you know the topic of the session."

    def model_post_init(self, __context: Any) -> None:
        super().model_post_init(__context)

    def activate(self, context: 'InteractionContext') -> None:
        self._current_context = context
        if self.machine_orchestrator is not None:
            return  # Already activated
        active_workspace_name = self.metadata.get('active_workspace')
        if self.agent_config is not None:
            for name, template in self.agent_config.state_machine_templates.items():
                if name not in self.state_machine_templates:
                    self.state_machine_templates[name] = template

            if active_workspace_name is None:
                active_workspace_name = self.agent_config.metadata.get("default_workspace")

        if active_workspace_name is not None:
            self.active_workspace = active_workspace_name

        self.machine_orchestrator = StateMachineOrchestrator(templates=self.state_machine_templates,
                                                             event_stream_owner=self)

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
    def session_class(self) -> Type['ChatSession']:
        """So that the subsession mixin can get the correct class type"""
        return ChatSession

    @property
    def machines(self) -> StateMachineOrchestrator:
        """
        Returns the state machine orchestrator for this session,
        creating one if it doesn't exist.
        """
        if self.machine_orchestrator is None:
            self.machine_orchestrator = StateMachineOrchestrator(templates=self.machine_templates, instances=self.machine_instances)

        return self.machine_orchestrator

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

    def on_machine_added(self, template: StateMachineTemplate, instance_name: Optional[str] = None) -> None:
        """
        Callback for when a state machine is added to the orchestrator by an external source.
        This ensures that we store it in our model collection
        """
        if instance_name is None:
            if isinstance(template, str):
                instance_name = template
            else:
                instance_name = template.name

        if instance_name in self.state_machine_templates and instance_name in self.machine_orchestrator.machines:
            return

        if isinstance(template, str):
            instance = StateMachineRegistry.create(instance_name)
            template = instance.template
        else:
            instance = StateMachineRegistry.create(instance_name, template)


        if instance_name not in self.state_machines:
            self.state_machines[instance_name] = template.template

        if instance_name not in self.machine_orchestrator.machines:
            self.machine_orchestrator.add_machine(instance_name, instance)

        self.trigger("state_machine_added", instance_name, template, self.machine_orchestrator.machines[instance_name])

    def get_toggle_state(self, name: str, default: Optional[Union[Literal['open', 'closed'], bool]] = 'closed') -> str:
        """
        Get the current state of a toggle machine, creating it if it doesn't exist.

        Args:
            name: Name of the toggle (will create toggle_{name}_machine)
            default: Initial state if machine doesn't exist

        Returns:
            Current state ('open' or 'closed')
        """
        machine_name = f"toggle_{name}_machine"

        # Check if machine already exists
        if self.machines.has_machine(machine_name):
            machine_instance = self.machines.get_machine(machine_name)
            return machine_instance.state

        if not default:
            return "No such machine, and no default state provided to create."

        if isinstance(default, bool):
            default: Literal['open', 'closed'] = 'open' if default else 'closed'

        # Create new toggle machine
        toggle_machine = ToggleMachine(name=machine_name, default_state=default)

        # Add to state machines dict (for persistence)
        self.state_machine_templates[machine_name] = toggle_machine

        # Add to orchestrator (for runtime)
        machine_instance = self.machines.add_machine(machine_name, toggle_machine)

        return machine_instance.state

    def get_machine_state(self, name: str) -> str:
        """
        Get the current state of a machine by its name.

        Args:
            name: Name of the machine (without toggle_ prefix and _machine suffix)

        Returns:
            Current state ('open' or 'closed') of the toggle machine
        """
        machine_name = f"toggle_{name}_machine"

        if not self.machines.has_machine(machine_name):
            raise ValueError(f"Machine '{machine_name}' does not exist.")

        machine_instance = self.machines.get_machine(machine_name)
        return machine_instance.state
