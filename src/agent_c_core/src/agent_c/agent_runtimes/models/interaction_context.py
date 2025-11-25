import threading
from copy import copy
from types import MethodType

from agent_c.interfaces import StringOrTemplate
from agent_c.serializers.yaml import YAMLStringSerializer
from agent_c.tools import ToolCache
from agent_c.util.logging_utils import LoggingManager
from agent_c.util.registries.event import EventRegistry
from agent_c.util.slugs import  MnemonicSlugs
from agent_c.util.user_notifier import UserNotifier
from pydantic import Field, model_validator
from typing import Optional, Dict, Any, Callable, Awaitable, TYPE_CHECKING, Union, List, Literal, MutableMapping
from agent_c.agent_runtimes.models.runtime_events import BaseEvent, RenderMediaEvent, SystemMessageEvent
from agent_c.agent_runtimes.runtimes.runtime_factory import RuntimeFactoryUserAdapter, RuntimeFactory
from agent_c.interfaces.agent_configuration import AbstractAgentConfiguration
from agent_c.interfaces.agent_runtime import AbstractAgentRuntime
from agent_c.interfaces.chat_session import AbstractChatSession
from agent_c.interfaces.chat_session_manager import AbstractChatSessionManager
from agent_c.interfaces.chat_user import AbstractChatUser
from agent_c.interfaces.interaction_context import AbstractInteractionContext
from agent_c.interfaces.tool_cache import AbstractToolCache
from agent_c.interfaces.tools import ToolProviderDict
from agent_c.interfaces.user_notifier import AbstractUserNotifier
from agent_c.interfaces.input.interaction_inputs import InteractionInputs
from agent_c.prompt_rendering import PromptBuilder, RenderStats
from agent_c.interfaces.render_variable_provider import RenderVariableProvider
from agent_c.tools.collection import ToolCollection
from agent_c.util.string import platform_timestamp
from agent_c.interfaces.env_provider import AbstractEnvProvider
from agent_c.util.has_proxy import HasProxy
from agent_c.interfaces.block_loader import AbstractBlockLoader

if TYPE_CHECKING:
    from agent_c.chat.models import ChatSession, ChatUser
    from agent_c.state_machines.orchestrator import StateMachineOrchestrator
    from agent_c.agent_runtimes.models.agent_config import CurrentAgentConfiguration

