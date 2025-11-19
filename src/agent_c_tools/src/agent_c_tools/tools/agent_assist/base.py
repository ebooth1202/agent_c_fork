import traceback
from typing import Any, Dict, Optional, TYPE_CHECKING, List
from agent_c.chat.models import ChatSession
from agent_c.interfaces.input import InteractionInputs, TextInput

from agent_c.agent_runtimes.models.runtime_events import SessionEvent
from agent_c.agent_runtimes.models.runtime_events.chat import SubsessionEndedEvent, SubsessionStartedEvent
from agent_c.prompt_rendering.jinjalike_template import JinjaLikeTemplate
from agent_c.tools.tool_set import Toolset


if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext
    from agent_c.chat.models import ChatUser

class AgentAssistToolBase(Toolset):
    def __init__(self, message_prefix: str, delegation_type: str):
        super().__init__()
        self._model_name =  'claude-sonnet-4-5'
        self.message_prefix = message_prefix
        self.delegation_type = delegation_type

    def _filter_agent_catalog(self, context: 'InteractionContext', valid_keys: Optional[List[str]] = None ) -> List['CurrentAgentConfiguration']:
        catalog = context.chat_user.runtime_factory.agent_config_loader.catalog
        available = []
        if valid_keys is None:
            valid_keys = ["agent_assist"]

        for key, agent_config in catalog.items():
            if any(valid_key in agent_config.category for valid_key in valid_keys):
                available.append(agent_config)

        return available

    def populate_render_variables(self, context: 'InteractionContext', data: Dict[str, Any]):
        """Populate render variables for the workspace toolset."""


        available = self._filter_agent_catalog()
        agent_descriptions = []
        for sub_agent in available:
            tool_list = ", ".join(sub_agent.tools) if sub_agent.tools else "None"
            agent_descriptions.append(f"**{sub_agent.name}**\n\nAgent Key: `{sub_agent.key}`\n\nTools: {tool_list}\n\n{sub_agent.agent_description}\n\n")

        data['assistant_agent_list'] = "\n\n---\n\n".join(agent_descriptions)

        agent_sessions: List['ChatSession'] = context.chat_session.sub_session_of_type('assist')
        sess_list = []

        if len(agent_sessions):
            for ses in agent_sessions:
                agent: 'CurrentAgentConfiguration' = ses.agent_config
                try:
                    sess_list.append(f"- `{ses.session_id}`: \"{ses.display_name}\" with \"{agent.name}\" ({agent.key}).")
                except Exception:
                    pass

            data['agent_assist_session_list'] = f"\n\n## Active Agent Assist Sessions:\n\n{"\n".join(sess_list)}\n\n"
        else:
            data['agent_assist_session_list'] = ""

        agent_sessions: context.chat_session.sub_session_of_type('clone')
        sess_list = []

        if len(agent_sessions):
            for ses in agent_sessions:
                try:
                    sess_list.append(f"- `{ses.session_id}`: \"{ses.display_name}\"")
                except Exception:
                    pass

            data['clone_session_list'] =  f"\n\n## Active Clone Sessions:\n\n{"\n".join(sess_list)}\n\n"
        else:
            data['clone_session_list'] = ""





    @staticmethod
    async def _raise_event(event: SessionEvent, streaming_callback):
        if streaming_callback:
            event.session_id = event.user_session_id
            await streaming_callback(event)

    async def _raise_subsession_start(self, context: 'InteractionContext', child_context: 'InteractionContext', one_shot: bool, process_context: str):
        chat_type = "one-shot" if one_shot else "chat"
        parent_chat_session: ChatSession = context.chat_session
        agent_session: ChatSession = child_context.chat_session
        new_agent_config = agent_session.agent_config
        notification: str = f"{self.delegation_type.title()} {chat_type} interaction started by {parent_chat_session.agent_config.key} with {new_agent_config.key}.\n\n"
        summary = f"<details>\n<summary>Click to expand - Context information</summary>\n\n{process_context}\n\n</details>"

        await context.send_system_message(f"{notification}{summary}", "info")

        await context.send_event(SubsessionStartedEvent(session_id=agent_session.session_id,
                                                        user_session_id=parent_chat_session.user_session_id,
                                                        parent_session_id=parent_chat_session.session_id,
                                                        sub_agent_type=self.delegation_type,
                                                        sub_session_type="oneshot" if one_shot else "chat",
                                                        prime_agent_key=parent_chat_session.agent_config.key,
                                                        sub_agent_key=new_agent_config.key))

    @staticmethod
    async def _raise_subsession_end(context: 'InteractionContext', child_context: 'InteractionContext'):
        await context.send_event(SubsessionEndedEvent(session_id=child_context.chat_session.session_id,
                                                      user_session_id=context.chat_session.user_session_id,
                                                      parent_session_id=context.chat_session.session_id))

    @staticmethod
    def streaming_callback_for_subsession(parent_context: 'InteractionContext'):
        async def callback_handler(event: SessionEvent):
            if event.type not in [ 'history_delta', 'history']:
                await parent_context.send_event(event)

        return callback_handler

    async def _agent_chat(self,
                          context: 'InteractionContext',
                          user_message: str,
                          with_agent_key: Optional[str] = None,
                          agent_session_id: Optional[str] = None,
                          one_shot: bool = False,
                          session_name: Optional[str] = None,
                          process_context: Optional[str] = ""):

        parent_chat_session: ChatSession = context.chat_session
        agent_session: Optional[ChatSession] = None
        sub_context: Optional['InteractionContext'] = None

        if agent_session_id and not one_shot:
            sub_context = context.chat_user.tool_memcache(self.name).get(agent_session_id)
            if sub_context:
                agent_session = sub_context.chat_session
            else:
                agent_session = await context.chat_session_manager.get_session(agent_session_id, parent_chat_session.user_session_id)

            if process_context is None or process_context.strip() == "":
                process_context = agent_session.metadata.get('delegated_process_context', '')

        if agent_session is None:
            if with_agent_key is None:
                new_agent_config = context.chat_user.runtime_factory.agent_config_loader.copy_agent(parent_chat_session.agent_config)
                new_agent_config.name = f"Clone {new_agent_config.name}"
            else:
                new_agent_config = context.chat_user.runtime_factory.agent_config_loader.duplicate(with_agent_key)

            new_agent_config.template = JinjaLikeTemplate('blocks/delegated_agent_master')
            agent_session = parent_chat_session.new_subsession(self.delegation_type, new_agent_config, new_session_name=session_name)
            agent_session.metadata['delegated_process_context'] = process_context

            agent_session.metadata['delegation_type'] = self.delegation_type
        else:
            new_agent_config = agent_session.agent_config

        user_message: str = f"{self.message_prefix}{user_message}"

        if sub_context is None:
            sub_context = context.clone(as_child=True,
                                        chat_session=agent_session,
                                        runtime_callback=self.streaming_callback_for_subsession(context))

        inputs = InteractionInputs(text=TextInput(content=user_message))
        await self._raise_subsession_start(context, sub_context, one_shot, process_context)

        try:
            await sub_context.run_interaction(inputs)
        except Exception as e:
            error_type = type(e).__name__
            error_traceback = traceback.format_exc()
            self.logger.error(f"Error in agent_runtime.chat: {error_type}: {str(e)}\n{error_traceback}")
            await context.send_tool_error(self.name, f"Error in agent_runtime.chat: {error_type}: {str(e)}\n{error_traceback}")
            await context.send_system_message(f"{self.delegation_type.title()} interaction between {parent_chat_session.agent_config.key} with {new_agent_config.key} FAILED!.", "error")
            await self._raise_subsession_end(context, sub_context)
            return None

        await self._raise_subsession_end(context, sub_context)

        if not one_shot:
            try:
                context.chat_user.tool_memcache(self.name)[agent_session_id] = sub_context
                await context.chat_session_manager.flush_session(agent_session)
            except Exception as e:
                error_type = type(e).__name__
                error_traceback = traceback.format_exc()
                self.logger.error(f"Error flushing session manager: {error_type}: {str(e)}\n{error_traceback}")
                await context.send_tool_error(self.name, f"Error flushing session manager: {error_type}: {str(e)}\n{error_traceback}")

        return agent_session
