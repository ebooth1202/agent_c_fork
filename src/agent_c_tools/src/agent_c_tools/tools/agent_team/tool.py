from typing import Any
from agent_c.toolsets.tool_set import Toolset
from agent_c_tools.tools.agent_assist.tool import AgentAssistTools

from .prompt import AgentTeamSection, AgentTeamBehaviorSection

class AgentTeamTools(AgentAssistTools):
    """
    Enables your agent to collaborate as part of a structured team of AI agents, each with specific roles
    and expertise. Your agent can coordinate with team members, delegate tasks to specialists, and work
    together on complex multi-faceted projects that require diverse skills and perspectives.
    """
    def __init__(self, **kwargs: Any):
        if not 'name' in kwargs:
            kwargs['name'] = 'ateam'

        if 'delegation_type' not in kwargs:
            kwargs['delegation_type'] = 'team'

        if 'delegation_type' not in kwargs:
            kwargs['delegation_type'] = 'clone'

        if 'section' not in kwargs:
            kwargs['section'] = AgentTeamSection(tool=self)

        if 'behavior_section' not in kwargs:
            kwargs['behavior_section'] = AgentTeamBehaviorSection()

        if 'message_prefix' not in kwargs:
            kwargs['message_prefix'] = "# Agent Team Tool Notice\nThe following request is from another agent on your team. The agent is delegating a task for YOU the expert.\n\n---\n\n"

        super().__init__(section=AgentTeamSection(tool=self), **kwargs)


# Register the toolset
Toolset.register(AgentTeamTools, required_tools=['WorkspaceTools'])