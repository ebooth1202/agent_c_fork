import fnmatch
import os
import re
import datetime
import platform

from typing import List, Set, Optional, Union

DEFAULT_TREE_IGNORE_PATTERNS = [".git", "__pycache__", "*.pyc", "node_modules", ".venv"]

def to_snake_case(s: str, remove_prefixes: Optional[Union[str, List[str]]] = None, remove_suffixes: Optional[Union[str, List[str]]] = None) -> str:
    """
    Converts a given string to snake_case format.

    - Replaces '.' and ' ' with '_'.
    - Removes all non-word characters.
    - Inserts an underscore before uppercase letters and converts them to lowercase.

    Args:
        s (str): The input string to convert to snake_case.
        remove_prefixes (Optional[Union[str, List[str]]]): Prefix or list of prefixes to remove from the start of the string.
        remove_suffixes (Optional[Union[str, List[str]]]): Suffix or list of suffixes to remove from the end of the string.

    Returns:
        str: The snake_case version of the input string.
    """
    s = re.sub(r'[\.\s]', '_', s)  # Replace '.' and ' ' with '_'
    s = re.sub(r'\W', '', s)  # Remove non-word characters
    result = ''.join(['_' + i.lower() if i.isupper() else i for i in s]).lstrip('_')

    if remove_prefixes:
        if isinstance(remove_prefixes, str):
            remove_prefixes = [remove_prefixes]

        # Sort by length (longest first) to ensure longest matches are tried first
        sorted_prefixes = sorted(remove_prefixes, key=len, reverse=True)
        escaped = [re.escape(p) for p in sorted_prefixes]
        pattern = f"^({'|'.join(escaped)})_?"
        result = re.sub(pattern, '', result, count=1)

    if remove_suffixes:
        if isinstance(remove_suffixes, str):
            remove_suffixes = [remove_suffixes]

        sorted_suffixes = sorted(remove_suffixes, key=len, reverse=True)
        escaped = [re.escape(s) for s in sorted_suffixes]
        pattern = f"_?({'|'.join(escaped)})$"
        result = re.sub(pattern, '', result, count=1)

    return result

def pascal_to_spaced(text):
    """
    Convert PascalCase string to space-separated words.

    Example: "RemoveToolCommand" -> "Remove Tool Command"
    """
    return re.sub(r'(?<!^)(?=[A-Z])', ' ', text)

def generate_path_tree(start_path: str, prefix: str = "", ignore_patterns: List[str] = None) -> List[str]:
    """
    Generates a directory structure tree as a list of formatted lines indicating structure.

    Args:
        start_path (str): The root directory to start generating the tree from.
        prefix (str, optional): String prefix used to maintain visual alignment during recursion. Defaults to "".
        ignore_patterns (List[str], optional): List of patterns to ignore. Can include glob patterns like ".git" or "*.pyc". Defaults to None.

    Returns:
        List[str]: A list of strings representing the recursive directory structure.
    """
    if ignore_patterns is None:
        ignore_patterns = DEFAULT_TREE_IGNORE_PATTERNS

    tree_structure: List[str] = []
    contents: List[str] = os.listdir(start_path)  # Get directory contents
    contents.sort()  # Sort for consistency

    # Filter out ignored patterns
    filtered_contents = [name for name in contents if not any(fnmatch.fnmatch(name, pattern) for pattern in ignore_patterns)]

    for index, name in enumerate(filtered_contents):
        path: str = os.path.join(start_path, name)
        connector: str = "├── " if index < len(filtered_contents) - 1 else "└── "  # Connector icon for tree-like structure

        tree_structure.append(f"{prefix}{connector}{name}")  # Add current file/folder to the structure

        if os.path.isdir(path):
            # If it's a directory, recursively generate sub-path(s)
            extension = "│   " if index < len(filtered_contents) - 1 else "    "  # Extend prefix for consistent formatting
            tree_structure.extend(generate_path_tree(path, prefix + extension, ignore_patterns))

    return tree_structure

