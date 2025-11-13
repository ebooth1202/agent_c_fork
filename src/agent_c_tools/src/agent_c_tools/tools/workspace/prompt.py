from copy import copy
from typing import Any, TYPE_CHECKING

from agent_c.prompt_rendering import prompt_variable, PromptSection

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext


class WorkspaceSection(PromptSection):
    """blocks/tools/workspace/agent_instructions.md"""
    tool: Any  # Reference to the workspace tool

    @prompt_variable
    def workspace_list(self, context: 'InteractionContext') -> str:
        workspaces = copy(self.tool.workspace_list)
        
        if not workspaces:
            return "No workspaces available"

        allowed_spaces = context.chat_session.agent_config.prompt_metadata.get('allowed_workspaces', [])
        disallowed_spaces = context.chat_session.agent_config.prompt_metadata.get('disallowed_workspaces', [])
        if len(allowed_spaces) > 0:
            workspaces = [space for space in workspaces if space.name in allowed_spaces]

        if len(disallowed_spaces) > 0:
            workspaces = [space for space in workspaces if space.name not in disallowed_spaces]

        lines = []
        for space in workspaces:
            lines.append(f"- `{space.name}` ({space.write_status}) - {space.description}")
            
        return "\n".join(lines)