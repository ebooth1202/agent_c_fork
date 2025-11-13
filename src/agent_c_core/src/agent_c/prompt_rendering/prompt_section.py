import inspect
from functools import wraps
from textwrap import dedent
from typing import Callable, Any, Dict, List, TYPE_CHECKING, Optional
from pydantic import Field, field_validator, model_validator, field_serializer

from agent_c.models.base import BaseModel
from agent_c.util import to_snake_case
from agent_c.prompt_rendering.jinjalike_template import JinjaLikeTemplate

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext

def prompt_variable(func: Callable) -> Callable:
    """
    Decorator to mark that method generates a variable for rendering the system prompt.
    Automatically detects async methods and marks them accordingly.
    """
    is_async = inspect.iscoroutinefunction(func)

    if is_async:
        @wraps(func)
        async def async_wrapper(*args: Any) -> Any:
            return await func(*args)

        async_wrapper.is_prompt_var = True
        async_wrapper.is_async_prompt_var = True
        return async_wrapper
    else:
        @wraps(func)
        def sync_wrapper(*args: Any) -> Any:
            return func(*args)

        sync_wrapper.is_prompt_var = True
        sync_wrapper.is_async_prompt_var = False
        return sync_wrapper

class PromptSection(BaseModel):
    section_type: str = Field(None, description="The type of the prompt section, used for registration and identification.")
    name: str = Field(None, description="The name of the prompt section, used if rendering the section header.")
    template: Optional[JinjaLikeTemplate] = Field(None, description="The template string for the prompt section.")
    render_section_header: bool = Field(False, description="Whether to render a section header.")
    required: bool = Field(False, description="Whether this section is required. If true and rendering fails the completion will be halted")

    _prompt_var_attrs: Optional[Dict[str, Callable]] = None

    def _cache_prompt_vars(self):
        if self._prompt_var_attrs is not None:
            return

        self._prompt_var_attrs = {}

        for attr_name in dir(self):
            if attr_name.startswith('_'):
                continue

            attr = getattr(self, attr_name)
            if callable(attr) and getattr(attr, 'is_prompt_var', False):
               self._prompt_var_attrs[attr_name] = attr

    @property
    def prompt_var_attrs(self) -> Dict[str, Callable]:
        if self._prompt_var_attrs is None:
            self._cache_prompt_vars()

        return self._prompt_var_attrs


    @model_validator(mode='after')
    def validate_section_type(self):
        if self.section_type is None:
            self.section_type  = to_snake_case(self.__class__.__name__.removesuffix('Section'))

        if self.name is None:
            self.name = self.section_type.replace('_', ' ').title()

        return self

    @field_serializer('template')
    def serialize_template(self, template: JinjaLikeTemplate) -> Optional[str]:
        if template is None:
            return None

        return template.template

    @field_validator('template', mode='before')
    @classmethod
    def validate_template(cls, v: Any) -> JinjaLikeTemplate:
        if v is None:
            if cls.__doc__ is None:
                v = "This prompt section has no template defined."
            else:
                v = dedent(cls.__doc__)

        if isinstance(v, str):
           v = JinjaLikeTemplate(v)

        if not isinstance(v, JinjaLikeTemplate):
            raise ValueError("Template must be a string or JinjaLikeTemplate instance.")

        return v


    @classmethod
    def get_dynamic_property_names(cls) -> List[str]:
        """
        Retrieves the names of all dynamic properties defined in the PromptSection.

        Returns:
            List[str]: A list of dynamic property names.
        """
        dynamic_prop_names: List[str] = []
        for attr_name in dir(cls):
            # Skip internal or special attributes
            if attr_name.startswith('_'):
                continue

            attr = getattr(cls, attr_name)
            if callable(attr) and getattr(attr, 'is_prompt_var', False):
                dynamic_prop_names.append(attr_name)

        return dynamic_prop_names

    async def populate_prompt_vars(self, context: 'InteractionContext'):
        """
        Populates the prompt variables in the given interaction context
        by invoking all dynamic property methods.
        """
        for k, v in self.prompt_var_attrs:
            if v.is_async_prompt_var:
                context.prompt_vars[k] = await v(context)
            else:
                context.prompt_vars[k] = v(context)


    async def render(self, data: Dict[str, Any]) -> Optional[str]:
        template: JinjaLikeTemplate = JinjaLikeTemplate(self.template)
        result = template.substitute(data)
        return result

    def __init_subclass__(cls, **kwargs):
        """Automatically register subclasses"""
        super().__init_subclass__(**kwargs)
        if cls.__name__.startswith('Base'):
            return

        from agent_c.util.registries.section import SectionRegistry
        SectionRegistry.register_section_class(cls)