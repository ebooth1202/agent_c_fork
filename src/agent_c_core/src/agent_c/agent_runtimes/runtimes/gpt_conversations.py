import asyncio
import copy
import json
import httpx
from typing import Any, List, Dict, TYPE_CHECKING, Optional, Tuple
from openai import AsyncOpenAI, AsyncAzureOpenAI, APITimeoutError, RateLimitError, InternalServerError
from tiktoken import Encoding, encoding_for_model

from agent_c.agent_runtimes.runtimes.base import BaseAgentRuntime
from agent_c.agent_runtimes.models.runtime_events.chat import OpenAIUserMessageEvent
from agent_c.interfaces.callable_tool import AbstractCallableTool
from agent_c.util.logging_utils import LoggingManager
from agent_c.agent_runtimes.util.token_counter import TokenCounter
from agent_c.interfaces.env_provider import AbstractEnvProvider
from agent_c.util.os_env_provider import ensure_env_provider

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext, InteractionInputs


DEFAULT_GPT_MODEL = "gpt-4o"


class TikTokenTokenCounter(TokenCounter):
    """Token counter using TikToken Encoding model."""

    def __init__(self, model_name: str = "gpt-4o"):
        try:
            self.encoder: Encoding = encoding_for_model(model_name)
        except Exception:
            # Fallback to a default model if specific model not found
            self.encoder: Encoding = encoding_for_model("gpt-4o")

    def count_tokens(self, text: str) -> int:
        try:
            return len(self.encoder.encode(text))
        except Exception as e:
            LoggingManager(__name__).get_logger().exception(f"Failed to count tokens: {e}", exc_info=True)
            return 0


