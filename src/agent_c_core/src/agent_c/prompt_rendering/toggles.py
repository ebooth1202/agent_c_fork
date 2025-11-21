from typing import Optional, Literal, Dict

class ToggleHelperMixin:
    @staticmethod
    def _normalize_block_name(block_name: str) -> str:
        if not block_name.startswith("blocks/"):
            block_name = f"blocks/{block_name.removeprefix('/')}"
        return block_name

    def toggle(self, name: str, default: Literal['open', 'closed'] = 'closed') -> str:
        """
        Helper function for managing toggle state machines.

        Creates a toggle state machine on first use and returns its current state.
        Subsequent calls return the current state of the existing machine.

        Usage in templates:
            {% if toggle('debug_info', default='closed') == 'open' %}
                <debug information here>
            {% endif %}

            {% if toggle('feature_x') == 'open' %}
                <feature content>
            {% endif %}

        Args:
            name: Name of the toggle (will create toggle_{name}_machine)
            default: Initial state if machine doesn't exist ('open' or 'closed')

        Returns:
            Current state of the toggle machine ('open' or 'closed')
        """

        return self.get_toggle_state(name, default)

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

    def toggle_switch(self, name: str) -> str:
        """
        Helper to toggle the state and return the new state.

        Usage:
            {{ toggle_switch('debug_info') }}

        Returns:
            New state after toggling ('open' or 'closed')
        """
        
        return self.toggle_switch(name)

    def include_for_state(self, machine_name: str, state_blocks: Dict[str, str], fallback: Optional[str] = None) -> str:
        """
        Include a block based on the current state of a machine.

        This helper looks up the current state of the specified machine and includes
        the corresponding block from the state_blocks mapping.

        Usage in templates:
            {{ include_for_state('user_auth_machine', {
                'logged_in': 'prompts/authenticated_user',
                'guest': 'prompts/guest_user',
                'admin': 'prompts/admin_user',
                'default': 'prompts/fallback_user'
            }) }}

            {{ include_for_state('debug_level_machine', {
                'verbose': 'debug/verbose_context',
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
            # Machine doesn't exist
            if fallback:
                return f"{{ {self._normalize_block_name(fallback)} }}"
            elif 'default' in state_blocks:
                default = state_blocks['default']
                return f"{{ {self._normalize_block_name(default)} }}"

            return ""

        machine_instance = self.machines.get_machine(machine_name)
        current_state = machine_instance.current_state

        # Look up block for current state
        block_name = None

        # First try exact state match
        if current_state in state_blocks:
            block_name = state_blocks[current_state]
        # Then try fallback parameter
        elif fallback:
            block_name = fallback
        # Finally try 'default' key in mapping
        elif 'default' in state_blocks:
            block_name = state_blocks['default']

        # Render the block if we found one
        if block_name:
            return f"{{ {self._normalize_block_name(block_name)} }}"

        return ""

    def include_for_toggle(self, toggle_name: str, open_block: str, closed_block: Optional[str] = None) -> str:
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

    def collapsible(self, toggle_name: str, content: str, message: str = "Additional information available", start_state: str = "closed") -> str:
        """
        Create collapsible content that shows/hides based on a toggle with user instructions.

        When toggle is open: Shows full content + instruction to hide
        When toggle is closed: Shows brief message + instruction to show

        Usage in templates:
            {{ collapsible('debug_info',
                          '<detailed debug context here>',
                          'Debug information available') }}

            {{ collapsible('verbose_mode',
                          prompt_section('debug/verbose_context'),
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
            return f"{content}\n\n*Use `toggle({toggle_name})` to hide this info and save context space.*"
        else:
            # Show brief message + show instruction
            return f"{message} - *Use `toggle({toggle_name})` to display.*"
    
    def collapsible_section(self, toggle_name: str, block_key: str, collapsed_message: str = "Additional section available", start_state: str = "open") -> str:
        """
        Create collapsible template section that shows/hides based on a toggle.

        When toggle is open: Renders template + instruction to hide
        When toggle is closed: Shows brief message + instruction to show

        Usage in templates:
            {{ collapsible_section('debug_info',
                                   'debug/verbose_context',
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
        
        current_state = self.get_toggle_state(toggle_name, start_state)

        if current_state == 'open':
            return f"{{ {block_key} }}\n\n*Use `toggle({toggle_name})` to hide this info and save context space.*"
        else:
            # Show brief message + show instruction
            return f"{collapsed_message} - *Use `toggle({toggle_name})` to display.*"

    def expandable_section(self, toggle_name: str, template_name: str, collapsed_message: str = "Additional section available", start_state: str = "closed") -> str:
        return self.collapsible_section(self, toggle_name, template_name, collapsed_message, start_state)
