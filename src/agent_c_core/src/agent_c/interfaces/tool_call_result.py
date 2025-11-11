from abc import ABC, abstractmethod
from typing import Any, Optional, Dict

class AbstractToolCallResult(ABC):
    tool_call_id: str
    content: Any
    exception: Optional[Any]

    @abstractmethod
    @property
    def content_str(self) -> str:
        pass

    @abstractmethod
    def as_result_message(self, vendor: str) -> Dict[str, Any]:
        pass

    def __format__(self, format_spec):
        return self.content_str