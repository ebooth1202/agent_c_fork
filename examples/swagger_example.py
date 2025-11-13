from typing import List
from agent_c.tools.callable_rool import CallableTool,  CallableToolRegistry
from bravado.client import SwaggerClient

client = SwaggerClient.from_url(spec_url='https://petstore.swagger.io/v2/swagger.json',
                                config={'validate_responses': False} )
tools: List[CallableTool] = CallableToolRegistry.from_swagger(client, tool_name='petstore', user='global')
for tool in tools:
    print(f"Registered tool: {tool.name}")

