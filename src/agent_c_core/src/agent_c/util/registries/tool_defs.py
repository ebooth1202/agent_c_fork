from typing import Dict, Optional, TYPE_CHECKING, List, Union

if TYPE_CHECKING:
    from agent_c.tools.tool import ToolDefinition


class ToolDefRegistry:
    _registry: Dict[str, 'ToolDefinition'] = {}
    _by_source: Dict[str, List['ToolDefinition']] = {}

    @classmethod
    def register(cls, tool_def: 'ToolDefinition'):
        cls._registry[tool_def.name] = tool_def
        if tool_def.tool_source:
            cls._by_source.setdefault(tool_def.tool_source.name, []).append(tool_def)

    @classmethod
    def get(cls, name_or_names: Union[str, List[str]]) -> Optional[Union['ToolDefinition', List['ToolDefinition']]]:
        if isinstance(name_or_names, list):
            return [cls._registry.get(name) for name in name_or_names]
        else:
            return cls._registry.get(name_or_names)

    @classmethod
    def get_for_source(cls, tool_source_or_sources: str) -> List['ToolDefinition']:
        if isinstance(tool_source_or_sources, list):
            result = []
            for source in tool_source_or_sources:
                result.extend(cls._by_source.get(source, []))
            return result
        else:
            return cls._by_source.get(tool_source_or_sources, [])

    @classmethod
    def tool_names(cls) -> list:
        return list(cls._registry.keys())

    @classmethod
    def tool_defs(cls) -> List['ToolDefinition']:
        return list(cls._registry.values())

    @classmethod
    def source_names(cls) -> list:
        return list(cls._by_source.keys())

