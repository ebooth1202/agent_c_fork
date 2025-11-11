from abc import ABC, abstractmethod

from .chat_user import ChatUserOrUserID
from .tool_source import AbstractToolSource, SourceNameOrClassName

class AbstractToolProvider(ABC):
    @abstractmethod
    def instantiate_source_for_user(self, user: ChatUserOrUserID, tool_source: SourceNameOrClassName) -> AbstractToolSource:
        pass