import os
import threading

from pydantic import Field, model_validator
from typing import List, Optional, Dict, Any, Callable, Awaitable, TYPE_CHECKING, Union

from agent_c.config import ModelConfigurationLoader
from agent_c.models import ChatUser
from agent_c.models.agent_config import CurrentAgentConfiguration
from agent_c.models.events import BaseEvent
from agent_c.models.context.base import BaseContext
from agent_c.models.context.interaction_inputs import InteractionInputs
from agent_c.models.chat_history.chat_session import ChatSession, MnemonicSlugs
from agent_c.agents.base import BaseAgent
from agent_c.prompting import PromptBuilder
from agent_c.toolsets import ToolCollection, ToolCache

from agent_c.toolsets.provider import ToolProvider
from agent_c.prompting.prompt_section import PromptSection
from agent_c.util.block_loader_interface import BlockLoader
from agent_c.util.notifier import UserNotifier
from agent_c.util.string import platform_timestamp
from agent_c.util.env_provider import EnvProvider
from agent_c.util.nested_access import HasProxy

if TYPE_CHECKING:
    from agent_c.config.agent_config_loader import AgentConfigLoader
    from agent_c.chat.session_manager import ChatSessionManager
    from agent_c.util.string import JinjaLikeTemplate



class InteractionContext(BaseContext):
    """
    Represents the context of an interaction with an agent.
    """
    interaction_id: str = Field(None,
                                description="The ID of the interaction, used to identify the interaction in the system. "
                                            "Will be generated if not provided")
    chat_session: ChatSession = Field(..., description="The chat session that this interaction is part of. "
                                                       "This is used to group interactions together.")
    chat_user: ChatUser = Field(..., description="The user associated with the interaction. ")
    inputs: InteractionInputs = Field(..., description="The inputs for the interaction. ")
    agent_runtime: BaseAgent = Field(..., description="The agent runtime to use for the interaction")
    tool_providers: Dict[str, ToolProvider] = Field(..., description="The tool chest to use for the interaction")
    client_wants_cancel: threading.Event = Field(default_factory=threading.Event,
                                                 description="An event that is set when the client wants to cancel the interaction. T"
                                                             "his is used to signal the agent to stop processing.")

    streaming_callback: Callable[[BaseEvent], Awaitable[None]] = Field(
        default=lambda event: None,
        description="A callback function that is called when a streaming event occurs. This is used to handle streaming events from the agent."
    )

    sections: List[Union[str, 'PromptSection', 'JinjaLikeTemplate' ]] = Field(default_factory=list, description="The prompt sections used in the interaction.")

    parent_context: Optional['InteractionContext'] = Field(None, description="The parent context of this interaction. "
                                                                             "This is used to link interactions together in a hierarchy.")

    runtime_role: Optional[str] = Field("assistant", description="The role the runtime should used for events in the interaction. ")

    block_loader: BlockLoader = Field(..., description="The block loader to use for loading instruction blocks.")
    notifier: UserNotifier = Field(..., description="The notifier to use for sending messages to the user.")
    env_loader: EnvProvider = Field(..., description="The environment provider to use for loading environment variables.")
    tool_cache: ToolCache = Field(..., description="The cache for tools to use for storing data.")
    agent_config_loader: 'AgentConfigLoader' = Field(..., description="The agent configuration loader to use for loading agent configurations.")
    model_config_loader: 'ModelConfigurationLoader' = Field(..., description="The model configuration loader to use for loading model configurations.")
    chat_session_manager: 'ChatSessionManager' = Field(..., description="The chat session manager to use for managing chat sessions.")

    _tool_collection: Optional[ToolCollection] = None
    _prompt_builder: Optional[PromptBuilder] = None
    _prompt_vars: Optional[Dict[str, Any]] = None
    _callback_opts: Optional[Dict[str, Any]] = None
    _has_proxy: Optional[HasProxy] = None
    _has_tool_proxy: Optional[HasProxy] = None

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

    async def call_tools(self, tool_calls: List[dict]) -> List[dict]:
        return await self.tool_collection.call_tools(tool_calls, self, self.agent_runtime.vendor)