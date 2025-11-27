from types import MethodType

from transitions import Machine
from transitions.extensions import HierarchicalMachine

from agent_c.state_machines.models.base import StateMachineTemplate, StateConfig
from typing import TypeAlias, Optional, TYPE_CHECKING

from agent_c.util.observable import AsyncObservableMixin

if TYPE_CHECKING:
    from agent_c.state_machines.orchestrator import StateMachineOrchestrator


StateMachine: TypeAlias = 'HierarchicalMachine | Machine'

class StateMachineInstance(AsyncObservableMixin):
    """Wrapper for a state machine instance with its model"""
    def __init__(self, name: str, template: StateMachineTemplate, orchestrator: Optional['StateMachineOrchestrator'] = None):
        super().__init__()
        self.orchestrator = orchestrator
        self.name = name
        self.template = template
        self.context = {}  # Instance-specific context
        self._machine_ref: StateMachine | None = None
        # Build the actual state machine
        self.machine: StateMachine = template.build(self)
        template.machine = self  # Link back to the template
        self.build_emitters()

    def details(self):
        """Get a markdown representation of the state machine"""
        lines = [f"# State Machine: {self.name} (State: {self.state} \n"]
        lines.append("## States:\n")
        for state in self.machine.states.values():
            lines.append(f"- **{state.name}**\n")
            if state.on_enter:
                lines.append(f"  - On Enter: {state.on_enter}\n")
            if state.on_exit:
                lines.append(f"  - On Exit: {state.on_exit}\n")
            if isinstance(state, HierarchicalMachine.state_cls) and state.states:
                lines.append(f"  - Children: {[child for child in state.states]}\n")

        lines.append("\n## Transitions:\n")
        for trigger in self.machine.get_triggers():
            transitions = self.machine.get_transitions(trigger)
            for transition in transitions:
                lines.append(f"- **{trigger}**: {transition.source} -> {transition.dest}\n")
                if transition.conditions:
                    lines.append(f"  - Conditions: {transition.conditions}\n")
                if transition.before:
                    lines.append(f"  - Before: {transition.before}\n")
                if transition.after:
                    lines.append(f"  - After: {transition.after}\n")

        return "".join(lines)

    def current_state_details(self):
        """Get details about the current state"""
        state = self.machine.get_state(self.state)
        lines = [f"# State Machine: {self.name} (State: {self.state} \n"]
        if state.on_enter or state.on_exit:
            line = "- "
            if state.on_enter:
                line = line + f"On Enter: {state.on_enter}"
            if state.on_exit and state.on_enter:
                line = line + f", On Exit: {state.on_exit}"
            elif state.on_exit:
                line = line + f"On Exit: {state.on_exit}"
            lines.append(line + "\n")

        lines.append("\n## Possible Transitions from Current State:\n")
        for trigger in self.machine.get_triggers(self.state):
            transitions = self.machine.get_transitions(trigger, source=self.state)
            for transition in transitions:
                lines.append(f"- **{trigger}**: {transition.source} -> {transition.dest}\n")
                if transition.conditions:
                    lines.append(f"  - Conditions: {transition.conditions}\n")
                if transition.before:
                    lines.append(f"  - Before: {transition.before}\n")
                if transition.after:
                    lines.append(f"  - After: {transition.after}\n")

        return "".join(lines)

    def to_md(self):
        """Get a markdown representation of the state machine"""
        return self.current_state_details()

    def __format__(self, format_spec):
        if format_spec == "md":
            return self.to_md()
        return super().__format__(format_spec)

    def __repr__(self):
        return f"<StateMachineInstance name={self.name} state={self.state}>"

    @property
    def event_stream(self):
        """Get the event stream adapter if available"""
        return self.orchestrator.event_stream

    def build_emitters(self):
        for state in self.machine.states.values():
            def before_enter(self, event):
                self.trigger(f"will_be:{state.name}", self)
                self.event_stream.trigger(f"machine:{self.name}:will_be:{state.name}", self)

            def after_enter(self, event):
                self.trigger(f"is:{state.name}", self)
                self.event_stream.trigger(f"machine:{self.name}:is:{state.name}", self)

            def before_exit(self, event):
                self.trigger(f"leaving:{state.name}", self)
                self.event_stream.trigger(f"machine:{self.name}:leaving:{state.name}", self)

            def after_exit(self, event):
                self.trigger(f"was:{state.name}", self)
                self.event_stream.trigger(f"machine:{self.name}:was:{state.name}", self)

            setattr(self, f"after_enter_{state.name}", MethodType(after_enter, self))
            setattr(self, f"before_enter_{state.name}", MethodType(before_enter, self))
            setattr(self, f"after_exit_{state.name}", MethodType(after_exit, self))
            setattr(self, f"before_exit_{state.name}", MethodType(before_exit, self))

        for trigger in self.machine.get_triggers():
            def before_transition(self, event):
                self.trigger(f"will_transition_via:{trigger}", self)
                self.event_stream.trigger(f"machine:{self.name}:will_transition_via:{trigger}", self)

            def after_transition(self, event):
                self.trigger(f"transitioned_via:{trigger}", self)
                self.event_stream.trigger(f"machine:{self.name}:transitioned_via:{trigger}", self)

            setattr(self, f"after_{trigger}", MethodType(after_transition, self))
            setattr(self, f"before_{trigger}", MethodType(before_transition, self))

    def on(self, event: str, callback) -> None:
        """Register an event callback on the state machine instance"""
        if self.orchestrator:
            self.orchestrator.on(event, callback)
        else:
            super().on(event, callback)

    def off(self, event: str, callback) -> None:
        """Unregister an event callback on the state machine instance"""
        if self.orchestrator:
            self.orchestrator.off(event, callback)
        else:
            super().off(event, callback)

    def trigger(self, event: str, *args, **kwargs) -> None:
        """Trigger an event on the state machine instance"""
        super().trigger(event, *args, **kwargs)
        if self.orchestrator:
            self.orchestrator.trigger(event, *args, **kwargs)

    async def atrigger(self, event: str, *args, **kwargs) -> None:
        """Asynchronously trigger an event on the state machine instance"""
        await super().atrigger(event, *args, **kwargs)
        if self.orchestrator:
            await self.orchestrator.atrigger(event, *args, **kwargs)

    def before_state_change(self, event):
        """Hook called before any state change"""
        self.trigger("before_state_change", self)

    def after_state_change(self, event):
        """Hook called after any state change"""
        self.trigger("after_state_change", self)

    def on_exception(self, event):
        """Hook called on exception during state transitions"""
        self.trigger("on_exception", self)
