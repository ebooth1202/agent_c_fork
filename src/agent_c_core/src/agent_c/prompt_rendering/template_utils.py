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
