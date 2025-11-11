from typing import Any, Mapping
from abc import ABC, abstractmethod

class MetadataProvider(ABC):

    @property
    def metadata(self) -> Mapping[str, Any]:
        if not hasattr(self, '_metadata'):
            self._metadata = {}

        return self._metadata