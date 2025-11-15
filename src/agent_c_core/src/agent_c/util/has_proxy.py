from typing import Any, Union, Tuple

from agent_c.util.nested_access import resolve_nested, _is_mapping


class HasProxy:
    """
    Accumulates tokens via attribute access (strings) and __getitem__ (str/int).
    On str(), returns 'has_{label}' or 'no_{label}' based on existence/truthiness.
    Label is composed from the last `label_depth` path tokens, joined by `label_join`.
    """
    __slots__ = ("_root", "_path", "_sep", "_yes", "_no", "_truthy", "_label_depth", "_label_join")

    def __init__(
        self,
        root: Any,
        path: Tuple[Union[str, int], ...] = (),
        *,
        sep: str = ".",
        yes: str = "has_{name}",
        no: str = "no_{name}",
        truthy: bool = True,
        label_depth: int = 1,
        label_join: str = ".",
    ):
        self._root = root
        self._path = path
        self._sep = sep
        self._yes = yes
        self._no = no
        self._truthy = truthy
        self._label_depth = max(1, int(label_depth))
        self._label_join = label_join

    def __getattr__(self, name: str) -> "HasProxy":
        if name.startswith("__") and name.endswith("__"):
            raise AttributeError(name)
        return HasProxy(
            self._root,
            self._path + (name,),
            sep=self._sep,
            yes=self._yes,
            no=self._no,
            truthy=self._truthy,
            label_depth=self._label_depth,
            label_join=self._label_join,
        )

    def __getitem__(self, key: Union[str, int]) -> "HasProxy":
        return HasProxy(
            self._root,
            self._path + (key,),
            sep=self._sep,
            yes=self._yes,
            no=self._no,
            truthy=self._truthy,
            label_depth=self._label_depth,
            label_join=self._label_join,
        )

    # ---- fluent config ----

    def with_labels(self, yes: str | None = None, no: str | None = None) -> "HasProxy":
        return HasProxy(
            self._root,
            self._path,
            sep=self._sep,
            yes=yes or self._yes,
            no=no or self._no,
            truthy=self._truthy,
            label_depth=self._label_depth,
            label_join=self._label_join,
        )

    def require_truthy(self, flag: bool = True) -> "HasProxy":
        return HasProxy(
            self._root,
            self._path,
            sep=self._sep,
            yes=self._yes,
            no=self._no,
            truthy=flag,
            label_depth=self._label_depth,
            label_join=self._label_join,
        )

    def with_label_depth(self, n: int) -> "HasProxy":
        """Show the last n tokens in the output label (e.g., 'has_a.b')."""
        return HasProxy(
            self._root,
            self._path,
            sep=self._sep,
            yes=self._yes,
            no=self._no,
            truthy=self._truthy,
            label_depth=max(1, int(n)),
            label_join=self._label_join,
        )

    def with_label_join(self, sep: str) -> "HasProxy":
        """Change how multi-part labels are joined (default '.')."""
        return HasProxy(
            self._root,
            self._path,
            sep=self._sep,
            yes=self._yes,
            no=self._no,
            truthy=self._truthy,
            label_depth=self._label_depth,
            label_join=sep,
        )

    # ---- evaluation ----

    def _label(self) -> str:
        if not self._path:
            return self._no.format(name="")

        found, value = resolve_nested(self._root, self._path, sep=self._sep)
        ok = found and (bool(value) if self._truthy else True)

        # Build the label tail: last `label_depth` tokens as strings
        tail = self._path[-self._label_depth:]
        tail_str = self._label_join.join(str(t) for t in tail)

        return (self._yes if ok else self._no).format(name=tail_str)

    def __str__(self) -> str:
        return self._label()

    def __repr__(self) -> str:
        return self._label()

class HasProvider(HasProxy):
    def __init__(
        self,
        root: Any,
        *,
        sep: str = ".",
        yes: str = "has_{name}",
        no: str = "no_{name}",
        truthy: bool = True,
        label_depth: int = 1,
        label_join: str = ".",
    ):
        super().__init__(
            root,
            (),
            sep=sep,
            yes=yes,
            no=no,
            truthy=truthy,
            label_depth=label_depth,
            label_join=label_join,
        )

def attach_has(root: Any, attr_name: str = "has", **kwargs) -> Any:
    """
    Attach a HasProvider at `attr_name` to a dict or object.
    Extra kwargs flow into HasProvider (e.g., label_depth=2).
    """
    provider = HasProvider(root, **kwargs)
    if _is_mapping(root):
        root[attr_name] = provider
    else:
        setattr(root, attr_name, provider)
    return root