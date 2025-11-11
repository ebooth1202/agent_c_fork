import json
from typing import Optional

from agent_c.models.events import SystemMessageEvent
from agent_c.tools.tool_set import Toolset
from agent_c.tools.tool_decorator import agentc_tool
from agent_c_tools.tools.agent_clone.prompt import AgentCloneSection, CloneBehaviorSection
from agent_c_tools.tools.agent_assist.tool import AgentAssistTools

class AgentCloneTools(AgentAssistTools):
    """
    Allows your agent to create copies of itself to work on multiple tasks simultaneously or approach problems
    from different angles. The agent can delegate work to its clones and have extended conversations with them,
    enabling parallel problem-solving and collaborative thinking.
    """
    def __init__(self, **kwargs):
        if not 'name' in kwargs:
            kwargs['name'] = 'act'

        if 'delegation_type' not in kwargs:
            kwargs['delegation_type'] = 'clone'

        if 'section' not in kwargs:
            kwargs['section'] = AgentCloneSection(tool=self)

        if 'behavior_section' not in kwargs:
            kwargs['behavior_section'] = CloneBehaviorSection()

        if 'message_prefix' not in kwargs:
            kwargs['message_prefix'] = "# Agent Clone Tool Notice\nYour prime is delegating a task for YOU (the clone) to perform.\n\n---\n\n"

        if 'delegation_type' not in kwargs:
            kwargs['delegation_type'] = 'clone'

        super().__init__(**kwargs)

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

        chat_session = await self._agent_chat(tool_context, request, process_context=process_context, one_shot=True)

        messages = chat_session.messages if chat_session else []

        if messages is not None and len(messages) > 0:
            last_message = messages[-1]

            response = {'notice': 'This response is also displayed in the UI for the user, you do not need to relay it.',
                        'agent_message': last_message}

            return json.dumps(response, ensure_ascii=False)

        await self._raise_event(SystemMessageEvent(content=f"Clone cone-shot completed with no messages returned.",
                                                   session_id=chat_session.session_id, parent_session_id=tool_context.get('parent_session_id'),
                                                   user_session_id=tool_context['user_session_id'], ), tool_context['streaming_callback'])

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

        chat_session = await self._agent_chat(tool_context, message, agent_session_id=agent_session_id , process_context=process_context, one_shot=False)

        messages = chat_session.messages if chat_session else []


        if messages is not None and len(messages) > 0:
            last_message = messages[-1]

            response = {'notice': 'This response is also displayed in the UI for the user, you do not need to relay it.',
                        'session_id': chat_session.session_id,
                        'agent_message': last_message }

            return json.dumps(response, ensure_ascii=False)


        await self._raise_event(SystemMessageEvent(content=f"Clone chat session {agent_session_id} completed with no messages returned.",
                                                   session_id=agent_session_id, parent_session_id=tool_context.get('parent_session_id'),
                                                   user_session_id=tool_context['user_session_id'], ), tool_context['streaming_callback'])

        return f"No messages returned from clone session {agent_session_id}.  This usually means that you overloaded the agent with too many tasks."


Toolset.register(AgentCloneTools, required_tools=['WorkspaceTools'])