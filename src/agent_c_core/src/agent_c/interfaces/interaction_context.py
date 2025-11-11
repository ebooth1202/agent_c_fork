import threading
from abc import ABC
from typing import Mapping, Callable, Awaitable, Optional

from agent_c.interfaces.block_loader import AbstractBlockLoader
from agent_c.interfaces.chat_session_manager import AbstractChatSessionManager
from agent_c.interfaces.env_provider import AbstractEnvProvider
from agent_c.interfaces.tool_cache import AbstractToolCache
from agent_c.interfaces.tool_provider import AbstractToolProvider
from agent_c.interfaces.user_notifier import AbstractUserNotifier

try:
    from agent_c.agent_runtimes.models.runtime_events import BaseEvent
except ImportError:
    from pydantic import BaseModel as BaseEvent

from agent_c.interfaces.chat_session import AbstractChatSession
from agent_c.interfaces.chat_user import AbstractChatUser
from agent_c.interfaces.input.interaction_inputs import InteractionInputs


class AbstractInteractionContext(ABC, AbstractUserNotifier):
    interaction_id: str
    chat_session: AbstractChatSession
    chat_user: AbstractChatUser
    inputs: InteractionInputs
    agent_runtime: 'BaseAgentRuntime'
    tool_providers: Mapping[str, AbstractToolProvider]
    client_wants_cancel: threading.Event
    event_callback: Callable[[BaseEvent], Awaitable[None]]
    parent_context: Optional['AbstractInteractionContext']
    runtime_role: str = "assistant"
    block_loader: AbstractBlockLoader
    notifier: AbstractUserNotifier
    env_loader: AbstractEnvProvider
    tool_cache: AbstractToolCache
    chat_session_manager: AbstractChatSessionManager
