import copy
import asyncio

from asyncio import Semaphore
from typing import Any, Dict, List, Optional

from agent_c.agent_runtimes.models.runtime_events.chat import ThoughtDeltaEvent, HistoryDeltaEvent, SystemPromptEvent, SystemMessageEvent
from agent_c.agent_runtimes.models.runtime_events import ToolCallEvent, InteractionEvent, TextDeltaEvent, CompletionEvent, ToolSelectDeltaEvent, OpenAIUserMessageEvent, AnthropicUserMessageEvent
from agent_c.interfaces.agent_runtime import AbstractAgentRuntime
from agent_c.interfaces.interaction_context import AbstractInteractionContext
from agent_c.util.logging_utils import LoggingManager
from agent_c.agent_runtimes.util.token_counter import TokenCounter
from agent_c.interfaces.env_provider import AbstractEnvProvider
from agent_c.util.observable import AsyncObservableMixin


class BaseAgentRuntime(AbstractAgentRuntime, AsyncObservableMixin):
    """
    Base class for agent runtimes providing common functionality.

     Observable Events Emitted:
        - interaction_start(context): When an interaction starts.
        - interaction_end(context: When an interaction ends.
        - history_delta(context, messages): When new messages are added to history.
        - text_delta(context, content): When new text content is generated.
        - thought_delta(context, content): When new thought content is generated.
        - completion_start(context, completion_options): When a completion starts.
        - completion_end(context, completion_options, stop_reason, input_tokens, output_tokens): When a completion ends.
        - tool_call_start(context, tool_calls, vendor): When a tool call starts.
        - tool_call_delta(context, tool_calls): When a tool call is updated.
        - tool_call_end(context, tool_calls, tool_results, vendor): When a tool call ends.
    """
    def __init__(self, vendor: str, env_provider: Optional[AbstractEnvProvider] = None, model_configs: Optional[Dict[str, Any]] = None, client: Any = None, concurrency_limit: int = 3,  **kwargs) -> None:
        if env_provider is None:
            from agent_c.util.os_env_provider import OSEnvProvider
            env_provider = OSEnvProvider()

        super().__init__(vendor, env_provider, client, concurrency_limit)

        self.model_configs: Dict[str, Any] = model_configs
        if self.model_configs is None:
            from agent_c.agent_runtimes.model_config_loader import ModelConfigurationLoader
            self.model_configs = ModelConfigurationLoader.instance().flattened_config()

        self.max_delay: int = kwargs.get("max_delay", 500)
        self.semaphore: Semaphore = asyncio.Semaphore(self.concurrency_limit)
        self.supports_multimodal: bool = False
        self.token_counter: TokenCounter = kwargs.get("token_counter", TokenCounter())
        self.root_message_role: str = kwargs.get("root_message_role", self.env_provider.get_env("ROOT_MESSAGE_ROLE", "system"))
        self.logger = LoggingManager(self.__class__.__name__).get_logger()

        if TokenCounter.counter() is None:
            TokenCounter.set_counter(self.token_counter)

    @classmethod
    def client(cls, env_provider: Optional[AbstractEnvProvider] = None, **kwargs) -> Any:
        raise NotImplementedError

    def count_tokens(self, text: str) -> int:
        return self.token_counter.count_tokens(text)

    async def chat(self, context: AbstractInteractionContext) -> List[dict[str, Any]]:
        """For chat interactions"""
        raise NotImplementedError

    @staticmethod
    async def _raise_event( context: AbstractInteractionContext, event):
        await context.runtime_callback(event)

    async def _log_internal_error(self, context: AbstractInteractionContext, error_type, error_message, _=None):
        """
        Log internal errors as system events.

        Args:
            error_type: Type/category of the error
            error_message: The error message or exception text
        """
        try:
            # Create system event for internal error
            await context.send_system_message(f"Internal error ({error_type}): {error_message}", severity="error")

        except Exception as e:
            # Fallback to standard logging if event raising fails
            self.logger.exception(f"Failed to log internal error as event: {e}")
            self.logger.error(f"Original error - {error_type}: {error_message}")

    async def _raise_system_event(context: AbstractInteractionContext, content: str, severity: str = "error"):
        """
        Raise a system event to the event stream.
        """
        opts = context.event_opts.copy()
        opts['role'] = "system"
        await context.runtime_callback(SystemMessageEvent(content=content, format="markdown", severity=severity, **opts))

    async def _raise_history_delta(self, context: AbstractInteractionContext, messages: List[dict[str, Any]]):
        """
        Raise a system event to the event stream.
        """
        await self.atrigger("history_delta", context, messages)
        await context.runtime_callback(HistoryDeltaEvent(messages=messages, vendor=self.vendor, **context.event_opts ))

    async def _raise_completion_start(self, context: AbstractInteractionContext, comp_options: Dict[str, Any]):
        """
        Raise a completion start event to the event stream.
        """
        completion_options: Dict[str, Any] = copy.deepcopy(comp_options)
        completion_options.pop("messages", None)
        await self.atrigger("completion_start", context, completion_options)
        await context.runtime_callback(CompletionEvent(running=True, completion_options=completion_options, **context.event_opts))

    async def _raise_completion_end(self, context: AbstractInteractionContext, comp_options: Dict[str, Any], stop_reason: str = None, input_tokens: str = None, output_tokens: str = None):
        """
        Raise a completion start event to the event stream.
        """
        completion_options: Dict[str, Any] = copy.deepcopy(comp_options)
        completion_options.pop("messages", None)
        await self.atrigger("completion_end", context, completion_options, stop_reason, input_tokens, output_tokens)
        await context.runtime_callback(CompletionEvent(running=False,
                                                       completion_options=completion_options,
                                                       stop_reason=stop_reason,
                                                       input_tokens=input_tokens,
                                                       output_tokens=output_tokens,
                                                       **context.event_opts))

    async def _raise_tool_call_start(self, context: AbstractInteractionContext, tool_calls: List[dict[str, Any]], vendor: str = None):
        await self.atrigger("tool_call_start", context, tool_calls, vendor)
        await context.runtime_callback(ToolCallEvent(active=True,
                                                     tool_calls=tool_calls,
                                                     vendor=vendor,
                                                     **context.event_opts))

    @staticmethod
    async def _raise_system_prompt(context: AbstractInteractionContext, prompt: str):
        await context.runtime_callback(SystemPromptEvent(content=prompt, **context.event_opts))

    @staticmethod
    async def _raise_user_message_event(context: AbstractInteractionContext, event):
        await context.runtime_callback(event)

    async def _raise_tool_call_delta(self, context: AbstractInteractionContext, tool_calls):
        await self.atrigger("tool_call_delta", context, tool_calls)
        await context.runtime_callback(ToolSelectDeltaEvent(tool_calls=tool_calls, **context.event_opts))

    async def _raise_tool_call_end(self, context: AbstractInteractionContext, tool_calls, tool_results, vendor):
        await self.atrigger("tool_call_end", context, tool_calls, tool_results, vendor)
        await context.runtime_callback(ToolCallEvent(active=False, tool_calls=tool_calls, tool_results=tool_results, vendor=vendor, **context.event_opts))

    async def _raise_interaction_start(self, context: AbstractInteractionContext):
        await self.atrigger("interaction_start", context)
        await context.runtime_callback(InteractionEvent(started=True, id=context.interaction_id, **context.event_opts))

    async def _raise_interaction_end(self, context: AbstractInteractionContext):
        await self.atrigger("interaction_end", context)
        await context.runtime_callback(InteractionEvent(started=False, id=context.interaction_id, **context.event_opts))

    async def _raise_text_delta(self, context: AbstractInteractionContext, content: str):
        await self.atrigger("text_delta", context, content)
        await context.runtime_callback(TextDeltaEvent(content=content, **context.event_opts))

    async def _raise_thought_delta(self, context: AbstractInteractionContext, content: str):
        await self.atrigger("thought_delta", context, content)
        await context.runtime_callback(ThoughtDeltaEvent(content=content, **context.event_opts))

    async def _raise_history_event(self, context: AbstractInteractionContext, messages: List[dict[str, Any]], **data):
        await self.atrigger("history_event", context)

    async def _exponential_backoff(self, delay: int) -> None:
        """
        Delays the execution for backoff strategy.

        Parameters
        ----------
        delay : int
            The delay in seconds.
        """
        await asyncio.sleep(min(2 * delay, self.max_delay))

    async def _generate_multi_modal_user_message(self, inputs) -> Optional[List[dict[str, Any]]]:
        """
        Subclasses will implement this method to generate a multimodal user message.
        """
        return None

    async def _add_user_input_to_history(self, context: AbstractInteractionContext):
        """
        Construct a message using an array of messages.

        Parameters:
            context: InteractionContext
                     The interaction context containing the chat session and inputs.

        Returns: Message array as a list.
        """
        if context.inputs.has_media:
            msg = await self._generate_multi_modal_user_message(context.inputs)
            context.chat_session.messages.extend(msg)
        else:
            msg = {"role": "user", "content": context.inputs.text.content}
            context.chat_session.messages.append(msg)

        await self.atrigger("history_delta", context, msg)

        if context.inputs.text.content != 'preview_system_prompt':
            if self.vendor == "openai":
                await context.send_event(OpenAIUserMessageEvent(message=msg, **context.event_opts))
            else:
                await context.send_event(AnthropicUserMessageEvent(message=msg, **context.event_opts))

        return context.chat_session.messages