class GPTConversationsRuntime(BaseAgentRuntime):
    """
    OpenAI Conversations API runtime with InteractionContext support.
    
    Uses the Conversations API endpoint for stateful conversations with automatic
    context management. Conversation IDs are stored in chat session metadata.
    """
    GPT_MAX_TOKENS: int = 16384  # Conservative default, can be overridden per model

    def __init__(self, client, env_provider: Optional[AbstractEnvProvider] = None, **kwargs) -> None:
        """
        Initialize GPTConversationsRuntime.

        Parameters:
        client: AsyncOpenAI
            The client to use for making requests to the OpenAI API.
        env_provider: Optional[AbstractEnvProvider]
            Environment provider for configuration.
        """
        kwargs['token_counter'] = kwargs.get('token_counter', TikTokenTokenCounter())
        super().__init__(env_provider=env_provider, vendor="openai", **kwargs)
        self.client: AsyncOpenAI = client
        self.supports_multimodal = True
        self.can_use_tools = True
        self.api_base_url = self.env_provider.get_env("OPENAI_API_BASE_URL", "https://api.openai.com/v1")

    @property
    def default_model_name(self) -> str:
        return self.env_provider.get_env("AGENT_C_DEFAULT_GPT_MODEL", DEFAULT_GPT_MODEL)

    @classmethod
    def client(cls, env_provider: Optional[AbstractEnvProvider] = None, **kwargs) -> AsyncOpenAI:
        """Create an AsyncOpenAI client using environment variables."""
        env_provider = ensure_env_provider(env_provider)
        kwargs['api_key'] = kwargs.get('api_key', env_provider.get_env("OPENAI_API_KEY"))
        kwargs['organization'] = kwargs.get('organization', env_provider.get_env("OPENAI_ORG_ID"))
        kwargs['project'] = kwargs.get('project', env_provider.get_env("OPENAI_PROJECT_ID"))
        kwargs['base_url'] = kwargs.get('base_url', env_provider.get_env("OPENAI_BASE_URL"))
        return AsyncOpenAI(**kwargs)

    @property
    def tool_format(self) -> str:
        return "openai"

    def _get_conversation_id(self, context: 'InteractionContext') -> Optional[str]:
        """Get the conversation ID from chat session metadata."""
        return context.chat_session.metadata.get('openai_conversation_id')

    def _set_conversation_id(self, context: 'InteractionContext', conversation_id: str) -> None:
        """Store the conversation ID in chat session metadata."""
        context.chat_session.metadata['openai_conversation_id'] = conversation_id
        self.logger.info(f"Stored conversation ID: {conversation_id} for session: {context.chat_session.session_id}")

    async def __build_conversation_request(self, context: 'InteractionContext') -> dict[str, Any]:
        """Build the request payload for the Conversations API."""
        model_config = self.model_configs[context.chat_session.agent_config.model_id]
        model_name: str = model_config['id']

        await self._add_user_input_to_history(context)

        temperature: float = 1.0
        max_tokens: int = self.GPT_MAX_TOKENS

        request_payload: Dict[str, Any] = {
            "model": model_name,
            "messages": context.chat_session.messages,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "stream": True,
            "metadata": {
                "user_id": context.chat_user.user_id,
                "chat_session_id": context.chat_session.session_id
            }
        }

        # Add conversation ID if it exists
        conversation_id = self._get_conversation_id(context)
        if conversation_id:
            request_payload["conversation_id"] = conversation_id

        # Add tools if available
        tool_schemas = context.tool_collection.tool_schemas("openai")
        if tool_schemas:
            request_payload["tools"] = tool_schemas
            request_payload["tool_choice"] = "auto"

        return request_payload

    async def chat(self, context: 'InteractionContext') -> List[dict[str, Any]]:
        """Main method for interacting with OpenAI Conversations API."""
        request_payload = await self.__build_conversation_request(context)

        await self._raise_interaction_start(context)

        delay = 3  # Initial delay between retries
        async with self.semaphore:
            while delay <= self.max_delay:
                # Render system prompt before each completion
                system_prompt = await context.render_system_prompt()
                
                # Update or add system message
                if context.chat_session.messages and context.chat_session.messages[0].get('role') == 'system':
                    context.chat_session.messages[0]['content'] = system_prompt
                else:
                    context.chat_session.messages.insert(0, {'role': 'system', 'content': system_prompt})
                
                request_payload['messages'] = context.chat_session.messages
                
                await self._raise_completion_start(context, request_payload)
                await self._raise_system_prompt(context, system_prompt)

                # Check for cancellation before starting
                if context.client_wants_cancel.is_set():
                    self.logger.info(f"Client requested cancellation before completion start for interaction {context.interaction_id}")
                    await self._raise_completion_end(context, request_payload, stop_reason="client_cancel")
                    await self._raise_interaction_end(context)
                    return context.chat_session.messages

                try:
                    # Handle the conversation stream
                    state = await self._handle_conversations_stream(context, request_payload)

                    if state['complete'] and state['stop_reason'] != 'tool_use':
                        self.logger.info(f"Interaction {context.interaction_id} stopped with reason: {state['stop_reason']}")
                        return context.chat_session.messages

                    # Check for cancellation after tool processing
                    if state['complete'] and state['stop_reason'] == 'client_cancel':
                        self.logger.info(f"Interaction {context.interaction_id} cancelled during tool processing")
                        await self._raise_interaction_end(context)
                        return context.chat_session.messages

                    # Continue loop for tool responses
                    delay = 3

                except RateLimitError:
                    self.logger.warning(f"Rate limit. Retrying...Delay is {delay} seconds")
                    await self._raise_system_event(context, f"Rate limit reached, slowing down... Delay is {delay} seconds\n", severity="warning")
                    delay = await self._handle_retryable_error(delay)
                except APITimeoutError:
                    self.logger.warning(f"API Timeout. Retrying...Delay is {delay} seconds")
                    await self._raise_system_event(context, f"OpenAI API is overloaded, retrying... Delay is {delay} seconds\n", severity="warning")
                    delay = await self._handle_retryable_error(delay)
                except Exception as e:
                    if "overloaded" in str(e).lower():
                        self.logger.warning(f"OpenAI API is overloaded, retrying... Delay is {delay} seconds")
                        await self._raise_system_event(context, f"OpenAI API is overloaded, retrying... Delay is {delay} seconds\n", severity="warning")
                        delay = await self._handle_retryable_error(delay)
                    else:
                        self.logger.exception(f"Unrecoverable error during OpenAI chat: {e}", exc_info=True)
                        await self._raise_system_event(context, f"Exception calling Conversations API.\n\n{e}\n")
                        await self._raise_completion_end(context, request_payload, stop_reason="exception")
                        return []

        self.logger.warning("ABNORMAL TERMINATION OF OPENAI CHAT")
        await self._raise_system_event(context, "ABNORMAL TERMINATION OF OPENAI CHAT")
        await self._raise_completion_end(context, request_payload, stop_reason="ABEND")
        return context.chat_session.messages

    async def _handle_retryable_error(self, delay):
        """Handle retryable errors with exponential backoff."""
        await self._exponential_backoff(delay)
        return delay * 2

    async def _handle_conversations_stream(self, context: 'InteractionContext', request_payload: Dict[str, Any]) -> Dict[str, Any]:
        """Handle the OpenAI Conversations API streaming response."""
        state = self._init_stream_state()
        state['interaction_id'] = context.interaction_id

        try:
            # Make request to Conversations API using httpx
            async with httpx.AsyncClient() as http_client:
                # Get credentials from environment provider
                api_key = self.env_provider.get_env("OPENAI_API_KEY")
                organization = self.env_provider.get_env("OPENAI_ORG_ID")
                project = self.env_provider.get_env("OPENAI_PROJECT_ID")
                
                headers = {
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json"
                }
                
                if organization:
                    headers["OpenAI-Organization"] = organization
                
                if project:
                    headers["OpenAI-Project"] = project

                url = f"{self.api_base_url}/conversations"
                
                async with http_client.stream("POST", url, json=request_payload, headers=headers, timeout=300.0) as response:
                    response.raise_for_status()
                    
                    async for line in response.aiter_lines():
                        if not line or line.strip() == "":
                            continue
                        
                        if line.startswith("data: "):
                            line = line[6:]  # Remove "data: " prefix
                        
                        if line == "[DONE]":
                            break
                        
                        try:
                            chunk = json.loads(line)
                            await self._process_stream_chunk(chunk, state, context, request_payload)
                        except json.JSONDecodeError:
                            continue

                        if context.client_wants_cancel.is_set():
                            self.logger.info("Client requested cancellation.")
                            state['complete'] = True
                            state['stop_reason'] = "client_cancel"

                        # If we've reached the end of a non-tool response, return
                        if state['complete'] and state['stop_reason'] != 'tool_use':
                            await self._raise_interaction_end(context)
                            return state

                        # If we've reached the end of a tool call response
                        elif state['complete'] and state['stop_reason'] == 'tool_use':
                            if state['collected_tool_calls']:
                                await self._finalize_tool_calls(state, context)

                            # Check if finalize_tool_calls set cancellation state
                            if state['stop_reason'] == 'client_cancel':
                                await self._raise_interaction_end(context)
                                return state

                            return state

                        await asyncio.sleep(0)

        except Exception as e:
            self.logger.exception(f"Exception during OpenAI Conversations streaming: {e}", exc_info=True)
            await self._raise_system_event(context, f"Exception during OpenAI Conversations streaming: {e}\n")
            state['complete'] = True
            state['stop_reason'] = "exception"

        return state

    @staticmethod
    def _init_stream_state() -> Dict[str, Any]:
        """Initialize the state object for stream processing."""
        return {
            "collected_messages": [],
            "collected_tool_calls": [],
            "input_tokens": 0,
            "output_tokens": 0,
            "tool_json_buffers": [],
            "stop_reason": None,
            "complete": False,
            "interaction_id": None,
            "conversation_id": None,
        }

    async def _process_stream_chunk(self, chunk: Dict[str, Any], state: Dict[str, Any], context: 'InteractionContext', request_payload: Dict[str, Any]) -> None:
        """Process a single chunk from the Conversations API stream."""
        await asyncio.sleep(0)

        # Extract conversation_id if present
        if 'conversation_id' in chunk and chunk['conversation_id']:
            state['conversation_id'] = chunk['conversation_id']
            self._set_conversation_id(context, chunk['conversation_id'])

        # Handle usage information
        if 'usage' in chunk:
            state['input_tokens'] = chunk['usage'].get('prompt_tokens', 0)
            state['output_tokens'] = chunk['usage'].get('completion_tokens', 0)

        # Process choices
        choices = chunk.get('choices', [])
        if not choices:
            return

        choice = choices[0]
        
        # Check for finish reason
        if choice.get('finish_reason'):
            finish_reason = choice['finish_reason']
            # Map tool_calls finish reason to tool_use for consistency
            if finish_reason == 'tool_calls':
                state['stop_reason'] = 'tool_use'
            else:
                state['stop_reason'] = finish_reason
            state['complete'] = True
            
            # Fire completion end event
            await self._raise_completion_end(context, request_payload, 
                                            stop_reason=state['stop_reason'],
                                            input_tokens=state['input_tokens'],
                                            output_tokens=state['output_tokens'])
            
            # Add assistant message to history if we have text content and no tool calls
            if state['collected_messages'] and not state['collected_tool_calls']:
                full_text = ''.join(state['collected_messages'])
                msg = {'role': 'assistant', 'content': full_text}
                context.chat_session.messages.append(msg)
                await self._raise_history_delta(context, [msg])
            
            return

        # Process delta
        delta = choice.get('delta', {})
        
        # Handle text content
        if 'content' in delta and delta['content']:
            content = delta['content']
            state['collected_messages'].append(content)
            await self._raise_text_delta(context, content)

        # Handle tool calls
        if 'tool_calls' in delta:
            await self._handle_tool_call_delta(delta['tool_calls'], state, context)

    async def _handle_tool_call_delta(self, tool_calls: List[Dict[str, Any]], state: Dict[str, Any], context: 'InteractionContext') -> None:
        """Handle tool call deltas from the stream."""
        for tool_call in tool_calls:
            index = tool_call.get('index', 0)
            
            # Ensure we have a slot for this tool call
            while len(state['collected_tool_calls']) <= index:
                state['collected_tool_calls'].append({})
                state['tool_json_buffers'].append("")

            current_tool_call = state['collected_tool_calls'][index]
            
            # Update tool call info
            if 'id' in tool_call:
                current_tool_call['id'] = tool_call['id']
                current_tool_call['type'] = 'function'
            
            if 'function' in tool_call:
                function = tool_call['function']
                if 'name' in function:
                    current_tool_call['name'] = function['name']
                if 'arguments' in function:
                    state['tool_json_buffers'][index] += function['arguments']

        # Update state for tool use
        if state['collected_tool_calls']:
            state['stop_reason'] = 'tool_use'
            await self._raise_tool_call_delta(context, state['collected_tool_calls'])

    async def _finalize_tool_calls(self, state: Dict[str, Any], context: 'InteractionContext') -> None:
        """Finalize tool calls after receiving a complete message."""
        if context.client_wants_cancel.is_set():
            self.logger.info("Client requested cancellation during tool call processing.")
            state['complete'] = True
            state['stop_reason'] = "client_cancel"
            return

        # Parse accumulated JSON for each tool call
        for i, tool_call in enumerate(state['collected_tool_calls']):
            if i < len(state['tool_json_buffers']):
                json_str = state['tool_json_buffers'][i]
                if json_str.strip():
                    try:
                        tool_call['function'] = {
                            'name': tool_call.get('name', ''),
                            'arguments': json.loads(json_str)
                        }
                    except json.JSONDecodeError as e:
                        self.logger.warning(f"Failed to parse tool arguments for {tool_call.get('name')}: {e}")
                        tool_call['function'] = {
                            'name': tool_call.get('name', ''),
                            'arguments': {}
                        }

        await self._raise_tool_call_start(context, state['collected_tool_calls'], vendor=self.vendor)

        # Execute tool calls
        tool_response_messages = await self.__tool_calls_to_messages(state, context)

        # Add tool response messages to history
        context.chat_session.messages.extend(tool_response_messages)

        await self._raise_tool_call_end(context, state['collected_tool_calls'],
                                       tool_response_messages, vendor=self.vendor)

    async def __tool_calls_to_messages(self, state: Dict[str, Any], context: 'InteractionContext') -> List[dict[str, Any]]:
        """Process tool calls and convert to message format."""
        tool_tasks: List[asyncio.Task] = []
        
        for tool_call in state['collected_tool_calls']:
            tool_name = tool_call.get('name')
            if not tool_name:
                continue
                
            callable_tool: AbstractCallableTool = context.tool_collection.tools.get(tool_name)
            if callable_tool:
                # Extract arguments
                input_args = {}
                if 'function' in tool_call and 'arguments' in tool_call['function']:
                    input_args = tool_call['function']['arguments']
                
                tool_tasks.append(callable_tool.call_as_task(
                    context=context,
                    tool_call_id=tool_call['id'],
                    tool_request=tool_call,
                    **input_args
                ))

        results = await asyncio.gather(*tool_tasks)
        
        # Build messages for OpenAI format
        assistant_message = {
            'role': 'assistant',
            'content': None,
            'tool_calls': []
        }
        
        for tool_call in state['collected_tool_calls']:
            args = tool_call.get('function', {}).get('arguments', {})
            # Ensure arguments are a JSON string
            if isinstance(args, dict):
                args = json.dumps(args)
            
            assistant_message['tool_calls'].append({
                'id': tool_call['id'],
                'type': 'function',
                'function': {
                    'name': tool_call.get('name', ''),
                    'arguments': args
                }
            })

        tool_response_messages = [assistant_message]
        
        for tool_result in results:
            tool_response_messages.append({
                'role': 'tool',
                'tool_call_id': tool_result.tool_call_id,
                'content': str(tool_result.result)
            })

        return tool_response_messages

    async def _generate_multi_modal_user_message(self, inputs: 'InteractionInputs') -> List[dict[str, Any]]:
        """Generate a multimodal message containing text, images, and file content."""
        contents = []

        # Add images
        for image in inputs.images:
            url = image.url
            if url is None and image.content is not None:
                url = f"data:{image.content_type};base64,{image.content}"
            
            if url is not None:
                contents.append({"type": "image_url", "image_url": {"url": url}})

        # Process file content
        if inputs.files:
            for file in inputs.files:
                text_content = file.get_text_content()
                if text_content:
                    file_name = file.file_name or "unknown file"
                    contents.append({
                        "type": "text",
                        "text": f"Content from file {file_name}:\n{text_content}"
                    })

        # Add the main text content
        main_text = inputs.text.content or ""
        contents.append({"type": "text", "text": main_text})

        return [{"role": "user", "content": contents}]


