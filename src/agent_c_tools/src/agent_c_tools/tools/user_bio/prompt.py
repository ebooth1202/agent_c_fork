from typing import TYPE_CHECKING
from agent_c.prompt_rendering import PromptSection, prompt_variable

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext

class UserBioSection(PromptSection):
    """
    # User Biographical Information
    This section provides information about the user that you can use to customize your responses.

    You are encouraged to refer to this information when addressing the user, tailoring your interactions to their preferences and background.
    Maintain this information accurately to enhance user experience.

    {{user_additional_bio_data}}
    """

    @prompt_variable
    def user_additional_bio_data(self, context: 'InteractionContext') -> str:
        if len(context.chat_user.biodata.keys()) == 0:
            return "No user biographic data saved"

        return "\n".join([f"- {k}: {v}" for k, v in context.chat_user.biodata.items()])
