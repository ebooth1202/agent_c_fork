import inspect
import operator
from typing import Dict, Optional, TYPE_CHECKING, List, Union, Any, Tuple, Mapping

from agent_c.interfaces import ChatUserOrUserID, ensure_user_id, UserOrUserID
from agent_c.util import to_snake_case
from agent_c.util.registries.tool_defs import ToolDefRegistry
from agent_c.util.registries.tool_source import ToolSourceRegistry

if TYPE_CHECKING:
    from agent_c.tools.callable_rool import CallableTool
    from agent_c.tools.tool_source import ToolSource
    from agent_c.tools.provider import ToolProvider

_XSD_TO_JSON_TYPES: Dict[str, str] = {
        # basic scalar mappings
        "string": "string",
        "normalizedString": "string",
        "token": "string",
        "language": "string",

        "int": "integer",
        "integer": "integer",
        "long": "integer",
        "short": "integer",
        "byte": "integer",
        "unsignedInt": "integer",
        "unsignedShort": "integer",
        "unsignedLong": "integer",
        "unsignedByte": "integer",

        "float": "number",
        "double": "number",
        "decimal": "number",

        "boolean": "boolean",

        # date-ish – model as strings, caller can layer formats if desired
        "date": "string",
        "dateTime": "string",
        "time": "string",
    }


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
    def get_all_with_prefix(cls, prefix: str, chat_user_or_user_id: ChatUserOrUserID = 'global') -> List['CallableTool']:
        user_registry = cls.registry(chat_user_or_user_id)
        return [tool for name, tool in user_registry.items() if name.startswith(prefix)]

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
    def from_swagger(cls, client: 'SwaggerClient', tool_name: str = 'swagger', user: UserOrUserID = 'global') -> Optional[List['CallableTool']]:
        from agent_c.tools.tool import ToolDefinition
        from agent_c.tools.callable_rool import CallableTool
        new_tools: List[CallableTool] = []
        for resource_name in dir(client):
            if resource_name.startswith('_'):
                continue

            resource = getattr(client, resource_name)

            for callable_name in dir(resource):
                if callable_name.startswith('_'):
                    continue

                operation = getattr(resource, callable_name)

                # Check if this is actually a Bravado operation
                if not hasattr(operation, 'operation'):
                    continue

                # Extract operation details
                op_spec = operation.operation

                # Build tool name: resource_name + _ + callable_name
                tool_full_name = f"{tool_name}.{to_snake_case(resource_name)}_{to_snake_case(callable_name)}"

                # Build schemas from OpenAPI operation spec
                schemas = cls._build_schemas_from_operation(tool_full_name, op_spec)

                # Create wrapper that handles Bravado's Future result
                wrapper_func = cls._create_operation_wrapper(operation, op_spec)

                # Create ToolDefinition with extracted schema
                tool_def = ToolDefinition(
                    name=tool_full_name,
                    func=wrapper_func,
                    schemas=schemas,
                    tool_source=None,
                    description=op_spec.op_spec.get('summary') or op_spec.op_spec.get('description', ''),
                    user_description=op_spec.op_spec.get('summary') or op_spec.op_spec.get('description', ''),
                    is_async=False,  # Bravado operations are sync (they return futures)
                    requires_context=False,
                    requires_tool_call_id=False,
                    register=False
                )

                # Create CallableTool
                callable_tool = CallableTool(definition=tool_def, instance=None)
                cls.register(callable_tool, user)
                new_tools.append(callable_tool)

        return new_tools if len(new_tools) > 0 else None

    @staticmethod
    def _create_operation_wrapper(operation, op_spec):
        """Create a wrapper function that properly calls the Bravado operation"""

        def wrapper(**kwargs):
            # Bravado operations return a BravadoResponseFuture
            # Call .result() to get the actual response
            future = operation(**kwargs)
            return future.result()

        # Set function metadata for better introspection
        wrapper.__name__ = operation.operation.operation_id or "swagger_operation"
        wrapper.__doc__ = op_spec.op_spec.get('description', '')

        return wrapper

    @staticmethod
    def _build_schemas_from_operation(tool_name: str, op_spec) -> Dict[str, Dict[str, Any]]:
        """Convert Bravado/OpenAPI operation spec to Agent C tool schemas"""

        description = op_spec.op_spec.get('summary') or op_spec.op_spec.get('description', f'{tool_name} operation')

        # Build parameters from OpenAPI parameter definitions
        properties = {}
        required = []

        # Access parameters from the operation spec directly
        # op_spec.op_spec is the raw OpenAPI operation dict
        params_list = op_spec.op_spec.get('parameters', [])

        for param_spec in params_list:
            param_name = param_spec.get('name')
            param_location = param_spec.get('in')  # 'query', 'path', 'body', etc.
            param_required = param_spec.get('required', False)
            param_description = param_spec.get('description', '')

            # Handle body parameters differently (they have a schema)
            if param_location == 'body':
                # Body parameters have a 'schema' field which might be a $ref
                schema = param_spec.get('schema', {})

                if '$ref' in schema:
                    # Reference to a definition - need to resolve it
                    # For now, we'll just note it's an object type
                    # You could resolve the $ref using swagger_spec.definitions
                    ref_path = schema['$ref']  # e.g., '#/definitions/Pet'
                    definition_name = ref_path.split('/')[-1]

                    # Try to resolve the definition
                    if hasattr(op_spec, 'swagger_spec') and hasattr(op_spec.swagger_spec, 'definitions'):
                        definition = op_spec.swagger_spec.definitions.get(definition_name)
                        if definition and hasattr(definition, '_model_spec'):
                            # Get the actual schema from the definition
                            model_spec = definition._model_spec
                            properties[param_name] = {
                                'type': 'object',
                                'description': param_description,
                                # Could add the actual properties from model_spec here
                            }
                        else:
                            properties[param_name] = {
                                'type': 'object',
                                'description': param_description or f'Object of type {definition_name}'
                            }
                    else:
                        properties[param_name] = {
                            'type': 'object',
                            'description': param_description or f'Object reference: {definition_name}'
                        }
                else:
                    # Inline schema
                    param_type = schema.get('type', 'object')
                    properties[param_name] = {
                        'type': param_type,
                        'description': param_description
                    }
            else:
                # Query, path, header, etc. parameters
                param_type = param_spec.get('type', 'string')

                # Map OpenAPI types to JSON schema types
                type_mapping = {
                    'integer': 'integer',
                    'number': 'number',
                    'string': 'string',
                    'boolean': 'boolean',
                    'array': 'array',
                    'object': 'object'
                }

                json_type = type_mapping.get(param_type, 'string')

                properties[param_name] = {
                    'type': json_type,
                    'description': param_description
                }

                # Add additional constraints if present
                if 'enum' in param_spec:
                    properties[param_name]['enum'] = param_spec['enum']
                if 'format' in param_spec:
                    properties[param_name]['format'] = param_spec['format']

            if param_required:
                required.append(param_name)

        # Build parameter schema
        parameters = None
        if properties:
            parameters = {
                'type': 'object',
                'properties': properties
            }
            if required:
                parameters['required'] = required

        # Claude schema format
        claude_schema = {
            'name': tool_name,
            'description': description,
        }
        if parameters:
            claude_schema['input_schema'] = parameters

        # OpenAI schema format
        openai_schema = {
            'type': 'function',
            'function': {
                'name': tool_name,
                'description': description
            }
        }
        if parameters:
            openai_schema['function']['parameters'] = parameters

        return {
            'claude': claude_schema,
            'openai': openai_schema
        }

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

    # --- helpers ---------------------------------------------------------------



    @staticmethod
    def _xsd_type_to_json_type(xsd_type_name: Optional[str]) -> str:
        """
        Map a Zeep XSD built-in type name to a JSON Schema type.
        Falls back to 'string' for unknown/complex types.
        """
        if not xsd_type_name:
            return "string"
        return _XSD_TO_JSON_TYPES.get(xsd_type_name, "string")

    def _build_input_schema_for_operation(self, operation) -> Dict[str, Any]:
        """
        Build a minimal JSON-like schema from a Zeep operation.

        We introspect:
            operation.input.body.type.elements
        which is a list of (name, Element) tuples. :contentReference[oaicite:5]{index=5}
        """
        properties: Dict[str, Any] = {}
        required: List[str] = []

        body = getattr(operation.input, "body", None)
        if not body or not getattr(body, "type", None):
            # No typed body – just allow a free-form dict
            return {
                "type": "object",
                "description": "Free-form payload for SOAP body.",
                "additionalProperties": True,
            }

        elements: List[Tuple[str, Any]] = getattr(body.type, "elements", [])  # type: ignore[assignment]

        for _, element in elements:
            # element is a zeep.xsd.Element
            name = element.name
            xsd_type_name = getattr(getattr(element, "type", None), "name", None)
            json_type = self._xsd_type_to_json_type(xsd_type_name)

            prop_schema: Dict[str, Any] = {
                "type": json_type,
                "description": f"SOAP parameter '{name}' (XSD type: {xsd_type_name})",
            }

            # Simple heuristic: flags non-optional params as required
            if not getattr(element, "is_optional", False):
                required.append(name)

            properties[name] = prop_schema

        schema: Dict[str, Any] = {
            "type": "object",
            "properties": properties,
            "additionalProperties": False,
        }
        if required:
            schema["required"] = required

        return schema

    @classmethod
    def _make_operation_func(cls, client: 'Zeep.Client', service_name: str, port_name: str, operation_name: str):
        """
        Build a Python callable that delegates to the Zeep service operation.

        We bind the service/port once and then call the operation by name. :contentReference[oaicite:6]{index=6}
        """
        # Binding once keeps things simple; if you want per-call binding, move this inside the inner func.
        service_proxy = client.bind(service_name, port_name)

        def _func(**kwargs):
            # kwargs should match the operation's parameter names
            zeep_op = getattr(service_proxy, operation_name)
            return zeep_op(**kwargs)

        _func.__name__ = f"soap_{service_name}_{port_name}_{operation_name}"
        _func.__doc__ = f"Auto-generated SOAP wrapper for {service_name}.{port_name}.{operation_name}"
        return _func


    @classmethod
    def from_wsdl(cls,
            client: 'Zeep.Client',
            *,
            service_name: Optional[str] = None,
            port_name: Optional[str] = None,
            tool_name: Optional[str] = "soap",
            block: Optional[str] = None
    ) -> List[CallableTool]:
        """
        Introspect a WSDL with Zeep and auto-register callable tools
        for each SOAP operation on the chosen service/port.

        Returns the list of created CallableTool instances.
        """
        from agent_c.tools.tool import ToolDefinition
        from agent_c.tools.callable_rool import CallableTool

        # --- pick service/port -------------------------------------------------
        # If not explicitly provided, use the first service + first port, which
        # matches Zeep's own default behavior. :contentReference[oaicite:8]{index=8}
        if service_name is None or port_name is None:
            services = list(client.wsdl.services.values())
            if not services:
                raise RuntimeError(f"No services found in WSDL")

            default_service = services[0]
            service_name = service_name or default_service.name

            ports = list(default_service.ports.values())
            if not ports:
                raise RuntimeError(f"No ports found in service {service_name} for WSDL")

            default_port = ports[0]
            port_name = port_name or default_port.name

        service = client.wsdl.services[service_name]
        port = service.ports[port_name]

        # Get operations sorted for stability. :contentReference[oaicite:9]{index=9}
        zeep_operations = sorted(
            port.binding._operations.values(),
            key=operator.attrgetter("name"),
        )

        tools: List[CallableTool] = []

        for op in zeep_operations:
            op_name: str = op.name

            # Build a tool name; this is where you'd mirror your from_swagger naming
            if tool_name:
                tool_name = f"{tool_name}.{op_name}"
            else:
                tool_name = op_name

            # Build the callable wrapper
            func = cls._make_operation_func(client, service_name, port_name, op_name)

            # Build a minimal schema entry that matches your ToolDefinition expectations. :contentReference[oaicite:10]{index=10}
            input_schema = cls._build_input_schema_for_operation(op)

            schemas: Dict[str, Dict[str, Any]] = {
                # Enough for your _to_md() to work and for LLM callers to get structure.
                "claude": {
                    "input_schema": input_schema,
                },
                # If your from_swagger populates other providers (openai, etc.),
                # you can mirror that here as well.
            }

            description = f"SOAP operation '{op_name}' on {service_name}/{port_name} from WSDL"

            # Create the ToolDefinition; it will auto-register with ToolDefRegistry. :contentReference[oaicite:11]{index=11}
            definition = ToolDefinition(
                name=tool_name,
                func=func,
                schemas=schemas,
                tool_source=None,
                block=block,
                user_description=description,
                description=description,
                is_async=False,
                requires_context=False,
                requires_tool_call_id=False,
            )

            # Wire it into a CallableTool and register that with CallableToolRegistry. :contentReference[oaicite:12]{index=12}
            callable_tool = CallableTool(definition=definition, instance=None)
            callable_tool.register()

            tools.append(callable_tool)

        return tools
