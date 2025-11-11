from typing import Any, Optional, TYPE_CHECKING

from agent_c.tools import Toolset
from .prompt import UserBioSection
from agent_c.tools.tool_decorator import agentc_tool
if TYPE_CHECKING:
    from agent_c.chat.models.user import ChatUser


class UserBioTools(Toolset):
    """
    Allows your agent to learn and remember personal information about you, such as your name and preferences.
    This helps your agent provide more personalized interactions and maintain relevant context about who you are
    across different conversations and sessions.
    """

    def __init__(self, **kwargs: Any):
        """Initialize MemoryTools with a MemorySection instance.

        Args:
            **kwargs (Any): Keyword arguments including those for ZepDependentToolset.
        """
        super().__init__(**kwargs, name='user')

        self.section = kwargs.get('section', UserBioSection())

    @agentc_tool()
    async def update_info(self, context: 'InteractionContext', first: Optional[str] = None, last: Optional[str] = None,
                               email: Optional[str] = None ) -> str:
        """
        Update system information about the user.

        Args:
            first (Optional[str]): The user's first name.
            last  (Optional[str]): The user's last name.
            email (Optional[str]): The user's email address.
        Returns:
            str: Confirmation message indicating the update status.
        """
        chat_user: 'ChatUser' = tool_context.get('chat_user')

        if first is not None:
            chat_user.first_name = first
            chat_user.touch()

        if last is not None:
            chat_user.last_name = last
            chat_user.touch()

        if email is not None:
            chat_user.email = email
            chat_user.touch()

        if not chat_user.dirty:
            return "You need to supply a value to update"

        return "User record updated"

    @agentc_tool()
    async def set_user_bio_data(self, context: 'InteractionContext', key: str, value: str) -> str:
        """
        Set additional biographic  for the user.

        Args:
            key (str): The biodata key to set.
            value (str): The biodata value to set.

        Returns:
            str: Confirmation message indicating the biodata has been set.
        """
        chat_user: 'ChatUser' = tool_context.get('chat_user')
        chat_user.biodata[key] = value
        chat_user.touch()

        return f"User biodata '{key}' set to '{value}'"

    @agentc_tool()
    async def clear_user_bio_data(self, context: 'InteractionContext', key: str) -> str:
        """
        Clear additional biodata for the user.

        Args:
            key (str): The biodata key to clear.

        Returns:
            str: Confirmation message indicating the biodata has been cleared.
        """
        chat_user: 'ChatUser' = tool_context.get('chat_user')
        if key in chat_user.biodata:
            del chat_user.biodata[key]
            chat_user.touch()
            return f"User biodata '{key}' cleared"
        else:
            return f"User biodata '{key}' not found"

Toolset.register(UserBioTools)
