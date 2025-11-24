import re
import inspect
from textwrap import dedent
from typing import Callable, Dict, Any, Optional, Union, List, get_origin, get_args
from agent_c.util.registries.tool_defs import ToolDefRegistry
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec
from .tool_definition import ToolDefinition

def parse_docstring_params(docstring: str) -> Dict[str, str]:
    """
    Parse parameter descriptions from docstring.
    Supports Google, Sphinx, and NumPy style docstrings.
    """
    if not docstring:
        return {}

    param_descriptions = {}

    # Google style: Args: param_name (type): description
    google_pattern = r'^\s*(\w+)\s*(?:\([^)]+\))?\s*:\s*(.+)$'

    # Sphinx style: :param param_name: description
    sphinx_pattern = r'^\s*:param\s+(\w+)\s*:\s*(.+)$'

    # Look for Args section (Google style)
    args_match = re.search(r'Args:\s*\n(.*?)(?:\n\s*\n|\n[A-Z][a-z]+:|\Z)', docstring, re.DOTALL)
    if args_match:
        args_section = args_match.group(1)
        for line in args_section.split('\n'):
            match = re.match(google_pattern, line.strip())
            if match:
                param_name, description = match.groups()
                param_descriptions[param_name] = description.strip()

    # Look for Sphinx style params
    for line in docstring.split('\n'):
        match = re.match(sphinx_pattern, line.strip())
        if match:
            param_name, description = match.groups()
            param_descriptions[param_name] = description.strip()

    return param_descriptions


def python_type_to_json_schema(py_type: type) -> Dict[str, Any]:
    """Convert Python type annotations to JSON schema types."""

    # Handle Union types (including Optional)
    origin = get_origin(py_type)
    if origin is Union:
        args = get_args(py_type)
        # Check if it's Optional (Union with None)
        if len(args) == 2 and type(None) in args:
            non_none_type = args[0] if args[1] is type(None) else args[1]
            return python_type_to_json_schema(non_none_type)
        else:
            # For now, just use the first type in Union
            return python_type_to_json_schema(args[0])

    # Basic type mappings
    type_map = {
        str: {"type": "string"},
        int: {"type": "integer"},
        float: {"type": "number"},
        bool: {"type": "boolean"},
        list: {"type": "array"},
        dict: {"type": "object"},
        Dict: {"type": "object"},
    }

    if py_type in type_map:
        return type_map[py_type]

    # Handle generic types
    if hasattr(py_type, '__origin__'):
        origin = py_type.__origin__
        if origin is list:
            return {"type": "array"}
        elif origin is dict:
            return {"type": "object"}

    # Default to string for unknown types
    return {"type": "string"}


