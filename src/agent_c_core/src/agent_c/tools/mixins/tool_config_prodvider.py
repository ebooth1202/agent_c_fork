from typing import Dict, Any


class ToolConfigProvider:
    """Mixin class to provide tool configuration."""
    def tool_config(self, tool_name: str) -> Dict[str, Any]:
        if not hasattr(self, '_tool_configuration'):
            self._tool_configuration = {}

        if tool_name not in self._tool_configuration:
            self._tool_configuration[tool_name] = {}

        return self._tool_configuration[tool_name]