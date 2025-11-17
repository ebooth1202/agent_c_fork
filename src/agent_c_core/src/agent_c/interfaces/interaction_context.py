import threading
from typing import TYPE_CHECKING, Awaitable
from types import MethodType
from typing import Any, Callable, Dict, Optional


HelperFn = Callable[..., Any]

from agent_c.interfaces.tools import ToolProviderDict

try:
    from agent_c.agent_runtimes.models.runtime_events import BaseEvent
except ImportError:
    from pydantic import BaseModel as BaseEvent

from agent_c.interfaces.user_notifier import AbstractUserNotifier

if TYPE_CHECKING:
    from agent_c.interfaces.agent_runtime import AbstractAgentRuntime
    from agent_c.interfaces.block_loader import AbstractBlockLoader
    from agent_c.interfaces.chat_session_manager import AbstractChatSessionManager
    from agent_c.interfaces.env_provider import AbstractEnvProvider
    from agent_c.interfaces.tool_cache import AbstractToolCache
    from agent_c.interfaces.chat_session import AbstractChatSession
    from agent_c.interfaces.chat_user import AbstractChatUser
    from agent_c.interfaces.input.interaction_inputs import InteractionInputs


class AbstractInteractionContext(AbstractUserNotifier):
    """Abstract base class for interaction context."""

    @property
    def event_opts(self) -> Dict[str, Any]:
        """Options for events in the interaction."""
        if hasattr(self, '_event_opts'):
            return self._event_opts
        return {}

    @property
    def runtime_callback(self) -> Optional[Callable[[BaseEvent], Awaitable[None]]]:
        """Callback function to handle runtime events."""
        if hasattr(self, '_runtime_callback'):
            return self._runtime_callback
        return None

    @runtime_callback.setter
    def runtime_callback(self, value: Callable[[BaseEvent], Awaitable[None]]) -> None:
        self._runtime_callback = value

    @property
    def interaction_id(self) -> str:
        """The ID of the interaction, used to identify the interaction in the system."""
        if hasattr(self, '_interaction_id'):
            return self._interaction_id
        return ""

    @interaction_id.setter
    def interaction_id(self, value: str) -> None:
        self._interaction_id = value

    @property
    def chat_session(self) -> Optional['AbstractChatSession']:
        """The chat session that this interaction is part of."""
        if hasattr(self, '_chat_session'):
            return self._chat_session
        return None

    @chat_session.setter
    def chat_session(self, value: 'AbstractChatSession') -> None:
        self._chat_session = value

    @property
    def chat_user(self) -> Optional['AbstractChatUser']:
        """The user associated with the interaction."""
        if hasattr(self, '_chat_user'):
            return self._chat_user
        return None

    @chat_user.setter
    def chat_user(self, value: 'AbstractChatUser') -> None:
        self._chat_user = value

    @property
    def inputs(self) -> Optional['InteractionInputs']:
        """The inputs for the interaction."""
        if hasattr(self, '_inputs'):
            return self._inputs
        return None

    @inputs.setter
    def inputs(self, value: 'InteractionInputs') -> None:
        self._inputs = value

    @property
    def agent_runtime(self) -> Optional['AbstractAgentRuntime']:
        """The agent runtime to use for the interaction."""
        if hasattr(self, '_agent_runtime'):
            return self._agent_runtime
        return None

    @agent_runtime.setter
    def agent_runtime(self, value: 'AbstractAgentRuntime') -> None:
        self._agent_runtime = value

    @property
    def tool_providers(self) -> Optional[ToolProviderDict]:
        """Tool providers available for the interaction."""
        if hasattr(self, '_tool_providers'):
            return self._tool_providers
        return None

    @tool_providers.setter
    def tool_providers(self, value: ToolProviderDict) -> None:
        self._tool_providers = value

    @property
    def client_wants_cancel(self) -> threading.Event:
        """An event that is set when the client wants to cancel the interaction."""
        if not hasattr(self, '_client_wants_cancel'):
            self._client_wants_cancel = threading.Event()
        return self._client_wants_cancel

    @client_wants_cancel.setter
    def client_wants_cancel(self, value: threading.Event) -> None:
        self._client_wants_cancel = value

    @property
    def parent_context(self) -> Optional['AbstractInteractionContext']:
        """The parent context of this interaction."""
        if hasattr(self, '_parent_context'):
            return self._parent_context
        return None

    @parent_context.setter
    def parent_context(self, value: 'AbstractInteractionContext') -> None:
        self._parent_context = value

    @property
    def runtime_role(self) -> str:
        """The role the runtime should use for events in the interaction."""
        if hasattr(self, '_runtime_role'):
            return self._runtime_role
        return "assistant"

    @runtime_role.setter
    def runtime_role(self, value: str) -> None:
        self._runtime_role = value

    @property
    def block_loader(self) -> Optional['AbstractBlockLoader']:
        """The block loader to use for loading instruction blocks."""
        if hasattr(self, '_block_loader'):
            return self._block_loader
        return None

    @block_loader.setter
    def block_loader(self, value: 'AbstractBlockLoader') -> None:
        self._block_loader = value

    @property
    def notifier(self) -> Optional['AbstractUserNotifier']:
        """The notifier to use for sending messages to the user."""
        if hasattr(self, '_notifier'):
            return self._notifier
        return None

    @notifier.setter
    def notifier(self, value: 'AbstractUserNotifier') -> None:
        self._notifier = value

    @property
    def env_provider(self) -> Optional['AbstractEnvProvider']:
        """The environment provider to use for loading environment variables."""
        if hasattr(self, '_env_provider'):
            return self._env_provider
        return None

    @env_provider.setter
    def env_provider(self, value: 'AbstractEnvProvider') -> None:
        self._env_provider = value

    @property
    def tool_cache(self) -> Optional['AbstractToolCache']:
        """The cache for tools to use for storing data."""
        if hasattr(self, '_tool_cache'):
            return self._tool_cache
        return None

    @tool_cache.setter
    def tool_cache(self, value: 'AbstractToolCache') -> None:
        self._tool_cache = value

    @property
    def chat_session_manager(self) -> Optional['AbstractChatSessionManager']:
        """The chat session manager to use for managing chat sessions."""
        if hasattr(self, '_chat_session_manager'):
            return self._chat_session_manager
        return None

    @chat_session_manager.setter
    def chat_session_manager(self, value: 'AbstractChatSessionManager') -> None:
        self._chat_session_manager = value

    def __init__(
            self,
            interaction_id: Optional[str] = None,
            chat_session: Optional['AbstractChatSession'] = None,
            chat_user: Optional['AbstractChatUser'] = None,
            inputs: Optional['InteractionInputs'] = None,
            agent_runtime: Optional['AbstractAgentRuntime'] = None,
            tool_providers: Optional[ToolProviderDict] = None,
            client_wants_cancel: Optional[threading.Event] = None,
            parent_context: Optional['AbstractInteractionContext'] = None,
            runtime_role: Optional[str] = None,
            block_loader: Optional['AbstractBlockLoader'] = None,
            notifier: Optional['AbstractUserNotifier'] = None,
            env_provider: Optional['AbstractEnvProvider'] = None,
            tool_cache: Optional['AbstractToolCache'] = None,
            chat_session_manager: Optional['AbstractChatSessionManager'] = None,
            helpers: Optional[Dict[str, HelperFn]] = None,
    ) -> None:
        """Initialize the interaction context with optional properties.

        Args:
            interaction_id: The ID of the interaction (generated if not provided)
            chat_session: The chat session this interaction is part of
            chat_user: The user associated with the interaction
            inputs: The inputs for the interaction
            agent_runtime: The agent runtime to use
            tool_providers: Tool providers available for the interaction
            client_wants_cancel: Event for cancellation signaling
            parent_context: The parent context of this interaction
            runtime_role: The role for the runtime (defaults to "assistant")
            block_loader: The block loader for instruction blocks
            notifier: The notifier for sending messages to the user
            env_provider: The environment provider for loading variables
            tool_cache: The cache for tools
            chat_session_manager: The chat session manager
            helpers: Optional dictionary of helper functions to register
        """
        self.interaction_id = interaction_id
        self.chat_session = chat_session
        self.chat_user = chat_user
        self.inputs = inputs
        self.agent_runtime = agent_runtime
        self.tool_providers = tool_providers
        self.client_wants_cancel = client_wants_cancel
        self.parent_context = parent_context
        self.runtime_role = runtime_role
        self.block_loader = block_loader
        self.notifier = notifier
        self.env_provider = env_provider
        self.tool_cache = tool_cache
        self.chat_session_manager = chat_session_manager
        self._helpers: Dict[str, HelperFn] = helpers if helpers is not None else {}

    def iff(self, cond: bool, true_val: Any, false_val: Any = "") -> Any:
        """Inline if/else for values (strings, numbers, etc)."""
        return true_val if cond else false_val

    def if_block(self, cond: bool, block_path: str) -> str:
        """
        Conditionally include a block.

        Returns a new template placeholder like '{{ blocks/... }}'
        so your render loop will pick it up on the next pass.
        """
        if not cond:
            return ""
        return f"{{{{ {block_path} }}}}"

    def unless_block(self, cond: bool, block_path: str) -> str:
        """
        Conditionally include a block.

        Returns a new template placeholder like '{{ blocks/... }}'
        so your render loop will pick it up on the next pass.
        """
        if cond:
            return ""
        return f"{{{{ {block_path} }}}}"

    def if_block_else(self,
            cond: bool,
            true_block: str,
            false_block: Optional[str] = None,
    ) -> str:
        """
        Conditional between 2 blocks.

        Example:
            {% tpl.if_block_else(context.is_admin,
                                 "blocks/admin/instructions",
                                 "blocks/default/instructions") %}
        """
        if cond:
            return f"{{{{ {true_block} }}}}"
        if false_block:
            return f"{{{{ {false_block} }}}}"
        return ""

    def when(self, cond: bool, text: str) -> str:
        """
        Simpler alias for iff(cond, text, "") for humans.
        """
        return text if cond else ""

    def if_not(self, cond: bool, text: str) -> str:
        """
        Simpler alias for iff(cond, text, "") for humans.
        """
        return text if not cond else ""

    def register_helper(
            self,
            name: str,
            func: HelperFn,
            *,
            overwrite: bool = False,
    ) -> None:
        """
        Register a helper function as a bound method on the context.

        - `func` should be defined as `def helper(self, ...)`, where `self`
          is a RenderContext instance.
        - If `overwrite` is False and the helper already exists, this is a no-op.
        """
        if not overwrite and (name in self._helpers or hasattr(self, name)):
            # Already present – respect ordering / priority
            return

        # Keep track for later inspection
        self._helpers[name] = func

        # Bind to this context instance so template can call `context.name(...)`
        bound_method = MethodType(func, self)
        setattr(self, name, bound_method)

    # Convenience for namespaced helpers: context.tools.foo_helper()
    def get_or_create_namespace(self, name: str) -> Any:
        """
        Ensure a namespace object exists on the context, e.g.:

        ns = context.get_or_create_namespace("tool_x")
        ns.some_helper = MethodType(helper_fn, context)

        This keeps tool helpers grouped under `context.tool_x.*` if you want.
        """
        existing = getattr(self, name, None)
        if existing is not None:
            return existing

        ns = _Namespace(self)
        setattr(self, name, ns)
        return ns


class _Namespace:
    """
    Lightweight namespace object for grouping helpers, e.g.:

        context.get_or_create_namespace("my_tool").some_helper(...)
    """

    def __init__(self, context: AbstractInteractionContext) -> None:
        self._context = context
