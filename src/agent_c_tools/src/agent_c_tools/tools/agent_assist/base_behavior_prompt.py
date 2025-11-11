from typing import Any, Optional,  List, TYPE_CHECKING
from agent_c.prompt_rendering.prompt_section import PromptSection, prompt_variable

if TYPE_CHECKING:
    from agent_c.models.context.interaction_context import InteractionContext

class BaseBehaviorSection(PromptSection):

    @prompt_variable
    def agent_process_directive(self, context: 'InteractionContext') -> str:
        """
        Returns the agent process directive from the prompt context.
        """
        context_str: Optional[str]  = context.chat_session.metadata.get('agent_process_directive', None)
        if context_str:
            return f"## Critical Process Context:\n\n{context_str}\n\n"

        return ""