def platform_timestamp() -> str:
    """
    Retrieves the current local timestamp formatted according to the OS platform.

    Returns:
        str: Formatted timestamp.

    Raises:
        Logs an error if formatting the timestamp fails, returning an error message.
    """
    try:

        local_time_with_tz = datetime.datetime.now(datetime.timezone.utc).astimezone()
        if platform.system() == "Windows":
            formatted_timestamp = local_time_with_tz.strftime('%A %B %#d, %Y %#I:%M%p (%Z %z)')
        else:
            formatted_timestamp = local_time_with_tz.strftime('%A %B %-d, %Y %-I:%M%p (%Z %z)')
        return formatted_timestamp
    except Exception:
        return 'Warn the user that there was an error formatting the timestamp.'

from string import Template


class JinjaLikeTemplate(Template):
    """
    Simple Template variant that recognizes {{ name }} placeholders.

    It only supports bare identifiers matching Template.idpattern, e.g.:

        {{ name }}
        {{user}}
    """
    def __format__(self, format_spec):
        return self.template


    # Drop IGNORECASE so we just get VERBOSE from base class
    flags = 0
    #idpattern = Template.idpattern  # reuse same identifier rules
    idpattern = r'(?a:[_a-z][\.\/_a-z0-9]*)'

    # Important: this is a *string*, not a compiled regex.
    # Also important: we define 'escaped', 'braced', and 'invalid'
    # as impossible branches so the base methods don't break.
    pattern = (
        r"""
        (?P<escaped>^\b\B) |      # never matches; placeholder only
        (?P<braced>^\b\B)  |      # never matches; placeholder only
        (?P<invalid>^\b\B) |      # never matches; placeholder only
        \{\{\s*
            (?P<named>""" + idpattern + r""")
        \s*\}\}
        """
    )

    callable__id_pattern = r'(?a:[_a-z][\.\/_a-z0-9\s\(\)\:\"\'=\[\]]*)'

    # Important: this is a *string*, not a compiled regex.
    # Also important: we define 'escaped', 'braced', and 'invalid'
    # as impossible branches so the base methods don't break.
    callable_pattern = (
            r"""
            (?P<escaped>^\b\B) |      # never matches; placeholder only
            (?P<braced>^\b\B)  |      # never matches; placeholder only
            (?P<invalid>^\b\B) |      # never matches; placeholder only
            \{%\s*
                (?P<named>""" + callable__id_pattern + r""")
            \s*%\}
            """
    )
    async_callable_pattern = (
            r"""
            (?P<escaped>^\b\B) |      # never matches; placeholder only
            (?P<braced>^\b\B)  |      # never matches; placeholder only
            (?P<invalid>^\b\B) |      # never matches; placeholder only
            \{~\s*
                (?P<named>""" + callable__id_pattern + r""")
                \s*~\}
                """
    )

    def get_identifiers(self) -> Set[str]:
        ids = set(super().get_identifiers())
        return ids.union(self.get_callable_identifiers()).union(self.get_async_callable_identifiers())

    def get_expression_identifiers(self) -> Set[str]:
        pattern = re.compile(self.pattern, self.flags | re.VERBOSE)
        return set(self._get_identifiers(pattern))

    def get_callable_identifiers(self) -> Set[str]:
        pattern = re.compile(self.callable_pattern, self.flags | re.VERBOSE)
        return set(self._get_identifiers(pattern))

    def get_async_callable_identifiers(self) -> Set[str]:
        pattern = re.compile(self.async_callable_pattern, self.flags | re.VERBOSE)
        return set(self._get_identifiers(pattern))


    def _get_identifiers(self, pattern: re.Pattern) -> List[str]:
        ids = []
        for mo in pattern.finditer(self.template):
            named = mo.group('named') or mo.group('braced')
            if named is not None and named not in ids:
                # add a named group only the first time it appears
                ids.append(named)
            elif (named is None
                and mo.group('invalid') is None
                and mo.group('escaped') is None):
                # If all the groups are None, there must be
                # another group we're not expecting
                raise ValueError('Unrecognized named group in pattern',
                    self.pattern)
        return ids



    @property
    def block_expressions(self) -> set[str]:
        identifiers = self.get_identifiers()
        return set([ident for ident in identifiers if ident.startswith(("blocks/", "block/"))])

    @property
    def nonblock_expressions(self) -> set[str]:
        identifiers = self.get_identifiers()
        return set([ident for ident in identifiers if not ident.startswith(("blocks/", "block/"))])