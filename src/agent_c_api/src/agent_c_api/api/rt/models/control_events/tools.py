from typing import List

from . import BaseEvent
from agent_c.models.client_tool_info import ClientToolInfo

class GetToolCatalogEvent(BaseEvent):
    """
    Event to request the tool catalog.

    This event does not require any additional data.
    """
    pass

class ToolCatalogEvent(BaseEvent):
    """
    Event to send the tool catalog.

    Attributes:
        tools (list): A list of available tools.
    """
    tools: List[ClientToolInfo]