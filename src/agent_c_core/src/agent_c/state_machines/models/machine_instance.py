from transitions import Machine
from transitions.extensions import HierarchicalMachine

from agent_c.state_machines.models.base import StateMachineTemplate
from typing import TypeAlias

StateMachine: TypeAlias = 'HierarchicalMachine | Machine'

class StateMachineInstance:
    """Wrapper for a state machine instance with its model"""
    def __init__(self, name: str, template: StateMachineTemplate):
        self.name = name
        self.template = template
        self.context = {}  # Instance-specific context
        self._machine_ref: StateMachine | None = None
        # Build the actual state machine
        self.machine: StateMachine = template.build(self)
        template.machine = self  # Link back to the template

