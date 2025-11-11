from typing import Any, List, TYPE_CHECKING
from agent_c.prompt_rendering.prompt_section import PromptSection, prompt_variable
from agent_c_tools.tools.agent_assist.base_behavior_prompt import BaseBehaviorSection

if TYPE_CHECKING:
    from agent_c.models import ChatSession
    from agent_c.models.context import InteractionContext

class CloneBehaviorSection(BaseBehaviorSection):
    """
    # AGENT CLONE MODe ACTIVATED
    **Important**: Clone mode has been activated.\n\n# Clone Operating Context\n

    You are an agent clone created to handle a specific delegated task. Important operating guidelines:

    - You are operating as a specialized clone with focused responsibilities
    - Your role is to complete the specific task assigned by your parent agent
    - Limit your actions and responses to the directives and scope provided
    - Only your final response will be relayed back to the parent agent
    - Focus on delivering complete, actionable results within your assigned scope
    - Do not attempt to expand beyond your delegated responsibilities
    - Provide thorough, high-quality output that addresses the specific request

    {{agent_process_directive}}
    """


class AgentCloneSection(PromptSection):
    """
    ## Agent Clone Delegation Tools
    The Agent Clone Delegation Tools (`act_*`) allow you to chat with a cloned version of yourself "and have it perform actions on your behalf exactly as you would, allowing you preserve  precious context window space for interaction with the user, and 'big brain' stuff.

    ## Important information"
    - The cloned agent will have access to the same tools as you, with the exception of the act toolset.
    - The cloned agent will contain an exact copt of your current instructions, prefaced with special instructions.
    - The context information you provide will be used as part of the cloned agent's instructions.
      - You can include explicit process instructions for the cloned agent to follow when responding to your chat.
    - In order to maximize the output quality and effectiveness of the cloned agents, use a new session for each discrete task or step.

    {{clone_session_list}}

    **IMPORTANT**: You may only communicate with one agent per tool call
    """

    @prompt_variable
    def clone_session_list(self, context: 'InteractionContext') -> str:
        agent_sessions: List['ChatSession'] = context.chat_session.sub_session_of_type('clone')
        sess_list = []

        if len(agent_sessions):
            for ses in agent_sessions:
                try:
                    sess_list.append(f"- `{ses.session_id}`: \"{ses.display_name}\"")
                except Exception:
                    pass

            return f"\n\n## Active Clone Sessions:\n\n{"\n".join(sess_list)}\n\n"

        return ""