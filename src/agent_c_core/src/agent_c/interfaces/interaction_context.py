import threading
from typing import Mapping, Callable, Awaitable, Optional

from agent_c.interfaces.agent_runtime import AbstractAgentRuntime
from agent_c.interfaces.block_loader import AbstractBlockLoader
from agent_c.interfaces.chat_session_manager import AbstractChatSessionManager
from agent_c.interfaces.env_provider import AbstractEnvProvider
from agent_c.interfaces.tool_cache import AbstractToolCache
from agent_c.interfaces.tool_provider import AbstractToolProvider
from agent_c.interfaces.tools import ToolProviderDict
from agent_c.interfaces.user_notifier import AbstractUserNotifier

try:
    from agent_c.agent_runtimes.models.runtime_events import BaseEvent
except ImportError:
    from pydantic import BaseModel as BaseEvent

from agent_c.interfaces.chat_session import AbstractChatSession
from agent_c.interfaces.chat_user import AbstractChatUser
from agent_c.interfaces.input.interaction_inputs import InteractionInputs


class AbstractInteractionContext(AbstractUserNotifier):
    interaction_id: str                 # The ID of the interaction, used to identify the interaction in the system. Will be generated if not provided
    chat_session: AbstractChatSession   # The chat session that this interaction is part of. This is used to group interactions together.
    chat_user: AbstractChatUser         # The user associated with the interaction.
    inputs: InteractionInputs               # The inputs for the interaction.
    agent_runtime: AbstractAgentRuntime     # The agent runtime to use for the interaction
    tool_providers: Optional[ToolProviderDict]  # tool providers available for the interaction.
    client_wants_cancel: threading.Event        # An event that is set when the client wants to cancel the interaction. this is used to signal the agent to stop processing.
    parent_context: Optional['AbstractInteractionContext']  # The parent context of this interaction. This is used to link interactions together in a hierarchy.")
    runtime_role: str = "assistant"  # The role the runtime should used for events in the interaction.
    block_loader:  Optional[AbstractBlockLoader] # The block loader to use for loading instruction blocks.
    notifier:  Optional[AbstractUserNotifier]    # The notifier to use for sending messages to the user.
    env_provider:  Optional[AbstractEnvProvider]   # The environment provider to use for loading environment variables.
    tool_cache:  Optional[AbstractToolCache]     # The cache for tools to use for storing data.
    chat_session_manager:  Optional[AbstractChatSessionManager]  # The chat session manager to use for managing chat sessions.
