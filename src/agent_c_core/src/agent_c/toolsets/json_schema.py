import copy
from typing import Callable, Dict, Union, Any, Optional


class JsonSchemaDescriptor:
    """Descriptor that automatically prefixes tool name with class metadata"""

    def __init__(self, func: Callable, description: str, params: Union[Dict[str, dict[str, Any]], None],
                 block: Optional[str], user_description: Optional[str]):
        self.func = func
        self.description = description
        self.params = params
        self.block = block
        self.user_description = user_description if user_description is not None else description
        self._owner_class = None
        self.schema = None  # Will be set in __set_name__

    def __set_name__(self, owner, name):
        """Called when the descriptor is assigned to a class"""
        self._owner_class = owner

        # Get the prefix from the owner class
        class_name = getattr(owner, 'name', '')
        tool_sep = getattr(owner, 'tool_sep', '')
        prefix = f"{class_name}{tool_sep}" if class_name else ""

        # Build the full tool name
        tool_name = f"{prefix}{self.func.__name__}"

        # Build the schemas with the prefixed name (EXACT SAME STRUCTURE)
        self.schema = self._build_schemas(tool_name)

    def _build_schemas(self, tool_name: str):
        """Build the OpenAI and Claude schemas - EXACT SAME STRUCTURE AS ORIGINAL"""
        if self.params is None:
            parameters = None
        else:
            properties: dict[str, dict[str, Any]] = copy.deepcopy(self.params)
            required = []

            for key in list(properties.keys()):
                if properties[key].get('required', False):
                    required.append(key)
                properties[key].pop('required', None)

            parameters = {
                'type': 'object',
                'properties': properties
            }

            if len(required) > 0:
                parameters['required'] = required

        openai_schema = {
            "type": "function",
            "function": {
                'name': tool_name,
                'description': self.description
            }
        }
        if parameters:
            openai_schema['function']['parameters'] = parameters

        claude_schema = {
            "name": tool_name,
            "description": self.description,
        }
        if parameters:
            claude_schema["input_schema"] = parameters

        # EXACT SAME STRUCTURE - just openai and claude keys
        return {
            "openai": openai_schema,
            "claude": claude_schema
        }

    def __get__(self, instance, owner):
        """Make it callable like a normal method"""
        if instance is None:
            return self
        return self.func.__get__(instance, owner)


def json_schema(description: str, params: Union[Dict[str, dict[str, Any]], None],
                block: Optional[str] = None, user_description: Optional[str] = None) -> Callable:
    """
    A decorator to attach an OpenAI compatible JSON schema to a function.
    Automatically prefixes the tool name with the parent class's name and tool_sep.
    """

    def decorator(func: Callable) -> JsonSchemaDescriptor:
        return JsonSchemaDescriptor(func, description, params, block, user_description)

    return decorator