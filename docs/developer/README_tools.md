# Agent C Tool System Developer Guide

The Agent C framework provides a sophisticated tool system that makes it easy to create professional, production-ready agent tools. At its core, a tool is a Python method that agents can call, but Agent C adds automatic schema generation, multi-user support, dependency management, and intelligent instruction block integration.

## Table of Contents

- [Core Concepts](#core-concepts)
- [Architecture Overview](#architecture-overview)
- [Creating Tools](#creating-tools)
- [Tool Sources](#tool-sources)
- [Instruction Blocks](#instruction-blocks)
- [The InteractionContext](#the-interactioncontext)
- [Dependencies](#dependencies)
- [Registries & Lifecycle](#registries--lifecycle)
- [Advanced Patterns](#advanced-patterns)
- [Best Practices](#best-practices)

## Core Concepts

### What is a Tool?

A tool is a Python function or method that an agent can call to perform an action or retrieve information. Agent C automatically:

- **Generates JSON schemas** from type hints and docstrings
- **Handles async/sync execution** transparently
- **Injects context** when tools need session/user information
- **Manages multi-user instances** with separate configurations per user
- **Integrates instruction blocks** into prompts

### Tool System Layers

The tool system has three conceptual layers:

1. **Definition Layer**: Metadata about what a tool is (`ToolDefinition`)
2. **Registration Layer**: Global catalogs of available tools and sources (registries)
3. **Execution Layer**: User-specific callable instances (`CallableTool`)

## Architecture Overview

### The Three Registries

Agent C uses three registries to manage tools:

#### ToolDefRegistry (Global)

**Location**: `//core/src/agent_c/util/registries/tool_defs.py`

Stores metadata about all tool definitions in the system.

```python
from agent_c.util.registries.tool_defs import ToolDefRegistry

# Get a tool definition by name
tool_def = ToolDefRegistry.get("workspace_read")

# Get all tools from a source
source_tools = ToolDefRegistry.get_for_source("workspace")

# List all registered tool names
all_names = ToolDefRegistry.tool_names()
```

#### ToolSourceRegistry (Global)

**Location**: `//core/src/agent_c/util/registries/tool_source.py`

Stores **classes** (not instances) of tool sources.

```python
from agent_c.util.registries.tool_source import ToolSourceRegistry

# Get a tool source class
WorkspaceToolsClass = ToolSourceRegistry.get("workspace")

# List all source names
all_sources = ToolSourceRegistry.list_names()
```

#### CallableToolRegistry (Per-User)

**Location**: `//core/src/agent_c/util/registries/callable_tool.py`

Stores **executable instances** of tools, organized by user. This is where tools are actually instantiated and called.

```python
from agent_c.util.registries.callable_tool import CallableToolRegistry

# Get or create a callable tool for a user
tool = CallableToolRegistry.get_or_instantiate("workspace_read", chat_user)

# Instantiate all tools from a source for a user
source_tools = CallableToolRegistry.get_or_instantiate_for_source("workspace", chat_user)

# Call the tool
result = await tool(context=interaction_context, path="//workspace/file.txt")
```

**Why per-user?** Different users may have:

- Different API keys and credentials
- Different configurations
- Different cached data
- Different workspace access

Tools can set the class property `multi_user` to indicate that they either store no internal state / caching or that they employ the multi-user support in the framework, in that case they are instantiated under the `global` user and shared.

### Key Classes

#### ToolDefinition

**Location**: `//core/src/agent_c/tools/tool_definition.py`

Contains all metadata about a tool:

```python
class ToolDefinition(AbstractToolDefinition):
    name: str                                  # Tool name (e.g., "workspace_read")
    func: Callable                             # The actual function
    schemas: Dict[str, Dict[str, Any]]         # JSON schemas (OpenAI, Claude, etc.)
    tool_source: Optional[Any]                 # Parent ToolSource class
    block: Optional[str]                       # Instruction block path
    description: Optional[str]                 # Agent-facing description
    user_description: Optional[str]            # User-facing description
    provider: str                              # Provider name (default: "agent_c")
    requires_context: bool                     # Needs InteractionContext parameter?
    is_async: bool                             # Is the function async?
    requires_tool_call_id: bool                # Needs tool_call_id parameter?
    dependencies: List[DependencySpec]         # Package dependencies
    multi_user: bool                           # Supports multi-user contexts?
```

You can create ToolDefinitions directly, but usually you'll use decorators which create `ToolDescriptor` instances.

#### ToolDescriptor

**Location**: `//core/src/agent_c/tools/tool_descriptor.py`

A subclass of `ToolDefinition` that **automatically generates schemas** from function signatures and docstrings:

```python
class ToolDescriptor(ToolDefinition):
    """
    Descriptor that automatically generates and prefixes tool schemas.

    This is what @tool() and @agentc_tool() decorators create.
    """
```

The descriptor:

- Parses docstrings (Google, Sphinx, NumPy styles)
- Converts Python type hints to JSON schema types
- Implements the descriptor protocol for class attributes
- Handles tool name prefixing automatically

#### CallableTool

**Location**: `//core/src/agent_c/tools/callable_rool.py`

An executable wrapper around a ToolDefinition:

```python
class CallableTool:
    definition: ToolDefinition      # Tool metadata
    instance: Optional[Any]         # Tool source instance (if from a class)

    async def __call__(self, tool_call_id=None, context=None, **kwargs) -> ToolCallResult
    def call_sync(self, **kwargs) -> ToolCallResult
    def call_as_task(self, **kwargs) -> asyncio.Task
```

CallableTool handles:

- Async/sync execution automatically
- Injecting `context` and `tool_call_id` parameters
- Exception handling
- Returning standardized `ToolCallResult` objects

#### ToolSource

**Location**: `//core/src/agent_c/tools/tool_source.py`

Groups related tools together:

```python
class ToolSource(AbstractToolSource):
    name: str                                  # Auto-generated from class name
    provider: str = "agent_c"                  # Provider identifier
    dependencies: List[DependencySpec] = []    # Source-level dependencies
    agent_instructions: Optional[str] = None   # Block path for agent
    user_instructions: Optional[str] = None    # Block path for users
    prefix_tool_names: bool = True             # Prefix tools with source name?
    tool_sep: str = "_"                        # Separator for prefixes

    @property
    def tool_defs(self) -> List[ToolDefinition]:
        """Returns all ToolDefinition attributes from this class"""
```

Tool sources automatically:

- Register themselves when defined (via `__init_subclass__`)
- Discover tool methods via introspection
- Provide default instruction block paths
- Support custom render variables

#### Toolset

**Location**: `//core/src/agent_c/tools/tool_set.py`

Extends `ToolSource` with convenience methods:

```python
class Toolset(ToolSource):
    """Common base class with helper methods for tool development"""

    def get_dependency(self, tool_source_name: str, 
                      context: InteractionContext) -> Optional[ToolSource]

    def get_dependency_as(self, tool_source_name: str, 
                         expected_type: Type[T], 
                         context: InteractionContext) -> Optional[T]

    def _count_tokens(self, text: str, context: InteractionContext) -> int

    def _serialize(self, data: Any) -> str
```

Tools built for Agent C should extend `Toolset` rather than `ToolSource`.

## Creating Tools

### Using @tool() for Standalone Tools

The `@tool()` decorator creates standalone tools not associated with a source:

```python
from agent_c.tools import tool

@tool()
def calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate the distance between two geographic coordinates in kilometers.

    Args:
        lat1: Latitude of the first point
        lon1: Longitude of the first point
        lat2: Latitude of the second point
        lon2: Longitude of the second point
    """
    from math import radians, sin, cos, sqrt, atan2

    R = 6371  # Earth's radius in kilometers

    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)

    a = sin(dlat/2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1-a))

    return R * c
```

The decorator automatically:

- Extracts description from the docstring
- Parses parameter descriptions from `Args:` section
- Converts type hints to JSON schema
- Registers the tool in `ToolDefRegistry`
- Tool name will be `calculate_distance` (not prefixed)

### Using @agentc_tool() for Tool Sources

The `@agentc_tool()` decorator is for tools within a `ToolSource`:

```python
from agent_c.tools import Toolset, agentc_tool
from agent_c.agent_runtimes.models.interaction_context import InteractionContext

class WeatherTools(Toolset):
    """Tools for retrieving weather information."""

    @agentc_tool()
    async def get_current(self, location: str, context: InteractionContext) -> str:
        """
        Get current weather conditions for a location.

        Args:
            location: City name or GPS coordinates
        """
        # Implementation here
        api_key = context.chat_user.get_env("WEATHER_API_KEY")
        data = await self._fetch_weather(location, api_key)
        return self._serialize(data)

    @agentc_tool()
    async def get_forecast(self, location: str, days: int = 3, 
                          context: InteractionContext) -> str:
        """
        Get weather forecast for upcoming days.

        Args:
            location: City name or GPS coordinates
            days: Number of days to forecast (1-10)
        """
        api_key = context.chat_user.get_env("WEATHER_API_KEY")
        data = await self._fetch_forecast(location, days, api_key)
        return self._serialize(data)
```

**Key differences from @tool():**

- Tool names are prefixed: `weather_get_current`, `weather_get_forecast`
- Tools share the source's configuration and dependencies
- Registration happens when the class is defined

### Type Hints and Schema Generation

The decorators support comprehensive type mapping:

```python
from typing import Optional, List, Dict, Any

@tool()
def example_types(
    name: str,                      # → {"type": "string"}
    age: int,                       # → {"type": "integer"}
    score: float,                   # → {"type": "number"}
    active: bool,                   # → {"type": "boolean"}
    tags: List[str],                # → {"type": "array", "items": {"type": "string"}}
    metadata: Dict[str, Any],       # → {"type": "object"}
    optional: Optional[str] = None, # → {"type": "string"} (not required)
    with_default: int = 5           # → {"type": "integer"} (not required)
) -> str:
    """
    Example showing type conversions.

    Args:
        name: User's name
        age: User's age in years
        score: Performance score (0.0-100.0)
        active: Whether the user is active
        tags: List of category tags
        metadata: Additional metadata dictionary
        optional: Optional description text
        with_default: Configuration value
    """
    pass
```

**Parameters without defaults** are marked as `required` in the schema.

### Docstring Formats

Multiple styles are supported:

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

#### context: InteractionContext

Automatically injected, never shown in schema:

```python
@tool()
async def search_data(query: str, context: InteractionContext) -> str:
    """
    Search the database.

    Args:
        query: Search query string
    """
    # Access user, session, etc.
    user_id = context.chat_user.user_id
    session_id = context.chat_session.session_id

    # Use context helpers
    await context.render_media_markdown("# Results\n...")

    results = await self._search(query, user_id)
    return self._serialize(results)
```

The schema will only show `query` - `context` is hidden from the agent.

#### tool_call_id: str

Automatically injected when present:

```python
@tool()
async def long_task(task_name: str, tool_call_id: str, 
                    context: InteractionContext) -> str:
    """
    Start a long-running background task.

    Args:
        task_name: Name of the task to run
    """
    # Use tool_call_id for tracking
    context.chat_user.tool_memcache(self.name)[tool_call_id] = {
        "started_at": time.time(),
        "task_name": task_name
    }

    return f"Task {task_name} started (call ID: {tool_call_id})"
```

Like `context`, this parameter is hidden from schemas.

## Tool Sources

### Automatic Registration

Tool sources register themselves when defined:

```python
class MyAwesomeTools(Toolset):
    """A collection of awesome tools."""
    pass

# Automatically registered as "my_awesome"
# Suffixes removed: "tools", "toolset", "source", "tool"
```

Name normalization:

- `MyAwesomeTools` → `my_awesome`
- `GitHubToolset` → `git_hub`
- `HTTPTools` → `http`

### Overriding the Name

```python
class MyAwesomeTools(Toolset):
    tool_class_name = "awesome_utils"
```

Now registered as `awesome_utils`.

### Provider System

Tools can be organized by provider:

```python
class OpenWeatherTools(Toolset):
    provider = "openweather"  # Groups tools by provider

    @agentc_tool()
    async def get_weather(self, location: str, context: InteractionContext) -> str:
        """Get weather from OpenWeather API."""
        api_key = context.chat_user.get_env("OPENWEATHER_API_KEY")
        # ...
```

Default blocks will be at:

```
blocks/tools/openweather/open_weather/agent_instructions.md
```

### Custom Instruction Blocks

Override the default paths:

```python
class GitTools(Toolset):
    # Custom paths
    agent_instructions = "blocks/git/complete_guide"
    user_instructions = "blocks/git/user_help"
```

Or provide inline:

```python
class SimpleTools(Toolset):
    agent_instructions = """
    # Simple Tools Usage

    Use these tools for basic operations.
    Always validate input before processing.
    """
```

### Custom Render Variables

Provide data for template expressions in instruction blocks:

```python
class GitHubTools(Toolset):
    def populate_render_variables(self, context: InteractionContext, 
                                  data: Dict[str, Any]):
        """Add custom variables for instruction block templates."""
        api_key = context.chat_user.get_env("GITHUB_API_KEY")

        data["github_authenticated"] = api_key is not None
        data["github_user"] = self._get_username(context) if api_key else None
        data["github_rate_limit"] = self._check_rate_limit(api_key)
```

Use in instruction blocks:

```markdown
# GitHub Tools

{% context.iff(github_authenticated, "✓ Authenticated", "⚠ Not authenticated") %}

{~ when(github_user, f"Logged in as: **{{{{ github_user }}}}**" %}

Rate limit: {{ github_rate_limit }} requests remaining
```

### Context Helpers

Add helper methods to the rendering context:

```python
from types import MethodType

class WorkspaceTools(Toolset):
    def extend_context(self, context: InteractionContext) -> None:
        """Add helper methods to the prompt rendering context."""
        # Create a namespace for our helpers
        ns = context.get_or_create_namespace("workspace_tool")

        def render_workspace_info(ctx, name: Optional[str] = None) -> str:
            """Render information about a workspace."""
            if name is None:
                name = context.chat_session.active_workspace.name

            workspace = context.chat_user.workspaces.get(name)
            if workspace:
                return f"**{workspace.name}**: {workspace.description} ({workspace.path})"
            return f"Workspace '{name}' not found"

        # Bind to context
        ns.render_workspace_info = MethodType(render_workspace_info, context)
```

Use in templates:

```
Current: {{ context.workspace_tool.render_workspace_info() }}
Specific: {{ context.workspace_tool.render_workspace_info("uploads") }}
```

## Instruction Blocks

Instruction blocks integrate tools with the prompt rendering system, providing dynamic, context-aware instructions to agents. Blocks support the full template system including `{% if %}` conditionals, `{% for %}` loops, variable expressions, and block references.

See [Advanced Prompt Rendering Guide](../prompt_rendering/advanced_rendering_guide.md) for complete details on template syntax and advanced patterns.

### What Are Blocks?

Blocks are reusable instruction fragments stored as files:

**System Blocks**: `//project/agent_c_config/blocks/`  
**Workspace Blocks**: `//[workspace]/.agent_c/blocks/`

Blocks can be:

- **Markdown files** (`.md`) - Text instructions
- **YAML files** (`.yaml`) - Structured data

### Default Block Paths

If not specified, blocks follow this pattern:

**For ToolSources:**

```
blocks/tools/{provider}/{tool_source_name}/agent_instructions
blocks/tools/{provider}/{tool_source_name}/user_instructions
```

**For individual tools:**

```
blocks/tools/{provider}/{tool_source_name}/{tool_name}_agent_instructions
```

**Example** for `WeatherTools` with provider `openweather`:

- Source: `blocks/tools/openweather/weather/agent_instructions.md`
- Tool: `blocks/tools/openweather/weather/get_current_agent_instructions.md`

### Referencing Blocks

Blocks are included using template expressions:

```
{{ blocks/core/base_instructions }}
{{ blocks/tools/workspace/guidelines }}
```

### Block Templates

Blocks support full template expressions including `{% if %}` conditionals and `{% for %}` loops:

**`blocks/tools/workspace/info.md`:**

```markdown
# Workspace Tools

Available workspaces for {{ context.chat_user.user_name }}:

{% for workspace in context.chat_user.workspace_list %}
  * **{{ workspace.name }}**: {{ workspace.description }}
  {% if loop.last %}({{ loop.length }} total){% endif %}
{% endfor %}

{{ blocks/tools/workspace/usage_examples }}
```

**Conditional blocks:**

```markdown
# Git Tools

{% if context.chat_user.has_git_config %}
  Git is configured for: {{ context.chat_user.git_username }}
{% else %}
  ⚠️ Git not configured. Use `git config` to set up.
{% endif %}

## Available Commands

{% for cmd in git_commands %}
  {{ loop.index }}. **{{ cmd.name }}** - {{ cmd.description }}
{% endfor %}
```

**Loop variables available in `{% for %}` loops:**

- `loop.index` - Current iteration (1-indexed)
- `loop.index0` - Current iteration (0-indexed)  
- `loop.first` - `True` if first iteration
- `loop.last` - `True` if last iteration
- `loop.length` - Total number of items

**For complex formatting logic**, use helper functions:

**Helper function in WorkspaceTools:**

```python
def extend_context(self, context: InteractionContext) -> None:
    ns = context.get_or_create_namespace("workspace_tool")

    def format_workspace_analysis(ctx) -> str:
        """Complex formatting with filtering, sorting, custom logic"""
        workspaces = context.chat_user.workspace_list
        # Complex filtering and sorting
        active = [ws for ws in workspaces if ws.is_active]
        sorted_ws = sorted(active, key=lambda x: x.last_accessed, reverse=True)

        # Custom formatting with icons and stats
        return "\n".join(
            f"{'🟢' if ws.is_active else '⚪'} **{ws.name}** - {ws.file_count} files"
            for ws in sorted_ws
        )

    ns.format_workspace_analysis = MethodType(format_workspace_analysis, context)
```

Use in templates: `{{ context.workspace_tool.format_workspace_analysis() }}`

**When to use each approach:**

- **`{% for %}` loops**: Simple iteration and formatting
- **Helper functions**: Complex logic (filtering, sorting, conditional formatting, external API calls)

### Progressive Disclosure

**The key feature**: Instruction blocks are automatically deduplicated to prevent repetition.

#### How It Works

1. **Main Prompt Renders**: Agent instructions render first
2. **Blocks Are Tracked**: All referenced blocks are marked as "used"
3. **Tool Instructions Render**: Each active tool source's instructions render
4. **Automatic Deduplication**: Blocks already used don't render again

#### Example

**Agent Template:**

```jinja
You are a coding assistant.

{{ blocks/coding/python_style }}
{{ blocks/coding/quality_standards }}
```

**Tool Source:**

```python
class PythonLinterTools(Toolset):
    agent_instructions = "blocks/tools/linting/python_guide"
```

**`blocks/tools/linting/python_guide.md`:**

```markdown
# Linting Tools

{{ blocks/coding/python_style }}

When linting:
- Fix errors before warnings
- Run tests after fixes
```

**Result**: The `blocks/coding/python_style` block appears **only once** (in main prompt). The tool instructions show only the linting-specific guidance.

### Skip Blocks

Mark a block as "used" without rendering it:

```jinja
# Custom content here
Use UNC paths: //workspace/path/to/file

{{ skip/blocks/tools/workspace/unc_paths }}
```

Tool instructions that reference `blocks/tools/workspace/unc_paths` will skip it.

## The InteractionContext

**Location**: `//core/src/agent_c/agent_runtimes/models/interaction_context.py`

The `InteractionContext` is automatically injected into tools that declare a `context` parameter. It provides access to the entire interaction environment.

### Key Properties

```python
context.interaction_id: str                     # Unique ID for this interaction
context.chat_session: ChatSession               # The current session
context.chat_user: ChatUser                     # The current user
context.client_wants_cancel: threading.Event    # Cancel signal
context.notifier: UserNotifier                  # Send events to UI
context.tool_cache: ToolCache                   # Server-wide disk cache
context.current_agent: CurrentAgentConfiguration # Current agent config
context.machines: StateMachineOrchestrator      # State machines
context.prompt_builder: PromptBuilder           # Template rendering
context.tool_collection: ToolCollection         # Active tools
```

### The ChatUser

```python
context.chat_user.user_id: str
context.chat_user.user_name: str
context.chat_user.email: Optional[str]
context.chat_user.first_name: Optional[str]
context.chat_user.last_name: Optional[str]
context.chat_user.metadata: Dict[str, Any]      # Available in templates
context.chat_user.workspace_list: List[BaseWorkspace]
context.chat_user.workspaces: Dict[str, BaseWorkspace]

# Get environment variable (user env or server env)
context.chat_user.get_env(key_name: str, default: str = None) -> Optional[str]

# In-memory cache (cleared when session ends)
context.chat_user.tool_memcache(tool_name: str) -> Dict[str, Any]

# Persistent configuration (saved with user record)
context.chat_user.tool_config(tool_name: str) -> Dict[str, Any]
```

### The ChatSession

```python
context.chat_session.session_id: str
context.chat_session.session_name: Optional[str]
context.chat_session.is_clone_session: bool
context.chat_session.active_workspace: BaseWorkspace
context.chat_session.metadata: Dict[str, Any]
```

### Sending Information to the UI

#### Display Markdown

```python
await context.render_media_markdown(
    """
    # Analysis Results

    Found 3 issues:
    - Issue 1: Missing docstring
    - Issue 2: Unused variable
    - Issue 3: Line too long
    """
)
```

#### Display Media

```python
await context.render_media(
    content_type="image/png",
    name="chart.png",
    content_bytes=image_data,
    sent_by_class=self.name,
    sent_by_function="generate_chart"
)
```

#### Send Error Toast

```python
context.send_tool_error(
    tool_name=self.name,
    error="API key is missing or invalid"
)
```

#### Send Warning Toast

```python
await context.send_tool_warning(
    tool_name=self.name,
    error="Rate limit approaching (90% used)"
)
```

#### Send System Message

```python
await context.send_system_message(
    content="File processing complete. 142 files analyzed.",
    severity="info"  # "info", "warning", or "error"
)
```

### Caching Patterns

#### Session Cache (In-Memory)

```python
@agentc_tool()
async def expensive_operation(self, query: str, context: InteractionContext) -> str:
    """Operation with session-level caching."""
    cache = context.chat_user.tool_memcache(self.name)

    if query in cache:
        return cache[query]

    result = await self._expensive_computation(query)
    cache[query] = result
    return result
```

#### User Configuration (Persistent)

```python
@agentc_tool()
def set_preference(self, key: str, value: str, context: InteractionContext) -> str:
    """Save a user preference."""
    config = context.chat_user.tool_config(self.name)
    config[key] = value
    context.chat_user.touch()  # Mark for saving
    return f"Preference saved: {key} = {value}"
```

#### Server-Wide Cache (Disk)

```python
@agentc_tool()
async def fetch_external_data(self, resource_id: str, 
                              context: InteractionContext) -> str:
    """Fetch data with server-wide disk caching."""
    cache_key = f"{context.chat_user.user_id}:resource:{resource_id}"

    cached = context.tool_cache.get(cache_key)
    if cached:
        return cached

    data = await self._fetch_from_api(resource_id)
    context.tool_cache.set(cache_key, data, ttl=3600)  # 1 hour TTL
    return data
```

## Dependencies

### Declaring Dependencies

Use `DependencySpec` to declare package requirements:

```python
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec

class HTTPTools(Toolset):
    dependencies = [
        DependencySpec(package="httpx", spec=">=0.27,<1"),
        DependencySpec(package="selectolax", import_name="selectolax"),
        DependencySpec(package="beautifulsoup4", import_name="bs4", spec=">=4.12"),
    ]
```

**DependencySpec fields:**

- `package`: pip package name
- `import_name`: module to import (if different from package)
- `spec`: version specifier (PEP 440)
- `extras`: list of extras to install (e.g., `['http2']`)
- `index_url`: custom PyPI index (optional)

### Just-In-Time Imports

Import dependencies only when needed:

```python
class ImageTools(Toolset):
    dependencies = [
        DependencySpec(package="pillow", import_name="PIL", spec=">=10.0")
    ]

    @agentc_tool()
    async def resize_image(self, path: str, width: int, height: int,
                          context: InteractionContext) -> str:
        """
        Resize an image.

        Args:
            path: Path to the image file
            width: Target width in pixels
            height: Target height in pixels
        """
        try:
            from PIL import Image
        except ImportError:
            await context.send_tool_error(
                self.name,
                "The 'pillow' package must be installed to use image tools"
            )
            return "Error: Missing dependency 'pillow'"

        # Now use PIL
        img = Image.open(path)
        resized = img.resize((width, height))
        resized.save(path)
        return f"Resized {path} to {width}x{height}"
```

### Type Hints with External Types

Use quotes for external types you're not instantiating:

```python
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from httpx import AsyncClient
    from anthropic import Anthropic

class APITools(Toolset):
    dependencies = [
        DependencySpec(package="httpx", spec=">=0.27")
    ]

    @agentc_tool()
    async def call_api(self, client: 'AsyncClient', url: str) -> str:
        """
        Make an API call.

        Args:
            client: HTTP client instance
            url: URL to call
        """
        try:
            import httpx
        except ImportError:
            return "Error: httpx not installed"

        # Use the client
        response = await client.get(url)
        return response.text
```

This keeps your IDE happy while avoiding import errors if the package isn't installed.

## Registries & Lifecycle

### Understanding the Lifecycle

```
1. Class Definition
   ↓
2. __init_subclass__ (ToolSource auto-registers class)
   ↓
3. Decorator Creates ToolDescriptor
   ↓
4. __set_name__ (ToolDescriptor registers definition)
   ↓
5. User Requests Tool
   ↓
6. CallableToolRegistry.get_or_instantiate()
   ↓
7. Tool Source Instantiated (if needed)
   ↓
8. CallableTool Created
   ↓
9. Tool Called
   ↓
10. ToolCallResult Returned
```

### ToolDefRegistry Operations

```python
from agent_c.util.registries.tool_defs import ToolDefRegistry

# Get a single tool definition
tool_def = ToolDefRegistry.get("workspace_read")

# Get multiple tool definitions
tool_defs = ToolDefRegistry.get(["workspace_read", "workspace_write"])

# Get all tools from a source
source_tools = ToolDefRegistry.get_for_source("workspace")

# Get tools from multiple sources
multi_source_tools = ToolDefRegistry.get_for_source(["workspace", "git"])

# List all tool names
all_tools = ToolDefRegistry.tool_names()

# List all source names
all_sources = ToolDefRegistry.source_names()

# Get all tool definitions
all_defs = ToolDefRegistry.tool_defs()
```

### ToolSourceRegistry Operations

```python
from agent_c.util.registries.tool_source import ToolSourceRegistry

# Get a tool source class by name
WorkspaceToolsClass = ToolSourceRegistry.get("workspace")

# Get multiple source classes
source_classes = ToolSourceRegistry.get(["workspace", "git"])

# Get by class name or type
source_class = ToolSourceRegistry.get("WorkspaceTools")
source_class = ToolSourceRegistry.get(WorkspaceTools)

# List all registered names
names = ToolSourceRegistry.list_names()

# List all registered classes
classes = ToolSourceRegistry.list_classes()
```

### CallableToolRegistry Operations

```python
from agent_c.util.registries.callable_tool import CallableToolRegistry

# Get or instantiate a tool for a user
tool = CallableToolRegistry.get_or_instantiate("workspace_read", chat_user)

# Get or instantiate multiple tools
tools = CallableToolRegistry.get_or_instantiate(
    ["workspace_read", "workspace_write"],
    chat_user
)

# Instantiate all tools from a source
source_tools = CallableToolRegistry.get_or_instantiate_for_source(
    "workspace",
    chat_user,
    providers=chat_user.tool_providers
)

# Instantiate multiple sources
multi_source_tools = CallableToolRegistry.get_or_instantiate_for_source(
    ["workspace", "git"],
    chat_user,
    providers=chat_user.tool_providers
)

# Directly instantiate a source (returns ToolSource instance)
workspace_instance = CallableToolRegistry.instantiate_source(
    "workspace",
    chat_user,
    providers=chat_user.tool_providers
)

# Check if a tool exists for a user
exists = CallableToolRegistry.exists("workspace_read", chat_user)

# Check if a source exists for a user
source_exists = CallableToolRegistry.exists_source("workspace", chat_user)

# Get tools from an already-instantiated source
tools = CallableToolRegistry.get_source_tools("workspace", chat_user)

# Clear a user's tools
CallableToolRegistry.clear_registry(chat_user)

# Clear a specific source for a user
CallableToolRegistry.clear_source_registry("workspace", chat_user)
```

### ToolCollection

**Location**: `//core/src/agent_c/tools/collection.py`

Manages the active set of tools for a session:

```python
from agent_c.tools.collection import ToolCollection

# Create a collection
collection = ToolCollection(
    tool_source_list=["workspace", "git"],
    tool_name_list=["calculate_distance"],
    user=chat_user,
    tool_providers=chat_user.tool_providers,
    tool_filter_fn=lambda name: not name.startswith("internal_")
)

# Initialize tools
collection.refresh_tools()

# Access tools
for tool in collection.tool_list:
    print(f"{tool.name}: {tool.definition.description}")

# Get schemas for a vendor
openai_schemas = collection.tool_schemas("openai")
claude_schemas = collection.tool_schemas("claude")

# Dynamically add/remove
collection.equip_tool_source("http_tools")
collection.equip_tool("custom_calculator")
collection.remove_tool("dangerous_operation")
collection.remove_tool_source("experimental_tools")

# Check what's equipped
equipped_names = collection.equipped()
missing_sources = collection.missing()
```

## Advanced Patterns

### Tool Providers

For tools requiring complex initialization (e.g., API credentials, user-specific setup):

```python
from agent_c.tools.provider import ToolProvider

class CustomAPIProvider(ToolProvider):
    def instantiate_source_for_user(self, chat_user: ChatUser, 
                                   source_class: Type[ToolSource]) -> ToolSource:
        """Create a tool source with custom initialization."""
        api_key = chat_user.get_env("CUSTOM_API_KEY")
        user_id = chat_user.user_id

        return source_class(api_key=api_key, user_id=user_id)
```

Register the provider:

```python
chat_user.tool_providers["custom_api"] = CustomAPIProvider()
```

Use in tool source:

```python
class CustomAPITools(Toolset):
    provider = "custom_api"  # Will use CustomAPIProvider

    def __init__(self, api_key: str, user_id: str):
        super().__init__()
        self.api_key = api_key
        self.user_id = user_id
```

When `CallableToolRegistry.instantiate_source()` encounters a source with `provider="custom_api"` and an `__init__` with required parameters, it will use the provider.

### From Swagger/OpenAPI

Automatically generate tools from a Swagger/OpenAPI specification:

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
for tool in tools:
    print(f"Generated: {tool.name}")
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

### Wrapping Existing Functions

Any Python function can become a tool:

```python
from some_package import existing_function
from agent_c.tools import tool

# Wrap it
wrapped_tool = tool()(existing_function)

# Now agents can call it
```

Or with a bound instance:

```python
from some_package import SomeClient

client = SomeClient(api_key="...")

# Wrap an instance method
get_data_tool = tool()(client.get_data)
```

### Multi-User Tools

Tools are per-user by default. For tools that need per-user state:

```python
class UserDataTools(Toolset):
    multi_user = True  # Each user gets their own instance

    def __init__(self):
        super().__init__()
        self.user_cache = {}  # Per-user cache

    @agentc_tool()
    def store_value(self, key: str, value: str, context: InteractionContext) -> str:
        """Store a value for this user."""
        user_id = context.chat_user.user_id
        if user_id not in self.user_cache:
            self.user_cache[user_id] = {}

        self.user_cache[user_id][key] = value
        return f"Stored {key} = {value}"

    @agentc_tool()
    def get_value(self, key: str, context: InteractionContext) -> str:
        """Retrieve a stored value."""
        user_id = context.chat_user.user_id
        value = self.user_cache.get(user_id, {}).get(key)

        if value is None:
            return f"No value stored for key: {key}"
        return f"{key} = {value}"
```

### Tool Dependencies Between Sources

Tools can depend on other tool sources:

```python
class AdvancedGitTools(Toolset):
    @agentc_tool()
    async def analyze_repo(self, repo_path: str, context: InteractionContext) -> str:
        """Analyze a git repository."""
        # Get the basic git tools
        git_tools = self.get_dependency("git", context)

        # Use them
        status = await git_tools.status(repo_path, context)
        log = await git_tools.log(repo_path, context, limit=10)

        # Analyze
        analysis = self._perform_analysis(status, log)
        return self._serialize(analysis)
```

With type safety:

```python
git_tools = self.get_dependency_as("git", GitTools, context)
```

### MCP (Model Context Protocol) Integration

Tools can be registered with FastMCP:

```python
from agent_c.util.registries.callable_tool import CallableToolRegistry

# Get a callable tool
tool = CallableToolRegistry.get_or_instantiate("workspace_read", chat_user)

# Register with MCP
tool.register_with_fast_mcp(mcp_server, context=interaction_context)
```

The tool will be available to MCP clients with the same schema.

## Best Practices

### 1. Use Type Hints

Type hints are essential for automatic schema generation:

```python
# ✅ Good - Clear types
@tool()
def search(query: str, limit: int = 10) -> str:
    pass

# ❌ Bad - No types
@tool()
def search(query, limit=10):
    pass
```

### 2. Write Clear Docstrings

The docstring becomes the agent's guide:

```python
@tool()
def search(query: str, limit: int = 10) -> str:
    """
    Search for items matching the query.

    Use this when the user asks to find or search for something.
    Results are ranked by relevance. Use a limit to control
    the number of results returned.

    Args:
        query: The search term or phrase to look for
        limit: Maximum number of results to return (1-100)
    """
```

### 3. Handle Errors Gracefully

Return error messages as strings rather than raising exceptions:

```python
@agentc_tool()
async def get_data(self, id: str, context: InteractionContext) -> str:
    """Get data by ID."""
    try:
        data = await self._fetch_data(id)
        return self._serialize(data)
    except NotFoundError:
        return f"No data found for ID: {id}"
    except APIError as e:
        await context.send_tool_error(self.name, f"API error: {str(e)}")
        return f"API error occurred. Please try again later."
    except Exception as e:
        self.logger.exception(f"Unexpected error in get_data: {e}")
        return "An unexpected error occurred"
```

### 4. Use Caching Wisely

Choose the right cache for your use case:

- **User memcache**: Session-specific data (cleared when session ends)
- **User tool_config**: Persistent user settings
- **Tool cache**: Server-wide disk cache (prefix keys with user_id)

### 5. Make Tools Atomic

Each tool should do one thing well:

```python
# ✅ Good - Atomic operations
@agentc_tool()
def search_repos(self, query: str) -> str:
    """Search GitHub repositories."""
    pass

@agentc_tool()
def get_repo_details(self, owner: str, repo: str) -> str:
    """Get detailed information about a repository."""
    pass

# ❌ Bad - Too much in one tool
@agentc_tool()
def github_operation(self, action: str, **kwargs) -> str:
    """Do various GitHub things based on action."""
    if action == "search":
        # search logic
    elif action == "get_repo":
        # get repo logic
    # ...
```

### 6. Don't Serialize Responses

The tool system automatically converts responses:

```python
# ✅ Good - Return structured data
@tool()
def get_user_info(user_id: str) -> dict:
    return {
        "id": user_id,
        "name": "Alice",
        "email": "alice@example.com"
    }

# ❌ Bad - Manual serialization
@tool()
def get_user_info(user_id: str) -> str:
    import json
    data = {"id": user_id, "name": "Alice"}
    return json.dumps(data)  # Unnecessary!
```

The system uses this logic:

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

If you need custom serialization, use:

```python
from agent_c.serializers import get_default_serializer

return get_default_serializer().serialize(data)
```

### 7. Leverage Progressive Disclosure

Put common instructions in the main prompt, let tools add specifics:

```python
# Main agent template includes common guidelines
# blocks/coding/general_standards
# blocks/coding/python_style

class PythonLinterTools(Toolset):
    # Tool-specific guidance only
    agent_instructions = """
    {{ blocks/tools/linting/specific_tips }}

    # Common guidelines already in main prompt
    {{ skip/blocks/coding/general_standards }}
    {{ skip/blocks/coding/python_style }}
    """
```

### 8. Document Dependencies Explicitly

```python
class ImageTools(Toolset):
    dependencies = [
        DependencySpec(
            package="pillow",
            import_name="PIL",
            spec=">=10.0",
            extras=[]
        ),
        DependencySpec(
            package="numpy",
            spec=">=1.20,<2.0"
        )
    ]
```

### 9. Use Just-In-Time Imports

```python
@agentc_tool()
async def process_image(self, path: str, context: InteractionContext) -> str:
    """Process an image file."""
    try:
        from PIL import Image
        import numpy as np
    except ImportError as e:
        await context.send_tool_error(
            self.name,
            f"Missing dependency: {e.name}"
        )
        return f"Error: {e.name} not installed"

    # Now use the imports
    img = Image.open(path)
    arr = np.array(img)
    # ...
```

### 10. Test Your Schemas

Verify schemas are generated correctly:

```python
from agent_c.util.registries.tool_defs import ToolDefRegistry

# Get the tool definition
tool_def = ToolDefRegistry.get("my_tool")

# Check schemas
print("OpenAI Schema:")
print(tool_def.schemas["openai"])

print("\nClaude Schema:")
print(tool_def.schemas["claude"])

# View as markdown
print(f"\n{tool_def:md}")
```

### 11. Keep Methods Small

Break complex tools into smaller methods:

```python
class DataAnalysisTools(Toolset):
    @agentc_tool()
    async def analyze_dataset(self, path: str, context: InteractionContext) -> str:
        """Analyze a dataset and provide insights."""
        data = await self._load_data(path, context)
        stats = self._calculate_statistics(data)
        insights = self._generate_insights(stats)
        visualization = await self._create_visualization(data, context)

        return self._serialize({
            "statistics": stats,
            "insights": insights,
            "visualization_path": visualization
        })

    async def _load_data(self, path: str, context: InteractionContext):
        """Helper: Load data from path."""
        # Implementation

    def _calculate_statistics(self, data):
        """Helper: Calculate descriptive statistics."""
        # Implementation

    def _generate_insights(self, stats):
        """Helper: Generate insights from statistics."""
        # Implementation

    async def _create_visualization(self, data, context):
        """Helper: Create and save visualization."""
        # Implementation
```

### 12. Use Meaningful Names

```python
# ✅ Good names
@agentc_tool()
async def search_user_by_email(self, email: str) -> str:
    """Search for a user by their email address."""
    pass

# ❌ Vague names
@agentc_tool()
async def do_thing(self, input: str) -> str:
    """Do a thing."""
    pass
```

### 13. Provide Rich Context in Blocks

Guide the agent on when and how to use your tools:

```markdown
# GitHub Tools Usage

## When to Use

Use GitHub tools when:
- User asks about repositories, issues, or pull requests
- User mentions GitHub URLs
- User asks to search code or repositories

## Do NOT Use When

- User is asking general programming questions (no GitHub needed)
- Information is already in the conversation history
- User hasn't provided authentication

## Authentication

{{ context.iff(github_authenticated, "✓ API access enabled", "⚠ No API key configured") }}

## Best Practices

- Always search before requesting specific repository details
- Use pagination for large result sets
- Respect rate limits - check before making many calls
```

## Summary

The Agent C tool system provides:

- **Automatic schema generation** from type hints and docstrings
- **Three-tier registry system** for global definitions and per-user instances
- **Multi-user support** with isolated configurations and caching
- **Dependency management** with graceful degradation
- **Instruction block integration** with progressive disclosure
- **Rich context access** for user, session, and workspace information
- **Flexible execution** supporting async, sync, and task-based patterns
- **External API integration** via Swagger/OpenAPI and WSDL
- **Provider pattern** for complex initialization scenarios

By following the patterns and best practices in this guide, you can create professional, maintainable tools that integrate seamlessly with the Agent C framework.

## See Also

- [Advanced Prompt Rendering Guide](../prompt_rendering/advanced_rendering_guide.md) - Template system and instruction blocks
- [State Machines Documentation](../prompt_rendering/state_machines.md) - Dynamic behavior control
- [Workspace Tools README](../../tools/src/agent_c_tools/tools/workspace/README.md) - Reference implementation
