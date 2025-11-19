from typing import List, TYPE_CHECKING

from agent_c.agent_runtimes.models.agent_config import CurrentAgentConfiguration
from agent_c.prompt_rendering.prompt_section import PromptSection, prompt_variable
from agent_c_tools.tools.agent_assist.base_behavior_prompt import BaseBehaviorSection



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