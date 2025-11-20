# Agent C Tool System

The Agent C framework provides a sophisticated tool system designed to make it easy to create professional, production-ready agent tools. At its core, a tool is simply a method that returns a value, but Agent C adds automatic schema generation, dependency management, instruction block integration, and multi-user support.

## Table of Contents

- [Core Architecture](#core-architecture)
- [Creating Tools](#creating-tools)
- [Tool Sources](#tool-sources)
- [Registries](#registries)
- [Dependencies](#dependencies)
- [Instruction Blocks](#instruction-blocks)
- [Progressive Disclosure](#progressive-disclosure)
- [Advanced Patterns](#advanced-patterns)
- [Best Practices](#best-practices)

## Core Architecture

The tool system has several key components:

### ToolDefinition

A `ToolDefinition` contains all metadata about a tool:

```python
class ToolDefinition:
    name: str                                  # Tool name (e.g., "workspace_read")
    func: Callable                             # The actual function to call
    schemas: Dict[str, Dict[str, Any]]         # JSON schemas for different vendors
    tool_source: Optional[Any]                 # The source class this tool belongs to
    block: Optional[str]                       # Instruction block path
    description: Optional[str]                 # Agent-facing description
    user_description: Optional[str]            # User-facing description
    provider: str                              # Tool provider name (default: "agent_c")
    requires_context: bool                     # Does func need InteractionContext?
    is_async: bool                             # Is func async?
    requires_tool_call_id: bool                # Does func need tool_call_id?
    dependencies: List[DependencySpec]         # Package dependencies
    multi_user: bool                           # Supports multi-user contexts
```

When you use the `@tool()` or `@agentc_tool()` decorators, they create a `ToolDefinition` automatically and register it in the `ToolDefRegistry`.

### CallableTool

A `CallableTool` is an executable instance of a tool:

```python
class CallableTool:
    definition: ToolDefinition   # The tool metadata
    instance: Optional[Any]      # The tool source instance (if any)
    
    async def __call__(self, tool_call_id: Optional[str] = None, 
                      context: Optional[Any] = None, **kwargs) -> ToolCallResult
```

`CallableTool` handles:
- Calling both async and sync functions
- Injecting `context` and `tool_call_id` parameters when needed
- Returning standardized `ToolCallResult` objects
- Exception handling

### ToolSource

A `ToolSource` groups related tools together:

```python
class ToolSource(AbstractToolSource):
    name: str                           # Source name (auto-generated from class name)
    provider: str = "agent_c"           # Provider identifier
    agent_instructions: Optional[str]   # Instructions for the agent
    user_instructions: Optional[str]    # Instructions for the user
    dependencies: List[DependencySpec]  # Source-level dependencies
    
    @property
    def tool_defs(self) -> List[ToolDefinition]:
        """Returns all tool definitions from this source"""
```

### Toolset

`Toolset` extends `ToolSource` with helper methods for common patterns:

```python
class Toolset(ToolSource):
    def get_dependency(self, tool_source_name: str, 
                      context: InteractionContext) -> Optional[ToolSource]
    
    def get_dependency_as(self, tool_source_name: str, 
                         expected_type: Type[T], 
                         context: InteractionContext) -> Optional[T]
    
    def _count_tokens(self, text: str, context: InteractionContext) -> int
    
    def _serialize(self, data: Any) -> str
```

## Creating Tools

### Simple Tools with @tool()

The `@tool()` decorator creates standalone tools:

```python
from agent_c.tools import tool

@tool()
def calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate the distance between two geographic coordinates.
    
    Args:
        lat1: Latitude of first point
        lon1: Longitude of first point
        lat2: Latitude of second point
        lon2: Longitude of second point
    """
    from math import radians, sin, cos, sqrt, atan2
    
    R = 6371  # Earth's radius in kilometers
    
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    
    a = sin(dlat/2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1-a))
    
    return R * c
```

The decorator:
- Extracts the description from the docstring
- Parses parameter descriptions from the `Args:` section
- Converts Python type hints to JSON schema types
- Generates schemas for both OpenAI and Claude formats
- Detects if the method is async
- Registers the tool automatically

### Grouped Tools with @agentc_tool()

The `@agentc_tool()` decorator is for tools within a `ToolSource`:

```python
from agent_c.tools import Toolset, agentc_tool
from agent_c.agent_runtimes.models.interaction_context import InteractionContext

class WeatherTools(Toolset):
    """Tools for retrieving weather information."""
    
    @agentc_tool()
    async def get_current_weather(self, location: str, context: InteractionContext) -> str:
        """
        Get the current weather for a location.
        
        Args:
            location: City name or coordinates
        """
        # Implementation here
        return f"Weather data for {location}"
    
    @agentc_tool()
    async def get_forecast(self, location: str, days: int = 3, 
                          context: InteractionContext) -> str:
        """
        Get weather forecast for upcoming days.
        
        Args:
            location: City name or coordinates
            days: Number of days to forecast (1-10)
        """
        # Implementation here
        return f"{days}-day forecast for {location}"
```

Key differences:
- `@agentc_tool()` automatically prefixes tools with the source name: `weather_get_current_weather`
- The `context` parameter is automatically filtered from the schema (not shown to the agent)
- Tools share the source's configuration and dependencies

### Type Hints and Schema Generation

The decorators convert Python types to JSON schema:

```python
@tool()
def example_tool(
    name: str,                      # {"type": "string"}
    age: int,                       # {"type": "integer"}
    score: float,                   # {"type": "number"}
    active: bool,                   # {"type": "boolean"}
    tags: List[str],                # {"type": "array", "items": {"type": "string"}}
    metadata: Dict[str, Any],       # {"type": "object"}
    optional: Optional[str] = None  # {"type": "string"} (not required)
) -> str:
    """Tool with various parameter types."""
    pass
```

### Docstring Formats

Multiple docstring styles are supported:

**Google Style** (recommended):
```python
def my_tool(city: str, days: int) -> str:
    """
    Get weather forecast.
    
    Args:
        city: The city name
        days: Number of days to forecast
    """
```

**Sphinx Style**:
```python
def my_tool(city: str, days: int) -> str:
    """
    Get weather forecast.
    
    :param city: The city name
    :param days: Number of days to forecast
    """
```

**NumPy Style**:
```python
def my_tool(city: str, days: int) -> str:
    """
    Get weather forecast.
    
    Parameters
    ----------
    city : str
        The city name
    days : int
        Number of days to forecast
    """
```

### Special Parameters

Certain parameter names have special meaning:

**`context: InteractionContext`**: Automatically injected, not included in schema
```python
@tool()
async def my_tool(query: str, context: InteractionContext) -> str:
    """
    Tool that needs access to the interaction context.
    
    Args:
        query: The search query
    """
    # Use context.chat_user, context.chat_session, etc.
    return f"Results for {query}"
```

**`tool_call_id: str`**: Automatically injected when the tool is called
```python
@tool()
async def long_running_task(task_id: str, tool_call_id: str) -> str:
    """
    A task that needs to track its call ID.
    
    Args:
        task_id: The task identifier
    """
    # Use tool_call_id for tracking
    return f"Task {task_id} (call {tool_call_id})"
```

## Tool Sources

### Naming and Registration

Tool sources are automatically registered when defined:

```python
class MyAwesomeTools(Toolset):
    """My collection of awesome tools."""
    pass

# Automatically registered as "my_awesome"
# (removes common suffixes: "tools", "toolset", "source", "tool")
```

You can override the name:

```python
class MyAwesomeTools(Toolset):
    tool_class_name = "awesome_utils"  # Will be registered as "awesome_utils"
```

### Provider System

Tools can be organized by provider:

```python
class CustomAPITools(Toolset):
    provider = "custom_api"  # Groups tools by provider
    
    @agentc_tool()
    def call_api(self, endpoint: str) -> str:
        """Call the custom API."""
        pass
```

### Instruction Blocks

Tool sources can specify instruction blocks for the agent:

```python
class GitTools(Toolset):
    # Block will be looked up at: blocks/tools/agent_c/git/agent_instructions.md
    agent_instructions = "blocks/tools/agent_c/git/agent_instructions"
    
    # Or provide directly:
    agent_instructions = """
    # Git Tools Usage
    
    When using git tools:
    - Always check status before committing
    - Use descriptive commit messages
    """
```

See the [Advanced Prompt Rendering Guide](../prompt_rendering/advanced_rendering_guide.md) for details on instruction blocks.

### Custom Render Variables

Tool sources can provide variables for template rendering:

```python
class GitHubTools(Toolset):
    def populate_render_variables(self, context: InteractionContext, 
                                  data: Dict[str, Any]):
        """Add custom variables for templates."""
        data["github_api_available"] = self._has_api_token(context)
        data["github_user"] = self._get_username(context)
        data["github_rate_limit"] = self._check_rate_limit()
```

These variables become available in instruction blocks:

```markdown
# GitHub Tools

API Status: {{ github_api_available }}
Authenticated as: {{ github_user }}
Rate limit: {{ github_rate_limit }} requests remaining
```

### Context Helpers

Tool sources can extend the rendering context with helper methods:

```python
from types import MethodType

class WorkspaceTools(Toolset):
    def extend_context(self, context: InteractionContext) -> None:
        """Add helper methods to the rendering context."""
        ns = context.get_or_create_namespace("workspace_tool")
        
        def render_workspace_info(self, name: Optional[str]) -> str:
            workspace = context.chat_user.workspaces.get(name)
            if workspace:
                return f"**{workspace.name}**: {workspace.description}"
            return "Workspace not found"
        
        ns.render_workspace_info = MethodType(render_workspace_info, context)
```

Use in templates:

```jinja
Current workspace: {% context.workspace_tool.render_workspace_info(context.chat_session.active_workspace.name) %}
```

## Registries

The tool system uses several registries:

### ToolDefRegistry

Tracks all tool definitions globally:

```python
from agent_c.util.registries.tool_defs import ToolDefRegistry

# Get a tool definition
tool_def = ToolDefRegistry.get("workspace_read")

# Get all tools from a source
source_tools = ToolDefRegistry.get_for_source("workspace")

# List all tool names
all_tools = ToolDefRegistry.tool_names()
```

### ToolSourceRegistry

Tracks all tool source classes:

```python
from agent_c.util.registries.tool_source import ToolSourceRegistry

# Get a tool source class
source_class = ToolSourceRegistry.get("workspace")

# List all sources
all_sources = ToolSourceRegistry.list_names()
```

### CallableToolRegistry

Tracks instantiated tools per user:

```python
from agent_c.util.registries.callable_tool import CallableToolRegistry

# Get or instantiate a tool for a user
callable_tool = CallableToolRegistry.get_or_instantiate("workspace_read", user)

# Get all tools from a source for a user
source_tools = CallableToolRegistry.get_or_instantiate_for_source("workspace", user)

# Instantiate a tool source
instance = CallableToolRegistry.instantiate_source("workspace", user)
```

The registry is user-aware, allowing different users to have separate tool instances with different configurations.

## Dependencies

Tools can declare dependencies using `DependencySpec`:

```python
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec

class HTTPTools(Toolset):
    dependencies = [
        DependencySpec(package="httpx", spec=">=0.27,<1"),
        DependencySpec(package="selectolax", import_name="selectolax"),
    ]
    
    @agentc_tool()
    async def fetch_url(self, url: str, context: InteractionContext) -> str:
        """Fetch content from a URL."""
        try:
            import httpx
        except ImportError:
            await context.send_tool_error(
                self.name, 
                "The httpx package must be installed to use this tool"
            )
            return "Error: Missing httpx dependency"
        
        async with httpx.AsyncClient() as client:
            response = await client.get(url)
            return response.text
```

### Dependency Best Practices

1. **Use "just in time" imports**: Import only when the tool is called
2. **Wrap imports in try/except**: Handle missing dependencies gracefully
3. **Report missing dependencies**: Use `context.send_tool_error()` to inform the user
4. **Use type hints with quotes**: For external types you're not instantiating

```python
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from external_package import ExternalClass

class MyTools(Toolset):
    @agentc_tool()
    def use_external(self, client: 'ExternalClass', context: InteractionContext) -> str:
        """Tool that accepts an external type."""
        try:
            import external_package
        except ImportError:
            return "Error: external_package not installed"
        
        # Use the client
        return client.do_something()
```

## Instruction Blocks

Tools integrate with the prompt rendering system through instruction blocks. See the [Advanced Prompt Rendering Guide](../prompt_rendering/advanced_rendering_guide.md) for complete details.

### Default Block Paths

If not specified, instruction blocks follow this pattern:

**For ToolSources:**
```
blocks/tools/{provider}/{tool_source_name}/agent_instructions
blocks/tools/{provider}/{tool_source_name}/user_instructions
```

**For individual tools:**
```
blocks/tools/{provider}/{tool_source_name}/{tool_name}_agent_instructions
```

Example for `WeatherTools` with provider `"openweather"`:
- Source instructions: `blocks/tools/openweather/weather/agent_instructions.md`
- Tool instructions: `blocks/tools/openweather/weather/get_current_agent_instructions.md`

### Custom Block Paths

Override the defaults:

```python
class WeatherTools(Toolset):
    provider = "openweather"
    agent_instructions = "blocks/weather/detailed_guide"
    
    @agentc_tool(block="blocks/weather/current_weather_tips")
    def get_current_weather(self, location: str) -> str:
        """Get current weather."""
        pass
```

### Block Templates

Blocks support the full template syntax:

**`blocks/tools/workspace/usage.md`:**
```markdown
# Workspace Tools

You have access to {{ len(context.chat_user.workspace_list) }} workspaces:

{% for ws in context.chat_user.workspace_list %}
- **{{ ws.name }}**: {{ ws.description }}
{% endfor %}

{{ blocks/tools/workspace/path_syntax }}

{% context.when_block(len(context.chat_user.workspace_list) > 1, "blocks/tools/workspace/multi_workspace_tips") %}
```

## Progressive Disclosure

Progressive disclosure prevents duplicate instructions in prompts. The `PromptBuilder` tracks which blocks have been used:

1. **Main Prompt Renders**: Agent instructions render first, all blocks are marked as "used"
2. **Tool Instructions Render**: Each tool's instructions render next
3. **Automatic Deduplication**: Blocks already used in main prompt are skipped

### Example: Avoiding Duplication

**Main Agent Template:**
```jinja
You are a coding assistant.

{{ blocks/coding/python_style }}
{{ blocks/coding/quality_standards }}
```

**Python Linter Tool:**
```python
class PythonLinterTools(Toolset):
    agent_instructions = "blocks/tools/linting/python_instructions"
```

**`blocks/tools/linting/python_instructions.md`:**
```markdown
# Python Linting Instructions

{{ blocks/coding/python_style }}

When linting:
- Fix errors before warnings
- Run tests after fixes
```

**Result**: The `blocks/coding/python_style` block appears only once (in the main prompt), even though the linter tool references it.

### Skip Blocks

Use `{{ skip/blocks/path }}` to prevent a block from rendering without including it:

**Main Template:**
```jinja
# Workspace Guidelines (written directly)
- Always use UNC paths: //workspace/path
- Check if paths exist before operations

{{ skip/blocks/tools/workspace/path_guidelines }}
```

**Tool Instructions:**
```markdown
{{ blocks/tools/workspace/path_guidelines }}  <!-- Won't render, already "used" -->
{{ blocks/tools/workspace/examples }}          <!-- Will render -->
```

This allows you to include content directly in the main prompt while preventing tools from duplicating it.

## Advanced Patterns

### Wrapping External Code

Any Python function can become a tool:

```python
from some_package import WeatherClient

# Wrap an existing function
weather_client = WeatherClient(api_key="...")
get_weather = tool()(weather_client.get_current_conditions)

# Agents now have the tool available
```

### Tool Providers

For tools requiring complex initialization:

```python
from agent_c.tools.provider import ToolProvider

class CustomToolProvider(ToolProvider):
    def instantiate_source_for_user(self, user: ChatUser, 
                                   source_class: Type[ToolSource]) -> ToolSource:
        """Create a tool source instance with custom initialization."""
        api_key = user.get_env("CUSTOM_API_KEY")
        return source_class(api_key=api_key, user_id=user.user_id)
```

Register the provider:

```python
user.tool_providers["custom"] = CustomToolProvider()
```

Use in tools:

```python
class CustomAPITools(Toolset):
    provider = "custom"  # Will use CustomToolProvider
    
    def __init__(self, api_key: str, user_id: str):
        super().__init__()
        self.api_key = api_key
        self.user_id = user_id
```

### Multi-User Tools

Tools support per-user instances:

```python
class UserSpecificTools(Toolset):
    multi_user = True  # Each user gets their own instance
    
    def __init__(self, user_id: str):
        super().__init__()
        self.cache = {}  # Per-user cache
    
    @agentc_tool()
    def store_data(self, key: str, value: str, context: InteractionContext) -> str:
        """Store data for this user."""
        self.cache[key] = value
        return f"Stored {key}"
```

### Tool Collections

The `ToolCollection` manages active tools for a session:

```python
from agent_c.tools.collection import ToolCollection

# Create a collection
collection = ToolCollection(
    tool_source_list=["workspace", "git"],
    tool_name_list=["calculate_distance"],
    user=chat_user,
    tool_filter_fn=lambda name: not name.startswith("admin_")
)

# Refresh tools (instantiate sources, load tools)
collection.refresh_tools()

# Access tools
for tool in collection.tool_list:
    print(tool.name)

# Get schemas for a vendor
schemas = collection.tool_schemas("openai")

# Dynamically add/remove tools
collection.equip_tool_source("http_tools")
collection.remove_tool("dangerous_tool")
```

### Caching and State

Tools should use the context for caching:

```python
class DataTools(Toolset):
    @agentc_tool()
    async def fetch_data(self, query: str, context: InteractionContext) -> str:
        """Fetch data with caching."""
        # User-specific in-memory cache (session lifetime)
        cache = context.chat_user.tool_memcache(self.name)
        
        if query in cache:
            return cache[query]
        
        # Fetch data
        result = await self._fetch_from_api(query)
        
        # Cache it
        cache[query] = result
        return result
```

For persistent configuration:

```python
@agentc_tool()
def set_preference(self, key: str, value: str, context: InteractionContext) -> str:
    """Set a user preference."""
    # Persistent per-user config (saved with user)
    config = context.chat_user.tool_config(self.name)
    config[key] = value
    context.chat_user.touch()  # Mark for saving
    return f"Set {key} = {value}"
```

### From Swagger/OpenAPI

Generate tools from a Swagger spec:

```python
from bravado.client import SwaggerClient
from agent_c.util.registries.callable_tool import CallableToolRegistry

# Load Swagger client
swagger_client = SwaggerClient.from_url(
    "https://api.example.com/swagger.json"
)

# Auto-generate tools
tools = CallableToolRegistry.from_swagger(
    swagger_client,
    tool_name="example_api",
    user=chat_user
)

# All API operations are now available as tools
```

### From WSDL (SOAP)

Generate tools from a WSDL:

```python
from zeep import Client
from agent_c.util.registries.callable_tool import CallableToolRegistry

# Load WSDL
wsdl_client = Client("https://example.com/service?wsdl")

# Auto-generate tools
tools = CallableToolRegistry.from_wsdl(
    wsdl_client,
    service_name="MyService",
    port_name="MyPort",
    tool_name="soap_api"
)

# All SOAP operations are now available as tools
```

## Best Practices

### 1. Use Type Hints

Type hints are essential for schema generation:

```python
# Good
@tool()
def my_tool(city: str, days: int = 3) -> str:
    pass

# Bad - loses type information
@tool()
def my_tool(city, days=3):
    pass
```

### 2. Write Clear Docstrings

The docstring becomes the agent's guide:

```python
@tool()
def search(self, query: str, limit: int = 10) -> str:
    """
    Search for items matching the query.
    
    Use this when the user asks to find or search for something.
    Results are ranked by relevance.
    
    Args:
        query: The search term or phrase to look for
        limit: Maximum number of results to return (1-100)
    """
```

### 3. Handle Errors Gracefully

Return error messages as strings:

```python
@agentc_tool()
async def get_data(self, id: str, context: InteractionContext) -> str:
    try:
        data = await self._fetch_data(id)
        return self._serialize(data)
    except NotFoundError:
        return f"No data found for ID: {id}"
    except APIError as e:
        await context.send_tool_error(self.name, str(e))
        return f"API error: {str(e)}"
```

### 4. Use Appropriate Caching

- **User memcache**: Session-specific data (cleared when session ends)
- **User tool_config**: Persistent user configuration
- **Tool cache**: Server-wide disk cache (use with user_id prefix)

### 5. Make Tools Atomic

Each tool should do one thing well:

```python
# Good - atomic operations
@agentc_tool()
def search_repos(self, query: str) -> str:
    """Search GitHub repositories."""
    pass

@agentc_tool()
def get_repo_details(self, owner: str, repo: str) -> str:
    """Get detailed information about a repository."""
    pass

# Bad - too much in one tool
@agentc_tool()
def handle_github(self, action: str, **kwargs) -> str:
    """Do various GitHub things."""
    pass
```

### 6. Don't Serialize Responses

The tool system automatically converts responses to strings:

```python
# Good - return structured data
@tool()
def get_user_info(self, user_id: str) -> dict:
    return {"id": user_id, "name": "Alice", "email": "alice@example.com"}

# Bad - manual serialization
@tool()
def get_user_info(self, user_id: str) -> str:
    import json
    data = {"id": user_id, "name": "Alice"}
    return json.dumps(data)  # Unnecessary!
```

The tool call system uses this logic:

```python
def as_tool_result(v: Any) -> str:
    if isinstance(v, str):
        return v
    elif isinstance(v, BaseModel):
        return as_tool_result(v.model_dump(mode='json'))
    elif isinstance(v, (dict, list, set)):
        return get_default_serializer().serialize(v)
    else:
        return str(v)
```

### 7. Leverage Progressive Disclosure

Put common instructions in the main prompt, let tools add specifics:

```python
class CodeAnalysisTools(Toolset):
    # References blocks already in main prompt
    agent_instructions = """
    {{ blocks/tools/analysis/specific_tips }}
    
    # Common guidelines already covered in main prompt:
    {{ skip/blocks/coding/general_guidelines }}
    {{ skip/blocks/coding/quality_standards }}
    """
```

### 8. Document Dependencies

Be explicit about what packages are needed:

```python
class ImageTools(Toolset):
    dependencies = [
        DependencySpec(package="pillow", import_name="PIL", spec=">=10.0"),
        DependencySpec(package="numpy", spec=">=1.20,<2"),
    ]
```

### 9. Test Tool Schemas

Verify your tools generate correct schemas:

```python
from agent_c.util.registries.tool_defs import ToolDefRegistry

# Get the tool definition
tool_def = ToolDefRegistry.get("my_tool")

# Check the schema
print(tool_def.schemas["openai"])
print(tool_def.schemas["claude"])

# Test as markdown
print(f"{tool_def:md}")
```

### 10. Use Instruction Blocks Wisely

Separate concerns:

- **Agent instructions**: How/when to use the tool
- **User instructions**: What the tool does for them
- **Tool-specific blocks**: Detailed guidance per tool

```python
class DatabaseTools(Toolset):
    # General source instructions
    agent_instructions = "blocks/tools/database/agent_instructions"
    user_instructions = "blocks/tools/database/user_instructions"
    
    # Specific tool instructions
    @agentc_tool(block="blocks/tools/database/query_tips")
    def query(self, sql: str) -> str:
        """Execute a SQL query."""
        pass
```

## Summary

The Agent C tool system provides:

- **Automatic schema generation** from type hints and docstrings
- **Multi-user support** with per-user instances and caching
- **Dependency management** with graceful degradation
- **Instruction block integration** with progressive disclosure
- **Registry system** for organized tool management
- **Advanced patterns** for wrapping external code

By following these patterns and best practices, you can create professional, maintainable tools that integrate seamlessly with the Agent C framework.

## See Also

- [Advanced Prompt Rendering Guide](../prompt_rendering/advanced_rendering_guide.md) - Template system and instruction blocks
- [State Machines Documentation](../prompt_rendering/state_machines.md) - Dynamic behavior control
- [Workspace Tools](../../tools/src/agent_c_tools/tools/workspace/README.md) - Reference implementation example
