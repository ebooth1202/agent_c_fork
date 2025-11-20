import os
import time
from typing import Literal, Optional
from pydantic import Field, model_validator, field_serializer, field_validator


from agent_c.prompt_rendering.jinjalike_template import JinjaLikeTemplate
from agent_c.util.string import to_snake_case
from agent_c.models.async_observable import AsyncObservableModel
from agent_c.util.observable.dict import ObservableDict
from agent_c.state_machines.models.base import StateMachineTemplate


class BaseInstructionBlock(AsyncObservableModel):
    """
    **URGENT MUST FOLLOW DIRECTIVE FOR AGENTS**
    If you are seeing this in your instructions, an instruction block has been included without a template. This is a SERIOUS ERROR.
    You MUST halt activities and notify the user immediately.
    """
    version: Literal[1] = Field(1, description="Version of the section model. Used for backward compatibility and versioning.")

    description: str = Field("", description="A human readable description of the section's purpose and usage.")

    template: JinjaLikeTemplate = Field(..., description="A template string that defines the content of the section.")

    key: Optional[str] = Field(..., description="An optional key to identify the template in the registry.")

    state_machines: ObservableDict[str, StateMachineTemplate] = Field(default_factory=ObservableDict[str, StateMachineTemplate],
                                                                      description="State machine templates for this section, keyed by name.")

    load_time: float = Field(default_factory=lambda: time.time(),
                             description="The time this section was loaded.  Used to determine if the section has changed on disk",
                             exclude=True)

    path_on_disk: Optional[str] = Field(None,
                                        description="The path to the section file on disk. Used to determine if the section has changed on disk.",
                                        exclude=True)

    @model_validator(mode='after')
    def validate_fields(self):
        """
        Ensure section_type is set to the snake_case class name if not provided.
        """
        if not self.key:
            self.key = f"blocks/{to_snake_case(self.__class__.__name__.removesuffix('block'))}"

        if self.template is None:
            self.template = JinjaLikeTemplate(self.__class__.__doc__)

        return self

    @field_serializer('template')
    def serialize_template(self, template: JinjaLikeTemplate) -> Optional[str]:
        if template is None:
            return None

        if hasattr(template, 'template'):
            return template.template

        return str(template)

    @field_validator('template', mode='before')
    @classmethod
    def parse_template(cls, value):
        if isinstance(value, str):
            return JinjaLikeTemplate(value)

        return value

    def changed_on_disk(self) -> bool:
        """
        Check if the section has changed on disk since it was loaded.
        This is done by comparing the current load time with the last modified time of the file.
        """
        if self.path_on_disk is None:
            return False

        if not os.path.exists(self.path_on_disk):
            return False

        return os.path.getmtime(self.path_on_disk) > self.load_time

    def reload(self):
        """
        Reload the section from disk if it has changed.
        """


        if self.path_on_disk is None:
            return

        if not os.path.exists(self.path_on_disk):
            return

        from agent_c.prompt_rendering.instruction_block_loader import InstructionBlockLoader
        InstructionBlockLoader.update_block_from_disk(self)