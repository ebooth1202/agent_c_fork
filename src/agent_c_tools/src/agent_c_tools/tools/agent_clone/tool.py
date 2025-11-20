from typing import Optional, TYPE_CHECKING

from agent_c.serializers.json import JSONStringSerializer
from agent_c.tools.tool_decorator import agentc_tool
from agent_c_tools.tools.agent_assist.tool import AgentAssistTools

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext


class AgentCloneTools(AgentAssistTools):
    """
    Allows your agent to create copies of itself to work on multiple tasks simultaneously or approach problems
    from different angles. The agent can delegate work to its clones and have extended conversations with them,
    enabling parallel problem-solving and collaborative thinking.
    """
    name: str = 'clone'

    def __init__(self):
        message_prefix = "# Agent Clone Tool Notice\nYour prime is delegating a task for YOU (the clone) to perform.\n\n---\n\n"
        super().__init__(message_prefix=message_prefix, delegation_type='clone')

    @agentc_tool(user_description="Allows your agent to make a one-time request of a clone of itself to tackle specific problems or questions without retaining any memory of the interaction.")
    async def oneshot(self, context: 'InteractionContext', request: str, process_context: Optional[str] = '') -> str:
        """
        Make a request of clone of yourself and receive a response. This is a "oneshot" request, meaning that the agent will not be able to remember anything from this request in the future.

        Args:
            request (str): A question, or request for the clone.
            process_context (Optional[str]): Optional process rules, context, or specific instructions to provide to the clone. This will be included to the clone's instructions to guide its behavior for this specific

        Returns:
            str: The final output from the agent along with the agent session ID in JSON format.
        """

        chat_session = await self._agent_chat(context, request, process_context=process_context, one_shot=True)

        messages = chat_session.messages if chat_session else []

        if messages is not None and len(messages) > 0:
            last_message = messages[-1]

            response = {'notice': 'This response is also displayed in the UI for the user, you do not need to relay it.',
                        'agent_message': last_message}

            return JSONStringSerializer.serialize(response)

        await context.send_system_message(f"Clone cone-shot completed with no messages returned.", "warning")

        return f"No messages returned from clone.  This usually means that you overloaded the agent with too many tasks."


    @agentc_tool(user_description="Allows your agent to create or resume a chat session with a clone of itself to work on multiple tasks simultaneously or approach problems from different angles.")
    async def chat(self, context: 'InteractionContext', message: str, agent_session_id: Optional[str] = None,  process_context: Optional[str] = '') -> str:
        """
        Begin or resume a chat session with a clone of yourself. The return value will be the final output from the agent along with the agent session ID. The process context needs et only once per chat unless you need to update it.

        Args:
            message (str): The message .
            agent_session_id (Optional[str]): Populate this with an existing  agent session ID to resume a chat session
            process_context (Optional[str]): Optional process rules, context, or specific instructions to provide to the clone. This will be included in the clone's instructions to guide its behavior for this session.

        Returns:
            str: The final output from the agent along with the agent session ID in JSON format.
        """

        chat_session = await self._agent_chat(context, message, agent_session_id=agent_session_id , process_context=process_context, one_shot=False)

        messages = chat_session.messages if chat_session else []


        if messages is not None and len(messages) > 0:
            last_message = messages[-1]

            response = {'notice': 'This response is also displayed in the UI for the user, you do not need to relay it.',
                        'session_id': chat_session.session_id,
                        'agent_message': last_message }

            return JSONStringSerializer.serialize(response)


        await context.send_system_message(f"Clone chat session {agent_session_id} completed with no messages returned.", "warning")

        return f"No messages returned from clone session {agent_session_id}.  This usually means that you overloaded the agent with too many tasks."
