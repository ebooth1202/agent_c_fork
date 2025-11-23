# GPT Conversations Runtime

## Overview

The `GPTConversationsRuntime` is an Agent C runtime implementation that uses OpenAI's Conversations API for stateful conversations with automatic context management. This runtime follows the same patterns as the Claude runtime but is adapted for OpenAI's API structure.

## Key Features

- **Stateful Conversations**: Automatically manages conversation IDs across multiple interactions
- **InteractionContext Support**: Fully updated to use the new `InteractionContext` pattern
- **Tool Support**: Full support for function calling with automatic tool execution
- **Multimodal Input**: Supports text, images, and file uploads
- **Streaming**: Real-time streaming of responses with proper event handling
- **Error Handling**: Automatic retry logic with exponential backoff for rate limits and timeouts
- **Cancellation Support**: Respects client cancellation requests

## Conversation ID Management

The runtime automatically manages conversation IDs:

1. **First Interaction**: No conversation ID is sent; the API returns one in the response
2. **Subsequent Interactions**: The conversation ID is retrieved from chat session metadata and included in requests
3. **Storage**: Conversation IDs are stored in `context.chat_session.metadata['openai_conversation_id']`
4. **Session Tracking**: The chat session ID is included in conversation metadata for tracking

## Environment Variables

The runtime uses the following environment variables:

- `OPENAI_API_KEY`: Your OpenAI API key (required)
- `OPENAI_ORG_ID`: Your OpenAI organization ID (optional)
- `OPENAI_PROJECT_ID`: Your OpenAI project ID (optional)
- `OPENAI_BASE_URL`: Custom base URL for the API (optional, defaults to `https://api.openai.com/v1`)
- `AGENT_C_DEFAULT_GPT_MODEL`: Default model to use (defaults to `gpt-4o`)
- `OPENAI_API_BASE_URL`: Override for the base URL used in conversation requests

## Usage

### Basic Initialization

```python
from agent_c.agent_runtimes.runtimes.gpt_conversations import GPTConversationsRuntime

# Create a runtime instance
runtime = GPTConversationsRuntime.client()
```

### With Custom Configuration

```python
from agent_c.util.os_env_provider import OSEnvProvider

env_provider = OSEnvProvider()
client = GPTConversationsRuntime.client(env_provider=env_provider)
runtime = GPTConversationsRuntime(client=client, env_provider=env_provider)
```

### Running an Interaction

```python
from agent_c.agent_runtimes.models.interaction_context import InteractionContext

# Create an interaction context
context = InteractionContext(
    chat_user=user,
    chat_session=session,
    client_wants_cancel=cancel_event,
    # ... other parameters
)

# Run the chat interaction
messages = await runtime.chat(context)
```

## Differences from Standard GPT Runtime

The `GPTConversationsRuntime` differs from the standard `GPTAgentRuntime` in several ways:

1. **API Endpoint**: Uses `/conversations` instead of `/chat/completions`
2. **Stateful**: Maintains conversation state across interactions via conversation IDs
3. **InteractionContext**: Fully migrated to use `InteractionContext` instead of kwargs
4. **Context Management**: Automatic conversation context management by the API
5. **Metadata Tracking**: Includes chat session metadata in API requests

## Comparison to Claude Runtime

The implementation follows similar patterns to `ClaudeAgentRuntime`:

- Uses `InteractionContext` throughout
- Similar event raising patterns (`_raise_interaction_start`, `_raise_text_delta`, etc.)
- Comparable tool calling workflow
- Equivalent error handling and retry logic
- Similar streaming chunk processing

### Key Differences from Claude

- **No Think Tool**: Special handling for think tools (present in Claude) is not implemented
- **Simpler Content Model**: OpenAI uses plain text content instead of Claude's content blocks
- **API Format**: Different streaming format and tool call structure
- **Conversation IDs**: Unique to the Conversations API

## Event Flow

The runtime emits the following events during an interaction:

1. `interaction_start`: When the interaction begins
2. `completion_start`: When a completion request starts
3. `system_prompt`: The rendered system prompt
4. `text_delta`: Streaming text content as it arrives
5. `tool_call_delta`: Tool call information as it streams
6. `tool_call_start`: When tool execution begins
7. `tool_call_end`: When tool execution completes
8. `completion_end`: When a completion finishes
9. `history_delta`: When messages are added to history
10. `interaction_end`: When the interaction completes

## Tool Calling

Tool calls are processed as follows:

1. **Streaming**: Tool call information streams in as deltas
2. **Accumulation**: Function arguments are accumulated as JSON strings
3. **Parsing**: Arguments are parsed when the tool call completes
4. **Execution**: Tools are executed in parallel using asyncio.gather
5. **Response**: Tool results are formatted and added to the message history

## Error Handling

The runtime handles several error scenarios:

- **Rate Limits**: Automatic retry with exponential backoff
- **Timeouts**: Retry with increasing delays
- **Overload**: Detects overload errors and retries appropriately
- **Cancellation**: Respects client cancellation at multiple checkpoints
- **Invalid Responses**: Gracefully handles malformed JSON in streams

## Azure Support

An Azure-specific variant is available:

```python
from agent_c.agent_runtimes.runtimes.gpt_conversations import AzureGPTConversationsRuntime

runtime = AzureGPTConversationsRuntime.client()
```

Azure-specific environment variables:
- `AZURE_OPENAI_API_KEY`
- `AZURE_OPENAI_ENDPOINT`
- `AZURE_OPENAI_API_VERSION`
- `AZURE_OPENAI_AD_TOKEN`

## Known Limitations

1. **Conversations API Availability**: The Conversations API may be in beta or limited availability
2. **Audio Support**: Unlike the standard GPT runtime, audio modalities are not yet implemented
3. **Reasoning Models**: Special handling for o1/o3 reasoning models is not included
4. **Extended Thinking**: No special handling for extended thinking/reasoning budgets

## Future Enhancements

Potential areas for improvement:

- Add support for audio inputs/outputs
- Implement reasoning model support (o1, o3 series)
- Add support for vision models with detailed image analysis
- Implement conversation management features (list, delete, etc.)
- Add support for conversation metadata retrieval
- Implement conversation branching/forking

## Testing

When testing this runtime:

1. Verify conversation IDs are properly stored and retrieved
2. Test tool calling with multiple tools
3. Verify streaming works correctly
4. Test cancellation at various stages
5. Validate error handling and retries
6. Check multimodal inputs (images, files)

## Troubleshooting

### Conversation ID Not Persisting

Check that `context.chat_session.metadata` is being properly persisted between interactions.

### Tool Calls Failing

Verify that:
- Tools are properly registered in `context.tool_collection`
- Tool schemas are in OpenAI format
- Tool function signatures match the schema

### Streaming Issues

Ensure that:
- The API endpoint supports Server-Sent Events (SSE)
- Network allows long-lived connections
- Timeouts are appropriately configured

### Authentication Errors

Verify that:
- `OPENAI_API_KEY` is set correctly
- Organization and project IDs (if used) are valid
- API endpoint URL is correct
