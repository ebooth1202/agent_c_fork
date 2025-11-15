import re

from string import Template
from typing import List, Set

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
    #flags = 0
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
        pattern = re.compile(self.pattern) # self.flags | re.VERBOSE)
        return set(self._get_identifiers(pattern))

    def get_callable_identifiers(self) -> Set[str]:
        pattern = re.compile(self.callable_pattern) #, self.flags | re.VERBOSE)
        return set(self._get_identifiers(pattern))

    def get_async_callable_identifiers(self) -> Set[str]:
        pattern = re.compile(self.async_callable_pattern) #, self.flags | re.VERBOSE)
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
    def skip_block_expressions(self) -> set[str]:
        identifiers = self.get_identifiers()
        return set([ident.removeprefix('skip/') for ident in identifiers if ident.startswith("skip/blocks/")])

    @property
    def block_expressions(self) -> set[str]:
        identifiers = self.get_identifiers()
        return set([ident for ident in identifiers if ident.startswith("blocks/")])

    @property
    def nonblock_expressions(self) -> set[str]:
        identifiers = self.get_identifiers()
        return set([ident for ident in identifiers if not ident.startswith(("blocks/", "skip/"))])