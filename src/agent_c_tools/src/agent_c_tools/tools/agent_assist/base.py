import traceback
from copy import copy
from typing import Any, Dict, List, Optional, cast, Callable, TYPE_CHECKING

from agent_c.chat import ChatSessionManager
from agent_c.models import ChatSession
from agent_c.prompt_rendering.prompt_section import PromptSection
from agent_c.prompt_rendering.basic_sections import ChatSessionInformationSection, AgentInstructionSection

from agent_c.agent_runtimes.model_config_loader import ModelConfigurationLoader
from agent_c.agent_runtimes.agent_config_loader import AgentConfigLoader
from agent_c.models.events import SessionEvent
from agent_c.agent_runtimes.models.runtime_events.chat import SubsessionEndedEvent, SubsessionStartedEvent, HistoryDeltaEvent, HistoryEvent
from agent_c.tools.tool_set import Toolset
from agent_c.prompt_rendering.prompt_builder import PromptBuilder
from agent_c_tools.tools.think.prompt import ThinkSection
from agent_c_tools.tools.workspace.tool import WorkspaceTools

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext

class AgentAssistToolBase(Toolset):
    def __init__(self, agent_config_loader: AgentConfigLoader, chat_session_manager: ChatSessionManager, model_config_loader: ModelConfigurationLoader, runtime_factory_with_tools: Callable, behavior_section: PromptSection, message_prefix: str, delegation_type: str, **kwargs: Any):
        if not 'name' in kwargs:
            kwargs['name'] = 'aa'
        super().__init__( **kwargs)
        self.agent_loader = agent_config_loader
        self.chat_session_manager = chat_session_manager
        self.runtime_for_agent = runtime_factory_with_tools
        self.model_config_loader = model_config_loader
        self._model_name = kwargs.get('agent_assist_model_name', 'claude-sonnet-4-5')
        self.workspace_tool: Optional[WorkspaceTools] = None
        self.behavior_section: PromptSection = behavior_section
        self.message_prefix = message_prefix
        self.delegation_type = delegation_type


    async def _raise_event(self, event: SessionEvent, streaming_callback):
        if streaming_callback:
            event.session_id = event.user_session_id
            await streaming_callback(event)

    async def _raise_subsession_start(self, event: SubsessionStartedEvent, streaming_callback):
        await self._raise_event(event, streaming_callback)

    async def _raise_subsession_end(self, event: SubsessionEndedEvent, streaming_callback):
        await self._raise_event(event, streaming_callback)

    @staticmethod
    def streaming_callback_for_subsession(parent_streaming_callback, sub_session: ChatSession):
        async def callback_handler(event: SessionEvent):
            if event.type not in [ 'history_delta', 'history'] and parent_streaming_callback is not None:
                await parent_streaming_callback(event)

            if event.session_id != sub_session.session_id:
                return

            if event.type == 'history_delta':
                event: HistoryDeltaEvent = cast(HistoryDeltaEvent, event)
                sub_session.messages.extend(event.messages)
            elif event.type == 'history':
                event: HistoryEvent = cast(HistoryEvent, event)
                sub_session.messages = event.messages

        return callback_handler

    async def post_init(self):
        self.workspace_tool = cast(WorkspaceTools, self.tool_chest.available_tools.get('WorkspaceTools'))

    def _build_chat_params(self, user_message: str, chat_session: ChatSession, context: 'InteractionContext', prompt_metadata: Dict[str, Any], agent_sections: List) -> Dict[str, Any]:
        if not agent_sections:
            if "ThinkTools" in chat_session.agent_config.tools:
                agent_sections = [ThinkSection(), self.behavior_section, AgentInstructionSection(), ChatSessionInformationSection()]
            else:
                agent_sections = [self.behavior_section, AgentInstructionSection(), ChatSessionInformationSection()]

        return {
            "user_id": chat_session.user_id,
            "user_message": user_message,
            "chat_session": chat_session,
            "messages": chat_session.messages,
            "tool_chest": self.tool_chest,
            "prompt_metadata": prompt_metadata,
            "client_wants_cancel": context.client_wants_cancel,
            "streaming_callback": context.streaming_callback,
            'context': context,
            'prompt_builder': PromptBuilder(self, self, sections=agent_sections),
        }

    async def _agent_chat(self, context: 'InteractionContext', user_message: str, with_agent_key: Optional[str] = None, agent_session_id: Optional[str] = None, one_shot: bool = False, session_name: Optional[str] = None, process_context: Optional[str] = "", sections: Optional[List[PromptSection]] = None):
        parent_chat_session: ChatSession = context.chat_session
        agent_session: Optional[ChatSession] = None

        if agent_session_id and not one_shot:
            agent_session = await self.chat_session_manager.get_session(agent_session_id, parent_chat_session.user_session_id)
            if process_context is None or process_context.strip() == "":
                process_context = agent_session.metadata.get('process_context', '')

        if agent_session is None:
            if with_agent_key is None:
                new_agent_config = self.agent_loader.copy_agent(parent_chat_session.agent_config)
            else:
                new_agent_config = self.agent_loader.duplicate(with_agent_key)

            agent_session = parent_chat_session.new_subsession(self.delegation_type, new_agent_config, new_session_name=session_name)
            agent_session.metadata['process_context'] = process_context

        agent_session.metadata['delegation_type'] = self.delegation_type

        prompt_metadata = copy(tool_context['prompt_metadata'])
        prompt_metadata = prompt_metadata | agent_session.metadata | { "active_agent": agent_session.agent_config,
                                                                       "agent_long_name": agent_session.agent_config.name,
                                                                       "agent_name": agent_session.agent_config.short_name,
                                                                       "agent_key": agent_session.agent_config.key,
                                                                       "chat_session": agent_session,
                                                                       "process_context": process_context,
                                                                       "delegation_type": self.delegation_type,}

        new_tool_context = copy(tool_context)
        new_tool_context['chat_session'] = agent_session
        new_tool_context['prompt_metadata'] = prompt_metadata
        new_tool_context['parent_session_id'] = parent_chat_session.session_id
        new_tool_context['streaming_callback'] = self.streaming_callback_for_subsession(tool_context['streaming_callback'], agent_session)

        chat_params = self._build_chat_params(f"{self.message_prefix}{user_message}", agent_session, new_tool_context, prompt_metadata, sections)

        agent_runtime = await self.runtime_for_agent(agent_session.agent_config)

        tool_params = {}
        if len(agent_session.agent_config.tools):
            await self.tool_chest.instantiate_tools(agent_session.agent_config.tools)
            tool_params = self.tool_chest.get_inference_data(agent_session.agent_config.tools, agent_runtime.tool_format)
            tool_params['schemas'] = agent_session.agent_config.filter_allowed_tools(tool_params['schemas'])
            tool_params["toolsets"] = agent_session.agent_config.tools

        full_params = chat_params | tool_params

        chat_type = "one-shot" if one_shot else "chat"
        notification: str = f"{self.delegation_type.title()} {chat_type} interaction started by {parent_chat_session.agent_config.key} with {new_agent_config.key}.\n\n"
        summary = f"<details>\n<summary>Click to expand - Context information</summary>\n\n{process_context}\n\n</details>"
        await tool_context['bridge'].send_system_message(f"{notification}{summary}", "info")

        await self._raise_event(SubsessionStartedEvent(session_id=agent_session.session_id,
                                                       user_session_id=parent_chat_session.user_session_id,
                                                       parent_session_id=parent_chat_session.session_id,
                                                       sub_agent_type=self.delegation_type,
                                                       sub_session_type="oneshot" if one_shot else "chat",
                                                       prime_agent_key=parent_chat_session.agent_config.key,
                                                       sub_agent_key=new_agent_config.key),tool_context['streaming_callback'])

        end_event = SubsessionEndedEvent(session_id=agent_session.session_id,
                                         user_session_id=parent_chat_session.user_session_id,
                                         parent_session_id=parent_chat_session.session_id)


        try:
            await agent_runtime.chat(**full_params)
        except Exception as e:
            error_type = type(e).__name__
            error_traceback = traceback.format_exc()
            self.logger.error(f"Error in agent_runtime.chat: {error_type}: {str(e)}\n{error_traceback}")
            await tool_context['bridge'].send_error(f"Error in agent_runtime.chat: {error_type}: {str(e)}\n{error_traceback}")
            await tool_context['bridge'].send_system_message(f"{self.delegation_type.title()} {chat_type} interaction between {parent_chat_session.agent_config.key} with {new_agent_config.key} FAILED!.", "error")
            await self._raise_event(end_event, tool_context['streaming_callback'])
            return None

        await tool_context['bridge'].send_system_message(f"{self.delegation_type.title()} {chat_type} interaction between {parent_chat_session.agent_config.key} with {new_agent_config.key} complete.", "info")
        await self._raise_event(end_event, tool_context['streaming_callback'])

        if not one_shot:
            try:
                await self.chat_session_manager.flush_session(agent_session)
            except Exception as e:
                error_type = type(e).__name__
                error_traceback = traceback.format_exc()
                self.logger.error(f"Error flushing session manager: {error_type}: {str(e)}\n{error_traceback}")
                await tool_context['bridge'].send_error(f"Error flushing session manager: {error_type}: {str(e)}\n{error_traceback}")

        return agent_session
