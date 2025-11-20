from collections.abc import Mapping
from typing import Optional, Any, List, TYPE_CHECKING, Union

from . import StringOrTemplate
from .metadata_provider import MetadataProvider
from .render_variable_provider import RenderVariableProvider

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.model_config.parameters import CompletionParams


CompletionParamsOrMapping = Optional[Union['CompletionParams', Mapping[str, Any]]]

class AbstractAgentConfiguration(MetadataProvider, RenderVariableProvider):

    @property
    def key(self) -> str:
        return ""

    @key.setter
    def key(self, value: str) -> None:
        pass

    @property
    def agent_instructions(self) ->  StringOrTemplate:
        return ""

    @agent_instructions.setter
    def agent_instructions(self, value: StringOrTemplate) -> None:
        pass

    @property
    def prompt_template(self) -> StringOrTemplate:
        return ""

    @prompt_template.setter
    def prompt_template(self, value: StringOrTemplate) -> None:
        pass

    @property
    def name(self) -> str:
        return "None"

    @name.setter
    def name(self, value: Optional[str]) -> None:
        pass

    @property
    def description(self) -> str:
        return ""

    @description.setter
    def description(self, value: str) -> None:
        pass

    @property
    def completion_params(self) -> Optional[CompletionParamsOrMapping]:
        return {}

    @completion_params.setter
    def completion_params(self, value: Optional[CompletionParamsOrMapping]) -> None:
        pass

    @property
    def tool_names(self) -> List[str]:
        return []

    @tool_names.setter
    def tool_names(self, value: List[str]) -> None:
        pass

    @property
    def tool_source_names(self) -> List[str]:
        return []

    @tool_source_names.setter
    def tool_source_names(self, value: List[str]) -> None:
        pass

    def tool_name_filter(self, tool_name: str) -> bool:
        return True

    def tool_source_name_filter(self, tool_source_name: str) -> bool:
        return True

    @property
    def template(self) -> StringOrTemplate:
        if hasattr(self, '_template'):
            return self._template
        return self.agent_instructions

    @template.setter
    def template(self, value: StringOrTemplate) -> None:
        self._template = value

