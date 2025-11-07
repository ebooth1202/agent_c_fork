from typing import Dict, Type, Optional, List

from agent_c.models.client_tool_info import ClientToolInfo
from agent_c.toolsets.tool_source import ToolSource

class ToolSourceRegistry:
    _name_registry: Dict[str, Type['ToolSource']] = {}
    _classname_registry: Dict[str, Type['ToolSource']] = {}
    _client_tool_registry: List[ClientToolInfo] = None

    @classmethod
    def register(cls, tool_class: Type['ToolSource']):
        if not tool_class.__name__ in cls._classname_registry:
            cls._name_registry[tool_class.name] = tool_class
            cls._name_registry[tool_class.__name__.lower()] = tool_class

    @classmethod
    def name_registry(cls) -> Dict[str, Type['ToolSource']]:
        return cls._name_registry

    @classmethod
    def classname_registry(cls) -> Dict[str, Type['ToolSource']]:
        return cls._classname_registry

    @classmethod
    def get_provider_class(cls, name_or_classname: str) -> Optional[Type['ToolSource']]:
        return cls._classname_registry.get(name_or_classname.lower(), cls._classname_registry.get(name_or_classname))

    @classmethod
    def list_classnames(cls) -> List[str]:
        return list(cls._classname_registry.keys())

    @classmethod
    def list_classes(cls) -> List[Type['ToolSource']]:
        return list(cls._classname_registry.values())

    @classmethod
    def list_names(cls) -> List[str]:
        return list(cls._classname_registry.keys())

    @classmethod
    def get_client_registry(cls) -> List[ClientToolInfo]:
        """
        Get the client tool registry, generating it if not already done.

        Returns:
            List[ClientToolInfo]: List of client tool information.
        """
        if not cls._client_tool_registry:
            cls._client_tool_registry = [ClientToolInfo.from_toolset(tool_class) for tool_class in ToolSourceRegistry.list_classes()]
            cls._client_tool_registry.sort(key=lambda x: x.name.lower())

        return cls._client_tool_registry