from types import MethodType
from typing import Literal, List

from pydantic import Field, model_validator

from .base import StateMachineTemplate, StateConfig, TransitionConfig
from ...models import BaseModel


class OpenFor(BaseModel):
    interactions: int = Field(-1, description="Number of interactions to keep the toggle open. -1 for indefinite.")
    completions: int = Field(-1, description="Number of completions to keep the toggle open. -1 for indefinite.")

class ToggleMachine(StateMachineTemplate):
    """
    A simple toggle state machine for controlling visibility of template blocks.

    Has two states: 'open' and 'closed' with transitions to toggle between them.
    Automatically configured with standard toggle transitions.
    """
    name: str = Field("toggle_machine",
                        description="Name of the toggle state machine template. ")

    stay_open_for: OpenFor = Field(default_factory=OpenFor,
                                   description="Configuration for how long to keep the toggle open")

    open_for: OpenFor = Field(default_factory=OpenFor,
                              description="How long the toggle has been open")

    states: List[StateConfig] = [StateConfig(name='open'), StateConfig(name='closed')]

    # Define transitions for toggling
    transitions: List[TransitionConfig] = [
        # Explicit state transitions
        TransitionConfig(trigger='open', source='closed', dest='open'),
        TransitionConfig(trigger='close', source='open', dest='closed'),

        # Generic toggle that switches between states
        TransitionConfig(trigger='toggle', source='open', dest='closed'),
        TransitionConfig(trigger='toggle', source='closed', dest='open'),

        # Force states (can be called from any state)
        TransitionConfig(trigger='force_open', source=['open', 'closed'], dest='open'),
        TransitionConfig(trigger='force_close', source=['open', 'closed'], dest='closed'),
    ]

    default_state: Literal['open', 'closed'] = Field('open',
                                                     description="Default initial state if none is provided.")
    @model_validator(mode='before')
    @classmethod
    def set_initial_state(cls, values):
        if 'initial' not in values or not values['initial']:
            values['initial'] = values.get('default_state', 'open')
        return values

    def update_counters(self, interaction_increment: int = 0, completion_increment: int = 0) -> bool:
        """
        Update the open_for counters based on interactions and completions.

        Args:
            interaction_increment (int): Number of interactions to add.
            completion_increment (int): Number of completions to add.
        """
        if self.open_for.interactions >= 0:
            self.open_for.interactions += interaction_increment
        if self.open_for.completions >= 0:
            self.open_for.completions += completion_increment

        if 0 <= self.stay_open_for.interactions <= self.open_for.interactions:
            self.close()
            return True
        elif 0 <= self.stay_open_for.completions <= self.open_for.completions:
            self.close()
            return True

        return False

    def clear_counters(self):
        self.open_for = OpenFor(interactions=-1, completions=-1)

    def increment_interaction_counter(self, *args, **kwargs):
        return self.update_counters(interaction_increment=1)

    def increment_completion_counter(self, *args, **kwargs):
        return self.update_counters(completion_increment=1)

    def start_counters(self):
        self.open_for = OpenFor(interactions=0, completions=0)

    @model_validator(mode='before')
    @classmethod
    def ensure_name(cls, values):
        name = values.get('name', 'toggle_machine')
        if not name.startswith('toggle_'):
            name = f"toggle_{name}"
        values['name'] = name
        return values

    def build(self, model_instance):
        machine = super().build(model_instance)

        def on_enter_open(self, *args, **kwargs):
            if self.template.stay_open_for.interactions >= 0 or self.template.stay_open_for.completions >= 0:
                if self.template.stay_open_for.interactions > 0 :
                    self.event_stream.on("event:interaction_started", self.interaction_counter_callback)
                if self.template.stay_open_for.completions > 0:
                    self.event_stream.on("event:completion_started", self.completion_counter_callback)

                self.template.start_counters()

            self.trigger("opened", self)
            self.event_stream.trigger(f"toggle:{self.name.replace("toggle_", "")}:opened", self)

        def on_enter_closed(self, *args, **kwargs):
            self.trigger("closed", self, *args, **kwargs)
            self.event_stream.trigger(f"toggle:{self.name.replace("toggle_", "")}:closed", self)
            self.template.clear_counters()

        def increment_interaction_counter(self, *args, **kwargs):
            should_close = self.template.increment_interaction_counter()
            if should_close:
                self.close()
                self.event_stream.off("event:interaction_started", self.interaction_counter_callback)

        def increment_completion_counter(self, *args, **kwargs):
            should_close = self.template.increment_completion_counter()
            if should_close:
                self.close()
                self.event_stream.off("event:completion_started", self.completion_counter_callback)

        setattr(machine, "on_enter_open",  MethodType(on_enter_open, machine))
        setattr(machine, "on_enter_closed", MethodType(on_enter_closed, machine))
        setattr(machine, "interaction_counter_callback", MethodType(increment_interaction_counter, machine))
        setattr(machine, "completion_counter_callback", MethodType(increment_completion_counter, machine))

        return machine