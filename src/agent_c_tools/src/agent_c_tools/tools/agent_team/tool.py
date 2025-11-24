from typing import Optional

from agent_c.serializers.json  import JSONStringSerializer
from agent_c.tools import agentc_tool
from agent_c_tools.tools.agent_assist.tool import AgentAssistTools

class AgentTeamTools(AgentAssistTools):
    """
    Enables your agent to collaborate as part of a structured team of AI agents, each with specific roles
    and expertise. Your agent can coordinate with team members, delegate tasks to specialists, and work
    together on complex multi-faceted projects that require diverse skills and perspectives.
    """
    name: str = 'ateam'
    def __init__(self):
        message_prefix = "# Agent Team Tool Notice\nThe following request is from another agent on your team. The agent is delegating a task for YOU the expert.\n\n---\n\n"
        super().__init__(delegation_type='team', message_prefix=message_prefix)

    @agentc_tool()
    async def oneshot(self, context: 'InteractionContext', request: str, agent_key: str, process_context: Optional[str]) -> str:
        """
        Make a request of another team member  and receive a response. This is a "oneshot" request, meaning that the agent will not be able to remember anything from this request in the future.

        Args:
            request (str): A question, or request for the agent.
            agent_key (str): The ID key of the agent to make a request of.
            process_context (Optional[str]): Optional process rules, context, or specific instructions to provide to the assistant.

        Returns:
            str: The final messages from the agent in JSON format
        """
        chat_session = await self._agent_chat(context, request, process_context=process_context, one_shot=True)

        messages = chat_session.messages if chat_session else []

        if messages is not None and len(messages) > 0:
            last_message = messages[-1]

            response = {'notice': 'This response is also displayed in the UI for the user, you do not need to relay it.',
                        'agent_message': last_message}

            return JSONStringSerializer.serialize(response)

        await context.send_system_message(f"{self.delegation_type.title()} cone-shot completed with no messages returned.", "warning")

        return f"No messages returned from agent.  This usually means that you overloaded the agent with too many tasks."

    @agentc_tool()
    async def chat(self, context: 'InteractionContext', message: str, agent_key: Optional[str] = None, agent_session_id: Optional[str] = None, process_context: Optional[str] = '') -> str:
        """
        Begin or resume a chat session with another team member.

        Args:
            message (str): The message .
            agent_key (Optional[str]): The ID key of the agent to chat with, required if agent_session_id is not provided.
            agent_session_id (Optional[str]): Populate this with an existing  agent session ID to resume a chat session, required if agent_key is not provided.
            process_context (Optional[str]): Optional process rules, context, or specific instructions to provide to the assistant. This will be included in the assistant's instructions

        Returns:
            str: The final output from the agent along with the agent session ID in JSON format.
        """
        if agent_key is None and agent_session_id is None:
            return "Error: You must provide either an agent_key to start a new chat session or an agent_session_id to resume an existing session."

        chat_session = await self._agent_chat(context,
                                              message,
                                              with_agent_key=agent_key,
                                              agent_session_id=agent_session_id,
                                              process_context=process_context,
                                              one_shot=False)

        messages = chat_session.messages if chat_session else []

        if messages is not None and len(messages) > 0:
            last_message = messages[-1]

            response = {'notice': 'This response is also displayed in the UI for the user, you do not need to relay it.',
                        'session_id': chat_session.session_id,
                        'agent_message': last_message}

            return JSONStringSerializer.serialize(response)

        await context.send_system_message(f"{self.delegation_type.title()} chat session {agent_session_id} completed with no messages returned.", )

        return f"No messages returned from team member in  {agent_session_id}.  This usually means that you overloaded the agent with too many tasks."
