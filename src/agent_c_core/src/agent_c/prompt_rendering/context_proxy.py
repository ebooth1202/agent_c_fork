from __future__ import annotations
from types import SimpleNamespace
from typing import Any, Mapping, MutableMapping, Iterable


def _wrap(value: Any) -> Any:
    """Recursively wrap dicts/lists so they support dot access."""
    if isinstance(value, Mapping):
        return ContextProxy(value)
    if isinstance(value, list):
        return [_wrap(v) for v in value]
    if isinstance(value, tuple):
        return tuple(_wrap(v) for v in value)
    return value


class ContextProxy(SimpleNamespace):
    """
    Provides attribute access for dict-like structures, recursively.

    - proxy.key  -> mapping['key'] if underlying is a dict-like
    - proxy['key'] still works
    - nested dicts/lists get wrapped as well
    """

    def __init__(self, mapping: Mapping[str, Any]):
        # don’t call SimpleNamespace.__init__ directly with mapping,
        # we want to wrap nested values first.
        super().__setattr__("_mapping", dict(mapping))

    def __getattr__(self, name: str) -> Any:
        mapping = super().__getattribute__("_mapping")
        if name in mapping:
            return _wrap(mapping[name])
        raise AttributeError(name)

    def __getitem__(self, key: str) -> Any:
        mapping = super().__getattribute__("_mapping")
        return _wrap(mapping[key])

    def __setattr__(self, name: str, value: Any) -> None:
        mapping = super().__getattribute__("_mapping")
        mapping[name] = value

    def __setitem__(self, key: str, value: Any) -> None:
        mapping = super().__getattribute__("_mapping")
        mapping[key] = value

    def to_dict(self) -> dict:
        return dict(super().__getattribute__("_mapping"))
