from typing import Any, Mapping

class MetadataProvider:
    @property
    def metadata(self) -> Mapping[str, Any]:
        if not hasattr(self, '_metadata'):
            self._metadata = {}

        return self._metadata