from typing import Any,  Optional, TYPE_CHECKING

from agent_c.prompting.prompt_section import PromptSection, property_bag_item

if TYPE_CHECKING:
    from agent_c.models import ChatSession, ChatUser


class EnvironmentInfoSection(PromptSection):
    """
    This class represents a section that provides runtime environment information to the agent,
    including the current timestamp, environment name, session info, and voice mode settings.
    Args:
        **data (Any): Additional keyword arguments passed to the PromptSection during initialization.
    """

    def __init__(self, **data: Any) -> None:
        """
        Initializes the EnvironmentInfoSection with template, environment rules, and other relevant data.

        Args:
            **data (Any): Data passed to customize the prompt section.
                          This can include overrides for the 'template', 'voice_tools', and 'env_rules' attributes.
        """
        TEMPLATE: str =  "- Current time: `{{timestamp}}`\n{{session_info}}"
        super().__init__(template=TEMPLATE, name="Session Info", **data)


    @property_bag_item
    async def session_info(self, context) -> str:
        """
        Generates a string representation of the current chat session's information and metadata,
        excluding AI-internal metadata.

        Returns:
            str: Formatted session information.
        """
        chat_session: Optional['ChatSession'] = context.get('chat_session', None)
        if chat_session is None:
            return ""

        session_name = chat_session.session_name or "ALERT! This session has no name!  Use `bridge_set_session_name` to set a name once you know the topic of the session."

        session_data = f"- Session ID: {chat_session.session_id}\n- Session Name: {session_name}\n"
        chat_user: 'ChatUser' = context['chat_user']
        groups: str = ", ".join(chat_user.groups) if chat_user.groups else "None"
        user_data = f"- User Name: {chat_user.user_name}\n- Groups: {groups}\n"

        return  f"{session_data}\n{user_data}"

