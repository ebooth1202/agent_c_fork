import yaml
import json
from typing import Any, Optional, Dict

from agent_c.models.agent_config import CurrentAgentConfiguration
from agent_c.models.events import SystemMessageEvent
from agent_c.toolsets import Toolset, json_schema, tool
from .base import AgentAssistToolBase
from .prompt import AgentAssistSection, AssistantBehaviorSection

class AgentAssistTools(AgentAssistToolBase):
    """
    Enables your agent to collaborate with other specialized AI agents and assistants to solve complex problems.
    Your agent can delegate specific tasks to expert agents, have ongoing conversations with them, or get one-time
    assistance with particular challenges that require specialized knowledge or capabilities.
    """
    def __init__(self, **kwargs: Any):
        if not 'name' in kwargs:
            kwargs['name'] = 'aa'

        if 'delegation_type' not in kwargs:
            kwargs['delegation_type'] = 'team'

        if 'delegation_type' not in kwargs:
            kwargs['delegation_type'] = 'clone'

        if 'section' not in kwargs:
            kwargs['section'] = AgentAssistSection(tool=self)

        if 'behavior_section' not in kwargs:
            kwargs['behavior_section'] = AssistantBehaviorSection()

        if 'message_prefix' not in kwargs:
            kwargs['message_prefix'] = "# Agent Assist Tool Notice\nThe following request is from another agent. The agent is delegating a task for YOU the expert.\n\n---\n\n"

        if 'delegation_type' not in kwargs:
            kwargs['delegation_type'] = 'assist'

        super().__init__( **kwargs)
        self.section = kwargs.get('section', AgentAssistSection(tool=self))

    @tool
    async def oneshot(self, tool_context: Dict[str, Any], request: str, agent_key: str, process_context: Optional[str]) -> str:
        """
        Make a request of another agent and receive a response. This is a "oneshot" request, meaning that the agent will not be able to remember anything from this request in the future.

        Args:
            request (str): A question, or request for the agent.
            agent_key (str): The ID key of the agent to make a request of.
            process_context (Optional[str]): Optional process rules, context, or specific instructions to provide to the assistant.

        Returns:
            str: The final messages from the agent in JSON format
        """
        chat_session = await self._agent_chat(tool_context, request,  process_context=process_context, one_shot=True)

        messages = chat_session.messages if chat_session else []

        if messages is not None and len(messages) > 0:
            last_message = messages[-1]

            response = {'notice': 'This response is also displayed in the UI for the user, you do not need to relay it.',
                        'agent_message': last_message}

            return json.dumps(response, ensure_ascii=False)

        await self._raise_event(SystemMessageEvent(content=f"{self.delegation_type.title()} cone-shot completed with no messages returned.",
                                                   session_id=chat_session.session_id, parent_session_id=tool_context.get('parent_session_id'),
                                                   user_session_id=tool_context['user_session_id'], ), tool_context['streaming_callback'])

        return f"No messages returned from agent.  This usually means that you overloaded the agent with too many tasks."

    @tool
    async def chat(self, tool_context: Dict[str, Any], message: str, agent_key: Optional[str] = None, agent_session_id: Optional[str] = None,  process_context: Optional[str] = '') -> str:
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

        chat_session = await self._agent_chat(tool_context, message, with_agent_key=agent_key, agent_session_id=agent_session_id, process_context=process_context, one_shot=False)

        messages = chat_session.messages if chat_session else []

        if messages is not None and len(messages) > 0:
            last_message = messages[-1]

            response = {'notice': 'This response is also displayed in the UI for the user, you do not need to relay it.',
                        'session_id': chat_session.session_id,
                        'agent_message': last_message}

            return json.dumps(response, ensure_ascii=False)

        await self._raise_event(SystemMessageEvent(content=f"{self.delegation_type.title()} chat session {agent_session_id} completed with no messages returned.",
                                                   session_id=agent_session_id, parent_session_id=tool_context.get('parent_session_id'),
                                                   user_session_id=tool_context['user_session_id'], ), tool_context['streaming_callback'])

        return f"No messages returned from clone session {agent_session_id}.  This usually means that you overloaded the agent with too many tasks."


    @json_schema(
        'Load an agent agent as a YAML string for you to review',
        {
            'agent_id': {
                'type': 'string',
                'description': 'The ID of the agent to load.',
                'required': True
            },
        }
    )
    async def load_agent(self, **kwargs) -> str:
        try:
            return yaml.dump(self.agent_loader.catalog[kwargs.get('agent_id')].model_dump(), allow_unicode=True)
        except Exception:
            return f"Error: Agent {kwargs.get('agent_id')} not found in catalog."

# Register the toolset
Toolset.register(AgentAssistTools, required_tools=['WorkspaceTools'])