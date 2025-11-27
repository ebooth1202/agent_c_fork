"""
AgentC Core Tools - Essential tools for agent state management and control.

This toolset provides access to state machine manipulation, particularly toggle machines
which are commonly used for conditional prompt rendering and behavior control.
"""
from typing import Optional, Dict, List, Any

from agent_c.agent_runtimes.delegation_manager import DelegationManager
from agent_c.serializers.json import JSONStringSerializer
from agent_c.tools import Toolset, agentc_tool
from agent_c.agent_runtimes.models.interaction_context import InteractionContext
from agent_c.state_machines.registry import StateMachineRegistry
from agent_c.state_machines.models.toggle_machine import ToggleMachine


class AgentCTools(Toolset):
    """
    Essential tools for agents running withing Agent C
    Core tools for managing agent state machines, toggles and other context objects
    
    State machines enable dynamic agent behavior by controlling which instruction
    blocks are rendered in the system prompt. Toggles are a simple two-state machine
    (open/closed) commonly used for this purpose.
    """
    # This is a core toolset - no prefix needed
    prefix_tool_names = False

    def __init__(self):
        super().__init__(name="agent_c")
        self.delegation_mgr = DelegationManager()


    def populate_render_variables(self, context: InteractionContext, data: Dict[str, Any]) -> None:
        """Provide state machine information for template rendering."""
        machine_list = context.machines.list_machines()
        toggles_list = context.list_toggles()
        data["state_machine_count"] = len(machine_list)
        data["state_machines_names"] = machine_list
        data['state_machine_states'] = {}
        for name, inst in context.machines.instances.items():
            data['state_machine_states'][name] = inst.state

        data["toggle_count"] = len(toggles_list)
        data["toggle_names"] = toggles_list
        data['toggles_states'] = context.get_all_toggle_states()

    # ==================== Thinking Tool ====================
    @agentc_tool(use_prefix=False)
    async def think(self, context: InteractionContext, thought: str) -> str:
        """
        Use this tool to think about something. It will not obtain new information or change the database, Use it when complex reasoning or some cache memory is needed.
        """
        # try:
        #     agent_thoughts: Dict[str, List[str]] = context.chat_session.metadata.get("agent_thoughts", {})
        #     list_of_thoughts = agent_thoughts.setdefault(context.interaction_id, [])
        #     list_of_thoughts.append(thought)
        #     agent_thoughts[context.interaction_id] = list_of_thoughts
        #     context.chat_session.metadata["agent_thoughts"] = agent_thoughts
        #     context.chat_session.metadata["last_thought"] = thought
        # except Exception as e:
        #     self.logger.exception(f"Failed to record agent thought: {str(e)}", exc_info=True)
        return ''

    # ==================== General State Machine Tools ====================
    
    @agentc_tool()
    async def machine_state(self, context: InteractionContext, machine_name: str) -> str:
        """
        Get the current state of a specific state machine.
        
        Args:
            machine_name: The full name of the state machine
        
        Returns the current state of the machine, or an error if it doesn't exist.
        """
        machine = context.machines.get_machine(machine_name)
        
        if not machine:
            return f"Error: Machine '{machine_name}' does not exist. Use list_machines to see available machines."
        
        return f"Machine **{machine_name}** is currently in state: `{machine.state}`"

    @agentc_tool()
    async def set_machine_state(self, context: InteractionContext, machine_name: str, state: str) -> str:
        """
        Set the state of a specific state machine.

        Args:
            machine_name: The full name of the state machine
            state: The state to set the machine to

        Sets the machine to the specified state if valid.
        """
        machine = context.machines.get_machine(machine_name)

        if not machine:
            return f"Error: Machine '{machine_name}' does not exist. Use list_machines to see available machines."

        if state not in machine.states:
            return f"Error: State '{state}' is not valid for machine '{machine_name}'. Valid states: {machine.states}"

        machine.set_state(state)
        return f"Machine **{machine_name}** state set to: `{state}`"

    @agentc_tool()
    async def machine_transit(self, context: InteractionContext, machine_name: str, trigger: str) -> str:
        """
        Trigger a transition on a specific state machine.
        Equivalent to calling `machine.[trigger]()`

        Args:
            machine_name: The full name of the state machine
            trigger: The transition trigger to invoke

        Triggers the specified transition if valid.
        """
        machine = context.machines.get_machine(machine_name)

        if not machine:
            return f"Error: Machine '{machine_name}' does not exist. Use list_machines to see available machines."

        trigger = getattr(machine, trigger)
        if not trigger.is_triggerable():
            return f"Error: Transition '{trigger}' cannot be triggered from current state '{machine.state}'."

        trigger()
        return f"Machine **{machine_name}** transitioned via '{trigger}' to state: `{machine.state}`"

    @agentc_tool()
    async def list_machine_transitions(self,
                                    context: InteractionContext,
                                    machine_name: str,
                                    state: Optional[str] = None) -> str:
        """
        List all possible transitions for a specific state machine.

        Args:
            machine_name: The full name of the state machine
            state: Optional state name to filter triggers
        """
        machine = context.machines.get_machine(machine_name)
        if not machine:
            return f"Error: Machine '{machine_name}' does not exist. Use list_machines to see available machines."
        triggers = machine.get_triggers(state=state)

        if not triggers:
            return f"Machine **{machine_name}** has no triggers available from state `{state}`."

        triggers_list = ", ".join(f"`{t}`" for t in triggers)

        return f"Machine **{machine_name}** triggers from state `{machine.state}`: {triggers_list}"


    @agentc_tool()
    async def toggle_open(
        self,
        context: InteractionContext,
        name: str,
        open_for: int = 0
    ) -> str:
        """
        Force a toggle to the 'open' state.

        Args:
            name: Name of the toggle (without 'toggle_' prefix or '_machine' suffix)
            open_for: Optional number of completions to keep the toggle open (0 = indefinite)

        Opens the toggle, optionally for a limited number of agent completions.
        When open_for > 0, the toggle will automatically close after that many completions.
        """
        context.set_toggle_open(name, open_for=open_for)

        if open_for > 0:
            return (f"🟢 Opened toggle **{name}** for {open_for} completion(s). "
                   f"It will automatically close after that.")
        else:
            return f"🟢 Opened toggle **{name}**. It will remain open until manually closed."

    @agentc_tool()
    async def toggle_closed(self, context: InteractionContext, name: str) -> str:
        """
        Force a toggle to the 'closed' state.
        
        Args:
            name: Name of the toggle (without 'toggle_' prefix or '_machine' suffix)
        
        Closes the toggle. Any auto-close countdown is cancelled.
        """
        context.set_toggle_closed(name)
        return f"🔴 Closed toggle **{name}**."
    
    @agentc_tool()
    async def toggle(self, context: InteractionContext, name: str) -> str:
        """
        Toggle a machine between its open and closed states.
        
        Args:
            name: Name of the toggle (without 'toggle_' prefix or '_machine' suffix)
        
        Switches the toggle: open becomes closed, closed becomes open.
        Returns the new state after toggling.
        """
        new_state = context.toggle_switch(name)
        icon = "🟢" if new_state == "open" else "🔴"
        
        return f"{icon} Toggled **{name}** to: `{new_state}`"

    @agentc_tool()
    async def set_session_name(self, context: 'InteractionContext', session_name: str) -> str:
        """
        Set the name of the current chat session

        Args:
            session_name (str): The new name for the chat session

        Returns:
            str: Success message or error description
        """
        try:
            await context.set_chat_session_name(session_name, context.chat_session.session_id)

            self.logger.info(f"Successfully set session name to: {session_name}")
            return f"Session name has been changed to: {session_name}"

        except Exception as e:
            error_msg = f"Failed to set session name: {str(e)}"
            self.logger.error(error_msg)
            return f"ERROR: {error_msg}"

    #@agentc_tool()
    async def delegate_oneshot(self,
                               context: 'InteractionContext',
                               request: str,
                               agent_key: Optional[str],
                               process_context: Optional[str]) -> str:
        """
        Make a request of another agent and receive a response. This is a "oneshot" request, meaning that the agent will not be able to remember anything from this request in the future.

        Args:
            request (str): A question, or request for the agent.
            agent_key (str): The ID key of the agent to make a request of, if not provided, the request will be delegated to a clone
            process_context (Optional[str]): Optional process rules, context, or specific instructions to provide to the assistant.

        Returns:
            str: The final messages from the agent in JSON format
        """
        if agent_key is None:
            delegation_type = "clone"
        else:
            delegation_type = "assist"

        chat_session = await self.delegation_mgr.agent_chat(context,
                                                            request,
                                                            with_agent_key=agent_key,
                                                            process_context=process_context,
                                                            delegation_type=delegation_type,
                                                            one_shot=True)

        messages = chat_session.messages if chat_session else []

        if messages is not None and len(messages) > 0:
            last_message = messages[-1]

            response = {'notice': 'This response is also displayed in the UI for the user, you do not need to relay it.',
                        'agent_message': last_message}

            return JSONStringSerializer.serialize(response)

        await context.send_system_message(f"{delegation_type.title()} cone-shot completed with no messages returned.", "warning")

        return f"No messages returned from agent.  This usually means that you overloaded the agent with too many tasks."

    #@agentc_tool()
    async def delegate_chat(self,
                            context: 'InteractionContext',
                            message: str,
                            agent_key: Optional[str] = None,
                            agent_session_id: Optional[str] = None,
                            process_context: Optional[str] = '') -> str:
        """
        Begin or resume a chat session with another agent.

        Args:
            message (str): The message .
            agent_key (Optional[str]): The ID key of the agent to chat with, if not provides and no agent_session_id is provided, a clone will be created. Otherwise, if agent_session_id is provided, the chat session will be resumed with that session.
            agent_session_id (Optional[str]): Populate this with an existing  agent session ID to resume a chat session,.
            process_context (Optional[str]): Optional process rules, context, or specific instructions to provide to the assistant. This will be included in the assistant's instructions

        Returns:
            str: The final output from the agent along with the agent session ID in JSON format.
        """
        if agent_key is None:
            delegation_type = "clone"
        else:
            delegation_type = "assist"

        chat_session = await self.delegation_mgr.agent_chat(context,
                                                            message,
                                                            with_agent_key=agent_key,
                                                            process_context=process_context,
                                                            delegation_type=delegation_type,
                                                            one_shot=True)

        messages = chat_session.messages if chat_session else []

        if messages is not None and len(messages) > 0:
            last_message = messages[-1]

            response = {'notice': 'This response is also displayed in the UI for the user, you do not need to relay it.',
                        'session_id': chat_session.session_id,
                        'agent_message': last_message}

            return JSONStringSerializer.serialize(response)

        await context.send_system_message(f"{delegation_type.title()} chat session {agent_session_id} completed with no messages returned.", )

        return f"No messages returned from assistant session {agent_session_id}.  This usually means that you overloaded the agent with too many tasks."
