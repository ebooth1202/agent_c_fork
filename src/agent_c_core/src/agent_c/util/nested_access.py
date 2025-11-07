from typing import Any, Iterable, MutableMapping, Tuple, Union, List
from types import SimpleNamespace
import re

_SENTINEL = object()


def _is_mapping(obj: Any) -> bool:
    return isinstance(obj, MutableMapping)

def _is_sequence(obj: Any) -> bool:
    # Treat list/tuple as indexable sequences; exclude str/bytes
    return isinstance(obj, (list, tuple, set))

def _get_child(container: Any, key: Union[str, int], default: Any = _SENTINEL) -> Any:
    """Get child for dict/object/sequence by key/attr/index."""
    # sequence index
    if isinstance(key, int):
        if _is_sequence(container) and -len(container) <= key < len(container):
            return container[key]
        return default

    if _is_sequence(container):
        return key in container

    # mapping key
    if _is_mapping(container):
        return container.get(key, default)

    # object attribute
    return getattr(container, key, default)


def _set_child(container: Any, key: Union[str, int], value: Any) -> None:
    """Set child for dict/object by key/attr; sequences are not auto-grown here."""
    if isinstance(key, int):
        if _is_sequence(container) and -len(container) <= key < len(container):
            container[key] = value
            return
        raise TypeError("Cannot set by index on non-sequence or out-of-range index.")

    if _is_mapping(container):
        container[key] = value
    else:
        setattr(container, key, value)

# ---------------- path parsing ----------------
# Supports:
#   a.b.c
#   items.0.name         (numeric path segment)
#   items[0].name
#   dict['a.b'].c        (quoted bracket key allows dots inside)
#   dict["spaced key"]
#
# Returns list of tokens: ['items', 0, 'name', ...]

_BRACKET_RE = re.compile(
    r"""
    (?:^|\.)(?P<name>[A-Za-z_]\w*)     # dotted name parts: foo.bar
    |                                  # OR bracketed:
    \[
        (?:
            (?P<index>-?\d+)           # [123] or [-1]
            |
            (?P<q>["'])(?P<qname>(?:\\.|(?!\1).)*)\1   # ["quoted key"] or ['quoted key']
        )
    \]
    """,
    re.VERBOSE,
)

def _unescape(s: str) -> str:
    # Simple unescape for \" and \'
    return s.replace(r"\'", "'").replace(r'\"', '"')

def tokenize_path(path: Union[str, Iterable[Any]], sep: str = ".") -> List[Union[str, int]]:
    if not isinstance(path, str):
        # Already tokenized (e.g., HasProxy passes a tuple)
        return list(path)

    tokens: List[Union[str, int]] = []
    # We walk the string left-to-right, matching either .name or [index]/["key"]
    i = 0
    while i < len(path):
        m = _BRACKET_RE.match(path, i)
        if not m:
            # If nothing matches, try to consume a bare segment until next dot
            # (supports plain 'foo' at start)
            if i == 0:
                j = path.find(sep, i)
                if j == -1:
                    tokens.append(path[i:])
                    break
                tokens.append(path[i:j])
                i = j + 1
                continue
            # Invalid syntax
            raise ValueError(f"Invalid path syntax near: {path[i:]!r}")

        if m.group("name") is not None:
            tokens.append(m.group("name"))
        elif m.group("index") is not None:
            tokens.append(int(m.group("index")))
        else:
            tokens.append(_unescape(m.group("qname") or ""))

        i = m.end()

    return tokens

def resolve_nested(root: Any, path: Union[str, Iterable[Any]], sep: str = ".") -> Tuple[bool, Any]:
    """
    Walk across dicts, objects, and sequences using tokens produced by tokenize_path.
    Returns (found, value). 'found' is False if any segment is missing/invalid.
    """
    tokens = tokenize_path(path, sep=sep)
    current = root
    for tok in tokens:
        current = _get_child(current, tok, default=_SENTINEL)
        if current is _SENTINEL:
            return False, None
    return True, current

def get_nested(root: Any, path: Union[str, Iterable[Any]], sep: str = ".", default: Any = None, *, require_truthy: bool = False) -> Any:
    found, value = resolve_nested(root, path, sep=sep)
    if not found:
        return default
    if require_truthy and not value:
        return default
    return value

def set_nested(
    root: Any,
    path: str,
    value: Any,
    sep: str = ".",
    create_missing: str = "dict",
    overwrite_non_container: bool = True,
) -> None:
    """
    Set a value at a nested dict/object path like 'a.b.c'.

    - Traversal treats each path segment as dict key (if current is a Mapping)
      or attribute name (otherwise).
    - If a segment is missing, it will be created:
        * create_missing='dict'  -> {}
        * create_missing='ns'    -> SimpleNamespace()
        * create_missing=None    -> don't create; return without setting
    - If a segment exists but isn't a container (dict or object with attrs), then:
        * overwrite_non_container=True  -> replace it with a fresh container (per create_missing)
        * overwrite_non_container=False -> abort without setting

    Behavior mirrors your original function's auto-creation/overwrite, just generalized.
    """
    if create_missing not in ("dict", "ns", None):
        raise ValueError("create_missing must be 'dict', 'ns', or None")

    def _new_container():
        if create_missing == "dict":
            return {}
        elif create_missing == "ns":
            return SimpleNamespace()
        else:
            return None  # will signal we shouldn't create

    parts = path.split(sep)
    current = root

    for part in parts[:-1]:
        next_val = _get_child(current, part, default=_SENTINEL)

        if next_val is _SENTINEL:
            # Missing segment
            newc = _new_container()
            if newc is None:
                return  # can't create; bail like a no-op
            _set_child(current, part, newc)
            current = newc
            continue

        # Segment exists; if it's a usable container, descend
        if _is_mapping(next_val) or hasattr(next_val, "__dict__"):
            current = next_val
            continue

        # Not a container
        if overwrite_non_container:
            newc = _new_container()
            if newc is None:
                return
            _set_child(current, part, newc)
            current = newc
        else:
            return  # refuse to overwrite; no-op

    # Set the leaf
    leaf_key = parts[-1]
    _set_child(current, leaf_key, value)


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
        path: tuple[Union[str, int], ...] = (),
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