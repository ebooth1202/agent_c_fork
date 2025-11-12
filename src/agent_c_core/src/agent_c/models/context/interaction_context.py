import os
import threading

from pydantic import Field, model_validator
from typing import List, Optional, Dict, Any, Callable, Awaitable, TYPE_CHECKING, Union
from agent_c.agent_runtimes.models.runtime_events import BaseEvent, RenderMediaEvent
from agent_c.models.context.base import BaseContext
from agent_c.interfaces.input.interaction_inputs import InteractionInputs
from agent_c.util.slugs import  MnemonicSlugs
from agent_c.prompt_rendering import PromptBuilder
from agent_c.interfaces.render_variable_provider import RenderVariableProvider
from agent_c.tools import ToolCollection, ToolCache
from agent_c.prompt_rendering.prompt_section import PromptSection
from agent_c.util.string import platform_timestamp
from agent_c.interfaces.env_provider import AbstractEnvProvider
from agent_c.util.nested_access import HasProxy
from agent_c.interfaces.block_loader import AbstractBlockLoader
if TYPE_CHECKING:
    from agent_c.config import ModelConfigurationLoader
    from agent_c.agent_runtimes.runtimes.base import BaseAgentRuntime
    from agent_c.tools.provider import ToolProvider
    from agent_c.chat.models.chat_session import ChatSession
    from agent_c.agent_runtimes.models.agent_config import CurrentAgentConfiguration
    from agent_c.chat.models.user import ChatUser
    from agent_c.agent_runtimes.agent_config_loader import AgentConfigLoader
    from agent_c.chat.session_manager import ChatSessionManager
    from agent_c.prompt_rendering.jinjalike_template import JinjaLikeTemplate



