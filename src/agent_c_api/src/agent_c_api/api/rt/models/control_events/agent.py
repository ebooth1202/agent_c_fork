from typing import List

from pydantic import Field

from agent_c.agent_runtimes.models.runtime_events import BaseEvent
from agent_c.agent_runtimes.models.agent_config import CurrentAgentConfiguration, AgentCatalogEntry

class GetAgentsEvent(BaseEvent):
    """
    Event to request a list of available agents.

    This event does not require any additional data.
    """
    pass

class AgentListEvent(BaseEvent):
    """
    Event to send a list of available agents.

    Attributes:
        agents (list): A list of available agent keys.
    """
    agents: List[AgentCatalogEntry]

class SetAgentEvent(BaseEvent):
    """
    Event to set the agent for the current session.

    Attributes:
        agent_key (str): The key of the agent to set.
    """
    agent_key: str

class AgentConfigurationChangedEvent(BaseEvent):
    """
    Event to notify that the agent configuration has changed.

    Attributes:
        agent_config (CurrentAgentConfiguration): The new agent configuration.
    """
    agent_config: CurrentAgentConfiguration

class SetAgentToolsEvent(BaseEvent):
    """
    Event to set the tools for the current agent.
    Once received the server will send an updated agent configuration with the current tools equipped.
    IMPORTANT: Just because a tool was requested to be equipped doesn't mean it was successfully equipped.
               clients should wait for the AgentConfigurationChangedEvent to get the actual list of equipped tools.

    Any errors will be sent as a system message to tu user.

    Attributes:
        tools (List[str]): The toolset names that should be equipped.
    """
    tools: List[str] = Field(default_factory=list)