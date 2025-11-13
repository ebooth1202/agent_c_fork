from typing import TYPE_CHECKING

from agent_c.tools import Toolset
from agent_c.tools.tool_decorator import agentc_tool

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext

class BridgeTools(Toolset):
    """
    Provides your agent with capabilities to interact with the RealTimeBridge for managing 
    session properties and user interface interactions. This toolset allows agents to 
    control aspects of their session presentation and communicate directly with the bridge.
    """
    name = 'bridge'

    @agentc_tool()
    async def set_session_name(self, context: 'InteractionContext', session_name: str) -> str:
        """
        Set the name of the current chat session

        Args:
            session_name (str): The new name for the chat session

        Returns:
            str: Success message or error description
        """
        try:
            await context.notifier.set_chat_session_name(session_name, context.chat_session.session_id)
            
            self.logger.info(f"Successfully set session name to: {session_name}")
            return f"Session name has been changed to: {session_name}"
            
        except Exception as e:
            error_msg = f"Failed to set session name: {str(e)}"
            self.logger.error(error_msg)
            return f"ERROR: {error_msg}"


# Register the toolset
Toolset.register(BridgeTools)