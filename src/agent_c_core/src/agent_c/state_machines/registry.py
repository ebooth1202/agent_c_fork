from typing import Dict, Type, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from agent_c.state_machines.models.base import StateMachineTemplate
    from agent_c.state_machines.models.machine_instance import StateMachineInstance


class StateMachineRegistry:
    """Registry for models with block_type field to enable polymorphic deserialization"""
    _registry: Dict[str, 'StateMachineTemplate'] = {}
    _instance_class: Optional[Type] = None

    @classmethod
    def set_instance_class(cls, instance_class: Type) -> None:
        """Set the instance class for the registry"""
        cls._instance_class = instance_class

    @classmethod
    def register_machine_template(cls, template: 'StateMachineTemplate', force_reregister: bool = False) -> None:
        """Register a template model"""
        if template.name in cls._registry and not force_reregister:
            return

        cls._registry[template.name] = template

    @classmethod
    def create(cls, instance_name: str,  name: Union[str, 'StateMachineTemplate']) -> Optional['StateMachineInstance']:
        """Create a state machine instance for a template by name"""
        if cls._instance_class is None:
            raise ValueError("Instance class not set for StateMachineRegistry")

        if isinstance(name, StateMachineTemplate):
            template = name
            return cls._instance_class(instance_name, template)

        if name in cls._registry:
            template = cls._registry[name]
            return cls._instance_class(instance_name, template)
        else:
            return None

    @classmethod
    def is_machine_template_registered(cls, name: str) -> bool:
        """Check if a template is registered"""
        return name in cls._registry

    @classmethod
    def list_types(cls) -> list[str]:
        """List all registered block types"""
        keys = list(cls._registry.keys())
        keys.sort()
        return keys
