from typing import Union

ChatUserOrUserID = Union['AbstractChatUser', str]

def ensure_user_id(chat_user: ChatUserOrUserID) -> str:
    """Get the user ID from a ChatUserOrUserID."""
    if hasattr(chat_user, 'user_id'):
        return chat_user.user_id
    return chat_user

ChatSessionOrSessionID = Union['AbstractChatSession', str]

def ensure_session_id(session: ChatSessionOrSessionID) -> str:
    if hasattr(session, 'session_id'):
        return session.session_id
    return session

StringOrTemplate = Union[str, 'AbstractJinjaLikeTemplate']
def ensure_string_not_template(value: StringOrTemplate) -> str:
    if hasattr(value, 'template'):
        return value.template

    return value
