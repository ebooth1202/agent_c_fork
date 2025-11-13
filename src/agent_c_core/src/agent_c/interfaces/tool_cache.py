from typing import Optional, Any


class AbstractToolCache:
    def set(self, key: Any, value: Any, expire: Optional[int] = None) -> None:
        raise NotImplementedError

    def get(self, key: Any, default: Optional[Any] = None) -> Any:
        raise NotImplementedError

    def delete(self, key: Any) -> None:
        raise NotImplementedError

    def clear(self) -> None:
        raise NotImplementedError
