import threading
from copy import copy

from agent_c.agent_runtimes.stream_adapters.base import EventStreamAdapter
from agent_c.agent_runtimes.stream_adapters.interaction import InteractionStreamAdapter
from agent_c.serializers.yaml import YAMLStringSerializer
from agent_c.tools import ToolCache
from agent_c.util.logging_utils import LoggingManager
from agent_c.util.slugs import  MnemonicSlugs
from pydantic import Field, model_validator
from typing import Optional, Dict, Any, Callable, Awaitable, TYPE_CHECKING, Union, Literal, MutableMapping
from agent_c.agent_runtimes.models.runtime_events import BaseEvent, RenderMediaEvent
from agent_c.agent_runtimes.runtimes.runtime_factory import RuntimeFactoryUserAdapter, RuntimeFactory
from agent_c.interfaces.agent_runtime import AbstractAgentRuntime
from agent_c.interfaces.chat_session import AbstractChatSession
from agent_c.interfaces.chat_session_manager import AbstractChatSessionManager
from agent_c.interfaces.chat_user import AbstractChatUser
from agent_c.interfaces.interaction_context import AbstractInteractionContext, _Namespace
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
                 event_stream: EventStreamAdapter = None,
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

        self.event_stream = InteractionStreamAdapter(self, event_stream)

        self.chat_session: 'ChatSession' = chat_session
        self.chat_user: 'ChatUser' = chat_user
        self.runtime_callback = event_stream.forward_event,
        self.client_wants_cancel = client_wants_cancel
        self.parent_context = parent_context
        self.tool_providers = tool_providers
        self.block_loader = block_loader
        self.tool_cache = ToolCache()
        self.runtime_role = runtime_role
        self.notifier = notifier
        self.starting_data: Dict[str, Any] = {}
        self.logger = LoggingManager(self.__class__.__name__).get_logger()
        if env_provider is None:
            if hasattr(chat_user, 'get_env'):
                env_provider = chat_user

        self.env_provider = env_provider
        self.chat_session_manager = chat_session_manager
        self.runtime_factory = self.chat_user.runtime_factory
        self.tool_collection.refresh_tools()
        self.apply_render_helpers(self.starting_data)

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
        self.chat_session.populate_render_variables(self, data)
        for source in self.tool_collection.tool_source_instance_list:
            try:
                source.populate_render_variables(context, data)
            except Exception as e:
                self.logger.exception(f"Error populating render variables from tool source {source.name}: {e}", exc_info=e)

    def apply_render_helpers(self, data: Optional[Dict[str, Any]] = None):
        self.chat_session.extend_context(self, data)
        for source in self.tool_collection.tool_source_instance_list:
            try:
                source.extend_context(self, data)
            except Exception as e:
                self.logger.exception(f"Error extending context from tool source {source.name}: {e}", exc_info=e)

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
        if self._event_opts is None or self._event_opts['interaction_id'] != self.interaction_id:
            if self.parent_context:
                parent_session_id = self.parent_context.chat_session.session_id
            else:
                parent_session_id = self.chat_session.user_session_id

            self._event_opts = { 'session_id': self.chat_session.session_id,
                                 'role': self.runtime_role,
                                 'user_session_id': self.chat_session.user_session_id,
                                 'parent_session_id': parent_session_id,
                                 'context': self,
                                 'interaction_id': self.interaction_id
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
        self.apply_render_helpers()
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

        self.tool_collection.refresh_tools()

        if data is None:
            data = copy(self.starting_data)
            data.update(self.chat_user.metadata)
            data.update(self.current_agent.metadata)
            data.update(self.chat_session.metadata)

        self.apply_render_helpers(data)

        self.agent_runtime = self.chat_user.runtime_factory.runtime_for_agent(self.current_agent)
        prompt = await self.render_system_prompt(data, render_stats=render_stats)

        pop_list = [ key for key, value in data.items() if key.startswith('blocks/') or callable(value) or isinstance(value, _Namespace)]
        for key in pop_list:
            data.pop(key, None)

        data.pop('rendered_agent_instructions', None)

        data['context'] = self.dict()
        data['tokens_in_prompt'] = self.agent_runtime.count_tokens(prompt)
        try:
            content = YAMLStringSerializer.serialize(data)
        except Exception as e:
            content = f"Error generating render variables: {e.__class__}:  {e}"
            self.logger.exception("Error serializing render variables for preview.", exc_info=e)

        stats = render_stats.dict()
        stat_content = YAMLStringSerializer.serialize(stats)
        footer = f"\n<details>\n<summary>Click to expand - Render information</summary>\n\n## Render Variables\n```yaml\n{content}\n```\n\n## Render Stats\n```yaml\n{stat_content}\n```\n\n</details>\n"
        markdown_text = f"{prompt}\n\n---\n\n{footer}"
        await self.render_media_markdown(markdown_text=markdown_text)
        return prompt
        
    
    async def render_system_prompt(self,
                                   data: Optional[Dict[str, Any]] = None,
                                   replace_missing_with: str = "",
                                   render_stats: Optional[RenderStats] = None) -> str:

        self.tool_collection.refresh_tools()

        if data is None:
            data = copy(self.starting_data)

            data.update(self.chat_user.metadata)
            data.update(self.current_agent.metadata)
            data.update(self.chat_session.metadata)

        self.apply_render_helpers(data)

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


    async def send_event(self, event: Union[BaseEvent, str, MutableMapping[str, Any]], **kwargs):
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

                await self.send_event(event, **self.event_opts, **kwargs)
                return

            await self.event_stream.send_event(event, **kwargs)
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

    @property
    def is_clone_session(self) -> bool:
        """
        Returns True if the interaction context is a clone of another context.
        """
        return self.chat_session.is_clone_session

    @property
    def is_subsession(self) -> bool:
        """
        Returns True if the interaction context is a subsession of another context.
        """
        return self.chat_session.is_subsession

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