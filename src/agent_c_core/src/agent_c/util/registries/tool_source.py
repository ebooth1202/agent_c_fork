from typing import Dict, Type, Optional, List, Union, TYPE_CHECKING

from agent_c.interfaces.tool_source import AbstractToolSource
from agent_c.util import to_snake_case

if TYPE_CHECKING:
    from agent_c.models.client_tool_info import ClientToolInfo

class ToolSourceRegistry:
    _name_registry: Dict[str, Type[AbstractToolSource]] = {}
    _classname_registry: Dict[str, Type[AbstractToolSource]] = {}
    _client_tool_registry: List['ClientToolInfo'] = None

    @staticmethod
    def _normalize_name(name: str) -> str:
        return to_snake_case(name, remove_suffixes=["tools", "toolset", "source", "tool"])

    @classmethod
    def has(cls, name_or_classname: str) -> bool:
        normalized_name = cls._normalize_name(name_or_classname)
        return normalized_name in cls._classname_registry or name_or_classname.lower() in cls._name_registry

    @classmethod
    def get(cls, name_or_names: Union[Type, str, List[str]]) -> Optional[Union[Type[AbstractToolSource], List[Type[AbstractToolSource]]]]:
        if isinstance(name_or_names, str):
            names = {cls._normalize_name(name_or_names)}
        elif isinstance(name_or_names, list):
            names = set([cls._normalize_name(name) for name in name_or_names])
        elif isinstance(name_or_names, type):
            names = {cls._normalize_name(name_or_names.__name__)}
        else:
            raise ValueError("name_or_names must be a string, list of strings, or a Type")

        sources: List[Type[AbstractToolSource]] = []

        for name in names:
            sources.append(cls._name_registry.get(name.lower(), cls._classname_registry.get(name)))

        if sources and len(sources) == 1:
            return sources[0]

        return sources

    @classmethod
    def register(cls, tool_class: Type[AbstractToolSource], force_register: bool = False, tool_class_name: Optional[str] = None) -> None:
        tool_class_name = tool_class_name or tool_class.__name__
        if not tool_class_name in cls._classname_registry or force_register:
            cls._name_registry[tool_class.name] = tool_class
            cls._classname_registry[cls._normalize_name(tool_class_name)] = tool_class

    @classmethod
    def name_registry(cls) -> Dict[str, Type[AbstractToolSource]]:
        return cls._name_registry

    @classmethod
    def classname_registry(cls) -> Dict[str, Type[AbstractToolSource]]:
        return cls._classname_registry

    @classmethod
    def get_provider_class(cls, name_or_classname: str) -> Optional[Type[AbstractToolSource]]:
        return cls._classname_registry.get(cls._normalize_name(name_or_classname), cls._classname_registry.get(name_or_classname))

    @classmethod
    def list_classnames(cls) -> List[str]:
        return list(cls._classname_registry.keys())

    @classmethod
    def list_classes(cls) -> List[Type[AbstractToolSource]]:
        return list(cls._classname_registry.values())

    @classmethod
    def list_names(cls) -> List[str]:
        return list(cls._classname_registry.keys())

    @classmethod
    def get_client_registry(cls) -> List['ClientToolInfo']:
        """
        Get the client tool registry, generating it if not already done.

        Returns:
            List[ClientToolInfo]: List of client tool information.
        """
        from agent_c.models.client_tool_info import ClientToolInfo
        if not cls._client_tool_registry:
            cls._client_tool_registry = [ClientToolInfo.from_toolset(tool_class) for tool_class in ToolSourceRegistry.list_classes()]
            cls._client_tool_registry.sort(key=lambda x: x.name.lower())

        return cls._client_tool_registry