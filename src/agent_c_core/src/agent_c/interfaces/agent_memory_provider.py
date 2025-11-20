from typing import Dict, Any

class AbstractAgentMemoryProvider:
    @property
    def agent_memory_store(self) -> Dict[str, Any]:
        if not hasattr(self, '_agent_memory_store'):
            self._agent_memory_store = {}

        return self._agent_memory_store
