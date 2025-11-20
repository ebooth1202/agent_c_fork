from typing import Any, Dict

class MetadataProvider:
    @property
    def metadata(self) -> Dict[str, Any]:
        if not hasattr(self, '_metadata'):
            self._metadata = {}

        return self._metadata