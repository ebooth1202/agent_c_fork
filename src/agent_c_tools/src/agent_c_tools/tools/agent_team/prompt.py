from typing import Any, Optional, Dict, List, TYPE_CHECKING

from agent_c.models.agent_config import CurrentAgentConfiguration
from agent_c.prompting.prompt_section import PromptSection, property_bag_item

if TYPE_CHECKING:
    from agent_c.models import ChatSession


class AgentTeamBehaviorSection(PromptSection):
    def __init__(self, **data: Any):
        TEMPLATE = ("**Important**: This is a request from anther agent on your team.\n\n# Operating Context\n\n"
                    "You are being contacted via the Agent Team Tool by another agent  to handle a specific delegated task. Important operating guidelines:\n\n"
                    "- You are operating as a specialized assistant with focused responsibilities\n""
                    "- Your role is to complete the specific task assigned by your requesting agent\n"
                    "- Limit your actions and responses to the directives and scope provided\n""
                    "- Only your final response will be relayed back to the requesting agent\n"
                    "- Focus on delivering complete, actionable results within your assigned scope\n""
                    "- Do not attempt to expand beyond your delegated responsibilities\n""
                    "- Provide thorough, high-quality output that addresses the specific request\nn"
                    "\n{{agent_process_directive}}\n\n")

        super().__init__(template=TEMPLATE, required=True, name="AGENT ASSIST MODE ACTIVE", render_section_header=True, **data)

    @property_bag_item
    async def agent_process_directive(self, prompt_context: Dict[str, Any]) -> str:
        """
        Returns the agent process directive from the prompt context.
        """
        context_str: Optional[str]  = prompt_context.get('process_context', None)
        if context_str:
            return f"# Critical Process Context:\n\n{context_str}\n\n"
        return ""


class AgentTeamSection(PromptSection):
    tool: Any

    def __init__(self, **data: Any):

        TEMPLATE = ("The Agent Team Toolset (ateam) provides you with a dedicated team of agents to leverage for performing tasks, answering questions "
                    "on behalf of the user or to execute your plans. These are highly capable agents with very specialized knowledge, they will allow "
                    "you to ensure both high quality and token efficiency by offloading the 'heavy lifting' to subject matter experts.\n\n"
                    "## Available Team Members:\n{{agent_team_member_list}}\n\n"
                    "{{agent_team_session_list}}\n\n**IMPORTANT**: You may only communicate with one agent per tool call\.")
        super().__init__(template=TEMPLATE, required=True, name="Agent Assist", render_section_header=True, **data)

    @property_bag_item
    async def agent_team_member_list(self, prompt_context: Dict[str, Any]) -> str:
        agent_config = prompt_context.get('agent_config')
        available = self._filter_agent_catalog(agent_config)
        agent_descriptions = []
        for sub_agent in available:
            agent_descriptions.append(f"**{sub_agent.name}**\n\nAgent Key: `{sub_agent.key}`\n\nTools: {", ".join(sub_agent.tools)}\n\n{sub_agent.agent_description}")

        return "\n\n".join(agent_descriptions)

    def _filter_agent_catalog(self, agent: Optional[CurrentAgentConfiguration]) -> List[CurrentAgentConfiguration]:
        catalog = self.tool.agent_loader.catalog
        available = []
        valid_keys = ["all_teams"]
        if agent is not None:
            valid_keys.append(agent.key)

        for key, agent_config in catalog.items():
            if any(valid_key in agent_config.category for valid_key in valid_keys):
                available.append(agent_config)

        return available

    @property_bag_item
    async def agent_team_session_list(self, prompt_context: Dict[str, Any]) -> str:
        chat_session: Optional["ChatSession"] = prompt_context['chat_session']
        agent_sessions: List['ChatSession'] = chat_session.sub_session_of_type('assist')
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