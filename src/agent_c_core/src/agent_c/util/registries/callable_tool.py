from typing import Dict, Optional, TYPE_CHECKING, List, Union


from agent_c.util.registries.tool_defs import ToolDefRegistry
from agent_c.util.registries.tool_source import ToolSourceRegistry

if TYPE_CHECKING:
    from agent_c.tools.tool import CallableTool
    from agent_c.models.chat_history import ChatUser
    from agent_c.tools.tool_source import ToolSource
    from agent_c.tools.provider import ToolProvider

class CallableToolRegistry:
    _registry: Dict[str, Dict[str, 'CallableTool']] = {}
    _by_source: Dict[str, Dict[str, List['CallableTool']]] = {}

    @classmethod
    def registry(cls, user_or_user_id: Union['ChatUser', str] = 'global') -> Dict[str, 'CallableTool']:
        if isinstance(user_or_user_id, str):
            user_id = user_or_user_id
        else:
            user_id = user_or_user_id.user_id

        if user_id not in cls._registry:
            cls._registry[user_id] = {}

        return cls._registry[user_id]

    @classmethod
    def source_registry(cls, user_or_user_id: Union['ChatUser', str] = 'global') -> Dict[str, List['CallableTool']]:
        if isinstance(user_or_user_id, str):
            user_id = user_or_user_id
        else:
            user_id = user_or_user_id.user_id

        if user_id not in cls._by_source:
            cls._by_source[user_id] = {}

        return cls._by_source[user_id]

    @classmethod
    def register(cls, callable_tool: 'CallableTool', chat_user_or_user_id: Union['ChatUser', str]= 'global'):
        if isinstance(chat_user_or_user_id, str):
            user_id = chat_user_or_user_id
        else:
            user_id = chat_user_or_user_id.user_id


        if callable_tool.definition.tool_source:
            if callable_tool.definition.tool_source.name not in cls.source_registry(user_id):
                cls.source_registry(user_id)[callable_tool.definition.tool_source.name] = []

            cls.source_registry(user_id)[callable_tool.definition.tool_source.name].append(callable_tool)

        cls.registry(user_id)[callable_tool.name] = callable_tool

    @classmethod
    def get(cls, name_or_names: Union[str, List[str]], chat_user_or_user_id: Union['ChatUser', str] = 'global') -> Optional[Union['CallableTool', List['CallableTool']]]:
        user_registry = cls.registry(chat_user_or_user_id)

        if isinstance(name_or_names, list):
            return [user_registry.get(name) for name in name_or_names]
        else:
            return user_registry.get(name_or_names)

    @classmethod
    def get_or_instantiate(cls, name_or_names: Union[str, List[str]], chat_user_or_user_id: Union['ChatUser', str]= 'global') -> Optional[Union['CallableTool', List['CallableTool']]]:
        user_registry = cls.registry(chat_user_or_user_id)
        from agent_c.tools.callable_rool import CallableTool
        if isinstance(name_or_names, list):
            result = []
            for name in name_or_names:
                if name in user_registry:
                    result.append(user_registry[name])
                    continue  # Already instantiated for this user

                tool_def = ToolDefRegistry.get(name)
                if tool_def is None:
                    continue

                if tool_def.tool_source is None:
                    callable_tool = CallableTool(definition=tool_def, instance=None)
                    cls.register(callable_tool, chat_user_or_user_id)
                    result.append(callable_tool)
                else:
                    cls.instantiate_source(tool_def.tool_source, chat_user_or_user_id)
                    if name in user_registry:
                        result.append(user_registry[name])


            return result
        else:
            tool_def = user_registry.get(name_or_names)
            if tool_def is None:
                tool_def = ToolDefRegistry.get(name_or_names)

            if tool_def is None:
                return None

            if tool_def.tool_source is None:
                callable_tool = CallableTool(definition=tool_def, instance=None)
                cls.register(callable_tool, chat_user_or_user_id)
            else:
                cls.instantiate_source(tool_def.tool_source, chat_user_or_user_id)
                callable_tool = cls.registry(chat_user_or_user_id).get(name_or_names)

            return callable_tool

    @classmethod
    def get_or_instantiate_for_source(cls, tool_source_or_sources: Union[str, List[str]], chat_user_or_user_id: Union['ChatUser', str]= 'global') -> Optional[List['CallableTool']]:
        callable_tools: List['CallableTool'] = []

        sources = set(tool_source_or_sources) if isinstance(tool_source_or_sources, list) else {tool_source_or_sources}

        for source in sources:
            if source in cls.source_registry(chat_user_or_user_id):
                callable_tools.extend(cls.source_registry(chat_user_or_user_id)[source])
                continue  # Already instantiated for this user

            instantiated_source = cls.instantiate_source(source, chat_user_or_user_id)
            if instantiated_source is None:
                continue
            else:
                callable_tools.extend(cls.source_registry(chat_user_or_user_id)[instantiated_source.name])

        if len(callable_tools) == 0:
            return None

        return callable_tools

    @classmethod
    def instantiate_source(cls, tool_source_or_sources: Union[str, List[str]], user: Optional['ChatUser']= 'global') -> Optional[Union[List['ToolSource'], 'ToolSource']]:
        sources = set(tool_source_or_sources) if isinstance(tool_source_or_sources, list) else {tool_source_or_sources}
        from agent_c.tools.callable_rool import CallableTool
        instantiated_sources: List['ToolSource'] = []
        for tsource in sources:
            if tsource in cls.source_registry(user):
                instantiated_sources.append(cls.source_registry(user)[tsource][0].source_instance)
                continue  # Already instantiated for this user

            tool_source = ToolSourceRegistry.get(tsource)
            if tool_source is None:
                continue

            if tool_source.provider is None:
                instance: Optional['ToolSource'] = tool_source()
            else:
                if user is None:
                    raise ValueError(f"User must be provided to instantiate tool source '{tsource}' with provider '{tool_source.provider}'")

                provider: Optional['ToolProvider'] = user.tool_providers.get(tool_source.provider)
                if provider is None:
                    raise ValueError(f"Tool provider '{tool_source.provider}' not found for tool source '{tsource}'")

                instance = provider.instantiate_source_for_user(user, tsource)

            if instance is None or not instance.valid:
                continue  # Invalid source instance

            instantiated_sources.append(instance)
            for tool_def in instance.tool_defs:
                callable_tool = CallableTool(definition=tool_def, instance=instance)
                cls.register(callable_tool, user)

        if isinstance(tool_source_or_sources, list):
            return instantiated_sources if len(instantiated_sources) > 0 else None

        return instantiated_sources[0] if len(instantiated_sources) > 0 else None

    @classmethod
    def tool_names(cls, chat_user_or_user_id: Union['ChatUser', str] = 'global') -> List[str]:
        return list(cls.registry(chat_user_or_user_id).keys())
