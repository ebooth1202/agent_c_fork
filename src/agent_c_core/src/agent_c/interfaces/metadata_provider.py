from typing import Any, Mapping
from abc import ABC, abstractmethod

class MetadataProvider(ABC):
    @abstractmethod
    @property
    def metadata(self) -> Mapping[str, Any]:
        pass