class InteractionContext(BaseContext, RenderVariableProvider):
    """
    Represents the context of an interaction with an agent.
    """
    interaction_id: str = Field(None,
                                description="The ID of the interaction, used to identify the interaction in the system. "
                                            "Will be generated if not provided")
    chat_session: 'ChatSession' = Field(..., description="The chat session that this interaction is part of. "
                                                       "This is used to group interactions together.")
    chat_user: 'ChatUser' = Field(..., description="The user associated with the interaction. ")
    inputs: InteractionInputs = Field(..., description="The inputs for the interaction. ")
    agent_runtime: 'BaseAgentRuntime' = Field(..., description="The agent runtime to use for the interaction")
    tool_providers: Dict[str, 'ToolProvider'] = Field(..., description="The tool chest to use for the interaction")
    client_wants_cancel: threading.Event = Field(default_factory=threading.Event,
                                                 description="An event that is set when the client wants to cancel the interaction. T"
                                                             "his is used to signal the agent to stop processing.")

    runtime_callback: Callable[[BaseEvent], Awaitable[None]] = Field(
        default=lambda event: None,
        description="A callback function that is called when a streaming event occurs. This is used to handle streaming events from the agent."
    )

    parent_context: Optional['InteractionContext'] = Field(None, description="The parent context of this interaction. "
                                                                             "This is used to link interactions together in a hierarchy.")

    runtime_role: Optional[str] = Field("assistant", description="The role the runtime should used for events in the interaction. ")

    block_loader: AbstractBlockLoader = Field(..., description="The block loader to use for loading instruction blocks.")
    notifier: 'UserNotifier' = Field(..., description="The notifier to use for sending messages to the user.")
    env_loader: 'AbstractEnvProvider' = Field(..., description="The environment provider to use for loading environment variables.")
    tool_cache: 'ToolCache' = Field(..., description="The cache for tools to use for storing data.")
    agent_config_loader: 'AgentConfigLoader' = Field(..., description="The agent configuration loader to use for loading agent configurations.")
    model_config_loader: 'ModelConfigurationLoader' = Field(..., description="The model configuration loader to use for loading model configurations.")
    chat_session_manager: 'ChatSessionManager' = Field(..., description="The chat session manager to use for managing chat sessions.")

    _tool_collection: Optional[ToolCollection] = None
    _prompt_builder: Optional[PromptBuilder] = None
    _prompt_vars: Optional[Dict[str, Any]] = None
    _callback_opts: Optional[Dict[str, Any]] = None
    _has_proxy: Optional[HasProxy] = None
    _has_tool_proxy: Optional[HasProxy] = None

    def populate_render_variables(self, context: 'InteractionContext', data: Dict[str, Any]):
        session_name = self.chat_session.session_name or "ALERT! This session has no name!  Use `bridge_set_session_name` to set a name once you know the topic of the session."
        data['chat_session_info'] = f"- Session ID: {self.chat_session.session_id}\n- Session Name: {session_name}\n"
        groups: str = ", ".join(self.chat_user.groups) if self.context.chat_user.groups else "None"
        data['chat_session_user_info'] =f"- User Name: {self.chat_user.user_name}\n- Name: {self.chat_user.first_name} {self.context.chat_user.last_name}\n- Email: {self.context.chat_user.email}\n- Groups: {groups}\n"
        for source in self.tool_collection.tool_source_instances:
            source.populate_render_variables(data)

    async def run_interaction(self) -> None:
        """
        Runs the interaction by invoking the agent runtime's run_interaction method.
        """
        await self.agent_runtime.chat(self)


    @property
    def has(self) -> 'HasProxy':
        if self._has_proxy is None:
            self._has_proxy = HasProxy(self)

        return self._has_proxy

    @property
    def timestamp(self) -> str:
        return platform_timestamp()

    @property
    def current_agent(self) -> 'CurrentAgentConfiguration':
        return self.chat_session.agent_config

    @property
    def callback_opts(self) -> Dict[str, Any]:
        if self._callback_opts is  None:
            self._callback_opts = {'session_id': self.chat_session.session_id, 'role': self.runtime_role,
                                    'user_session_id': self.chat_session.user_session_id,
                                    'parent_session_id': self.chat_session.user_session_id,
                                    'streaming_callback': self.streaming_callback
                                   }

        return self._callback_opts

    @property
    def prompt_builder(self) -> PromptBuilder:
        """
        Returns the prompt builder for the interaction.
        """
        if self._prompt_builder is None:
            self._prompt_builder = PromptBuilder(self.notifier, self.block_loader)

        return self._prompt_builder

    async def render_system_prompt(self):
        return await self.prompt_builder.render(self)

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
                toolsets=self.chat_session.agent_config.tools,
                tool_provider=self.tool_provider,
                schema_filter_fn=self.chat_session.agent_config.filter_allowed_tools
            )

        return self._tool_collection

    @property
    def meta(self) -> Dict[str, Any]:
        """
        Returns the prompt variables for the interaction.
        """
        if self._prompt_vars is None:
            self._prompt_vars = {
                "interaction_id": self.interaction_id,
                "session_id": self.chat_session.session_id,
                "user_id": self.chat_session.user_id,
                "user_name": self.chat_user.user_name,
                "agent_config": self.chat_session.agent_config,
                "agent_long_name": self.chat_session.agent_config.name,
                "agent_name": self.chat_session.agent_config.short_name,
                "agent_key": self.chat_session.agent_config.key,
                "env_name": os.getenv('ENV_NAME', "development"),
                "user_session_id": self.chat_session.session_id,
                "chat_session": self.chat_session,
                "chat_user": self.chat_user
            } | self.chat_session.agent_config.full_prompt_metadata | self.chat_session.metadata

        return self._prompt_vars


    @model_validator(mode='before')
    @classmethod
    def validate_interaction_id(cls, values):
        """
        Ensure the interaction_id is set to a unique value based on the chat session ID.
        """
        if 'interaction_id' not in values or not values['interaction_id']:
            values['interaction_id'] = f"{values['chat_session'].session_id}:{MnemonicSlugs.generate_slug(2)}"

        return values


    @property
    def tool_schemas(self) -> List[Dict[str, Any]]:
        """
        Returns the tool schemas for the interaction.
        """
        return self.tool_collection.tool_schemas(self.agent_runtime.vendor)

    @property
    def tool_sections(self):
        """
        Returns the tool sections for the interaction.
        """
        return self.tool_collection.tool_sections;


    async def render_media_markdown(self, markdown_text: str, sent_by_class: Optional[str] = None, sent_by_function: Optional[str] = None,
                                    file_name: Optional[str] = None, foreign_content: bool = False) -> None:
        """
        Raises a render media even to render markdown text.
        """
        await self.render_media(sent_by_class=sent_by_class, sent_by_function=sent_by_function, content_type="text/markdown", content=markdown_text, foreign_content=foreign_content, file_name=file_name)

    async def render_media(self, context: 'InteractionContext', content_type: str, name: Optional[str] = None,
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
                                              sent_by_class=sent_by_class or self.name,
                                              sent_by_function=sent_by_function,
                                              foreign_content=foreign_content,
                                              **self.callback_opts)

        await self.streaming_callback(render_media_event)


    async def send_event(self, event: BaseEvent) -> None:
        """
        Sends a generic event through the streaming callback.

        Args:
            event (BaseEvent): The event to be sent.
        """
        await self.streaming_callback(event)
