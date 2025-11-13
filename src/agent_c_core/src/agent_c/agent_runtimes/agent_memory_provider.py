
from typing import Dict, Any

from agent_c.interfaces.agent_memory_provider import AbstractAgentMemoryProvider

class AgentMemoryProvider(AbstractAgentMemoryProvider):
    @property
    def agent_memory_store(self) -> Dict[str, Any]:
        """
        Property to get the agent memory store dictionary for the user.  This is a reserved block in the metadata under agent control
        """
        if "_agent_memory" not in self.metadata:
            self.metadata["_agent_memory"] = {}

        return self.metadata["_agent_memory"]
