from typing import Union, Optional, Any, Literal, TYPE_CHECKING, Dict, List

from agent_c.prompt_rendering.template_utils import block
from agent_c.util.markdown_utils import as_markdown

if TYPE_CHECKING:
    from agent_c.state_machines.models.toggle_machine import ToggleMachine



class RenderLogicInterface:
    @staticmethod
    def _is_truthy(value: Any) -> bool:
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
        return as_markdown(true_val) if self._is_truthy(cond) else as_markdown(false_val)

    def if_block(self, cond: Any, block_path: str) -> str:
        """
        Conditionally include a block.

        Returns a new template placeholder like '{{ blocks/... }}'
        so your render loop will pick it up on the next pass.
        """
        if not self._is_truthy(cond):
            return ""
        return block(block_path)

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

        return block(block_path)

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
            return block(true_block)
        if false_block:
            return block(false_block)
        return ""

    def when(self, cond: Any, text: Any) -> str:
        """
        Simpler alias for iff(cond, text, "") for humans.
        
        Returns text if cond is truthy, empty string otherwise.
        """
        return as_markdown(text) if self._is_truthy(cond) else ""

    def if_not(self, cond: Any, text: Any) -> str:
        """
        Simpler alias for iff(not cond, text, "") for humans.
        
        Returns text if cond is falsy, empty string otherwise.
        """
        return as_markdown(text) if not self._is_truthy(cond) else ""

    def unless(self, cond: Any, text: Any) -> str:
        """
        Simpler alias for iff(not cond, text, "") for humans.
        
        Returns text if cond is falsy, empty string otherwise.
        """
        return as_markdown(text) if not self._is_truthy(cond) else ""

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
            return machine_instance.state

        if not default:
            return "No such machine, and no default state provided to create."

        # Create new toggle machine
        toggle_machine = ToggleMachine(name=name, default_state=default)

        # Add to state machines dict (for persistence)
        self.state_machines[machine_name] = toggle_machine

        # Add to orchestrator (for runtime)
        machine_instance = self.machines.add_machine(machine_name, toggle_machine)

        return machine_instance.state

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
        return machine_instance.state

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
                self.event_stream.off('event:completion_started', close_after_countdown)

        if open_for > 0:
            # Register a listener to close the toggle after the specified duration
            self.event_stream('event:completion_started', close_after_countdown)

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
        return machine_instance.state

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
                states[toggle_name] = machine_instance.state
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
                states[machine_name] = machine_instance.state

        return states

    def machine_states_is(self, name: str, state_name: str) -> bool:
        """
        Jinja helper function to check if a machine is in a specific state.
        """

        return self.get_machine_state(name) == state_name

    def toggle_open(self, name: str, close_after: int = 0) -> None:
        """
        Helper to explicitly open a toggle.

        Usage:
            {{ toggle_open('debug_info') }}
        """

        self.set_toggle_open(name, close_after)

    def toggle_close(self, name: str) -> None:
        """
        Helper to explicitly close a toggle.

        Usage:
            {{ toggle_close('debug_info') }}
        """

        self.set_toggle_closed(name)

    def include_for_state(self,
                          machine_name: str,
                          state_blocks: Dict[str, str],
                          fallback: Optional[str] = None) -> str:
        """
        Include a block based on the current state of a machine.

        This helper looks up the current state of the specified machine and includes
        the corresponding block from the state_blocks mapping.

        Usage in templates:
            {{ include_for_state('user_auth_machine', {
                'logged_in': 'blocks/authenticated_user',
                'guest': 'blocks/guest_user',
                'admin': 'blocks/admin_user',
                'default': 'blocks/fallback_user'
            }) }}

            {{ include_for_state('debug_level_machine', {
                'verbose': 'blocks/debug/verbose_context',
                'normal': 'debug/standard_context',
                'minimal': 'debug/minimal_context'
            }, fallback='debug/no_debug') }}

        Args:
            self: Jinja context (automatically passed)
            machine_name: Name of the state machine to check
            state_blocks: Dictionary mapping state names to block names
            fallback: Optional fallback block if state not found in mapping

        Returns:
            block expression for the current state, or empty string if no match
        """

        # Get the current state of the machine
        if not self.machines.has_machine(machine_name):
            if fallback:
                return block(fallback)
            elif 'default' in state_blocks:
                default = state_blocks['default']
                return block(default)
            return ""

        machine_instance = self.machines.get_machine(machine_name)
        current_state = machine_instance.state


        block_name = None

        if current_state in state_blocks:
            block_name = state_blocks[current_state]
        elif fallback:
            block_name = fallback
        elif 'default' in state_blocks:
            block_name = state_blocks['default']

        if block_name:
            return block(block_name)

        return ""

    def include_for_toggle(self,
                           toggle_name: str,
                           open_block: str,
                           closed_block: Optional[str] = None) -> str:
        """
        Convenience helper for including blocks based on toggle state.

        Usage in templates:
            {{ include_for_toggle('blocks/debug_info', 'blocks/debug/verbose_context') }}

            {{ include_for_toggle('feature_x',
                                 open_block='features/feature_x_enabled',
                                 closed_block='features/feature_x_disabled') }}

        Args:
            toggle_name: Name of the toggle (without toggle_ prefix or _machine suffix)
            open_block: Block to include when toggle is 'open'
            closed_block: Optional block to include when toggle is 'closed'

        Returns:
            Rendered template content based on toggle state
        """
        machine_name = f"toggle_{toggle_name}_machine"

        # Build state mapping
        state_templates = {'open': open_block}
        if closed_block:
            state_templates['closed'] = closed_block

        return self.include_for_state(machine_name, state_templates)

    def switch_on_state(self, machine_name: str, **state_templates) -> str:
        """
        Alternative syntax for state-based template inclusion using keyword arguments.

        Usage in templates:
            {{ switch_on_state('user_role_machine',
                              admin='prompts/admin_context',
                              user='prompts/user_context',
                              guest='prompts/guest_context',
                              default='prompts/fallback') }}

        Args:
            self: Jinja context (automatically passed)
            machine_name: Name of the state machine to check
            **state_templates: Keyword arguments mapping state names to template names

        Returns:
            Rendered template content for the current state
        """
        return self.include_for_state(machine_name, state_templates)

    def collapsible(self,
                    toggle_name: str,
                    content: str,
                    message: str = "Additional information available",
                    start_state: str = "open") -> str:
        """
        Create collapsible content that shows/hides based on a toggle with user instructions.

        When toggle is open: Shows full content + instruction to hide
        When toggle is closed: Shows brief message + instruction to show

        Usage in templates:
            {{ collapsible('debug_info',
                          '<detailed debug context here>',
                          'Debug information available') }}

            {{ collapsible('verbose_mode',
                          'debug/verbose_context',
                          'Verbose logging details available') }}

        Args:
            self: Jinja context (automatically passed)
            toggle_name: Name of the toggle to control visibility
            content: Full content to show when toggle is open
            message: Brief message to show when toggle is closed
            start_state: Initial state of the toggle ('open' or 'closed')

        Returns:
            Either full content with hide instruction, or brief message with show instruction
        """

        current_state = self.get_toggle_state(toggle_name, start_state)

        if current_state == 'open':
            # Show content + hide instruction
            return f"{content}\n\n*Use `toggle({toggle_name})` to hide this info and save context space.*\n\n---\n"
        else:
            # Show brief message + show instruction
            return f"{message} - *Use `toggle({toggle_name})` to display.*\n\n---\n"

    def collapsible_block(self,
                          toggle_name: str,
                          block_key: Optional[str] = None,
                          collapsed_message: Optional[str] = None,
                          start_state: Union[bool, Literal["open", "closed"]] = "open") -> str:
        """
        Create collapsible template section that shows/hides based on a toggle.

        When toggle is open: Renders template + instruction to hide
        When toggle is closed: Shows brief message + instruction to show

        Usage in templates:
            {{ collapsible_block('debug_info',
                                 'blocks/debug/verbose_context',
                                 'Debug information available') }}

        Args:
            self: Jinja context (automatically passed)
            toggle_name: Name of the toggle to control visibility
            block_key: Block to render when toggle is open
            collapsed_message: Brief message to show when toggle is closed
            start_state: Initial state of the toggle ('open' or 'closed')

        Returns:
            Either rendered template with hide instruction, or brief message with show instruction
        """
        if block_key is None:
            block_key = toggle_name
            toggle_name = block_key.split('/')[-1]

        if collapsed_message is None:
            collapsed_message = toggle_name.replace("_", " ").title() + " available"

        current_state = self.get_toggle_state(toggle_name, start_state)

        if current_state == 'open':
            return f"{block(block_key)}\n\n*Use `toggle({toggle_name})` to hide this info and save context space.*\n\n---\n"
        else:
            # Show brief message + show instruction
            return f"**{collapsed_message}** - *Use `toggle({toggle_name})` to display.*\n\n---\n"

    def expandable_block(self,
                         toggle_name: str,
                         block_key: Optional[str] = None,
                         collapsed_message: Optional[str] = None) -> str:
        """
        Create an expandable  template section based on a toggle.

        Usage in templates:
            {{ expandable_block('advanced_options',
                                'settings/advanced_options',
                                'Advanced options available') }}
        Args:
            toggle_name: Name of the toggle to control visibility
            block_key: Block to render when toggle is open
            collapsed_message: Brief message to show when toggle is closed
        Returns:
            Either rendered template with hide instruction, or brief message with show instruction
        """

        return self.collapsible_block(toggle_name, block_key, collapsed_message, start_state='closed')

    def machine_state_block(self, machine_name: str, prefix: Optional[str], suffix: Optional[str]) -> str:
        """
        Returns an instruction block to be rendered  based on the current state of a state machine.
        """
        machine = self.machines.get_machine(machine_name)
        if machine is None:
            return f"@@`INVALID_MACHINE {machine_name} @@"

        state_name = machine.state
        block_path = f"blocks/{prefix or ''}{state_name}{suffix or ''}"
        return block(block_path)

    def machine_when_block(self, machine_name: str, state_name: str, block_path: str) -> str:
        """
        Conditionally include a block. if the machine is in the given state.

        Returns a new template placeholder like '{{ blocks/... }}'
        so your render loop will pick it up on the next pass.
        """
        machine = self.machines.get_machine(machine_name)
        if machine is None:
            return f"@@`INVALID_MACHINE {machine_name} @@"

        return self.if_block(machine.state == state_name, block_path)

    def unless_machine_block(self, machine_name: str, state_name: str, block_path: str) -> str:
        """
        Conditionally include a block. if the machine is NOT in the given state.

        Returns a new template placeholder like '{{ blocks/... }}'
        so your render loop will pick it up on the next pass.
        """
        machine = self.machines.get_machine(machine_name)
        if machine is None:
            return f"@@`INVALID_MACHINE {machine_name} @@"

        return self.unless_block(machine.state == state_name, block_path)

    def machine_if_else_block(self, machine_name: str, state_name: str, if_block_path: str, else_block_path: str) -> str:
        """
        Conditionally include one of two blocks based on the state of a machine.

        Returns a new template placeholder like '{{ blocks/... }}'
        so your render loop will pick it up on the next pass.
        """
        machine = self.machines.get_machine(machine_name)
        if machine is None:
            return f"@@`INVALID_MACHINE {machine_name} @@"

        return self.if_block_else(machine.state == state_name, if_block_path, else_block_path)

    def if_clone_block(self, block_path: str) -> str:
        """
        Conditionally include a block. if this is a clone sesion

        Returns a new template placeholder like '{{ blocks/... }}'
        so your render loop will pick it up on the next pass.
        """
        return self.if_block(self.is_clone_session, block_path)

    def if_prime_block(self, block_path: str) -> str:
        """
        Conditionally include a block. if this is a clone sesion

        Returns a new template placeholder like '{{ blocks/... }}'
        so your render loop will pick it up on the next pass.
        """
        return self.unless_block(self.is_clone_session, block_path)

    def clone_prime_block(self, prefix: str) -> str:
        """
        Returns a block path based on whether this is a clone or prime session.
        """
        if self.is_clone_session:
            return block(f"{prefix}_clone")
        else:
            return block(f"{prefix}_prime")