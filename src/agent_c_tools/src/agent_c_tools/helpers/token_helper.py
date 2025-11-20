from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext


def is_content_too_large(content: str, context: 'InteractionContext', max_tokens: int = None) -> bool:
    if max_tokens is None:
        max_tokens = context.chat_session.agent_config.prompt_metadata.get('max_tool_content_tokens', 25000)

    return context.agent_runtime.count_tokens(content) > max_tokens

def token_count(content: str, context: 'InteractionContext') -> int:
    return context.agent_runtime.count_tokens(content)
