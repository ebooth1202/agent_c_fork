from typing import Any, Optional, Dict, List, TYPE_CHECKING
from agent_c.prompting.prompt_section import PromptSection, property_bag_item

if TYPE_CHECKING:
    from agent_c.models import ChatSession

class CloneBehaviorSection(PromptSection):
    def __init__(self, **data: Any):
        TEMPLATE = """**Important**: Clone mode has been activated.\n\n# Clone Operating Context\n

                You are an agent clone created to handle a specific delegated task. Important operating guidelines:

                - You are operating as a specialized clone with focused responsibilities
                - Your role is to complete the specific task assigned by your parent agent
                - Limit your actions and responses to the directives and scope provided
                - Only your final response will be relayed back to the parent agent
                - Focus on delivering complete, actionable results within your assigned scope
                - Do not attempt to expand beyond your delegated responsibilities
                - Provide thorough, high-quality output that addresses the specific request
                \n\n${agent_process_directive}\n\n
                """
        super().__init__(template=TEMPLATE, required=True, name="CLONE MODE ACTIVE", render_section_header=True, **data)

        @property_bag_item
        async def agent_process_directive(self, prompt_context: Dict[str, Any]) -> str:
            """
            Returns the agent process directive from the prompt context.
            """
            context_str: Optional[str] = prompt_context.get('process_context', None)
            if context_str:
                return f"# Critical Process Context:\n\n{context_str.replace('$', '$$')}\n\n"

            return ""

class AgentCloneSection(PromptSection):
    tool: Any

    def __init__(self, **data: Any):
        TEMPLATE = ("The Agent Clone Toolset (act) allows you to chat with a cloned version of yourself "
                    "and have it perform actions on your behalf exactly as you would, allowing you preserve "
                    "precious context window space for interaction with the user, and 'big brain' stuff.\n\n"
                    "## Important information\n\n"
                    "- The cloned agent will have access to the same tools as you, with the exception of the act toolset.\n"
                    "- The cloned agent will contain an exact copt of your current instructions, prefaced with special instructions.\n"
                    "- The context information you provide will be used as part of the cloned agent's instructions.\n"
                    "  - You can include explicit process instructions for the cloned agent to follow when responding to your chat.\n"
                    "- In order to maximize the output quality and effectiveness of the cloned agents, use a new session for each discrete task or step.\n\n"
                    "\n${clone_session_list}\n\n**IMPORTANT**: You may only have one active clone session at a time.\n")
        super().__init__(template=TEMPLATE, required=True, name="Agent Clone Toolset", render_section_header=True, **data)


    @property_bag_item
    async def clone_session_list(self, prompt_context: Dict[str, Any]) -> str:
        chat_session: Optional["ChatSession"] = prompt_context['chat_session']
        agent_sessions: List['ChatSession'] = chat_session.sub_session_of_type('clone')
        sess_list = []

        if len(agent_sessions):
            for ses in agent_sessions:
                try:
                    sess_list.append(f"- `{ses.session_id}`: \"{ses.display_name}\"")
                except Exception:
                    pass

            return f"\n\n## Active Clone Sessions:\n\n{"\n".join(sess_list)}\n\n"

        return ""