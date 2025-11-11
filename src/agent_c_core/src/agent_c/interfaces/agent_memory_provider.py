from abc import ABC, abstractmethod
from typing import Dict, Any

class AbstractAgentMemoryProvider(ABC):
    @abstractmethod
    @property
    def agent_memory_store(self) -> Dict[str, Any]:
        pass
