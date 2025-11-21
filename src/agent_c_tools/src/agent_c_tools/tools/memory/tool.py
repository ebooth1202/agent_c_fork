from typing import Any, Dict, Union

from agent_c.util.dict import get_nested, set_nested, delete_nested
from agent_c.tools import agentc_tool, Toolset
from agent_c.agent_runtimes.models.interaction_context import InteractionContext
import yaml


class MemoryTools(Toolset):
    """
    Allows your agent to remember important information about you and your conversations across sessions.
    Your agent can store preferences, context, and key details that help personalize your interactions
    and maintain continuity between different conversations and tasks.
    """

    def populate_render_variables(self, context: InteractionContext, data: Dict[str, Any]):
        """Provide memory data for template rendering."""
        data["session_memory"] = yaml.dump(
            context.chat_session.get_agent_memory_store(),
            allow_unicode=True,
            sort_keys=True
        )
        data["user_memory"] = yaml.dump(
            context.chat_user.get_agent_memory_store(),
            allow_unicode=True,
            sort_keys=True
        )

    @agentc_tool()
    async def store(
        self,
        context: InteractionContext,
        key: str,
        value: Union[str, Dict[str, Any]],
        location: str = "user"
    ) -> str:
        """
        Store or update memory information for the current user or session.
        
        Use this to remember important information across conversations, such as
        user preferences, project context, or any details that should persist.
        
        Args:
            key: The key to store the value under. Use "/" for nested keys (e.g., "preferences/theme")
            value: The value to store, can be a string or a dictionary for complex data
            location: Where to store the memory. Must be either "user" or "session" (default: "user")
        """
        if location not in ("user", "session"):
            return f"Error: location must be 'user' or 'session', got '{location}'"

        if location == "session":
            source = context.chat_session
        else:
            source = context.chat_user

        mem_store = source.get_agent_memory_store()
        set_nested(mem_store, key, value, "/")
        source.touch()

        return f"Value for '{key}' stored in {location} memory"

    @agentc_tool()
    async def clear(
        self,
        context: InteractionContext,
        key: str,
        location: str = "user"
    ) -> str:
        """
        Remove a stored memory value from the current user or session.
        
        Use this to delete information that is no longer needed or relevant.
        
        Args:
            key: The key to remove. Use "/" for nested keys (e.g., "preferences/theme")
            location: Which memory to update. Must be either "user" or "session" (default: "user")
        """
        if location not in ("user", "session"):
            return f"Error: location must be 'user' or 'session', got '{location}'"

        if location == "session":
            source = context.chat_session
        else:
            source = context.chat_user

        mem_store = source.get_agent_memory_store()
        delete_nested(mem_store, key, "/")
        source.touch()

        return f"Value for '{key}' cleared from {location} memory"

    @agentc_tool()
    async def recall(
        self,
        context: InteractionContext,
        key: str = None,
        location: str = "user"
    ) -> str:
        """
        Retrieve stored memory information for the current user or session.
        
        Use this to access previously stored information. If no key is provided,
        returns all memory for the specified location.
        
        Args:
            key: The key to retrieve. Use "/" for nested keys. If None, returns all memory (default: None)
            location: Which memory to query. Must be either "user" or "session" (default: "user")
        """
        if location not in ("user", "session"):
            return f"Error: location must be 'user' or 'session', got '{location}'"

        if location == "session":
            source = context.chat_session
        else:
            source = context.chat_user

        mem_store = source.get_agent_memory_store()
        
        if key is None:
            # Return all memory
            if not mem_store:
                return f"No memory stored in {location}"
            return yaml.dump(mem_store, allow_unicode=True, sort_keys=True)
        
        # Get specific key
        value = get_nested(mem_store, key, "/")
        if value is None:
            return f"No value found for key '{key}' in {location} memory"
        
        if isinstance(value, dict):
            return yaml.dump(value, allow_unicode=True, sort_keys=True)
        return str(value)
