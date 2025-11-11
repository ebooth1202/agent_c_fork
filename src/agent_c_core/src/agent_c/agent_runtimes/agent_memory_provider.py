from abc import ABC
from typing import Dict, Any

from agent_c.interfaces.agent_memory_provider import AbstractAgentMemoryProvider
from agent_c.interfaces.metadata_provider import MetadataProvider


class AgentMemoryProvider(ABC, AbstractAgentMemoryProvider, MetadataProvider):
    @property
    def agent_memory_store(self) -> Dict[str, Any]:
        """
        Property to get the agent memory store dictionary for the user.  This is a reserved block in the metadata under agent control
        """
        if "_agent_memory" not in self.meta:
            self.metadata["_agent_memory"] = {}

        return self.metadata["_agent_memory"]
