from typing import List

from . import BaseEvent
from agent_c.models.heygen import Avatar, HeygenAvatarSessionData, NewSessionRequest

class GetAvatarsEvent(BaseEvent):
    """
    Event to request a list of available avatars.

    This event does not require any additional data.
    """
    pass

class AvatarListEvent(BaseEvent):
    avatars: List[Avatar]

class SetAvatarSessionEvent(BaseEvent):
    """
    Contains the access token and avatar session ID to allow the server to drive the HeyGen avatar speech.
    """
    access_token: str
    avatar_session_id: str

class SetAvatarEvent(BaseEvent):
    """
    Event to set the avatar for the current session.

    Attributes:
        avatar_id (str): The ID of the avatar to set.
    """
    avatar_id: str
    quality: str = "medium"
    video_encoding: str = "H264"

class AvatarConnectionChangedEvent(BaseEvent):
    avatar_session_request: NewSessionRequest
    avatar_session: HeygenAvatarSessionData