class ToolDescriptor(ToolDefinition):
    """Descriptor that automatically generates and prefixes tool schemas"""
    name: str
    func: Callable
    schemas: Dict[str, Dict[str, Any]]
    block: Optional[str]
    description: Optional[str]
    user_description: Optional[str]
    provider: str = None  # The tool provider name, or None for no provider
    requires_context = False  # Set during schema building, if the tool function has a context parameter
    is_async = False  # Set during initialization, if the tool function is async
    requires_tool_call_id = False  # Set during schema building, if the tool function has a tool_call_id parameter

    def __init__(self,
                 func: Callable,
                 user_description: Optional[str]=None,
                 block: Optional[str]=None,
                 skip_params: Optional[List[str]]=None,
                 name_prefix: Optional[str]=None,
                 name_sep: Optional[str]=None,
                 use_prefix: Optional[bool]=None,
                 provider: Optional[str] = None,
                 name: Optional[str] = None,
                 register: bool = True,
                 params: Optional[Dict[str, Any]] = None,
                 description: Optional[str] = None,
                 title: Optional[str] = None,
                 icons: Optional[List['Icon']] = None,
                 meta: Optional[Dict[str, Any]] = None,
                 structured_output: Optional[bool] = None,
                 annotations: Optional['ToolAnnotations'] = None,
                 force_schema: Optional[Dict[str, Any]] = None,
                 dependencies: List[DependencySpec] = None,
                 requires_tool_call_id: Optional[bool] = None,
                 multi_user: bool = True,
                 tool_source: Any = None
                 ):
        super().__init__(user_description=user_description,
                         block=block,
                         provider=provider,
                         register=False,
                         title=title,
                         icons=icons,
                         meta=meta,
                         structured_output=structured_output,
                         annotations=annotations,
                         dependencies=dependencies,
                         requires_tool_call_id=requires_tool_call_id,
                         multi_user=multi_user)
        self.func = func
        self._user_description = user_description
        self.block = block
        self.skip_params = skip_params or []
        self._name_prefix = name_prefix
        self._name_sep = name_sep
        self._use_prefix = use_prefix
        self._forced_params = params
        self._forced_description = description
        self._forced_schema = force_schema
        self._forced_source = tool_source

        # Detect if we're decorating a bound method (from an instance)
        self._is_bound_method = inspect.ismethod(func)
        if self._is_bound_method:
            # Extract info from bound method
            self.tool_source = type(func.__self__)  # The class
            self._wrapped_func = func.__func__  # The original function
            self._is_classmethod = False
            self._is_staticmethod = False
        else:
            # Detect if this is wrapping a classmethod or staticmethod
            self._is_classmethod = isinstance(func, classmethod)
            self._is_staticmethod = isinstance(func, staticmethod)

            # Extract the actual function if wrapped
            if self._is_classmethod or self._is_staticmethod:
                self._wrapped_func = func.__func__
            else:
                self._wrapped_func = func

        if self._forced_source is not None:
            owner = self._forced_source
        else:
            owner = type(func.__self__) if self._is_bound_method else None

        self.is_async = inspect.iscoroutinefunction(self._wrapped_func)

        self._use_prefix = use_prefix

        if self._use_prefix is None and owner and hasattr(owner, 'prefix_tool_names'):
            self._use_prefix = getattr(owner, 'prefix_tool_names')

        if name_prefix is None and owner and hasattr(owner, 'name'):
            self._name_prefix = getattr(owner, 'name')
            name_prefix = self._name_prefix

        if name_sep is None and owner and hasattr(owner, 'tool_sep'):
            self._name_sep = getattr(owner, 'tool_sep')
            name_sep = self._name_sep

        tool_name = name if name else self._wrapped_func.__name__

        if self.block is None:
            if name_prefix:
                block_start = f"blocks/tools/{name_prefix}/"
            else:
                block_start = "blocks/tools/"

            self.block = f"{block_start}{tool_name}_tool_agent_instructions"

        if self._use_prefix:
            # Build initial schema for bare function usage (no prefix)
            prefix = f"{name_prefix}{name_sep}" if name_prefix and name_sep else ""
            tool_name = f"{prefix}{tool_name}"
            self.name = tool_name
        else:
            self.name = tool_name
        if self._forced_source:
            self.tool_source = self._forced_source

        if self._forced_schema is not None:
            self.schemas = self._forced_schema
            self.user_description = self._user_description
        else:
            self.schemas, self.user_description = self._build_schema(tool_name)

        # Only register in __init__ for bound methods (which won't get __set_name__ called)
        # For class methods, __set_name__ will handle registration with proper prefix
        if self.name is not None and register:
            ToolDefRegistry.register(self)

    def __set_name__(self, owner, name):
        """Called when descriptor is assigned to a class - rebuilds with class prefix"""
        # Set the tool_source to the owner class (unless already set from bound method)
        if not self._is_bound_method:
            self.tool_source = owner

        # Safely get the name attribute from the owner class
        owner_name = getattr(owner, 'name', None)
        if owner_name is None:
            from agent_c.util.string import to_snake_case
            computed_name = to_snake_case(owner.__name__, remove_suffixes=["tools", "toolset", "source", "tool"])
        else:
            computed_name = owner_name


        use_prefix = self._use_prefix if self._use_prefix is not None else getattr(owner, 'prefix_tool_names', True)
        if use_prefix:
            class_name = self._name_prefix if self._name_prefix else computed_name
            tool_sep = self._name_sep if self._name_sep else getattr(owner, 'tool_sep', '_')

            prefix = f"{class_name}{tool_sep}" if class_name else ""
            tool_name = f"{prefix}{self._wrapped_func.__name__}"
            self.name = tool_name
        else:
            tool_name = self._wrapped_func.__name__
            self.name = tool_name

        if self._forced_schema is not None:
            self.schemas = self._forced_schema
            self.user_description = self._user_description
        else:
            self.schemas, self.user_description = self._build_schema(tool_name)

        ToolDefRegistry.register(self)

    def _build_schema(self, tool_name: str):
        """Build the tool schema from function signature and docstring"""

        # Use the unwrapped function for inspection
        sig = inspect.signature(self._wrapped_func)

        # Detect if 'context' parameter is present
        param_names = list(sig.parameters.keys())
        docstring = inspect.getdoc(self._wrapped_func)
        self.requires_context = 'context' in param_names
        self.requires_tool_call_id = 'tool_call_id' in param_names
        # Always extract description from docstring for JSON schema
        if self._forced_description is not None:
            schema_description = self._forced_description
        else:
            schema_description = None
            docstring = inspect.getdoc(self._wrapped_func)
            if docstring:
                docstring = dedent(docstring)
                # Get everything before "Args:" or use first paragraph
                desc_match = re.search(r'^(.*?)(?:\n\s*\n|Args:|Parameters:|\Z)', docstring, re.DOTALL)
                if desc_match:
                    schema_description = desc_match.group(1).strip()
                else:
                    schema_description = docstring.strip()

        # Use schema description as fallback for user description
        if self._user_description is None:
            final_user_description = schema_description
        else:
            final_user_description = self._user_description

        # Fallback if no docstring found
        if schema_description is None:
            schema_description = f"{tool_name} Tool"

        self.description = schema_description

        if self._forced_params is None:

            # Parse parameter descriptions from docstring
            param_descriptions = parse_docstring_params(docstring or "")

            # Set default parameters to skip (internal framework params)
            # For classmethods, skip 'cls'; for staticmethods, skip nothing extra
            if self._is_classmethod:
                params_to_skip = ['cls', 'context', 'tool_call_id']
            elif self._is_staticmethod:
                params_to_skip = ['context', 'tool_call_id']
            else:
                params_to_skip = ['self', 'context', 'tool_call_id']

            params_to_skip.extend(self.skip_params)

            # Build parameters schema
            properties = {}
            required = []

            for param_name, param in sig.parameters.items():
                # Skip internal parameters
                if param_name in params_to_skip or param_name.startswith('_'):
                    continue

                # Get type information
                param_type = param.annotation if param.annotation != inspect.Parameter.empty else str
                schema_type = python_type_to_json_schema(param_type)

                # Add description if available
                if param_name in param_descriptions:
                    schema_type["description"] = param_descriptions[param_name]

                properties[param_name] = schema_type

                # Check if parameter is required (no default value)
                if param.default == inspect.Parameter.empty:
                    required.append(param_name)

            # Build input_schema structure (always include type and properties)
            parameters = {
                "type": "object",
                "properties": properties
            }

            # Only add required array if there are required parameters
            if required:
                parameters["required"] = required
        else:
            # Process forced params to extract required fields
            properties = {}
            required = []

            for param_name, param_schema in self._forced_params.items():
                # Copy the schema without the 'required' field
                clean_schema = {k: v for k, v in param_schema.items() if k != 'required'}
                properties[param_name] = clean_schema

                # Check if this param was marked as required
                if param_schema.get('required', False):
                    required.append(param_name)

            # Build the proper parameters structure
            parameters = {
                "type": "object",
                "properties": properties
            }

            if required:
                parameters["required"] = required

        # Build Claude schema - always include input_schema matching the spec format
        claude_schema = {
            "name": tool_name,
            "description": schema_description,
            "input_schema": parameters
        }

        # Build OpenAI schema
        openai_schema = {
            "type": "function",
            "function": {
                "name": tool_name,
                "description": schema_description,
                "parameters": parameters
            }
        }

        schema = {
            "openai": openai_schema,
            "claude": claude_schema
        }

        return schema, final_user_description

    def __get__(self, instance, owner):
        """Make it callable like a normal method, classmethod, or staticmethod"""
        # If this was created from a bound method, return the original func bound to that instance
        if self._is_bound_method:
            return self.func  # Return the original bound method

        if instance is None:
            # Accessing from the class
            if self._is_classmethod:
                # Return a bound method with the class
                return self._wrapped_func.__get__(None, owner)
            elif self._is_staticmethod:
                # Return the unwrapped function
                return self._wrapped_func
            else:
                # Return descriptor for schema access
                return self

        # Accessing from an instance
        if self._is_classmethod:
            # Classmethods get the class, not the instance
            return self._wrapped_func.__get__(None, owner)
        elif self._is_staticmethod:
            # Staticmethods get neither
            return self._wrapped_func
        else:
            # Regular methods get bound to the instance
            return self._wrapped_func.__get__(instance, owner)

    def __call__(self, *args, **kwargs):
        """Allow calling as a bare function or bound method"""
        if self._is_bound_method:
            return self.func(*args, **kwargs)
        return self._wrapped_func(*args, **kwargs)