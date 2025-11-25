from typing import List, Literal

from pydantic import Field

from . import BaseEvent
from agent_c_api.core.voice.models import AvailableVoiceModel

class SetAgentVoiceEvent(BaseEvent):
    """
    Event to set the voice for the current agent.

    Attributes:
        voice_id (str): The ID of the voice to set.
    """
    voice_id: str

class GetVoicesEvent(BaseEvent):
    """
    Event to request a list of available voices.

    This event does not require any additional data.
    """
    pass

class VoiceListEvent(BaseEvent):
    """
    Event to send a list of available voices.

    Attributes:
        voices (list): A list of available voices.
    """
    voices: List[AvailableVoiceModel]

class AgentVoiceChangedEvent(BaseEvent):
    """
    Event to notify that the agent voice has changed.

    Attributes:
        voice (AvailableVoiceModel): The updated voice of the agent.
    """
    voice: AvailableVoiceModel


class PushToTalkStartEvent(BaseEvent):
    """
    Event for the client to notify that it's starting to accept push-to-talk audio input.
    """
    event_type: str = Field( "ptt_start", description="The type of the event. Defaults to the snake case class name without event")

class PushToTalkEndEvent(BaseEvent):
    """
    Event for the client to notify that it's stopping accepting push-to-talk audio input.
    """
    event_type: str = Field( "ptt_end", description="The type of the event. Defaults to the snake case class name without event")

class SetVoiceInputMode(BaseEvent):
    """
    Sent by the client to set the voice input mode.
    """
    mode: Literal["ptt", "vad", "realtime"] = Field(..., description="The voice input mode, either 'ptt' for push-to-talk or 'vad' for voice activity detection.")

class VoiceInputSupportedEvent(BaseEvent):
    """
    Sent by the server to notify the client of the supported voice input modes.
    """
    modes: List[Literal["ptt", "vad", "realtime"]] = Field(["ptt"], description="The list of supported voice input modes, either 'ptt' for push-to-talk or 'vad' for voice activity detection.")

class ServerListeningEvent(BaseEvent):
    """
    Event to notify that the server is listening for audio input.

    This event does not require any additional data.
    """
    pass