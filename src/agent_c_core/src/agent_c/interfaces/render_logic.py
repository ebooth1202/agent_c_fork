from typing import Union, Optional, Any

class RenderLogicInterface:
    def iff(self, cond: bool, true_val: Any, false_val: Any = "") -> Any:
        """Inline if/else for values (strings, numbers, etc)."""
        return true_val if cond else false_val

    def if_block(self, cond: bool, block_path: str) -> str:
        """
        Conditionally include a block.

        Returns a new template placeholder like '{{ blocks/... }}'
        so your render loop will pick it up on the next pass.
        """
        if not cond:
            return ""
        return f"{{{{ {block_path} }}}}"

    def when_block(self, cond: bool, block_path: str) -> str:
        """
        Simpler alias for if_block for humans.
        """
        return self.if_block(cond, block_path)

    def unless_block(self, cond: bool, block_path: str) -> str:
        """
        Conditionally include a block.

        Returns a new template placeholder like '{{ blocks/... }}'
        so your render loop will pick it up on the next pass.
        """
        if cond:
            return ""

        return f"{{{{ {block_path} }}}}"

    def if_block_else(self,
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

    def when(self, cond: Union[bool, str], text: str) -> str:
        """
        Simpler alias for iff(cond, text, "") for humans.
        """
        if cond is None:
            return ""

        if isinstance(cond, str):
            return text if cond.strip() != "" else ""

        return text if cond else ""

    def if_not(self, cond: bool, text: str) -> str:
        """
        Simpler alias for iff( not cond, text, "") for humans.
        """
        return text if not cond else ""

    def unless(self, cond: bool, text: str) -> str:
        """
        Simpler alias for iff(not cond, text, "") for humans.
        """
        return text if not cond else ""
