import yaml
from typing import TYPE_CHECKING
from agent_c.prompt_rendering import PromptSection, prompt_variable

if TYPE_CHECKING:
    from agent_c.models.context import InteractionContext

class MemorySection(PromptSection):
    """
    # Memory
    This section displays memory information you have stored for the current session and user.
    Use `memory_store` to update this information, either by user request or when you have a need to store something outside of the chat log.
    The data has have been converted to YAML below for readability

    ## Memory data (Session):
    "```yaml
    {{session_memory}}
    ```

    ## Memory data (User):
    "```yaml
    {{user_memory}}
    ```
    """

    @prompt_variable
    def session_memory(self, context: 'InteractionContext') -> str:
        return yaml.dump(context.chat_session.get_agent_memory_store(), allow_unicode=True, sort_keys=True)

    @prompt_variable
    def user_memory(self, context:'InteractionContext') -> str:
        return yaml.dump(context.chat_user.get_agent_memory_store(), allow_unicode=True, sort_keys=True)