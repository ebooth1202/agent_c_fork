from pydantic import Field
from typing import Optional, Any

from agent_c.agent_runtimes.models.runtime_events import BaseEvent


class UserTurnStartEvent(BaseEvent):
    """
    Event to notify that the client we're accepting user input

    This event does not require any additional data.
    """
    pass

class UserTurnEndEvent(BaseEvent):
    """
    Event to notify that the client we're accepting user input

    This event does not require any additional data.
    """
    pass

class ErrorEvent(BaseEvent):
    """
    Event to send an error message.

    Attributes:
        message (str): The error message to send.
    """
    message: str
    source: Optional[str] = None

class PingEvent(BaseEvent):
    """
    Event to check if the connection is alive.

    This event does not require any additional data.
    """
    pass

class PongEvent(BaseEvent):
    """
    Event to respond to a ping event.

    This event does not require any additional data.
    """
    pass


class ClientWantsCancelEvent(BaseEvent):
    """
    Event sent by the client to notify that it wants to cancel the current agent response.
    """
    pass

class CancelledEvent(BaseEvent):
    """
    Event sent by the server to notify that the current agent response has been cancelled.
    """
    pass

class UISessionIDChangedEvent(BaseEvent):
    """
    Event sent by the server to notify that the UI session ID has changed.
    This can happen when the client connects with a session ID that doesn't exist, and a new session is created.
    Or when the user opens a new tab when they've already logged in in another tab and there's no ui_session_id in memory.
    The client should update its stored session ID to the new value.

    Attributes:
        ui_session_id (str): The new UI session ID.
    """
    type: str = Field( 'ui_session_id_changed`', description="The type of the event. Defaults to the snake case class name without event")
    ui_session_id: str

    def __init__(self, **data: Any) -> None:
        data['type'] = 'ui_session_id_changed'
        super().__init__(**data)