import re
from typing import Set, List, Dict, Any, Optional, Callable, Coroutine, LiteralString, Tuple
from dataclasses import dataclass
from enum import Enum

from agent_c.prompt_rendering import RenderStats
from agent_c.prompt_rendering.control_flow_parser import ControlFlowParser
from agent_c.util.logging_utils import LoggingManager


class ExpressionType(Enum):
    """Types of template expressions"""
    VARIABLE = "variable"  # {{ expr }}
    STATEMENT = "statement"  # {% expr %}
    ASYNC = "async"  # {~ expr ~}


@dataclass
class TemplateExpression:
    """Represents a single expression found in a template"""
    type: ExpressionType
    content: str
    start: int
    end: int
    full_match: str


class JinjaLikeTemplate:
    """
    A Jinja-like template engine that supports:
    - {{ expr }} for variable/expression substitution
    - {% expr %} for statement evaluation (including conditionals)
    - {~ expr ~} for async expression evaluation

    Supports full Python expressions including:
    - Conditionals: {% "text" if condition else "other" %}
    - Function calls: {% func(arg1, arg2) %}
    - Complex expressions: {{ context.user.name.upper() }}
    """

    # Regex patterns for different expression types
    VARIABLE_PATTERN = r'\{\{\s*(.+?)\s*\}\}'
    STATEMENT_PATTERN = r'\{%\s*(.+?)\s*%\}'
    ASYNC_PATTERN = r'\{~\s*(.+?)\s*~\}'

    def __init__(self, template: str):
        self.template = template
        self._expressions: Optional[List[TemplateExpression]] = None
        self._control_flow_parser = ControlFlowParser()

    def __format__(self, format_spec):
        return self.template

    @property
    def expressions(self) -> List[TemplateExpression]:
        """Parse and cache all expressions in the template"""
        if self._expressions is None:
            self._expressions = self._parse_expressions()
        return self._expressions

    def _parse_expressions(self) -> List[TemplateExpression]:
        """Find all expressions in the template and return them in order"""
        expressions = []

        # Find all variable expressions {{ }}
        for match in re.finditer(self.VARIABLE_PATTERN, self.template, re.DOTALL):
            expressions.append(TemplateExpression(
                type=ExpressionType.VARIABLE,
                content=match.group(1).strip(),
                start=match.start(),
                end=match.end(),
                full_match=match.group(0)
            ))

        # Find all statement expressions {% %}
        for match in re.finditer(self.STATEMENT_PATTERN, self.template, re.DOTALL):
            expressions.append(TemplateExpression(
                type=ExpressionType.STATEMENT,
                content=match.group(1).strip(),
                start=match.start(),
                end=match.end(),
                full_match=match.group(0)
            ))

        # Find all async expressions {~ ~}
        for match in re.finditer(self.ASYNC_PATTERN, self.template, re.DOTALL):
            expressions.append(TemplateExpression(
                type=ExpressionType.ASYNC,
                content=match.group(1).strip(),
                start=match.start(),
                end=match.end(),
                full_match=match.group(0)
            ))

        # Sort by position in template
        expressions.sort(key=lambda e: e.start)
        return expressions

    def get_identifiers(self) -> Set[str]:
        """
        Get all identifiers used in the template.
        This extracts simple identifiers for backward compatibility.
        """
        identifiers = set()
        identifiers.update(self.get_expression_identifiers())
        identifiers.update(self.get_callable_identifiers())
        identifiers.update(self.get_async_callable_identifiers())
        return identifiers

    def get_expression_identifiers(self) -> Set[str]:
        """Get identifiers from {{ }} expressions"""
        identifiers = set()
        for expr in self.expressions:
            if expr.type == ExpressionType.VARIABLE:
                # Extract simple identifiers (for blocks/ references)
                simple_ids = self._extract_simple_identifiers(expr.content)
                identifiers.update(simple_ids)
        return identifiers

    def get_callable_identifiers(self) -> Set[str]:
        """Get identifiers from {% %} expressions"""
        identifiers = set()
        for expr in self.expressions:
            if expr.type == ExpressionType.STATEMENT:
                simple_ids = self._extract_simple_identifiers(expr.content)
                identifiers.update(simple_ids)
        return identifiers

    def get_async_callable_identifiers(self) -> Set[str]:
        """Get identifiers from {~ ~} expressions"""
        identifiers = set()
        for expr in self.expressions:
            if expr.type == ExpressionType.ASYNC:
                simple_ids = self._extract_simple_identifiers(expr.content)
                identifiers.update(simple_ids)
        return identifiers

    @staticmethod
    def _extract_simple_identifiers(expr: str) -> Set[str]:
        """
        Extract simple dot-notation and slash-notation identifiers from an expression.
        This is for backward compatibility with block references like 'blocks/...'
        """
        identifiers = set()

        # Pattern for simple identifiers with dots, slashes, underscores
        # Matches things like: context.user, blocks/admin, tpl.if_block, skip/blocks/foo
        identifier_pattern = r'\b([a-z_][a-z0-9_]*(?:[\.\/][a-z_][a-z0-9_]*)*)\b'

        for match in re.finditer(identifier_pattern, expr, re.IGNORECASE):
            identifiers.add(match.group(1))

        return identifiers

    @staticmethod
    def _is_simple_identifier(expr: str) -> bool:
        """
        Check if an expression is a simple identifier (possibly with dots/slashes).
        These should be looked up directly rather than evaluated.
        """
        # Pattern for simple identifiers: name, name.attr, blocks/path
        simple_id_pattern = r'^[a-z_][a-z0-9_]*(?:[\.\/][a-z_][a-z0-9_]*)*$'
        return bool(re.match(simple_id_pattern, expr, re.IGNORECASE))

    @property
    def skip_block_expressions(self) -> Set[str]:
        """Get skip/blocks/ identifiers"""
        identifiers = self.get_identifiers()
        return set([
            ident.removeprefix('skip/')
            for ident in identifiers
            if ident.startswith("skip/blocks/")
        ])

    @property
    def block_expressions(self) -> Set[str]:
        """Get blocks/ identifiers"""
        identifiers = self.get_identifiers()
        return set([
            ident for ident in identifiers
            if ident.startswith("blocks/")
        ])

    @property
    def nonblock_expressions(self) -> Set[str]:
        """Get non-block identifiers"""
        identifiers = self.get_identifiers()
        return set([
            ident for ident in identifiers
            if not ident.startswith(("blocks/", "skip/"))
        ])

    def substitute(self, data: Dict[str, Any]) -> str:
        """
        Substitute expressions with values from data dict.
        This is for backward compatibility - the new render method is preferred.
        """
        result = self.template

        # Sort expressions by start position in reverse to maintain positions during replacement
        sorted_exprs = sorted(self.expressions, key=lambda e: e.start, reverse=True)

        for expr in sorted_exprs:
            # For substitute, we just do simple variable replacement
            # The actual evaluation happens in render_expression
            if expr.content in data:
                replacement = str(data[expr.content])
                result = result[:expr.start] + replacement + result[expr.end:]

        return result

    async def render_expression(
            self,
            expr: TemplateExpression,
            env: Dict[str, Any],
            as_markdown: Optional[Callable] = None,
            replace_missing_with: Optional[str] = None,
            render_stats: Optional[RenderStats] = None
    ) -> str:
        """
        Evaluate a single expression and return its string representation.

        Args:
            expr: The expression to evaluate
            env: The evaluation environment (globals/locals)
            as_markdown: Optional function to convert result to markdown
            replace_missing_with: Optional string to replace missing variables
            render_stats: Optional RenderStats object to track rendering stats

        Returns:
            String representation of the evaluated expression
        """
        try:
            # Check if this is a simple identifier (like blocks/system/core)
            # If so, try direct lookup first
            if self._is_simple_identifier(expr.content):
                if expr.content in env:
                    result = env[expr.content]
                    if as_markdown:
                        return as_markdown(result)
                    return str(result) if result is not None else ""

            # Add safe builtins
            safe_builtins = {
                'str': str,
                'int': int,
                'float': float,
                'bool': bool,
                'len': len,
                'sum': sum,
                'min': min,
                'max': max,
                'abs': abs,
                'round': round,
                'sorted': sorted,
                'list': list,
                'dict': dict,
                'set': set,
                'tuple': tuple,
                'enumerate': enumerate,
                'zip': zip,
                'range': range,
                'any': any,
                'all': all
            }

            # Evaluate the expression
            if expr.type == ExpressionType.ASYNC:
                # For async expressions, eval then await if it's a coroutine
                result = eval(expr.content, {'__builtins__': safe_builtins}, env)
                if callable(result):
                    result = await result()
                # Check if result is a coroutine (not yet awaited)
                import inspect
                if inspect.iscoroutine(result):
                    result = await result
            else:
                # For regular expressions, just eval
                result = eval(expr.content, {'__builtins__': safe_builtins}, env)
                if callable(result) and expr.type == ExpressionType.STATEMENT:
                    # Call callables in statement context
                    result = result()
                # Check if result is a coroutine
                import inspect
                if inspect.iscoroutine(result):
                    result = await result

            # Convert to string
            if as_markdown:
                return as_markdown(result)

            return str(result) if result is not None else ""

        except Exception as e:
            if render_stats is not None:
                render_stats.add_failed_expressions(expr.content)
            LoggingManager("JinjaLikeTemplate").get_logger().exception(f"Error evaluating expression '{expr.content}': {e}", exc_info=True)
            if replace_missing_with is not None:
                return replace_missing_with

            return f"~@@ ERROR evaluating '{expr.content}': {e.__class__.__name__} {e} @@~"

    async def render(
            self,
            env: Dict[str, Any],
            as_markdown: Optional[Callable] = None,
            replace_missing_with: Optional[str] = None,
            render_stats: Optional[RenderStats] = None
    ) -> Tuple[Set[str], str, Dict[str, str]]:
        """
        Render the template by evaluating all expressions.

        Args:
            env: The evaluation environment containing variables and functions
            as_markdown: Optional function to convert results to markdown
            replace_missing_with: Optional string to replace missing variables
            render_stats: Optional RenderStats object to track rendering stats
        Returns:
            Tuple of (expressions_set, rendered_template, raw_blocks_dict)
        """
        # First, process control flow structures (if/for)
        # This expands {% if %} and {% for %} blocks before expression evaluation
        # Also extracts {% raw %} blocks to protect them from rendering
        result, raw_blocks = self._control_flow_parser.process(self.template, env)
        
        # Now parse expressions in the expanded template
        # We need to re-parse since the template has changed
        temp_template = JinjaLikeTemplate(result)
        sorted_exprs = sorted(temp_template.expressions, key=lambda e: e.start, reverse=True)

        for expr in sorted_exprs:
            replacement = await self.render_expression(expr,
                                                       env,
                                                       as_markdown=as_markdown,
                                                       replace_missing_with=replace_missing_with,
                                                       render_stats=render_stats)

            result = result[:expr.start] + replacement + result[expr.end:]

        return set([expr.content for expr in sorted_exprs]), result, raw_blocks
