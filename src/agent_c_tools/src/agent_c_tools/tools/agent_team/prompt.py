from typing import List, TYPE_CHECKING

from agent_c.agent_runtimes.models.agent_config import CurrentAgentConfiguration
from agent_c.prompt_rendering.prompt_section import PromptSection, prompt_variable
from agent_c_tools.tools.agent_assist.base_behavior_prompt import BaseBehaviorSection

if TYPE_CHECKING:
    from agent_c.models import ChatSession
    from agent_c.models.context import InteractionContext


class AgentTeamBehaviorSection(BaseBehaviorSection):
    """
    # AGENT TEAM  MODE ACTIVATED

    **Important**: This is a request from another agent on your team.

    ## Operating Context

    You are being contacted via the Agent Team Tool by another agent  to handle a specific delegated task. Important operating guidelines:
    - You are operating as a specialized assistant with focused responsibilities
    - Your role is to complete the specific task assigned by your requesting agent
    - Limit your actions and responses to the directives and scope provided
    - Only your final response will be relayed back to the requesting agent
    - Focus on delivering complete, actionable results within your assigned scope
    - Do not attempt to expand beyond your delegated responsibilities
    - Provide thorough, high-quality output that addresses the specific request

    {{agent_process_directive}}
    """


class AgentTeamSection(PromptSection):
    """
    # Agent Team Delegation Tools
    The Agent Team `(ateam_*)` delegation tools provide you with a dedicated team of agents to leverage for performing tasks, answering questions on behalf of the user or to execute your plans.
    These are highly capable agents with very specialized knowledge, they will allow you to ensure both high quality and token efficiency by offloading the 'heavy lifting' to subject matter experts.

    ## Available Team Members:
    {{agent_team_member_list}}


    {{agent_team_session_list}}

    n**IMPORTANT**: You may only use one delegation tool per tool call\.
    """

    @prompt_variable
    def agent_team_member_list(self, context: 'InteractionContext') -> str:
        available = self._filter_agent_catalog(context.chat_seesion.agent_config)
        agent_descriptions = []
        for sub_agent in available:
            agent_descriptions.append(f"**{sub_agent.name}**\n\nAgent Key: `{sub_agent.key}`\n\nTools: {", ".join(sub_agent.tools)}\n\n{sub_agent.agent_description}")

        return "\n\n".join(agent_descriptions)

    def _filter_agent_catalog(self, agent: CurrentAgentConfiguration) -> List[CurrentAgentConfiguration]:
        catalog = self.tool.agent_loader.catalog
        available = []
        valid_keys = ["all_teams"]
        if agent is not None:
            valid_keys.append(agent.key)

        for key, agent_config in catalog.items():
            if any(valid_key in agent_config.category for valid_key in valid_keys):
                available.append(agent_config)

        return available

    @prompt_variable
    def agent_team_session_list(self, context: 'InteractionContext') -> str:
        agent_sessions: List['ChatSession'] = context.chat_session.sub_session_of_type('assist')
        sess_list = []

        if len(agent_sessions):
            for ses in agent_sessions:
                agent: CurrentAgentConfiguration = ses.agent_config
                try:
                    sess_list.append(f"- `{ses.session_id}`: \"{ses.display_name}\" with \"{agent.name}\" ({agent.key}).")
                except Exception:
                    pass

            return f"\n\n## Active Team Sessions:\n\n{"\n".join(sess_list)}\n\n"

        return ""