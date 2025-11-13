from typing import Any, List, TYPE_CHECKING
from agent_c.prompt_rendering.prompt_section import PromptSection, prompt_variable
from agent_c_tools.tools.agent_assist.base_behavior_prompt import BaseBehaviorSection

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.agent_config import CurrentAgentConfiguration
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext
    from agent_c.models.chat_history import ChatSession

class AssistantBehaviorSection(BaseBehaviorSection):
    """
    # AGENT ASSIST MODE ACTIVATED
    **Important**: Agent Assist mode has been activated.\n\n# Assistant Operating Context You are being contacted via the Agent Assist Tool by another agent to handle a specific delegated task.

    - You are operating as a specialized assistant with focused responsibilities
    - Your role is to complete the specific task assigned by your requesting agent
    - Limit your actions and responses to the directives and scope provided
    - Only your final response will be relayed back to the requesting agent
    - Focus on delivering complete, actionable results within your assigned scope
    - Do not attempt to expand beyond your delegated responsibilities
    - Provide thorough, high-quality output that addresses the specific request

    {{agent_process_directive}}
    """

class AgentAssistSection(PromptSection):
    """
    # Agent Assist Delegation Tools
    The Agent Assist ('aa_*`) delegation tools allow you to leverage other agents to perform tasks, answer questions"on behalf of the user or to execute your plans..
    These are highly capable agents with very specialized knowledge, they will allow you to ensure both high quality and token efficiency by offloading the 'heavy lifting' to subject matter experts.

    ## Available Agent IDS:

    {{assistant_agent_list}}

    ## Interaction Guidelines:
    - The user will often use casual languages such as `ask cora to do X`.
      - If only one agent persona matches that name than use that agent ID to make an`aa_` tool call.
      - If more than one name matches, inform the user of the ambiguity and list the roles available.
        - For example: I'm sorry, do you mean 'Cora the Agent C core dev' or 'Cora the Fast API dev'?

    {{agent_assist_session_list}}

    **IMPORTANT**: You may only use one delegation tool  per tool call
    """

    tool: Any

    @prompt_variable
    def assistant_agent_list(self, _) -> str:
        available = self._filter_agent_catalog()
        agent_descriptions = []
        for sub_agent in available:
            tool_list = ", ".join(sub_agent.tools) if sub_agent.tools else "None"
            agent_descriptions.append(f"**{sub_agent.name}**\n\nAgent Key: `{sub_agent.key}`\n\nTools: {tool_list}\n\n{sub_agent.agent_description}\n\n")

        return "\n\n---\n\n".join(agent_descriptions)

    def _filter_agent_catalog(self) -> List['CurrentAgentConfiguration']:
        catalog = self.tool.agent_loader.catalog
        available = []
        valid_keys = ["agent_assist"]

        for key, agent_config in catalog.items():
            if any(valid_key in agent_config.category for valid_key in valid_keys):
                available.append(agent_config)

        return available

    @prompt_variable
    def agent_assist_session_list(self, context: 'InteractionContext') -> str:
        agent_sessions: List['ChatSession'] = context.chat_session.sub_session_of_type('assist')
        sess_list = []

        if len(agent_sessions):
            for ses in agent_sessions:
                agent: 'CurrentAgentConfiguration'  = ses.agent_config
                try:
                    sess_list.append(f"- `{ses.session_id}`: \"{ses.display_name}\" with \"{agent.name}\" ({agent.key}).")
                except Exception:
                    pass

            return f"\n\n## Active Agent Assist Sessions:\n\n{"\n".join(sess_list)}\n\n"

        return ""