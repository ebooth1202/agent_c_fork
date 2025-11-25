from typing import Any, Optional
from pydantic import Field, field_validator, model_validator

from agent_c.util import to_snake_case
from agent_c.models.base import BaseModel
from agent_c.util.registries.event import EventRegistry


class BaseEvent(BaseModel):
    """
    A base model for event objects.

    Attributes:
        type (str): The type identifier for the event. Defaults to the snake_case
            version of the class name if not provided.

    Args:
        **data: Arbitrary keyword arguments that will be used to initialize the model.
            If 'type' is not provided in the data, it will be automatically set to
            the snake_case version of the class name, without "event".
    """
    event_type: str = Field(..., description="The type of the event. Defaults to the snake case class name without event" )
    context: Optional[Any] = Field(None, description="Optional context information associated with the event.", exclude=True)

    @property
    def binary(self) -> bool:
        return False

    @property
    def type(self):
        return self.event_type

    @model_validator(mode='before')
    @classmethod
    def set_type_if_missing(cls, data: Any):
        if isinstance(data, dict) and 'event_type' not in data:
            data = {**data, 'event_type': to_snake_case(cls.__name__.removesuffix('Event'))}
        return data

    def __init_subclass__(cls, **kwargs):
        """Auto-register event classes when they're defined"""
        super().__init_subclass__(**kwargs)
        EventRegistry.register(cls)
