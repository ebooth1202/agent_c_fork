from agent_c.util.logging_utils import LoggingManager
from pydantic import BaseModel, Field, field_validator, model_serializer, ConfigDict
from typing import List, Optional, Any, Union, Dict
from transitions import Machine
from transitions.extensions import HierarchicalMachine

from agent_c.models.async_observable import AsyncObservableModel
from agent_c.state_machines.registry import StateMachineRegistry
from agent_c.util import to_snake_case


class StateConfig(BaseModel):
    name: str
    on_enter: Optional[str] = None
    on_exit: Optional[str] = None
    children: Optional[List['StateConfig']] = None


class TransitionConfig(BaseModel):
    trigger: str
    source: str | List[str]
    dest: str
    conditions: Optional[List[str]] = None
    unless: Optional[List[str]] = None
    before: Optional[str] = None
    after: Optional[str] = None


class StateMachineTemplate(AsyncObservableModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)

    name: str = Field(...,
                      description="Name of the state machine template, used for registration and lookup, "
                                  "Will be converted to snake case for normalization."
                                  "If the resulting name does nor end with '_machine', it will be appended automatically.")
    states: List[StateConfig] = Field(default_factory=list,
                                      description="List of states for the state machine")

    transitions: List[TransitionConfig] = Field(default_factory=list,
                                                description="List of transitions for the state machine")
    initial: str = Field(...,
                         description="Initial state of the state machine")

    context_vars: Dict[str,Any] = Field(default_factory=dict,
                                        description="Context variables for the state machine, used in Jinja templates"
                                                    "this wille be available as `session.context.[state_machine_name]` in the Jinja environment")

    hierarchical: bool = Field(False,
                               description="If True, use HierarchicalMachine instead of Machine")

    saved_state: Optional[str] = Field(None,
                                       description="Current state of the state machine, used for persistence across sessions")

    machine: Optional[Union['HierarchicalMachine', 'Machine']] = Field(None,
                                                                       description="The actual state machine instance built from this template. "
                                                                                   "This is set after the build method is called.",
                                                                       exclude=True)
    source: Optional[str] = Field(None,
                                  description="Optional source identifier for where this template was defined (e.g., file path)",
                                  exclude=True)

    auto_transitions: bool = Field(False,
                                   description="If True, allow automatic transitions for undefined triggers.")

    queued: bool = Field(True,
                         description="If True, enable queued transitions to handle concurrent events safely.")

    @field_validator('name', mode='after')
    @classmethod
    def normalize_name(cls, value: str) -> str:
        """
        Normalize the name to snake_case for consistency.
        This is done after the model is initialized to ensure the name is always in the correct format.
        """
        new_val = to_snake_case(value)
        if not new_val.endswith('_machine'):
            new_val += '_machine'
        return new_val

    def sync_state(self, machine_instance: Optional[Union['HierarchicalMachine', 'Machine']] = None):
        """Sync the saved state from the actual machine instance"""
        if machine_instance is None:
            machine_instance = self.machine
        try:

            if machine_instance is not None:
                self.saved_state = machine_instance.state
            else:
                LoggingManager("StateMachineTemplate").get_logger().warning(
                    "sync_state called but machine_instance is None"
                )
        except Exception as e:
            LoggingManager("StateMachineTemplate").get_logger().error(
                f"Error syncing state for machine template '{self.name}': {e}"
            )

    @model_serializer(mode='wrap')
    def serialize_model(self, serializer, info):
        self.sync_state()
        return serializer(self, info)

    def build(self, model_instance):
        """Build actual state machine from config"""
        MachineClass = HierarchicalMachine if self.hierarchical else Machine

        states = [s.model_dump(exclude_none=True) for s in self.states]
        transitions = [t.model_dump(exclude_none=True) for t in self.transitions]
        initial = self.saved_state if self.saved_state else self.initial
        inst =  MachineClass(model=model_instance,
                             states=states,
                             transitions=transitions,
                             initial=initial,
                             auto_transitions=self.auto_transitions,
                             queued=self.queued,
                             before_state_change='before_state_change',
                             after_state_change='after_state_change',
                             on_exception='on_exception',
                             send_event=True)
        return inst

    def __init_subclass__(cls, **kwargs):
        """Auto-register state machine templates when they're defined"""
        super().__init_subclass__(**kwargs)
        name = kwargs.get('name', cls.name)
        StateMachineRegistry.register_machine_class(name, cls)