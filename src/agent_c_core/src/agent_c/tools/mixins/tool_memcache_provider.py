from typing import Dict, Any


class ToolMemcacheProvider:
    """Mixin class to provide memcache tool functionality."""
    def tool_memcache(self, tool_name: str) -> Dict[str, Any]:
        if not hasattr(self, '_tool_memcache'):
            self._tool_memcache: Dict[str, Dict[str, Any]] = {}

        return self._tool_memcache.setdefault(tool_name, {})