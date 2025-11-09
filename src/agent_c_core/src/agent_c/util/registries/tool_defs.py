from typing import Dict, Optional, TYPE_CHECKING, List, Union

from agent_c.util.registries.tool_source import ToolSourceRegistry

if TYPE_CHECKING:
    from agent_c.toolsets.tool import ToolDefinition, CallableTool
    from agent_c.models.chat_history import ChatUser
    from agent_c.toolsets.tool_source import ToolSource
    from agent_c.toolsets.provider import ToolProvider


class ToolDefRegistry:
    _registry: Dict[str, 'ToolDefinition'] = {}
    _by_source: Dict[str, List['ToolDefinition']] = {}

    @classmethod
    def register(cls, tool_def: 'ToolDefinition'):
        cls._registry[tool_def.name] = tool_def
        cls._by_source.setdefault(tool_def.tool_source, []).append(tool_def)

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


class CallableToolRegistry:
    _registry: Dict[str, Dict[str, 'CallableTool']] = {}
    _by_source: Dict[str, Dict[str, List['CallableTool']]] = {}

    @classmethod
    def user_registry(cls, user_or_user_id: Union['ChatUser', str] = 'global') -> Dict[str, 'CallableTool']:
        if isinstance(user_or_user_id, ChatUser):
            user_id = user_or_user_id.user_id
        else:
            user_id = user_or_user_id

        if user_id not in cls._registry:
            cls._registry[user_id] = {}

        return cls._registry[user_id]

    @classmethod
    def by_source_registry(cls, user_or_user_id: Union['ChatUser', str] = 'global') -> Dict[str, List['CallableTool']]:
        if isinstance(user_or_user_id, str):
            user_id = user_or_user_id
        else:
            user_id = user_or_user_id.user_id

        if user_id not in cls._by_source:
            cls._by_source[user_id] = {}

        return cls._by_source[user_id]

    @classmethod
    def register(cls, callable_tool: 'CallableTool', chat_user_or_user_id: Union['ChatUser', str]= 'global'):
        if isinstance(chat_user_or_user_id, ChatUser):
            user_id = chat_user_or_user_id.user_id
        else:
            user_id = chat_user_or_user_id

        if user_id not in cls._registry:
            cls._registry[user_id] = {}

        if user_id not in cls._by_source:
            cls._by_source[user_id] = {}

        if callable_tool.definition.tool_source not in cls._by_source[user_id]:
            cls._by_source[user_id][callable_tool.definition.tool_source] = []

        cls._by_source[user_id][callable_tool.definition.tool_source].append(callable_tool)
        cls.user_registry(user_id)[callable_tool.name] = callable_tool

    @classmethod
    def get(cls, name_or_names: Union[str, List[str]], chat_user_or_user_id: Union['ChatUser', str] = 'global') -> Optional[Union['CallableTool', List['CallableTool']]]:
        user_registry = cls.user_registry(chat_user_or_user_id)

        if isinstance(name_or_names, list):
            return [user_registry.get(name) for name in name_or_names]
        else:
            return user_registry.get(name_or_names)

    @classmethod
    def get_or_instantiate(cls, name_or_names: Union[str, List[str]], chat_user_or_user_id: Union['ChatUser', str]= 'global') -> Optional[Union['CallableTool', List['CallableTool']]]:
        user_registry = cls.user_registry(chat_user_or_user_id)

        if isinstance(name_or_names, list):
            result = []
            for name in name_or_names:
                tool = user_registry.get(name)
                if tool is None:
                    tool_defs = ToolDefRegistry.get(name)
                    if tool_defs is None:
                        continue
                    tool = cls.instantiate_source(tool_defs.tool_source, chat_user_or_user_id)[0]
                result.append(tool)
            return result
        else:
            tool = user_registry.get(name_or_names)
            if tool is None:
                tool_defs = ToolDefRegistry.get(name_or_names)
                if tool_defs is None:
                    return None
                tool = cls.instantiate_source(tool_defs.tool_source, chat_user_or_user_id)[0]

            return tool
    @classmethod
    def get_or_instantiate_for_source(cls, tool_source_or_sources: Union[str, List[str]], chat_user_or_user_id: Union['ChatUser', str]= 'global') -> List['CallableTool']:
        callable_tools: List['CallableTool'] = []

        sources = set(tool_source_or_sources) if isinstance(tool_source_or_sources, list) else {tool_source_or_sources}

        for source in sources:
            if source in cls.by_source_registry(chat_user_or_user_id):
                callable_tools.extend(cls.by_source_registry(chat_user_or_user_id)[source])
                continue  # Already instantiated for this user

            instantiated_sources = cls.instantiate_source(source, chat_user_or_user_id)
            for instantiated_source in instantiated_sources:
                for tool_def in instantiated_source.tool_defs:
                    callable_tool = CallableTool(definition=tool_def, instance=instantiated_source)
                    cls.register(callable_tool, chat_user_or_user_id)
                    callable_tools.append(callable_tool)

        return callable_tools

    @classmethod
    def instantiate_source(cls, tool_source_or_sources: Union[str, List[str]], user: Optional['ChatUser']= 'global') -> List['ToolSource']:
        sources = set(tool_source_or_sources)
        instantiated_sources: List['ToolSource'] = []
        for source in sources:
            if source in cls.by_source_registry(user):
                instantiated_sources.append(cls.by_source_registry(user)[source][0].source_instance)
                continue  # Already instantiated for this user

            tool_def: 'ToolDefinition' = ToolDefRegistry.get_for_source(source)[0]

            if tool_def.provider is None or tool_def.provider == "open":
                source_obj = ToolSourceRegistry.name_registry().get(source, ToolSourceRegistry.classname_registry().get(source))
                if not source_obj:
                    raise ValueError(f"Tool source '{source}' not found in ToolSourceRegistry")

                instance: Optional['ToolSource'] = source_obj()
            else:
                if user is None:
                    raise ValueError(f"User must be provided to instantiate tool source '{source}' with provider '{tool_def.provider}'")

                provider: Optional['ToolProvider'] = user.tool_providers.get(tool_def.provider)
                if provider is None or provider == "open":
                    raise ValueError(f"Tool provider '{tool_def.provider}' not found for tool source '{source}'")

                instance = provider.instantiate_source_for_user(user, source)

            if instance is None or not instance.valid:
                continue  # Invalid source instance
            instantiated_sources.append(instance)
            for tool_def in instance.tool_defs:
                callable_tool = CallableTool(definition=tool_def, instance=instance)
                cls.register(callable_tool, user)


        return instantiated_sources

    @classmethod
    def tool_names(cls, chat_user_or_user_id: Union['ChatUser', str] = 'global') -> List[str]:
        return list(cls.user_registry(chat_user_or_user_id).keys())





