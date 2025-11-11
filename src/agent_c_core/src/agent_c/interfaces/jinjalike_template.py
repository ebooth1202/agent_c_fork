from typing import Set, Union


class AbstractJinjaLikeTemplate:
    @property
    def template(self) -> str:
        return ""

    @template.setter
    def template(self, value: str) -> None:
        pass

    def get_identifiers(self) -> Set[str]:
        pass

    def get_expression_identifiers(self) -> Set[str]:
        pass

    def get_callable_identifiers(self) -> Set[str]:
        pass

    def get_async_callable_identifiers(self) -> Set[str]:
        pass

    @property
    def block_expressions(self) -> set[str]:
        return set()

    @property
    def nonblock_expressions(self) -> set[str]:
        return set()

StringOrTemplate = Union[str, AbstractJinjaLikeTemplate]