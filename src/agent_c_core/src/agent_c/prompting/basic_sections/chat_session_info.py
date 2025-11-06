from typing import TYPE_CHECKING
from agent_c.prompting.prompt_section import PromptSection, prompt_variable

if TYPE_CHECKING:
    from agent_c.models.context.interaction_context import InteractionContext


class ChatSessionInformationSection(PromptSection):
    """
    ## Chat Session / User Information

    - Current time: `{{timestamp}}`
    {{chat_session_info}}
    {{chat_session_user_info}}
    """
    @prompt_variable
    def chat_session_info(self, context: 'InteractionContext') -> str:
        session_name = context.chat_session.session_name or "ALERT! This session has no name!  Use `bridge_set_session_name` to set a name once you know the topic of the session."
        session_data = f"- Session ID: {context.chat_session.session_id}\n- Session Name: {session_name}\n"
        return session_data

    @prompt_variable
    def chat_session_user_info(self, context: 'InteractionContext') -> str:
        groups: str = ", ".join(context.chat_user.groups) if context.chat_user.groups else "None"
        user_data = f"- User Name: {context.chat_user.user_name}\n- Name: {context.chat_user.first_name} {context.chat_user.last_name}\n- Email: {context.chat_user.email}\n- Groups: {groups}\n"

        return user_data
