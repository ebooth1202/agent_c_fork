from abc import ABC, abstractmethod
from typing import Optional, Any


class AbstractToolCache(ABC):
    @abstractmethod
    def set(self, key: Any, value: Any, expire: Optional[int] = None) -> None:
        pass

    @abstractmethod
    def get(self, key: Any, default: Optional[Any] = None) -> Any:
        pass

    @abstractmethod
    def delete(self, key: Any) -> None:
        pass

    @abstractmethod
    def clear(self) -> None:
        pass
