import copy
from typing import Callable, Dict, Union, Any, Optional

from agent_c.toolsets.tool_decorator import ToolDescriptor


class JsonSchemaDescriptor(ToolDescriptor):
    """Descriptor that automatically prefixes tool name with class metadata"""

    def __init__(self, func: Callable, description: str, params: Union[Dict[str, dict[str, Any]], None],
                 block: Optional[str], user_description: Optional[str]):
        super().__init__(func=func, block=block, user_description=user_description)
        self.func = func
        self.description = description
        self.params = params

        if self.user_description is None:
            self.final_user_description = self.description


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


        return  {"openai": openai_schema,"claude": claude_schema}, self.user_description



def json_schema(description: str, params: Union[Dict[str, dict[str, Any]], None],
                block: Optional[str] = None, user_description: Optional[str] = None) -> Callable:
    """
    A decorator to attach an OpenAI compatible JSON schema to a function.
    Automatically prefixes the tool name with the parent class's name and tool_sep.
    """

    def decorator(func: Callable) -> JsonSchemaDescriptor:
        return JsonSchemaDescriptor(func, description, params, block, user_description)

    return decorator