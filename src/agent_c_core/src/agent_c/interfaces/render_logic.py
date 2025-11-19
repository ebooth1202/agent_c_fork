from typing import Union, Optional, Any

class RenderLogicInterface:
    def _is_truthy(self, value: Any) -> bool:
        """
        Evaluate if a value is truthy using Python's standard truthiness rules.
        
        Falsy values:
        - None
        - False
        - Zero numbers (0, 0.0, 0j)
        - Empty sequences ([], (), '', b'')
        - Empty collections ({}, set())
        
        Truthy values:
        - True
        - Non-zero numbers
        - Non-empty sequences and collections
        - Most other objects
        
        Args:
            value: Any value to evaluate
            
        Returns:
            bool: True if value is truthy, False otherwise
        """
        return bool(value)

    def iff(self, cond: Any, true_val: Any, false_val: Any = "") -> Any:
        """Inline if/else for values (strings, numbers, etc)."""
        return true_val if self._is_truthy(cond) else false_val

    def if_block(self, cond: Any, block_path: str) -> str:
        """
        Conditionally include a block.

        Returns a new template placeholder like '{{ blocks/... }}'
        so your render loop will pick it up on the next pass.
        """
        if not self._is_truthy(cond):
            return ""
        return f"{{{{ {block_path} }}}}"

    def when_block(self, cond: Any, block_path: str) -> str:
        """
        Simpler alias for if_block for humans.
        """
        return self.if_block(cond, block_path)

    def unless_block(self, cond: Any, block_path: str) -> str:
        """
        Conditionally include a block.

        Returns a new template placeholder like '{{ blocks/... }}'
        so your render loop will pick it up on the next pass.
        """
        if self._is_truthy(cond):
            return ""

        return f"{{{{ {block_path} }}}}"

    def if_block_else(self,
                      cond: Any,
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
        if self._is_truthy(cond):
            return f"{{{{ {true_block} }}}}"
        if false_block:
            return f"{{{{ {false_block} }}}}"
        return ""

    def when(self, cond: Any, text: str) -> str:
        """
        Simpler alias for iff(cond, text, "") for humans.
        
        Returns text if cond is truthy, empty string otherwise.
        """
        return text if self._is_truthy(cond) else ""

    def if_not(self, cond: Any, text: str) -> str:
        """
        Simpler alias for iff(not cond, text, "") for humans.
        
        Returns text if cond is falsy, empty string otherwise.
        """
        return text if not self._is_truthy(cond) else ""

    def unless(self, cond: Any, text: str) -> str:
        """
        Simpler alias for iff(not cond, text, "") for humans.
        
        Returns text if cond is falsy, empty string otherwise.
        """
        return text if not self._is_truthy(cond) else ""
