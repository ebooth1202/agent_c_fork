from typing import Optional, List, Dict, Any, Union

from pydantic import Field

from agent_c.agent_runtimes.stream_adapters.base import EventStreamAdapter
from agent_c.models.async_observable import AsyncObservableModel
from agent_c.state_machines.models.base import StateMachineTemplate
from agent_c.state_machines.models.machine_instance import StateMachineInstance
from agent_c.state_machines.registry import StateMachineRegistry


class StateMachineOrchestrator(AsyncObservableModel):
    """Orchestrator for managing multiple state machines"""

    templates: Dict[str, StateMachineTemplate] = Field(default_factory=dict,
                                                       description="State machine templates by name")

    instances: Dict[str, StateMachineInstance] = Field(default_factory=dict,
                                                       description="State machine instances by name",
                                                       exclude=True)

    event_stream_owner: Optional[Any] = Field(None,
                                              description="Optional event stream adapter for hooking events",
                                              exclude=True)

    @property
    def event_stream(self) -> Optional[EventStreamAdapter]:
        """Get the event stream adapter if available"""
        if self.event_stream_owner and hasattr(self.event_stream_owner, 'event_stream'):
            return self.event_stream_owner.event_stream
        return None

    def machine_count(self) -> int:
        """Get the count of managed state machines"""
        return len(self.instances)

    def add_machine(self, name: str, template: Union[StateMachineTemplate, StateMachineInstance, str]) -> StateMachineInstance:
        """Add a new state machine from a template"""
        instance = None
        if isinstance(template, StateMachineInstance):
            instance = template
            template = instance.template

        if isinstance(template, str):
            instance = StateMachineRegistry.create(name, template, self)
            if instance is None:
                raise ValueError(f"State machine template '{template}' not found in registry")

            template = instance.template

        if name not in self.templates:
            self.templates[name] = template
            self.trigger('machine_template_added', orechestrator=self, name=name)

        if instance is None:
            instance = StateMachineInstance(name, template, self)

        self.instances[name] = instance
        self.trigger('machine_instance_added', orechestrator=self, name=name)

        return instance

    def remove_machine(self, name: str):
        """Remove a state machine"""
        if name in self.templates:
            del self.templates[name]
            self.trigger('machine_template_removed', orechestrator=self, name=name)
        if name in self.instances:
            self.trigger('machine_instance_removed', orechestrator=self, name=name)
            del self.instances[name]

    def __getattr__(self, name: str) -> Any:
        if name.startswith('_'):
            raise AttributeError(f"{type(self).__name__!r} object has no attribute {name!r}")

        instances = object.__getattribute__(self, 'instances')
        if name in instances:
            return instances[name]

        raise AttributeError(f"{type(self).__name__!r} object has no attribute or state machine {name!r}")

    def get_machine(self, name: str) -> Optional[StateMachineInstance]:
        """Explicitly get a machine instance by name"""
        return self.instances.get(name)

    def list_machines(self) -> List[str]:
        """List all machine names"""
        return list(self.instances.keys())

    def has_machine(self, name: str) -> bool:
        """Check if a machine exists by name"""
        return name in self.instances

    def model_post_init(self, __context: Any) -> None:
        super().model_post_init(__context)
        for name, template in self.templates.items():
            if isinstance(template, str):
                instance = StateMachineRegistry.create(name, template, self)
                self.templates[name] = instance.template
            else:
                instance = StateMachineInstance(name, template, self)

            self.instances[name] = instance

    def trigger(self, event: str, *args, **kwargs) -> None:
        """Trigger an event on the state machine instance"""
        super().trigger(event, *args, **kwargs)
        if self.event_stream:
            self.event_stream.trigger(event, *args, **kwargs)

    async def atrigger(self, event: str, *args, **kwargs) -> None:
        """Asynchronously trigger an event on the state machine instance"""
        await super().atrigger(event, *args, **kwargs)
        if self.event_stream:
            await self.event_stream.atrigger(event, *args, **kwargs)