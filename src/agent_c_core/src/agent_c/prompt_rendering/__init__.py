from typing import Union, Set, List, Dict, Any

class RenderStats:
    def __init__(self, starting_blocks_used: Set[str] = None) -> None:
        self.expressions_used: Set[str] = set()
        if starting_blocks_used is not None:
            self.blocks_used: Set[str] = set(starting_blocks_used)
        else:
            self.blocks_used: Set[str] = set()

        self.missing_blocks: Set[str] = set()
        self.skipped_blocks: Set[str] = set()
        self.failed_expressions: Set[str] = set()

    def dict(self) -> Dict[str, Any]:
        expr_list = [expr for expr in self.expressions_used if not expr.startswith("blocks/")]
        return {
            "expressions_used": expr_list,
            "failed_expressions": list(self.failed_expressions),
            "blocks_used": list(self.blocks_used),
            "skipped_blocks": list(self.skipped_blocks),
            "missing_blocks": list(self.missing_blocks),
        }

    def add_failed_expressions(self, failed_expressions: Union[Set[str], List[str], str]):
        if isinstance(failed_expressions, str):
            self.failed_expressions.add(failed_expressions)
        else:
            self.failed_expressions.update(failed_expressions)

    def add_missing_blocks(self, missing_blocks: Union[Set[str], List[str], str]):
        if isinstance(missing_blocks, str):
            self.missing_blocks.add(missing_blocks)
        else:
            self.missing_blocks.update(missing_blocks)

    def add_used_blocks(self, used_blocks: Union[Set[str], List[str], str]):
        if isinstance(used_blocks, str):
            self.blocks_used.add(used_blocks)
        else:
            self.blocks_used.update(used_blocks)

    def add_skipped_blocks(self, skipped_blocks: Union[Set[str], List[str], str]):
        if isinstance(skipped_blocks, str):
            self.skipped_blocks.add(skipped_blocks)
        else:
            self.skipped_blocks.update(skipped_blocks)

    def add_used_expressions(self, expressions_used: Union[Set[str], List[str], str]):
        if isinstance(expressions_used, str):
            self.expressions_used.add(expressions_used)
        else:
            self.expressions_used.update(expressions_used)

from agent_c.prompt_rendering.prompt_builder import PromptBuilder
__all__ = ['PromptBuilder', 'RenderStats']