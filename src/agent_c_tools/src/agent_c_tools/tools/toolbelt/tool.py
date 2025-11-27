from typing import TYPE_CHECKING, Optional, Type, List

from agent_c.tools.tool_set import Toolset
from agent_c.tools.tool_source import ToolSource
from agent_c.util.registries.tool_defs import ToolDefRegistry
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

            await context.send_system_message(f"Agent has equipped {toolset_name} toolset.", severity="info")

            return f"{toolset_name} equipped"
            
        except Exception as e:
            error_msg = f"Failed to equip toolset: {toolset_name} {str(e)}"
            self.logger.error(error_msg)
            return f"ERROR: {error_msg}"

    @agentc_tool(user_description="Allows your agent to remove a toolset when it determines it no longer needs certain capabilities.",)
    async def remove(self,
                     context: 'InteractionContext',
                     toolset_name: Optional[str] = None,
                     tool_name: Optional[str] = None) -> str:
        """
        Remove all tools from a toolset or a single tool from your available tools.

        Args:
            tool_name (str): The name of the tool to remove.
            toolset_name(str): The name of the toolset to remove.
        Returns:
            str: Success message or error description
        """
        try:
            if (not toolset_name or toolset_name.strip() == "") and (not tool_name or tool_name.strip() == ""):
                return "ERROR: Either toolset_name or tool_name parameter is required"

            if toolset_name and toolset_name not in context.tool_collection.tool_source_names:
                return f"ERROR: Toolset {toolset_name} is not currently equipped."

            if tool_name and tool_name not in context.tool_collection.tool_names:
                return f"ERROR: Tool {tool_name} is not currently equipped."

            if tool_name:
                removed = context.tool_collection.deactivate_tool(tool_name)
                if not removed:
                    return f"ERROR: Failed to remove tool: {tool_name}"

                await context.send_system_message(f"Agent has removed {tool_name} tool.", severity="info")

                return f"{tool_name} removed"

            if toolset_name:
                removed = await context.tool_collection.deactivate_tool_source(toolset_name)
                if not removed:
                    return f"ERROR: Failed to remove toolset: {toolset_name}"

                await context.send_system_message(f"Agent has removed {toolset_name} toolset.", severity="info")

                return f"{toolset_name} removed"

        except Exception as e:
            tname = tool_name if tool_name else toolset_name
            error_msg = f"Failed to remove toolset / tool '{tname} : {e.__class__} {str(e)}"
            await context.send_system_message(error_msg, severity="error")
            self.logger.error(error_msg)
            return f"ERROR: {error_msg}"

    @agentc_tool()
    async def get_toolset_names(self, context: 'InteractionContext' ) -> str:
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
    async def get_tools_provided_by_toolset(self, context: 'InteractionContext', toolset_name: str) -> str:
        """
        Get a list of tools provided by a specific toolset.

        Args:
            toolset_name (str): The name of the toolset to get tools for
        Returns:
            str: YAML formatted string of tool names or error description
        """
        if not toolset_name:
            return "ERROR: toolset_name parameter is required"

        try:
            tool_source: Type[ToolSource]  = ToolSourceRegistry.get(toolset_name)
            if not tool_source:
                return f"ERROR: No toolset found with name: {toolset_name}"

            tool_defs = tool_source.get_tool_defs()

            return "\n\n".join([f"{tool_def:short}" for tool_def in tool_defs])
        except Exception as e:
            error_msg = f"Failed to get tools for toolset {toolset_name}: {str(e)}"
            self.logger.error(error_msg)
            return f"ERROR: {error_msg}"

    @agentc_tool()
    async def details(self,
                      context: 'InteractionContext',
                      toolset_name: Optional[str] = None,
                      tool_name: Optional[str] = None) -> str:
        """
        Get the details for a specific tool or all tools on a toolset.

        Args:
            toolset_name (strl): The name of the toolset to get details for
        Returns:
            str: YAML formatted string of toolset details or error description
        """
        if (not toolset_name or toolset_name.strip() == "") and (not tool_name or tool_name.strip() == ""):
            return "ERROR: Either toolset_name or tool_name parameter is required"



        if toolset_name:
            try:
                tool_source: Type[ToolSource] = ToolSourceRegistry.get(toolset_name)
                if not tool_source:
                    return f"ERROR: No toolset found with name: {toolset_name}"

                tool_defs = tool_source.get_tool_defs()

                return "\n\n".join([f"{tool_def:md}" for tool_def in tool_defs])
            except Exception as e:
                error_msg = f"Failed to get details for toolset {toolset_name}: {e.__class__}  {str(e)}"
                self.logger.error(error_msg)
                return f"ERROR: {error_msg}"

        try:
            tool_def =ToolDefRegistry.get(tool_name)
            if not tool_def:
                return f"ERROR: No tool found with name: {tool_name}"

            return f"{tool_def:md}"

        except Exception as e:
            error_msg = f"Failed to get details for tool {tool_name}: {e.__class__} {str(e)}"
            self.logger.error(error_msg)
            return f"ERROR: {error_msg}"
