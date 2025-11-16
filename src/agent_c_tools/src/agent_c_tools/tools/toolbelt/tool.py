from typing import TYPE_CHECKING

from agent_c.tools.tool_set import Toolset
from agent_c.util.registries.tool_source import ToolSourceRegistry
from agent_c.tools.tool_decorator import agentc_tool

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext

class ToolbeltTools(Toolset):
    """
    Provides your agent with capabilities to equip and remove toolsets.
    """
    name = "toolbelt"

    @agentc_tool(user_description="Allows your agent to equip a toolset when it determines it needs additional capabilities.",)
    async def equip(self, context: 'InteractionContext', toolset_name: str) -> str:
        """
        Add a toolset your available tools.

        Args:
            toolset_name (str): The name of the toolset to equip.

        Returns:
            str: Success message or error description
        """
        try:
            if not toolset_name:
                return "ERROR: toolset_name parameter is required"

            equipped = await context.tool_collection.equip_toolset(toolset_name)
            if not equipped:
                return f"ERROR: Failed to equip toolset: {toolset_name}"

            await context.notifier.send_system_message(f"Agent has equipped {toolset_name} toolset.", severity="info")

            return f"{toolset_name} equipped"
            
        except Exception as e:
            error_msg = f"Failed to equip toolset: {toolset_name} {str(e)}"
            self.logger.error(error_msg)
            return f"ERROR: {error_msg}"

    @agentc_tool(user_description="Allows your agent to remove a toolset when it determines it no longer needs certain capabilities.",)
    async def remove(self, context: 'InteractionContext', toolset_name: str) -> str:
        """
        Remove  a toolset from your available tools.

        Args:
            toolset_name (str): The name of the toolset to remove.

        Returns:
            str: Success message or error description
        """
        try:
            removed = await context.tool_collection.remove_toolset(toolset_name)
            if not removed:
                return f"ERROR: Failed to remove toolset: {toolset_name}"

            await context.notifier.send_system_message(f"Agent has removed {toolset_name} toolset.", severity="info")

            return f"{toolset_name} removed"

        except Exception as e:
            error_msg = f"Failed to remove toolset: {toolset_name} {str(e)}"
            await context.notifier.send_system_message(f"Agent has removed {toolset_name} toolset.", severity="error")
            self.logger.error(error_msg)
            return f"ERROR: {error_msg}"

    @agentc_tool()
    async def list(self, context: 'InteractionContext' ) -> str:
        """
        Get a list of available toolset names.
        """
        try:
           return self._serialize(ToolSourceRegistry.list_names())

        except Exception as e:
            error_msg = f"Failed to list toolsets: {str(e)}"
            self.logger.error(error_msg)
            return f"ERROR: {error_msg}"

    @agentc_tool()
    async def details(self, context: 'InteractionContext', toolset_name: str) -> str:
        """
        Get a list of available toolset names.

        Args:
            toolset_name (strl): The name of the toolset to get details for
        Returns:
            str: YAML formatted string of toolset details or error description
        """
        if not toolset_name:
            return "ERROR: toolset_name parameter is required"

        try:
            catalog = ToolSourceRegistry.get_client_registry()
            if toolset_name:
                catalog = [tool for tool in catalog if tool.name == toolset_name]

            if not catalog:
                return f"ERROR: No toolset found with name: {toolset_name}"

            return self._serialize(catalog)


        except Exception as e:
            error_msg = f"Failed to get details for toolset {toolset_name}: {str(e)}"
            self.logger.error(error_msg)
            return f"ERROR: {error_msg}"


# Register the toolset
Toolset.register(ToolbeltTools)