class AzureGPTConversationsRuntime(GPTConversationsRuntime):
    """Azure-specific implementation of GPTConversationsRuntime."""
    
    def __init__(self, client, env_provider: Optional[AbstractEnvProvider] = None, **kwargs) -> None:
        """Initialize Azure GPT Conversations Runtime."""
        super().__init__(client, env_provider, **kwargs)
        # Override API base URL for Azure
        azure_endpoint = self.env_provider.get_env("AZURE_OPENAI_ENDPOINT")
        if azure_endpoint:
            self.api_base_url = azure_endpoint.rstrip('/')
    
    @classmethod
    def client(cls, env_provider: Optional[AbstractEnvProvider] = None, **kwargs) -> AsyncAzureOpenAI:
        """Create an AsyncAzureOpenAI client using environment variables."""
        env_provider = ensure_env_provider(env_provider)
        kwargs['api_key'] = kwargs.get('api_key', env_provider.get_env("AZURE_OPENAI_API_KEY"))
        kwargs['azure_endpoint'] = kwargs.get('azure_endpoint', env_provider.get_env("AZURE_OPENAI_ENDPOINT"))
        kwargs['organization'] = kwargs.get('organization', env_provider.get_env("OPENAI_ORG_ID"))
        kwargs['project'] = kwargs.get('project', env_provider.get_env("OPENAI_PROJECT_ID"))
        kwargs['api_version'] = kwargs.get('api_version', env_provider.get_env("AZURE_OPENAI_API_VERSION"))
        kwargs['azure_ad_token'] = kwargs.get('azure_ad_token', env_provider.get_env("AZURE_OPENAI_AD_TOKEN"))
        return AsyncAzureOpenAI(**kwargs)
    
    async def _handle_conversations_stream(self, context: 'InteractionContext', request_payload: Dict[str, Any]) -> Dict[str, Any]:
        """Handle Azure-specific conversation streaming."""
        state = self._init_stream_state()
        state['interaction_id'] = context.interaction_id

        try:
            async with httpx.AsyncClient() as http_client:
                # Get Azure-specific credentials
                api_key = self.env_provider.get_env("AZURE_OPENAI_API_KEY")
                api_version = self.env_provider.get_env("AZURE_OPENAI_API_VERSION", "2024-02-15-preview")
                
                headers = {
                    "api-key": api_key,
                    "Content-Type": "application/json"
                }

                # Azure uses a different URL structure
                url = f"{self.api_base_url}/openai/conversations?api-version={api_version}"
                
                async with http_client.stream("POST", url, json=request_payload, headers=headers, timeout=300.0) as response:
                    response.raise_for_status()
                    
                    async for line in response.aiter_lines():
                        if not line or line.strip() == "":
                            continue
                        
                        if line.startswith("data: "):
                            line = line[6:]
                        
                        if line == "[DONE]":
                            break
                        
                        try:
                            chunk = json.loads(line)
                            await self._process_stream_chunk(chunk, state, context, request_payload)
                        except json.JSONDecodeError:
                            continue

                        if context.client_wants_cancel.is_set():
                            self.logger.info("Client requested cancellation.")
                            state['complete'] = True
                            state['stop_reason'] = "client_cancel"

                        if state['complete'] and state['stop_reason'] != 'tool_use':
                            await self._raise_interaction_end(context)
                            return state

                        elif state['complete'] and state['stop_reason'] == 'tool_use':
                            if state['collected_tool_calls']:
                                await self._finalize_tool_calls(state, context)

                            if state['stop_reason'] == 'client_cancel':
                                await self._raise_interaction_end(context)
                                return state

                            return state

                        await asyncio.sleep(0)

        except Exception as e:
            self.logger.exception(f"Exception during Azure OpenAI Conversations streaming: {e}", exc_info=True)
            await self._raise_system_event(context, f"Exception during Azure OpenAI Conversations streaming: {e}\n")
            state['complete'] = True
            state['stop_reason'] = "exception"

        return state
