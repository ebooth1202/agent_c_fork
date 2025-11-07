from typing import Optional, Dict, Any, List, Union, TYPE_CHECKING

if TYPE_CHECKING:
    from agent_c.util.string import JinjaLikeTemplate
    from agent_c.prompting import PromptSection
    from agent_c.models.context.interaction_context import InteractionContext
    from agent_c.models.instruction_block import BaseToolInstructionBlock, BaseInstructionBlock


class ToolSource:
    """
    Interface for a source of tools that can be called by an agent.

    The bare minimum implementation of a ToolSource must implement the `call` and `tool_schemas` methods.
    1. `call` - to execute a tool by name with given arguments in a specific interaction context.
    2. `tool_schemas` - to provide the schemas of available tools in model-vendor format ("claude", "openai", etc).

    """
    name: str  = None
    valid: bool  = True
    agent_instructions: Optional[Union[str, 'PromptSection',  JinjaLikeTemplate, 'BaseInstructionBlock']] = None
    user_instructions: Optional[Union[str, 'PromptSection',  JinjaLikeTemplate, 'BaseInstructionBlock']] = None
    required_tools: Optional[List[str]] = []

    async def call(self, tool_name: str, context: 'InteractionContext', args: Dict[str, Any]) -> str:
        pass

    def tool_schemas(self, vendor: str) -> List[Dict[str, Any]]:
        pass
