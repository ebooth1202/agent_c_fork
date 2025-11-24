from typing import Optional, TYPE_CHECKING

from agent_c.serializers.json import JSONStringSerializer
from agent_c.tools.tool_decorator import agentc_tool
from .base import AgentAssistToolBase

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext

class AgentAssistTools(AgentAssistToolBase):
    """
    Enables your agent to collaborate with other specialized AI agents and assistants to solve complex problems.
    Your agent can delegate specific tasks to expert agents, have ongoing conversations with them, or get one-time
    assistance with particular challenges that require specialized knowledge or capabilities.
    """
    name: str ='aa'
    def __init__(self, delegation_type: str = 'assist', message_prefix: str = None):

        if message_prefix is None:
            message_prefix = "# Agent Assist Tool Notice\nThe following request is from another agent. The agent is delegating a task for YOU the expert.\n\n---\n\n"

        super().__init__(message_prefix=message_prefix, delegation_type=delegation_type)


    @agentc_tool()
    async def oneshot(self, context: 'InteractionContext', request: str, agent_key: str, process_context: Optional[str]) -> str:
        """
        Make a request of another agent and receive a response. This is a "oneshot" request, meaning that the agent will not be able to remember anything from this request in the future.

        Args:
            request (str): A question, or request for the agent.
            agent_key (str): The ID key of the agent to make a request of.
            process_context (Optional[str]): Optional process rules, context, or specific instructions to provide to the assistant.

        Returns:
            str: The final messages from the agent in JSON format
        """
        chat_session = await self._agent_chat(context,
                                              request,
                                              with_agent_key=agent_key,
                                              process_context=process_context,
                                              one_shot=True)

        messages = chat_session.messages if chat_session else []

        if messages is not None and len(messages) > 0:
            last_message = messages[-1]

            response = {'notice': 'This response is also displayed in the UI for the user, you do not need to relay it.',
                        'agent_message': last_message}

            return JSONStringSerializer.serialize(response)

        await context.send_system_message(f"{self.delegation_type.title()} cone-shot completed with no messages returned.", "warning")

        return f"No messages returned from agent.  This usually means that you overloaded the agent with too many tasks."

    @agentc_tool()
    async def chat(self, context: 'InteractionContext', message: str, agent_key: Optional[str] = None, agent_session_id: Optional[str] = None,  process_context: Optional[str] = '') -> str:
        """
        Begin or resume a chat session with another agent.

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

        await context.send_system_message(f"{self.delegation_type.title()} chat session {agent_session_id} completed with no messages returned.",)

        return f"No messages returned from assistant session {agent_session_id}.  This usually means that you overloaded the agent with too many tasks."


    @agentc_tool
    async def load_agent(self, context: 'InteractionContext', agent_id: str) -> str:
        """
        Load an agent from the catalog and return its configuration
        Args:
            agent_id (str): The ID of the agent to load.
        """
        try:
            return self._serialize(context.chat_user.runtime_factory.agent_config_loader.catalog[agent_id])
        except Exception:
            return f"Error: Agent {agent_id} not found in catalog."
