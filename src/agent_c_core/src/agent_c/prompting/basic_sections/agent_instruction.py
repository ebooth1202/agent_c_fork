from typing import TYPE_CHECKING

from agent_c.prompting.prompt_section import PromptSection, prompt_variable

if TYPE_CHECKING:
    from agent_c.models.context.interaction_context import InteractionContext


class AgentInstructionSection(PromptSection):
    """{{agent_instructions}}"""

    @prompt_variable
    def agent_instructions(self, context: 'InteractionContext') -> str:
        return context.chat_session.agent_config.persona
