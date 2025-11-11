from collections.abc import Mapping
from abc import ABC, abstractmethod
from typing import Optional, Any, List, TYPE_CHECKING, Union

from .jinjalike_template import StringOrTemplate
from .metadata_provider import MetadataProvider
from .render_variable_provider import RenderVariableProvider

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.model_config.parameters import CompletionParams


CompletionParamsOrMapping = Optional[Union['CompletionParams', Mapping[str, Any]]]

class AbstractAgentConfiguration(ABC, MetadataProvider, RenderVariableProvider):
    @abstractmethod
    @property
    def key(self) -> str:
        return ""

    @abstractmethod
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

    @abstractmethod
    @property
    def name(self) -> str:
        return "None"

    @abstractmethod
    @name.setter
    def name(self, value: Optional[str]) -> None:
        pass

    @abstractmethod
    @property
    def description(self) -> str:
        return ""

    @abstractmethod
    @description.setter
    def description(self, value: str) -> None:
        pass

    @abstractmethod
    @property
    def completion_params(self) -> Optional[CompletionParamsOrMapping]:
        return {}

    @abstractmethod
    @completion_params.setter
    def completion_params(self, value: Optional[CompletionParamsOrMapping]) -> None:
        pass

    @abstractmethod
    @property
    def tool_names(self) -> List[str]:
        return []

    @abstractmethod
    @tool_names.setter
    def tool_names(self, value: List[str]) -> None:
        pass

    @abstractmethod
    @property
    def tool_source_names(self) -> List[str]:
        return []

    @abstractmethod
    @tool_source_names.setter
    def tool_source_names(self, value: List[str]) -> None:
        pass
