from typing import Union, Optional, Any, Literal, TYPE_CHECKING, Dict, List

from agent_c.state_machines.models.base import StateMachineTemplate

if TYPE_CHECKING:
    from agent_c.state_machines.orchestrator import StateMachineOrchestrator
    from agent_c.state_machines.models.toggle_machine import ToggleMachine



class RenderLogicInterface:

    @property
    def machines(self) -> 'StateMachineOrchestrator':
        """
        Access the state machine orchestrator.
        """
        return self.orchestrator.state_machines

    @property
    def state_machine_templates(self) -> Dict[str, 'StateMachineTemplate']:
        """
        Access the state machine templates dictionary.
        """
        return self.chat_session.state_machine_templates

    def _is_truthy(self, value: Any) -> bool:
        """
        Evaluate if a value is truthy using Python's standard truthiness rules.
        
        Falsy values:
        - None
        - False
        - Zero numbers (0, 0.0, 0j)
        - Empty sequences ([], (), '', b'')
        - Empty collections ({}, set())
        
        Truthy values:
        - True
        - Non-zero numbers
        - Non-empty sequences and collections
        - Most other objects
        
        Args:
            value: Any value to evaluate
            
        Returns:
            bool: True if value is truthy, False otherwise
        """
        return bool(value)

    def iff(self, cond: Any, true_val: Any, false_val: Any = "") -> Any:
        """Inline if/else for values (strings, numbers, etc)."""
        return true_val if self._is_truthy(cond) else false_val

    def if_block(self, cond: Any, block_path: str) -> str:
        """
        Conditionally include a block.

        Returns a new template placeholder like '{{ blocks/... }}'
        so your render loop will pick it up on the next pass.
        """
        if not self._is_truthy(cond):
            return ""
        return f"{{{{ {block_path} }}}}"

    def when_block(self, cond: Any, block_path: str) -> str:
        """
        Simpler alias for if_block for humans.
        """
        return self.if_block(cond, block_path)

    def unless_block(self, cond: Any, block_path: str) -> str:
        """
        Conditionally include a block.

        Returns a new template placeholder like '{{ blocks/... }}'
        so your render loop will pick it up on the next pass.
        """
        if self._is_truthy(cond):
            return ""

        return f"{{{{ {block_path} }}}}"

    def if_block_else(self,
                      cond: Any,
                      true_block: str,
                      false_block: Optional[str] = None,
                      ) -> str:
        """
        Conditional between 2 blocks.

        Example:
            {% tpl.if_block_else(context.is_admin,
                                 "blocks/admin/instructions",
                                 "blocks/default/instructions") %}
        """
        if self._is_truthy(cond):
            return f"{{{{ {true_block} }}}}"
        if false_block:
            return f"{{{{ {false_block} }}}}"
        return ""

    def when(self, cond: Any, text: str) -> str:
        """
        Simpler alias for iff(cond, text, "") for humans.
        
        Returns text if cond is truthy, empty string otherwise.
        """
        return text if self._is_truthy(cond) else ""

    def if_not(self, cond: Any, text: str) -> str:
        """
        Simpler alias for iff(not cond, text, "") for humans.
        
        Returns text if cond is falsy, empty string otherwise.
        """
        return text if not self._is_truthy(cond) else ""

    def unless(self, cond: Any, text: str) -> str:
        """
        Simpler alias for iff(not cond, text, "") for humans.
        
        Returns text if cond is falsy, empty string otherwise.
        """
        return text if not self._is_truthy(cond) else ""

    def get_toggle_state(self, name: str, default: Optional[Literal['open', 'closed']] = 'closed') -> str:
        """
        Get the current state of a toggle machine, creating it if it doesn't exist.

        Args:
            name: Name of the toggle (will create toggle_{name}_machine)
            default: Initial state if machine doesn't exist

        Returns:
            Current state ('open' or 'closed')
        """
        machine_name = f"toggle_{name}_machine"

        # Check if machine already exists
        if self.machines.has_machine(machine_name):
            machine_instance = self.machines.get_machine(machine_name)
            return machine_instance.current_state

        if not default:
            return "No such machine, and no default state provided to create."

        # Create new toggle machine
        toggle_machine = ToggleMachine(name=name, default_state=default)

        # Add to state machines dict (for persistence)
        self.state_machines[machine_name] = toggle_machine

        # Add to orchestrator (for runtime)
        machine_instance = self.machines.add_machine(machine_name, toggle_machine)

        return machine_instance.current_state

    def get_machine_state(self, name: str) -> str:
        """
        Get the current state of a machine by its name.

        Args:
            name: Name of the machine (without toggle_ prefix and _machine suffix)

        Returns:
            Current state ('open' or 'closed') of the toggle machine
        """
        machine_name = f"toggle_{name}_machine"

        if not self.machines.has_machine(machine_name):
            raise ValueError(f"Machine '{machine_name}' does not exist.")

        machine_instance = self.machines.get_machine(machine_name)
        return machine_instance.current_state

    def set_toggle_open(self, name: str, open_for: int = 0) -> None:
        """
        Force a toggle to the 'open' state.

        Args:
            name: Name of the toggle
            open_for: Optional duration in seconds to keep the toggle open for in completions
        """
        machine_name = f"toggle_{name}_machine"

        # Ensure machine exists (create with closed state if not)
        if not self.machines.has_machine(machine_name):
            self.get_toggle_state(name, 'closed')

        machine_instance = self.machines.get_machine(machine_name)
        machine_instance.force_open()

        def close_after_countdown(_):
            nonlocal open_for
            open_for -= 1
            if open_for <= 0:
                machine_instance.force_close()
                self.off('completion_started', close_after_countdown)

        if open_for > 0:
            # Register a listener to close the toggle after the specified duration
            self.on('completion_started', close_after_countdown)

    def set_toggle_closed(self, name: str) -> None:
        """
        Force a toggle to the 'closed' state.

        Args:
            name: Name of the toggle
        """
        machine_name = f"toggle_{name}_machine"

        # Ensure machine exists (create with open state if not)
        if not self.machines.has_machine(machine_name):
            self.get_toggle_state(name, 'open')

        machine_instance = self.machines.get_machine(machine_name)
        machine_instance.force_close()

    def toggle_switch(self, name: str) -> str:
        """
        Toggle a machine's state and return the new state.

        Args:
            name: Name of the toggle

        Returns:
            New state after toggling ('open' or 'closed')
        """
        machine_name = f"toggle_{name}_machine"

        # Ensure machine exists (create with closed state if not, then toggle to open)
        if not self.machines.has_machine(machine_name):
            self.get_toggle_state(name, 'closed')

        machine_instance = self.machines.get_machine(machine_name)
        machine_instance.toggle()
        return machine_instance.current_state

    def list_toggles(self) -> List[str]:
        """
        List all toggle machine names (without the toggle_ prefix and _machine suffix).

        Returns:
            List of toggle names
        """
        toggles = []
        for machine_name in self.machines.list_machines():
            if machine_name.startswith('toggle_') and machine_name.endswith('_machine'):
                # Extract the toggle name from toggle_{name}_machine
                toggle_name = machine_name[7:-8]  # Remove 'toggle_' and '_machine'
                toggles.append(toggle_name)

        return toggles

    def list_non_toggle_machines(self) -> List[str]:
        """
        List all non-toggle machine names (without the toggle_ prefix and _machine suffix).

        Returns:
            List of machine names
        """
        machine_names= []
        for machine_name in self.machines.list_machines():
            if not (machine_name.startswith('toggle_') and machine_name.endswith('_machine')):
                machine_names.append(machine_name)

        return machine_names

    def get_all_toggle_states(self) -> Dict[str, str]:
        """
        Get the current state of all toggle machines.

        Returns:
            Dictionary mapping toggle names to their current states
        """
        states = {}
        for toggle_name in self.list_toggles():
            machine_name = f"toggle_{toggle_name}_machine"
            machine_instance = self.machines.get_machine(machine_name)
            if machine_instance:
                states[toggle_name] = machine_instance.current_state
        return states

    def get_all_non_toggle_states(self) -> Dict[str, str]:
        """
        Get the current state of all non toggle machines.

        Returns:
            Dictionary mapping machine  names to their current states
        """
        states = {}
        for machine_name in self.list_non_toggle_machines():
            machine_instance = self.machines.get_machine(machine_name)
            if machine_instance:
                states[machine_name] = machine_instance.current_state

        return states