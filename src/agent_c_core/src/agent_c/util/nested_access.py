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


