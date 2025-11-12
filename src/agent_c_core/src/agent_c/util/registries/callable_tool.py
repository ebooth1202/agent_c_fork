import inspect
from typing import Dict, Optional, TYPE_CHECKING, List, Union, Any, Tuple, Mapping

from agent_c.interfaces import ChatUserOrUserID, ensure_user_id
from agent_c.util.registries.tool_defs import ToolDefRegistry
from agent_c.util.registries.tool_source import ToolSourceRegistry

if TYPE_CHECKING:
    from agent_c.tools.tool import CallableTool
    from agent_c.tools.tool_source import ToolSource
    from agent_c.tools.provider import ToolProvider

class CallableToolRegistry:
    _registry: Dict[str, Dict[str, 'CallableTool']] = {}
    _by_source: Dict[str, Dict[str, List['CallableTool']]] = {}

    @classmethod
    def registry(cls, user_or_user_id: ChatUserOrUserID = 'global') -> Dict[str, 'CallableTool']:
        user_id = ensure_user_id(user_or_user_id)

        if user_id not in cls._registry:
            cls._registry[user_id] = {}

        return cls._registry[user_id]

    @classmethod
    def source_registry(cls, user_or_user_id: ChatUserOrUserID = 'global') -> Dict[str, List['CallableTool']]:
        user_id = ensure_user_id(user_or_user_id)

        if user_id not in cls._by_source:
            cls._by_source[user_id] = {}

        return cls._by_source[user_id]

    @classmethod
    def register(cls, callable_tool: 'CallableTool', user_or_user_id: ChatUserOrUserID = 'global'):
        user_id = ensure_user_id(user_or_user_id)

        if callable_tool.definition.tool_source:
            if callable_tool.definition.tool_source.name not in cls.source_registry(user_id):
                cls.source_registry(user_id)[callable_tool.definition.tool_source.name] = []

            cls.source_registry(user_id)[callable_tool.definition.tool_source.name].append(callable_tool)

        cls.registry(user_id)[callable_tool.name] = callable_tool

    @classmethod
    def get(cls, name_or_names: Union[str, List[str]], chat_user_or_user_id: ChatUserOrUserID = 'global') -> Optional[Union['CallableTool', List['CallableTool']]]:
        user_registry = cls.registry(chat_user_or_user_id)

        if isinstance(name_or_names, list):
            return [user_registry.get(name) for name in name_or_names]
        else:
            return user_registry.get(name_or_names)

    @classmethod
    def exists(cls, name: str, chat_user_or_user_id: ChatUserOrUserID = 'global') -> bool:
        user_registry = cls.registry(chat_user_or_user_id)
        return name in user_registry

    @classmethod
    def exists_source(cls, tool_source_name: str, chat_user_or_user_id: ChatUserOrUserID = 'global') -> bool:
        user_source_registry = cls.source_registry(chat_user_or_user_id)
        return tool_source_name in user_source_registry

    @classmethod
    def get_source_tools(cls, tool_source_name_or_names: Union[str, List[str]], chat_user_or_user_id: ChatUserOrUserID = 'global') -> Optional[List['CallableTool']]:
        user_source_registry = cls.source_registry(chat_user_or_user_id)

        if isinstance(tool_source_name_or_names, str):
            return user_source_registry.get(tool_source_name_or_names)

        result: List['CallableTool'] = []
        for source_name in tool_source_name_or_names:
            tools = user_source_registry.get(source_name)
            if tools:
                result.extend(tools)

        return result if len(result) > 0 else None

    @classmethod
    def get_or_instantiate(cls, name_or_names: Union[str, List[str]], chat_user_or_user_id: ChatUserOrUserID = 'global',
                           providers: Optional[Mapping[str, 'ToolProvider']] = None, *args, **kwargs) -> Optional[Union['CallableTool', List['CallableTool']]]:
        """
        Retrieve or lazily instantiate callable tools by their individual tool names.

        This method provides tool-level access (as opposed to source-level), automatically handling
        both standalone tools and tools that belong to sources. If a tool hasn't been instantiated
        for the user, this method will either create it directly (for standalone tools) or instantiate
        its entire parent source (which registers all tools from that source).

        Args:
            name_or_names: A single tool name or list of tool names to retrieve or instantiate.
                Tool names should match those registered in the ToolDefRegistry.
            chat_user_or_user_id: The user or user ID to get/instantiate tools for. Defaults to 'global'.
                Can be an object with a `user_id` attribute  or a string user ID.
            providers: Optional mapping of provider names to ToolProvider instances. Required if
                any tools belong to sources that need providers. If not provided, will attempt to
                extract from chat_user_or_user_id.tool_providers.
            *args: Additional positional arguments passed to tool source constructors if source
                instantiation is required.
            **kwargs: Additional keyword arguments passed to tool source constructors if source
                instantiation is required.

        Returns:
            - If input is a list: List of CallableTool objects (empty list if none found/instantiated)
            - If input is a string: Single CallableTool object, or None if tool doesn't exist

        Raises:
            ValueError: If a tool's source requires a provider, but providers is None or doesn't
                contain the required provider.

        Notes:
            - Already instantiated tools are retrieved from cache (no re-instantiation)
            - Tools not found in ToolDefRegistry are silently skipped (list input only)
            - Standalone tools (tool_source=None) are instantiated as CallableTool with instance=None
            - Sourced tools trigger instantiation of their entire parent source
            - When a source is instantiated, ALL of its tools become available in the registry

        Example:
            >>> # Get a single tool by name
            >>> weather_tool = CallableTool.get_or_instantiate('get_weather', 'user123')
            >>>
            >>> # Get multiple tools (mix of standalone and sourced)
            >>> tools = CallableTool.get_or_instantiate(
            ...     ['add_numbers', 'get_weather', 'query_database'],
            ...     chat_user_or_user_id='user123',
            ...     providers={'api': api_provider, 'db': db_provider}
            ... )
            >>>
            >>> # Check what was retrieved
            >>> if tools:
            ...     for tool in tools:
            ...         print(f"Tool: {tool.name}, Source: {tool.definition.tool_source or 'standalone'}")
        """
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
                    cls.instantiate_source(tool_def.tool_source, chat_user_or_user_id, providers, *args, **kwargs)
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
    def get_or_instantiate_for_source(cls, tool_source_or_sources: Union[str, List[str]],
                                      chat_user_or_user_id: ChatUserOrUserID = 'global',
                                      providers: Optional[Mapping[str, 'ToolProvider']] = None,
                                      *args, **kwargs) -> Optional[List['CallableTool']]:
        """
        Retrieve or lazily instantiate callable tools for one or more tool sources.

        This method provides a convenient way to access all callable tools from specified sources,
        automatically instantiating sources that haven't been set up for the user yet. It checks
        the source registry first and only instantiates sources that are missing.

        Args:
            tool_source_or_sources: A single tool source name or list of source names to retrieve
                or instantiate.
            chat_user_or_user_id: The user or user ID to get/instantiate sources for. Defaults to 'global'.
                Can be an object with a `user_id` attribute or a string user ID.
            providers: Optional mapping of provider names to ToolProvider instances. Required if
                any uninstantiated sources need providers. If not provided, will attempt to extract
                from chat_user_or_user_id.tool_providers.
            *args: Additional positional arguments passed to tool source constructors during instantiation.
            **kwargs: Additional keyword arguments passed to tool source constructors during instantiation.

        Returns:
            List of CallableTool objects from all specified sources, or None if no tools were available.
            Note: Returns all CallableTool instances, not the ToolSource objects themselves.

        Raises:
            ValueError: If a source requires instantiation with a provider, but providers is None
                or doesn't contain the required provider.

        Notes:
            - Already instantiated sources are retrieved from cache (no re-instantiation)
            - Sources that fail to instantiate or validate are silently skipped
            - Duplicate source names are automatically deduplicated
            - The returned CallableTool list aggregates tools from all successfully loaded sources

        Example:
            >>> # Get tools from a single source (instantiates if needed)
            >>> tools = CallableTool.get_or_instantiate_for_source('weather_api', 'user123')
            >>>
            >>> # Get tools from multiple sources
            >>> tools = CallableTool.get_or_instantiate_for_source(
            ...     ['calculator', 'weather_api', 'database_query'],
            ...     chat_user_or_user_id='user123',
            ...     providers=my_providers
            ... )
            >>> if tools:
            ...     for tool in tools:
            ...         print(f"Available tool: {tool.name}")
        """
        callable_tools: List['CallableTool'] = []
        user_id = ensure_user_id(chat_user_or_user_id)

        sources = set(tool_source_or_sources) if isinstance(tool_source_or_sources, list) else {tool_source_or_sources}

        for source in sources:
            if source in cls.source_registry(user_id):
                callable_tools.extend(cls.source_registry(user_id)[source])
                continue  # Already instantiated for this user

            instantiated_source = cls.instantiate_source(source, user_id, providers, *args, **kwargs)
            if instantiated_source is None:
                continue
            else:
                callable_tools.extend(cls.source_registry(user_id)[instantiated_source.name])

        if len(callable_tools) == 0:
            return None

        return callable_tools

    @classmethod
    def instantiate_source(cls, tool_source_or_sources: Union[str, List[str]],
                           chat_user_or_user_id: ChatUserOrUserID = 'global',
                           providers: Dict[str, 'ToolProvider'] = None,
                           *args,
                           **kwargs
                           ) -> Optional[Union[List['ToolSource'], 'ToolSource']]:
        """
        Instantiate one or more tool sources for a specific user, with automatic provider resolution.

        This method handles the complete lifecycle of tool source instantiation, including:
        - Checking if sources are already instantiated for the user
        - Resolving tool source classes from the registry
        - Filtering initialization arguments based on the source's __init__ signature
        - Using tool providers when required
        - Registering all callable tools from the instantiated sources

        Args:
            tool_source_or_sources: A single tool source name or list of source names to instantiate.
            chat_user_or_user_id: The user or user ID to instantiate sources for. Defaults to 'global'.
                Can be an object with a `user_id` attribute or a string user ID.
            providers: Optional dictionary mapping provider names to ToolProvider instances.
                If not provided, will attempt to extract from chat_user_or_user_id.tool_providers.
            *args: Additional positional arguments to pass to tool source constructors.
            **kwargs: Additional keyword arguments to pass to tool source constructors.
                Arguments are automatically filtered based on each source's __init__ signature.

        Returns:
            - If input is a list: List of instantiated ToolSource objects, or None if no sources were valid
            - If input is a string: Single ToolSource object, or None if source was invalid

        Raises:
            ValueError: If a tool source requires a provider but providers dict is None or doesn't
                contain the required provider.

        Notes:
            - Sources already instantiated for the user are returned from cache
            - Invalid sources (not in registry or failed validation) are silently skipped
            - Each instantiated source's tool definitions are automatically registered as CallableTools
            - Arguments are filtered per source based on each source's __init__ signature

        Example:
            >>> # Instantiate a single source
            >>> source = ToolSource.instantiate_source('weather_api', user_id='user123')
            >>>
            >>> # Instantiate multiple sources with providers
            >>> providers = {'api': ApiProvider(), 'db': DatabaseProvider()}
            >>> sources = ToolSource.instantiate_source(
            ...     ['weather_api', 'calculator', 'database_query'],
            ...     chat_user_or_user_id='user123',
            ...     providers=providers,
            ...     api_key='secret123'
            ... )
        """
        sources = set(tool_source_or_sources) if isinstance(tool_source_or_sources, list) else {tool_source_or_sources}

        from agent_c.tools.callable_rool import CallableTool

        user = ensure_user_id(chat_user_or_user_id)
        instantiated_sources: List['ToolSource'] = []

        if providers is None:
            if hasattr(chat_user_or_user_id, 'tool_providers'):
                providers = getattr(chat_user_or_user_id, 'tool_providers')

        for tool_source in sources:
            if tool_source in cls.source_registry(user):
                instantiated_sources.append(cls.source_registry(user)[tool_source][0].source_instance)
                continue  # Already instantiated for this user

            tool_source_class = ToolSourceRegistry.get(tool_source)
            if tool_source_class is None:
                continue

            instance: Optional['ToolSource']

            # Check if __init__ has required parameters (beyond self)
            _, _, _, _, has_required_params = cls._get_callable_info(tool_source_class.__init__)

            # Always filter based on the tool source class's __init__
            filtered_args, filtered_kwargs = cls._filter_args_kwargs(tool_source_class.__init__, args, kwargs)

            if tool_source_class.provider is None or not has_required_params:
                # Direct instantiation
                instance = tool_source_class(*filtered_args, **filtered_kwargs)
            else:
                if providers is None:
                    raise ValueError(
                        f"You must supply providers to instantiate tool source '{tool_source}' "
                        f"with provider '{tool_source_class.provider}'"
                    )

                provider: Optional['ToolProvider'] = providers.get(tool_source_class.provider)
                if provider is None:
                    raise ValueError(
                        f"Tool provider '{tool_source_class.provider}' not found "
                        f"for tool source '{tool_source}'"
                    )

                # Pass the filtered args/kwargs to the provider
                instance = provider.instantiate_source_for_user(chat_user_or_user_id, tool_source_class, *filtered_args,**filtered_kwargs)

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
    def tool_names(cls, chat_user_or_user_id: ChatUserOrUserID = 'global') -> List[str]:
        return list(cls.registry(chat_user_or_user_id).keys())

    @classmethod
    def tools(cls, chat_user_or_user_id: ChatUserOrUserID = 'global') -> List['CallableTool']:
        return list(cls.registry(chat_user_or_user_id).values())

    @classmethod
    def clear_registry(cls, chat_user_or_user_id: ChatUserOrUserID = 'global'):
        user_id = ensure_user_id(chat_user_or_user_id)

        if user_id in cls._registry:
            del cls._registry[user_id]

        if user_id in cls._by_source:
            del cls._by_source[user_id]

    @classmethod
    def clear_source_registry(cls, tool_source_name: str, chat_user_or_user_id: ChatUserOrUserID = 'global'):
        user_id = ensure_user_id(chat_user_or_user_id)

        if user_id in cls._by_source and tool_source_name in cls._by_source[user_id]:
            del cls._by_source[user_id][tool_source_name]

            # Also remove individual tools from the main registry
            tools_to_remove = [tool.name for tool in cls._by_source[user_id].get(tool_source_name, [])]
            for tool_name in tools_to_remove:
                if tool_name in cls._registry.get(user_id, {}):
                    del cls._registry[user_id][tool_name]

    @classmethod
    def clear_all_registries(cls):
        cls._registry = {}
        cls._by_source = {}

    @classmethod
    def list_registered_users(cls) -> List[str]:
        return list(cls._registry.keys())

    @classmethod
    def _get_callable_info(cls, callable_obj: Any) -> Tuple[int, bool, set, bool, bool]:
        """
        Inspect a callable and return information about its signature.

        Returns:
            - max_positional: Maximum number of positional args accepted
            - accepts_var_positional: Whether it accepts *args
            - param_names: Set of keyword parameter names
            - accepts_var_keyword: Whether it accepts **kwargs
            - has_required_params: Whether it has any required parameters (beyond self)
        """
        try:
            sig = inspect.signature(callable_obj)

            max_positional = 0
            accepts_var_positional = False
            param_names = set()
            accepts_var_keyword = False
            has_required_params = False

            for param_name, param in sig.parameters.items():
                # Skip 'self' parameter
                if param_name == 'self':
                    continue

                if param.kind == inspect.Parameter.VAR_POSITIONAL:
                    accepts_var_positional = True
                elif param.kind == inspect.Parameter.VAR_KEYWORD:
                    accepts_var_keyword = True
                elif param.kind in (inspect.Parameter.POSITIONAL_ONLY,
                                    inspect.Parameter.POSITIONAL_OR_KEYWORD):
                    max_positional += 1
                    param_names.add(param_name)
                    if param.default == inspect.Parameter.empty:
                        has_required_params = True
                elif param.kind == inspect.Parameter.KEYWORD_ONLY:
                    param_names.add(param_name)
                    if param.default == inspect.Parameter.empty:
                        has_required_params = True

            return max_positional, accepts_var_positional, param_names, accepts_var_keyword, has_required_params
        except (ValueError, TypeError):
            # If we can't inspect, assume it's restrictive and has required params
            return 0, False, set(), False, True

    @classmethod
    def _filter_args_kwargs(cls, callable_obj: Any, args: tuple, kwargs: Dict[str, Any]) -> Tuple[tuple, Dict[str, Any]]:
        """Filter args and kwargs to only include parameters accepted by the callable."""
        max_pos, accepts_var_pos, param_names, accepts_var_kw, _ = cls._get_callable_info(callable_obj)

        # Filter positional args
        if accepts_var_pos:
            filtered_args = args
        else:
            filtered_args = args[:max_pos]

        # Filter keyword args
        if accepts_var_kw:
            filtered_kwargs = kwargs
        else:
            filtered_kwargs = {k: v for k, v in kwargs.items() if k in param_names}

        return filtered_args, filtered_kwargs
