from abc import ABC, abstractmethod
from typing import Any, Optional, Dict

class AbstractToolCallResult(ABC):
    tool_call_id: str
    content: Any
    exception: Optional[Any]

    @property
    def content_str(self) -> str:
        return str(self.content) if self.content is not None else ""

    @abstractmethod
    def as_result_message(self, vendor: str) -> Dict[str, Any]:
        pass

    def __format__(self, format_spec):
        return self.content_str