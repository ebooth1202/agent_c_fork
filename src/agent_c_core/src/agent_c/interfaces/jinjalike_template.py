from abc import ABC, abstractmethod
from typing import Set, Union


class AbstractJinjaLikeTemplate(ABC):
    @abstractmethod
    @property
    def template(self) -> str:
        return ""

    @abstractmethod
    @template.setter
    def template(self, value: str) -> None:
        pass

    @abstractmethod
    def get_identifiers(self) -> Set[str]:
        pass

    @abstractmethod
    def get_expression_identifiers(self) -> Set[str]:
        pass

    @abstractmethod
    def get_callable_identifiers(self) -> Set[str]:
        pass

    @abstractmethod
    def get_async_callable_identifiers(self) -> Set[str]:
        pass

    @abstractmethod
    @property
    def block_expressions(self) -> set[str]:
        pass

    @abstractmethod
    @property
    def nonblock_expressions(self) -> set[str]:
        pass

StringOrTemplate = Union[str, AbstractJinjaLikeTemplate]