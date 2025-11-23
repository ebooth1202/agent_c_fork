from typing import Any, Optional, TYPE_CHECKING, Dict

from agent_c.tools import Toolset
from agent_c.tools.tool_decorator import agentc_tool

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext


class UserBioTools(Toolset):
    """
    Allows your agent to learn and remember personal information about you, such as your name and preferences.
    This helps your agent provide more personalized interactions and maintain relevant context about who you are
    across different conversations and sessions.
    """

    def __init__(self, **kwargs: Any):
        """Initialize UserBioTools.

        Args:
            **kwargs (Any): Keyword arguments for Toolset.
        """
        super().__init__(**kwargs, name='user', provider='agent_c')

    def populate_render_variables(self, context: 'InteractionContext', data: Dict[str, Any]):
        """Add custom variables for block templates."""
        if len(context.chat_user.biodata.keys()) == 0:
            data["user_biodata_list"] = "No additional biographical data stored."
        else:
            data["user_biodata_list"] = "\n".join(
                [f"- **{k}**: {v}" for k, v in context.chat_user.biodata.items()]
            )

    @agentc_tool()
    async def update_info(
        self,
        context: 'InteractionContext',
        first: Optional[str] = None,
        last: Optional[str] = None,
        email: Optional[str] = None
    ) -> str:
        """
        Update system information about the user.

        Args:
            first: The user's first name.
            last: The user's last name.
            email: The user's email address.

        Returns:
            str: Confirmation message indicating the update status.
        """
        updated_fields = []

        if first is not None:
            context.chat_user.first_name = first
            context.chat_user.touch()
            updated_fields.append("first name")

        if last is not None:
            context.chat_user.last_name = last
            context.chat_user.touch()
            updated_fields.append("last name")

        if email is not None:
            context.chat_user.email = email
            context.chat_user.touch()
            updated_fields.append("email")

        if not updated_fields:
            return "You need to supply at least one value to update (first, last, or email)."

        return f"User record updated: {', '.join(updated_fields)}."

    @agentc_tool()
    async def set_user_bio_data(
        self,
        context: 'InteractionContext',
        key: str,
        value: str
    ) -> str:
        """
        Set additional biographical data for the user.

        Args:
            key: The biodata key to set.
            value: The biodata value to set.

        Returns:
            str: Confirmation message indicating the biodata has been set.
        """
        context.chat_user.biodata[key] = value
        context.chat_user.touch()

        return f"User biodata '{key}' set to '{value}'."

    @agentc_tool()
    async def clear_user_bio_data(
        self,
        context: 'InteractionContext',
        key: str
    ) -> str:
        """
        Clear additional biodata for the user.

        Args:
            key: The biodata key to clear.

        Returns:
            str: Confirmation message indicating the biodata has been cleared.
        """
        if key in context.chat_user.biodata:
            del context.chat_user.biodata[key]
            context.chat_user.touch()
            return f"User biodata '{key}' has been cleared."
        else:
            return f"User biodata '{key}' not found. Nothing to clear."
