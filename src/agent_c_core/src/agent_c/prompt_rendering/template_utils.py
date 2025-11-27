# agent_c/prompt_rendering/template_utils.py
from __future__ import annotations
from typing import Any, Optional

def iff(cond: bool, true_val: Any, false_val: Any = "") -> Any:
    """Inline if/else for values (strings, numbers, etc)."""
    return true_val if cond else false_val


def if_block(cond: bool, block_path: str) -> str:
    """
    Conditionally include a block.

    Returns a new template placeholder like '{{ blocks/... }}'
    so your render loop will pick it up on the next pass.
    """
    if not cond:
        return ""
    return f"{{{{ {block_path} }}}}"


def if_block_else(
    cond: bool,
    true_block: str,
    false_block: Optional[str] = None,
) -> str:
    """
    Conditional between 2 blocks.

    Example:
        {% tpl.if_block_else(context.is_admin,
                             "blocks/admin/instructions",
                             "blocks/default/instructions") %}
    """
    if cond:
        return f"{{{{ {true_block} }}}}"
    if false_block:
        return f"{{{{ {false_block} }}}}"
    return ""


def when(cond: bool, text: str) -> str:
    """
    Simpler alias for iff(cond, text, "") for humans.
    """
    return text if cond else ""

def alert(alert_type: str, message: str) -> str:
    """
    Create a markdown alert block.

    Example:
        {{ alert("warning", "This is a warning message.") }}
    """
    md_quoted = "\n> ".join(message.splitlines())

    return f"> [!{alert_type.upper()}]\n> {md_quoted}\n"

def normalize_block_key(block_key: str) -> str:
    """
    Normalizes a block key by ensuring it starts with "blocks/" and is in lowercase.

    Args:
        block_key (str): The block key to normalize.
    Returns:
        str: The normalized block key.
    """
    if not block_key.startswith("blocks/"):
        block_key = f"blocks/{block_key}"

    if block_key.startswith("block/"):
        block_key = block_key.replace("block/", "blocks/", 1)

    return block_key.lower()

def block(block_name: str) -> str:
    """
    Returns a block expression string for the given block name.

    Args:
        block_name (str): The name of the block.
    Returns:
        str: The block expression in the format "{{ block_name }}".
    """
    return f"{{{{ {normalize_block_key(block_name)} }}}}"

def skip_block(block_name: str) -> str:
    """
    Returns a skip block expression string for the given block name.

    Args:
        block_name (str): The name of the block.
    Returns:
        str: The skip block expression in the format "{{ skip block_name }}"
    """
    return f"{{{{ skip/{normalize_block_key(block_name)} }}}}"

def template_expr(expression: str) -> str:
    """
    Wraps a template expression in double curly braces.
    Args:
        expression (str): The expression to wrap.
    Returns:
        str: The wrapped expression in the format "{{ expression }}"
    """
    return f"{{{{ {expression} }}}}"

def template_stmt(statement: str) -> str:
    """
    Wraps a template statement in curly brace percent notation.
    Args:
        statement (str): The statement to wrap.
    Returns:
        str: The wrapped statement in the format "{% statement %}"
    """
    return f"{{% {statement} %}}"

def escape_expr(expression: str) -> str:
    """
    Escapes a template expression using our caret notation.
        - `{{` becomes `^{^{`
        - `}}` becomes `^}^}`
        - `{%` becomes `^{^%`
        - `%}` becomes `^%^}`
    Args:
        expression (str): The expression to escape.
    Returns:
        str: The escaped expression in the format
    """
    expression = expression.replace("{{", "^{^{").replace("}}", "^}^}")
    expression = expression.replace("{%", "^{^%").replace("%}", "^%^}")
    return expression