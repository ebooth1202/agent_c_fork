from typing import Union, List, Optional, Dict, Any, TYPE_CHECKING
from .tool_source import ToolSource

if TYPE_CHECKING:
    from agent_c.models.context.interaction_context import InteractionContext


class ToolProvider:
    """Interface for providing tool instances and managing toolsets."""
    def get_tool_instances(self, tool_name_or_names: Union[List[str], str]) -> List[ToolSource]:
        """Retrieve tool instances by their names."""
        pass

    async def instantiate_tools(self, tool_name_or_names: Union[str, List[str]], tool_opts: Optional[Dict[str, any]] = None) -> bool:
        """Instantiate tools by their names with optional configuration."""
        pass

    async def call_tools(self, tool_calls: List[Dict[str, Any]], context: 'InteractionContext', vendor: str) -> List[Dict[str, Any]]:
        """Call multiple tools with the given context and vendor information."""
        pass

    @property
    def available_tools(self) -> Dict[str, ToolSource]:
        return {}