class InteractionContext(AbstractInteractionContext, RenderVariableProvider):
    """
    Represents the context of an interaction with an agent.
    """
    interaction_id: str                 # The ID of the interaction, used to identify the interaction in the system. Will be generated if not provided
    chat_session: 'ChatSession'         # The chat session that this interaction is part of. This is used to group interactions together.
    chat_user: 'ChatUser'         # The user associated with the interaction.
    inputs: InteractionInputs           # The inputs for the interaction.
    agent_runtime: AbstractAgentRuntime # The agent runtime to use for the interaction
    tool_providers: Optional[ToolProviderDict]               # tool providers available for the interaction.
    client_wants_cancel: threading.Event                     # An event that is set when the client wants to cancel the interaction. this is used to signal the agent to stop processing.
    parent_runtime_callback: Callable[[BaseEvent], Awaitable[None]] # The callback to use for sending events back to the client.
    parent_context: Optional['InteractionContext']           # The parent context of this interaction. This is used to link interactions together in a hierarchy.")
    runtime_role: str = "assistant"                          # The role the runtime should used for events in the interaction.

    block_loader: AbstractBlockLoader = Field(..., description="The block loader to use for loading instruction blocks.")
    notifier: AbstractUserNotifier = Field(..., description="The notifier to use for sending messages to the user.")
    env_provider: AbstractEnvProvider = Field(..., description="The environment provider to use for loading environment variables.")
    tool_cache: AbstractToolCache = Field(..., description="The cache for tools to use for storing data.")
    chat_session_manager: AbstractChatSessionManager = Field(..., description="The chat session manager to use for managing chat sessions.")

    _tool_collection: Optional[ToolCollection] = None
    _prompt_builder: Optional[PromptBuilder] = None
    _prompt_vars: Optional[Dict[str, Any]] = None
    _event_opts: Optional[Dict[str, Any]] = None
    _has_proxy: Optional[HasProxy] = None
    _has_tool_proxy: Optional[HasProxy] = None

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
                                      "unless_machine_when_block"]

    def dict(self ) -> Dict[str, Any]:
        data = {'chat_user': self.chat_user.model_dump(mode='json'),
                'chat_session': self.chat_session.info_dict(),
                'agent_runtime': self.agent_runtime.vendor if self.agent_runtime else None,
                'tool_sources': [src.name for src in self.tool_collection.tool_source_instance_list],
                'tools': [tool.name for tool in self.tool_collection.tool_list]}
        return data


    def __init__(self,
                 chat_user: 'ChatUser',
                 chat_session: 'ChatSession',
                 client_wants_cancel: threading.Event,
                 parent_context: Optional['InteractionContext'] = None,
                 tool_providers: Optional[ToolProviderDict] = None,
                 block_loader: Optional[AbstractBlockLoader] = None,
                 notifier: Optional[AbstractUserNotifier] = None,
                 env_provider: Optional[AbstractEnvProvider] = None,
                 chat_session_manager: Optional[AbstractChatSessionManager] = None,
                 runtime_callback: Optional[Callable[[BaseEvent], Awaitable[None]]] = None,
                 runtime_role: str = "assistant",
                 *args,
                 **kwargs):
        super().__init__(chat_user=chat_user,
                         chat_session=chat_session,
                         client_wants_cancel=client_wants_cancel,
                         parent_context=parent_context,
                         tool_providers=tool_providers,
                         block_loader=block_loader,
                         notifier=notifier,
                         env_provider=env_provider,
                         chat_session_manager=chat_session_manager,
                         *args, **kwargs)
        self.chat_session: 'ChatSession' = chat_session
        self.chat_user: 'ChatUser' = chat_user
        self.runtime_callback = runtime_callback,
        self.client_wants_cancel = client_wants_cancel
        self.parent_context = parent_context
        self.tool_providers = tool_providers
        self.block_loader = block_loader
        self.tool_cache = ToolCache()
        self.runtime_role = runtime_role
        self.notifier = notifier
        self.logger = LoggingManager(self.__class__.__name__).get_logger()
        if env_provider is None:
            if hasattr(chat_user, 'get_env'):
                env_provider = chat_user

        self.env_provider = env_provider
        self.chat_session_manager = chat_session_manager
        self.parent_runtime_callback = runtime_callback
        self.runtime_factory = self.chat_user.runtime_factory

    @property
    def current_agent(self) -> 'CurrentAgentConfiguration':
        return self.chat_session.agent_config

    async def set_chat_session_name(self, session_name: str, session_id: str = None) -> None:
        """
        Sets the name of the chat session.
        """
        self.chat_session.session_name = session_name
        await self.notifier.set_chat_session_name(session_name, session_id or self.chat_session.session_id)

    def populate_render_variables(self, context: 'InteractionContext', data: Dict[str, Any]):
        for helper in self.__class__._global_helper_list:
            data[helper] = getattr(self, helper)

        self.chat_session.populate_render_variables(self, data)
        for source in self.tool_collection.tool_source_instance_list:
            source.populate_render_variables(context, data)

    def apply_tool_helpers(self):
        for source in self.tool_collection.tool_source_instance_list:
            source.extend_context(self)

    async def run_interaction(self, inputs: InteractionInputs, runtime_factory: Optional[Union[RuntimeFactoryUserAdapter, RuntimeFactory]] = None) -> None:
        """
        Runs the interaction by invoking the agent runtime's run_interaction method.
        """
        self.inputs = inputs
        self.interaction_id = f"{self.chat_session.session_id}:{MnemonicSlugs.generate_slug(2)}"
        if runtime_factory is None:
            runtime_factory = self.runtime_factory

        self.agent_runtime = runtime_factory.runtime_for_agent(self.current_agent)

        await self.agent_runtime.chat(self)

        self.chat_session.agent_config.tool_source_names = [instance.name for instance in self.tool_collection.tool_source_instance_list]
        self.chat_session.agent_config.tool_names = [tool.name for tool in self.tool_collection.tool_list]
        self.chat_session.touch()

    @property
    def machines(self) -> 'StateMachineOrchestrator':
        return self.chat_session.machines

    @property
    def state_machine_count(self) -> int:
        return self.machines.machine_count()

    @property
    def timestamp(self) -> str:
        return platform_timestamp()

    @property
    def event_opts(self) -> Dict[str, Any]:
        if self._event_opts is  None:
            if self.parent_context:
                parent_session_id = self.parent_context.chat_session.session_id
            else:
                parent_session_id = self.chat_session.user_session_id
            self._event_opts = { 'session_id': self.chat_session.session_id,
                                 'role': self.runtime_role,
                                 'user_session_id': self.chat_session.user_session_id,
                                 'parent_session_id': parent_session_id
                                }

        return self._event_opts

    @property
    def prompt_builder(self) -> PromptBuilder:
        """
        Returns the prompt builder for the interaction.
        """
        if self._prompt_builder is None:
            self._prompt_builder = PromptBuilder(self.notifier, self.block_loader)

        return self._prompt_builder

    async def show_render_variables(self):
        self.tool_collection.refresh_tools()
        self.apply_tool_helpers()
        self.interaction_id = f"{self.chat_session.session_id}:{MnemonicSlugs.generate_slug(2)}"
        self.agent_runtime = self.runtime_factory.runtime_for_agent(self.current_agent)
        data = {'context': self.dict(), "timestamp": platform_timestamp()}
        try:
            self.populate_render_variables(self, data)
            yaml_str = YAMLStringSerializer.serialize(data)
        except Exception as e:
            yaml_str = f"Error generating render variables: {e.__class__}:  {e}"

        await self.render_media_markdown(markdown_text=f"# Current Render Variables\n```yaml\n{yaml_str}\n```\n",
                                         sent_by_class=self.__class__.__name__)
    
    async def preview_system_prompt(self,
                                    data: Optional[MutableMapping[str, Any]] = None,
                                    render_stats: Optional[RenderStats] = None) -> str:
        if render_stats is None:
            render_stats = RenderStats()

        if data is None:
            data: Dict[str, any] = {}

        self.agent_runtime = self.chat_user.runtime_factory.runtime_for_agent(self.current_agent)
        prompt = await self.render_system_prompt(data, render_stats=render_stats)

        pop_list = [ key for key, value in data.items() if key.startswith('blocks/')]
        for key in pop_list:
            data.pop(key, None)

        for key in self.__class__._global_helper_list:
            data.pop(key, None)

        data.pop('rendered_agent_instructions', None)

        data['context'] = self.dict()
        data['tokens_in_prompt'] = self.agent_runtime.count_tokens(prompt)
        try:
            content = YAMLStringSerializer.serialize(data)
        except Exception as e:
            content = f"Error generating render variables: {e.__class__}:  {e}"
        stat_content = YAMLStringSerializer.serialize(render_stats.dict())
        footer = f"\n<details>\n<summary>Click to expand - Render information</summary>\n\n## Render Variables\n```yaml\n{content}\n```\n\n## Render Stats\n```yaml\n{stat_content}\n```\n\n</details>\n"
        markdown_text = f"{prompt}\n\n---\n\n{footer}"
        await self.render_media_markdown(markdown_text=markdown_text)
        return prompt
        
    
    async def render_system_prompt(self,
                                   data: Optional[Dict[str, Any]] = None,
                                   replace_missing_with: str = "",
                                   render_stats: Optional[RenderStats] = None) -> str:

        self.tool_collection.refresh_tools()
        self.apply_tool_helpers()

        if data is None:
            data: Dict[str, any] = copy(self.chat_user.metadata)
            data.update(copy(self.current_agent.metadata))
            data.update(copy(self.chat_session.metadata))

        return await self.prompt_builder.render_system_prompt(context=self,
                                                              data=data,
                                                              replace_missing_with=replace_missing_with,
                                                              render_stats=render_stats)

    async def update_session_system_message(self, role: str = "system"):
        prompt = await self.render_system_prompt()
        if len(self.chat_session.messages) > 0:
            self.chat_session.messages[0]["content"] = prompt
        else:
            self.chat_session.messages.append({"role": role, "content": prompt})

        return prompt

    @property
    def tool_collection(self) -> ToolCollection:
        """
        Returns the tool collection for the interaction.
        """
        if self._tool_collection is None:
            self._tool_collection = ToolCollection(
                tool_source_list=self.chat_session.agent_config.tool_source_names,
                tool_name_list=self.chat_session.agent_config.tool_names,
                tool_providers=self.tool_providers,
                user=self.chat_user,
                tool_filter_fn=self.chat_session.agent_config.tool_name_filter
            )

        return self._tool_collection

    @model_validator(mode='before')
    @classmethod
    def validate_interaction_id(cls, values):
        """
        Ensure the interaction_id is set to a unique value based on the chat session ID.
        """
        if 'interaction_id' not in values or not values['interaction_id']:
            values['interaction_id'] = f"{values['chat_session'].session_id}:{MnemonicSlugs.generate_slug(2)}"

        return values

    async def render_media_markdown(self, markdown_text: str, sent_by_class: Optional[str] = None, sent_by_function: Optional[str] = None,
                                    file_name: Optional[str] = None, foreign_content: bool = False) -> None:
        """
        Raises a render media even to render markdown text.
        """
        await self.render_media(sent_by_class=sent_by_class, sent_by_function=sent_by_function, content_type="text/markdown", content=markdown_text, foreign_content=foreign_content, file_name=file_name)

    async def render_media(self,  content_type: str, name: Optional[str] = None,
                                  url: Optional[str] = None, content: Optional[str] = None, content_bytes: Optional[bytes] = None,
                                  sent_by_class: Optional[str] = None, sent_by_function: Optional[str] = None, file_name: Optional[str] = None,
                                  foreign_content: bool = False) -> None:
        """
        Raises a render media event. Either content, content_bytes, or url must be provided.
        Will encode content_bytes to base64 if provided.

        Args:
            context (InteractionContext): The interaction context.
            content_type (str): The content type of the media.
            name (Optional[str]): The name of the media.
            url (Optional[str]): The URL of the media.
            content (Optional[str]): The content of the media as a base64 string.
            content_bytes (Optional[bytes]): The content of the media as raw bytes.
            sent_by_class (Optional[str]): The class name sending the event.
            sent_by_function (Optional[str]): The function name sending the event.
            file_name (Optional[str]): The file name of the media.
            foreign_content (bool): Whether the content is foreign.
        """

        if content is None and content_bytes is None and url is None:
            raise ValueError("Either content, content_bytes, or url must be provided for RenderMediaEvent.")

        if content is None and content_bytes is not None:
            import base64
            content = base64.b64encode(content_bytes).decode('utf-8')
            content_bytes = None  # Clear content_bytes to avoid duplication


        render_media_event = RenderMediaEvent(content_type=content_type,
                                              name=name,
                                              url=url,
                                              content=content,
                                              content_bytes=content_bytes,
                                              sent_by_class=sent_by_class or self.__class__.__name__,
                                              sent_by_function=sent_by_function,
                                              foreign_content=foreign_content,
                                              **self.event_opts)

        await self.send_event(render_media_event)


    async def send_event(self, event: Union[BaseEvent, str], **kwargs) -> None:
        """
        Sends a generic event through the runtime callback.

        Args:
            event (Union[BaseEvent, str]): The event to be sent.
        """
        try:

            if isinstance(event, str):
                for field in self.event_opts.keys():
                    if field in kwargs:
                        kwargs.pop(field)

                event = EventRegistry.create_event(event, **self.event_opts, **kwargs)

            await self.parent_runtime_callback(event)
        except Exception as e:
            self.logger.exception(f"Error sending event {event}: {e}")


    async def send_tool_error(self, tool_name: str, error: str, role: Optional[str] = None) -> None:
        """Report a tool error to the client"""
        await self.send_event("system_message",
                              message=f"# Error using tool '{tool_name}':\n```{error}```",
                              severity="error",
                              role=role)

    async def send_tool_warning(self, tool_name: str, error: str, role: Optional[str] = None) -> None:
        """Report a tool error to the client"""
        await self.send_event("system_message",
                              message=f"# Error using tool '{tool_name}':\n\n```{error}```",
                              severity="warning",
                              role=role)

    async def send_system_message(self,
                                  message: str,
                                  severity: str = "info",
                                  content: Optional[str] = None,
                                  role: Optional[str] = None) -> None:
        """Send a system message to the client"""
        await self.send_event("system_message",
                              message=message,
                              content=content,
                              severity=severity,
                              role=role)

    def machine_state_block(self, machine_name: str, prefix: Optional[str], suffix: Optional[str]) -> str:
        """
        Returns an instruction block to be rendered  based on the current state of a state machine.
        """
        machine = self.machines.get_machine(machine_name)
        if machine is None:
            return f"@@`INVALID_MACHINE {machine_name} @@"

        state_name = machine.state
        block_path = f"blocks/{prefix or ''}{state_name}{suffix or ''}"
        return block_path

    def machine_when_block(self, machine_name: str, state_name: str, block_path: str) -> str:
        """
        Conditionally include a block. if the machine is in the given state.

        Returns a new template placeholder like '{{ blocks/... }}'
        so your render loop will pick it up on the next pass.
        """
        machine = self.machines.get_machine(machine_name)
        if machine is None:
            return f"@@`INVALID_MACHINE {machine_name} @@"

        return self.if_block(machine.state == state_name, block_path)

    def unless_machine_when_block(self, machine_name: str, state_name: str, block_path: str) -> str:
        """
        Conditionally include a block. if the machine is NOT in the given state.

        Returns a new template placeholder like '{{ blocks/... }}'
        so your render loop will pick it up on the next pass.
        """
        machine = self.machines.get_machine(machine_name)
        if machine is None:
            return f"@@`INVALID_MACHINE {machine_name} @@"

        return self.unless_block(machine.state == state_name, block_path)

    def machine_if_else_block(self, machine_name: str, state_name: str, if_block_path: str, else_block_path: str) -> str:
        """
        Conditionally include one of two blocks based on the state of a machine.

        Returns a new template placeholder like '{{ blocks/... }}'
        so your render loop will pick it up on the next pass.
        """
        machine = self.machines.get_machine(machine_name)
        if machine is None:
            return f"@@`INVALID_MACHINE {machine_name} @@"

        return self.if_block_else(machine.state == state_name, if_block_path, else_block_path)

    def if_clone_block(self, block_path: str) -> str:
        """
        Conditionally include a block. if this is a clone sesion

        Returns a new template placeholder like '{{ blocks/... }}'
        so your render loop will pick it up on the next pass.
        """
        return self.if_block(self.chat_session.is_clone_session, block_path)

    def if_prime_block(self, block_path: str) -> str:
        """
        Conditionally include a block. if this is a clone sesion

        Returns a new template placeholder like '{{ blocks/... }}'
        so your render loop will pick it up on the next pass.
        """
        return self.unless_block(self.chat_session.is_clone_session, block_path)

    def clone_prime_block(self, prefix: str) -> str:
        """
        Returns a block path based on whether this is a clone or prime session.
        """
        if self.chat_session.is_clone_session:
            return f"{prefix}_clone"
        else:
            return f"{prefix}_prime"

    def clone(self, as_child: bool = False, chat_user: Optional[ AbstractChatUser]=None,
                    chat_session: Optional[AbstractChatSession] = None, client_wants_cancel: Optional[threading.Event] = None,
                    parent_context: Optional[AbstractInteractionContext] = None,
                    tool_providers: Optional[ToolProviderDict] = None, block_loader: Optional[AbstractBlockLoader] = None,
                    notifier: Optional[AbstractUserNotifier] = None, env_provider: Optional[AbstractEnvProvider] = None,
                    chat_session_manager: Optional[AbstractChatSessionManager]= None,
                    runtime_callback: Optional[Callable[[BaseEvent], Awaitable[None]]] = None) -> 'InteractionContext':
        """
        Creates a clone of the current interaction context.
        """
        if parent_context is None:
            parent_context = self if as_child else self.parent_context

        if chat_user is None:
            chat_user = self.chat_user

        return InteractionContext(
            chat_user=chat_user,
            chat_session= chat_session or self.chat_session,
            client_wants_cancel=client_wants_cancel or self.client_wants_cancel,
            parent_context= parent_context,
            tool_providers= tool_providers or self.tool_providers,
            block_loader = block_loader or self.block_loader,
            notifier = notifier or self.notifier,
            env_provider = env_provider or chat_user,
            chat_session_manager = chat_session_manager or self.chat_session_manager,
            runtime_callback = runtime_callback or self.send_event
        )

    def get_toggle_state(self, name: str, default: Union[Literal['open', 'closed'], bool] = 'closed') -> str:
        return self.chat_session.get_toggle_state(name, default=default)

    @staticmethod
    def _normalize_block_name(block_name: str) -> str:
        if not block_name.startswith("blocks/"):
            block_name = f"blocks/{block_name.removeprefix('/')}"
        return block_name

    def toggle(self, name: str, default: Union[Literal['open', 'closed'], bool] = 'closed') -> bool:
        """
        Helper function for managing toggle state machines.

        Creates a toggle state machine on first use and returns its current state.
        Subsequent calls return the current state of the existing machine.

        Usage in templates:
            {% if toggle('debug_info', default='closed') %}
                <debug information here>
            {% endif %}

            {% if toggle('feature_x') %}
                <feature content>
            {% endif %}

        Args:
            name: Name of the toggle (will create toggle_{name}_machine)
            default: Initial state if machine doesn't exist ('open' or 'closed')

        Returns:
            Current state of the toggle machine ('open' or 'closed')
        """

        return self.get_toggle_state(name, default) == 'open'

    def machine_states_is(self, name: str, state_name: str) -> bool:
        """
        Jinja helper function to check if a machine is in a specific state.
        """

        return self.get_machine_state(name) == state_name

    def toggle_open(self, name: str, close_after: int = 0) -> None:
        """
        Helper to explicitly open a toggle.

        Usage:
            {{ toggle_open('debug_info') }}
        """

        self.set_toggle_open(name, close_after)

    def toggle_close(self, name: str) -> None:
        """
        Helper to explicitly close a toggle.

        Usage:
            {{ toggle_close('debug_info') }}
        """

        self.set_toggle_closed(name)

    def toggle_switch(self, name: str) -> str:
        """
        Helper to toggle the state and return the new state.

        Usage:
            {{ toggle_switch('debug_info') }}

        Returns:
            New state after toggling ('open' or 'closed')
        """

        return self.chat_session.toggle(name)

    def include_for_state(self, machine_name: str, state_blocks: Dict[str, str], fallback: Optional[str] = None) -> str:
        """
        Include a block based on the current state of a machine.

        This helper looks up the current state of the specified machine and includes
        the corresponding block from the state_blocks mapping.

        Usage in templates:
            {{ include_for_state('user_auth_machine', {
                'logged_in': 'prompts/authenticated_user',
                'guest': 'prompts/guest_user',
                'admin': 'prompts/admin_user',
                'default': 'prompts/fallback_user'
            }) }}

            {{ include_for_state('debug_level_machine', {
                'verbose': 'debug/verbose_context',
                'normal': 'debug/standard_context',
                'minimal': 'debug/minimal_context'
            }, fallback='debug/no_debug') }}

        Args:
            self: Jinja context (automatically passed)
            machine_name: Name of the state machine to check
            state_blocks: Dictionary mapping state names to block names
            fallback: Optional fallback block if state not found in mapping

        Returns:
            block expression for the current state, or empty string if no match
        """

        # Get the current state of the machine
        if not self.machines.has_machine(machine_name):
            # Machine doesn't exist
            if fallback:
                return f"{{ {self._normalize_block_name(fallback)} }}"
            elif 'default' in state_blocks:
                default = state_blocks['default']
                return f"{{ {self._normalize_block_name(default)} }}"

            return ""

        machine_instance = self.machines.get_machine(machine_name)
        current_state = machine_instance.current_state

        # Look up block for current state
        block_name = None

        # First try exact state match
        if current_state in state_blocks:
            block_name = state_blocks[current_state]
        # Then try fallback parameter
        elif fallback:
            block_name = fallback
        # Finally try 'default' key in mapping
        elif 'default' in state_blocks:
            block_name = state_blocks['default']

        # Render the block if we found one
        if block_name:
            return f"{{ {self._normalize_block_name(block_name)} }}"

        return ""

    def include_for_toggle(self, toggle_name: str, open_block: str, closed_block: Optional[str] = None) -> str:
        """
        Convenience helper for including blocks based on toggle state.

        Usage in templates:
            {{ include_for_toggle('blocks/debug_info', 'blocks/debug/verbose_context') }}

            {{ include_for_toggle('feature_x',
                                 open_block='features/feature_x_enabled',
                                 closed_block='features/feature_x_disabled') }}

        Args:
            toggle_name: Name of the toggle (without toggle_ prefix or _machine suffix)
            open_block: Block to include when toggle is 'open'
            closed_block: Optional block to include when toggle is 'closed'

        Returns:
            Rendered template content based on toggle state
        """
        machine_name = f"toggle_{toggle_name}_machine"

        # Build state mapping
        state_templates = {'open': open_block}
        if closed_block:
            state_templates['closed'] = closed_block

        return self.include_for_state(machine_name, state_templates)

    def switch_on_state(self, machine_name: str, **state_templates) -> str:
        """
        Alternative syntax for state-based template inclusion using keyword arguments.

        Usage in templates:
            {{ switch_on_state('user_role_machine',
                              admin='prompts/admin_context',
                              user='prompts/user_context',
                              guest='prompts/guest_context',
                              default='prompts/fallback') }}

        Args:
            self: Jinja context (automatically passed)
            machine_name: Name of the state machine to check
            **state_templates: Keyword arguments mapping state names to template names

        Returns:
            Rendered template content for the current state
        """
        return self.include_for_state(machine_name, state_templates)

    def collapsible(self,
                    toggle_name: str,
                    content: str,
                    message: str = "Additional information available",
                    start_state: str = "closed") -> str:
        """
        Create collapsible content that shows/hides based on a toggle with user instructions.

        When toggle is open: Shows full content + instruction to hide
        When toggle is closed: Shows brief message + instruction to show

        Usage in templates:
            {{ collapsible('debug_info',
                          '<detailed debug context here>',
                          'Debug information available') }}

            {{ collapsible('verbose_mode',
                          'debug/verbose_context',
                          'Verbose logging details available') }}

        Args:
            self: Jinja context (automatically passed)
            toggle_name: Name of the toggle to control visibility
            content: Full content to show when toggle is open
            message: Brief message to show when toggle is closed
            start_state: Initial state of the toggle ('open' or 'closed')

        Returns:
            Either full content with hide instruction, or brief message with show instruction
        """

        current_state = self.get_toggle_state(toggle_name, start_state)

        if current_state == 'open':
            # Show content + hide instruction
            return f"{content}\n\n*Use `toggle({toggle_name})` to hide this info and save context space.\n\n---\n"
        else:
            # Show brief message + show instruction
            return f"{message} - *Use `toggle({toggle_name})` to display.\n\n---\n"

    def collapsible_block(self,
                            toggle_name: str,
                            block_key: str,
                            collapsed_message: str = "Additional info available",
                            start_state: Union[bool, Literal["open", "closed"]] = "open") -> str:
        """
        Create collapsible template section that shows/hides based on a toggle.

        When toggle is open: Renders template + instruction to hide
        When toggle is closed: Shows brief message + instruction to show

        Usage in templates:
            {{ collapsible_block('debug_info',
                                 'blocks/debug/verbose_context',
                                 'Debug information available') }}

        Args:
            self: Jinja context (automatically passed)
            toggle_name: Name of the toggle to control visibility
            block_key: Block to render when toggle is open
            collapsed_message: Brief message to show when toggle is closed
            start_state: Initial state of the toggle ('open' or 'closed')

        Returns:
            Either rendered template with hide instruction, or brief message with show instruction
        """

        current_state = self.get_toggle_state(toggle_name, start_state)

        if current_state == 'open':
            return f"{{{{ {block_key} }}}}\n\n*Use `toggle({toggle_name})` to hide this info and save context space.\n\n---\n"
        else:
            # Show brief message + show instruction
            return f"{collapsed_message} - *Use `toggle({toggle_name})` to display.\n\n---\n"

    def expandable_block(self,
                         toggle_name: str,
                         block_key: str,
                         collapsed_message: str = "Additional info available") -> str:
        """
        Create an expandable  template section based on a toggle.

        Usage in templates:
            {{ expandable_block('advanced_options',
                                'settings/advanced_options',
                                'Advanced options available') }}
        Args:
            toggle_name: Name of the toggle to control visibility
            block_key: Block to render when toggle is open
            collapsed_message: Brief message to show when toggle is closed
        Returns:
            Either rendered template with hide instruction, or brief message with show instruction
        """

        return self.collapsible_block(toggle_name, block_key, collapsed_message, start_state='closed')
