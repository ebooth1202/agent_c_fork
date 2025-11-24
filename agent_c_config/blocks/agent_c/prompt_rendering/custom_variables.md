# Custom Render Variables and Helpers

## Overview

Tool sources can provide **custom variables** and **helper methods** for use in templates. This allows tools to:

- ✅ Pre-compute expensive operations
- ✅ Provide formatted data
- ✅ Add tool-specific context information
- ✅ Create reusable formatting functions
- ✅ Encapsulate complex logic

## Providing Render Variables

### The `populate_render_variables()` Method

Tool sources can override this method to add variables to the render context:

```python
class MyTool(Toolset):
    def populate_render_variables(self, context: InteractionContext, data: Dict[str, Any]):
        """Add custom variables for template rendering."""
        # Simple values
        data["my_status"] = "operational"
        data["my_count"] = len(self.get_items())
        
        # Computed values
        data["has_api_token"] = context.chat_user.get_env("API_TOKEN") is not None
        data["workspace_count"] = len(context.chat_user.workspace_list)
        
        # Formatted strings
        regions = ["US", "EU", "Asia"]
        data["supported_regions"] = ", ".join(regions)
        
        # Complex data
        data["api_info"] = {
            "status": "online",
            "version": "2.0",
            "rate_limit": 1000
        }
```

### Using Render Variables in Templates

Variables are available directly in templates:

```markdown
API Status: ^{^{ my_status ^}^}
Items Found: ^{^{ my_count ^}^}

^{^% if has_api_token ^%^}
  API authentication configured
^{^% else ^%^}
  ⚠️ API token not configured
^{^% endif ^%^}

Supported Regions: ^{^{ supported_regions ^}^}

API Version: ^{^{ api_info.version ^}^}
Rate Limit: ^{^{ api_info.rate_limit ^}^}/hour
```

### Use Cases for Render Variables

#### 1. API Availability Status

```python
def populate_render_variables(self, context: InteractionContext, data: Dict[str, Any]):
    data["github_api_available"] = self._check_api_token(context)
    data["github_rate_limit"] = self._get_rate_limit()
```

**In template:**
```markdown
^{^% if github_api_available ^%^}
  GitHub API: ✅ Connected (^{^{ github_rate_limit ^}^} calls remaining)
^{^% else ^%^}
  GitHub API: ❌ Token not configured
^{^% endif ^%^}
```

#### 2. Feature Flags

```python
def populate_render_variables(self, context: InteractionContext, data: Dict[str, Any]):
    data["experimental_enabled"] = context.chat_session.metadata.get("experimental", False)
    data["debug_mode"] = context.chat_user.get_env("DEBUG_MODE") == "true"
```

**In template:**
```markdown
^{^% if experimental_enabled ^%^}
  ^{^{ blocks/features/experimental ^}^}
^{^% endif ^%^}

^{^% if debug_mode ^%^}
  ^{^{ blocks/debug/verbose_output ^}^}
^{^% endif ^%^}
```

#### 3. Workspace Statistics

```python
def populate_render_variables(self, context: InteractionContext, data: Dict[str, Any]):
    workspaces = context.chat_user.workspace_list
    data["workspace_count"] = len(workspaces)
    data["has_multiple_workspaces"] = len(workspaces) > 1
    data["workspace_names"] = [ws.name for ws in workspaces]
```

**In template:**
```markdown
^{^% if has_multiple_workspaces ^%^}
  You have ^{^{ workspace_count ^}^} workspaces: ^{^{ ", ".join(workspace_names) ^}^}
^{^% else ^%^}
  Single workspace: ^{^{ workspace_names[0] ^}^}
^{^% endif ^%^}
```

#### 4. Tool Configuration

```python
def populate_render_variables(self, context: InteractionContext, data: Dict[str, Any]):
    config = context.chat_user.tool_config(self.name)
    data["auto_commit"] = config.get("auto_commit", False)
    data["default_branch"] = config.get("default_branch", "main")
```

**In template:**
```markdown
Git Configuration:
- Auto-commit: ^{^{ "Enabled" if auto_commit else "Disabled" ^}^}
- Default branch: ^{^{ default_branch ^}^}
```

#### 5. Pre-Formatted Lists

```python
def populate_render_variables(self, context: InteractionContext, data: Dict[str, Any]):
    items = self.get_items(context)
    # Pre-format to save template complexity
    data["item_list"] = "\n".join(f"- **{item.name}**: {item.description}" for item in items)
```

**In template:**
```markdown
## Available Items

^{^{ item_list ^}^}
```

## Creating Helper Functions

For complex formatting or operations that need parameters, create helper functions.

### The `extend_context()` Method

```python
from types import MethodType

class MyTool(Toolset):
    def extend_context(self, context: InteractionContext) -> None:
        """Add helper methods to the rendering context."""
        # Create a namespace for your tool's helpers
        ns = context.get_or_create_namespace("my_tool")

        def format_item_list(ctx, category: str = "all") -> str:
            """Format items as a markdown list."""
            items = self.get_items(context, category)
            return "\n".join(f"- **{item.name}**: {item.description}" for item in items)

        def get_status_summary(ctx) -> str:
            """Get a status summary."""
            status = self.check_status(context)
            return f"Status: {status.level} - {status.message}"
        
        def calculate_stats(ctx, metric: str) -> Dict[str, Any]:
            """Calculate statistics for a metric."""
            return self._compute_stats(context, metric)

        # Attach methods to the namespace
        ns.format_item_list = MethodType(format_item_list, context)
        ns.get_status_summary = MethodType(get_status_summary, context)
        ns.calculate_stats = MethodType(calculate_stats, context)
```

### Using Helper Functions in Templates

```markdown
## Items

^{^{ context.my_tool.format_item_list() ^}^}

## Status

^{^{ context.my_tool.get_status_summary() ^}^}

## By Category

### Tools
^{^{ context.my_tool.format_item_list(category="tools") ^}^}

### Libraries
^{^{ context.my_tool.format_item_list(category="libraries") ^}^}

## Statistics

^{^{ context.my_tool.calculate_stats("performance") ^}^}
```

### When to Use Helpers vs. Variables

**Use Variables When:**
- ✅ Value is computed once and used multiple times
- ✅ No parameters needed
- ✅ Simple formatting
- ✅ Boolean flags or status checks

```python
data["item_count"] = len(items)
data["has_items"] = len(items) > 0
data["status"] = "operational"
```

**Use Helper Functions When:**
- ✅ Need to pass parameters
- ✅ Complex formatting logic
- ✅ Multiple variations of the same operation
- ✅ Conditional logic based on parameters

```python
def format_items(ctx, category: str, max_items: int = 10) -> str:
    items = self.get_items(context, category)[:max_items]
    return "\n".join(f"- {item}" for item in items)
```

## Real-World Examples

### Example 1: GitHub Integration

```python
class GitHubTools(Toolset):
    def populate_render_variables(self, context: InteractionContext, data: Dict[str, Any]):
        """Provide GitHub-specific render variables."""
        # API availability
        api_token = self._get_api_token(context)
        data["github_connected"] = api_token is not None
        
        if api_token:
            data["github_rate_limit"] = self._get_rate_limit(api_token)
            data["github_user"] = self._get_username(api_token)
        else:
            data["github_rate_limit"] = 0
            data["github_user"] = None
    
    def extend_context(self, context: InteractionContext) -> None:
        """Add GitHub helper functions."""
        ns = context.get_or_create_namespace("github")

        def format_repo_info(ctx, owner: str, repo: str) -> str:
            """Get formatted repository information."""
            info = self._fetch_repo_info(owner, repo)
            return f"""**{info.full_name}**
Stars: {info.stars} ⭐
Forks: {info.forks}
Language: {info.language}
{info.description}"""

        ns.format_repo_info = MethodType(format_repo_info, context)
```

**In template:**
```markdown
^{^% if github_connected ^%^}
  ## GitHub Integration
  
  Connected as: **^{^{ github_user ^}^}**
  Rate limit: ^{^{ github_rate_limit ^}^} calls remaining
  
  ### Repository Info
  
  ^{^{ context.github.format_repo_info("owner", "repo") ^}^}
^{^% else ^%^}
  GitHub integration not configured. Set GITHUB_API_TOKEN.
^{^% endif ^%^}
```

### Example 2: Workspace Tools

```python
class WorkspaceTools(Toolset):
    def populate_render_variables(self, context: InteractionContext, data: Dict[str, Any]):
        """Provide workspace render variables."""
        workspaces = context.chat_user.workspace_list
        active_ws = context.chat_session.active_workspace
        
        data["workspace_count"] = len(workspaces)
        data["active_workspace_name"] = active_ws.name
        data["has_multiple_workspaces"] = len(workspaces) > 1
    
    def extend_context(self, context: InteractionContext) -> None:
        """Add workspace helper functions."""
        ns = context.get_or_create_namespace("workspace")

        def list_workspaces(ctx, include_descriptions: bool = True) -> str:
            """Format workspace list."""
            workspaces = context.chat_user.workspace_list
            active = context.chat_session.active_workspace.name
            
            lines = []
            for ws in workspaces:
                marker = " (Active)" if ws.name == active else ""
                if include_descriptions:
                    lines.append(f"- **{ws.name}**{marker}: {ws.description}")
                else:
                    lines.append(f"- {ws.name}{marker}")
            
            return "\n".join(lines)
        
        def workspace_by_name(ctx, name: str) -> str:
            """Get workspace info by name."""
            ws = context.chat_user.workspaces.get(name)
            if ws:
                return f"**{ws.name}**: {ws.description}"
            return f"Workspace '{name}' not found"

        ns.list_workspaces = MethodType(list_workspaces, context)
        ns.workspace_by_name = MethodType(workspace_by_name, context)
```

**In template:**
```markdown
## Workspaces

Active: **^{^{ active_workspace_name ^}^}**

^{^% if has_multiple_workspaces ^%^}
  ### All Workspaces
  
  ^{^{ context.workspace.list_workspaces() ^}^}
  
  ### Project Workspace
  
  ^{^{ context.workspace.workspace_by_name("project") ^}^}
^{^% else ^%^}
  Single workspace environment
^{^% endif ^%^}
```

### Example 3: Data Analysis Tool

```python
class DataAnalysisTools(Toolset):
    def populate_render_variables(self, context: InteractionContext, data: Dict[str, Any]):
        """Provide data analysis render variables."""
        cache = context.chat_user.tool_memcache(self.name)
        
        data["has_loaded_data"] = "dataframe" in cache
        data["row_count"] = cache.get("row_count", 0)
        data["column_count"] = cache.get("column_count", 0)
    
    def extend_context(self, context: InteractionContext) -> None:
        """Add data analysis helper functions."""
        ns = context.get_or_create_namespace("data")

        def summarize_dataframe(ctx) -> str:
            """Get dataframe summary."""
            cache = context.chat_user.tool_memcache(self.name)
            df_info = cache.get("dataframe_info")
            
            if not df_info:
                return "No data loaded"
            
            return f"""Data Summary:
- Rows: {df_info['rows']}
- Columns: {df_info['columns']}
- Memory: {df_info['memory_usage']}
- Missing values: {df_info['missing_count']}"""

        def list_columns(ctx, data_type: str = None) -> str:
            """List columns, optionally filtered by type."""
            cache = context.chat_user.tool_memcache(self.name)
            columns = cache.get("columns", [])
            
            if data_type:
                columns = [c for c in columns if c['dtype'] == data_type]
            
            return "\n".join(f"- {c['name']} ({c['dtype']})" for c in columns)

        ns.summarize_dataframe = MethodType(summarize_dataframe, context)
        ns.list_columns = MethodType(list_columns, context)
```

**In template:**
```markdown
^{^% if has_loaded_data ^%^}
  ## Current Dataset
  
  ^{^{ context.data.summarize_dataframe() ^}^}
  
  ### Numeric Columns
  
  ^{^{ context.data.list_columns(data_type="float64") ^}^}
  
  ### Text Columns
  
  ^{^{ context.data.list_columns(data_type="object") ^}^}
^{^% else ^%^}
  No data loaded. Use `load_data` to begin analysis.
^{^% endif ^%^}
```

## Best Practices

### ✅ DO:

1. **Namespace Your Variables**

```python
# Good - clearly namespaced
data["github_api_available"] = True
data["github_rate_limit"] = 5000

# Bad - too generic
data["api_available"] = True
data["rate_limit"] = 5000
```

2. **Compute Once, Use Many Times**

```python
def populate_render_variables(self, context, data):
    # Compute expensive operation once
    items = self._fetch_all_items(context)
    data["item_count"] = len(items)
    data["has_items"] = len(items) > 0
    data["expensive_calc"] = self._expensive_operation(items)
```

3. **Provide Boolean Flags for Common Checks**

```python
data["has_api_token"] = self._check_token(context)
data["is_configured"] = self._check_configuration(context)
data["has_permissions"] = self._check_permissions(context)
```

4. **Use Helpers for Parameterized Operations**

```python
def format_list(ctx, items, max_items: int = 10, style: str = "bullet"):
    # Can be called with different parameters
    pass
```

5. **Handle Missing Data Gracefully**

```python
def populate_render_variables(self, context, data):
    try:
        data["api_status"] = self._check_api_status()
    except Exception:
        data["api_status"] = "unavailable"
```

### ❌ DON'T:

1. **Use Generic Names**

```python
data["count"] = 10  # Count of what?
data["status"] = "ok"  # Status of what?
```

2. **Do Expensive Operations in Helpers**

```python
# Bad - called every time it's referenced in template
def expensive_operation(ctx):
    return self._slow_api_call()  # Might be called multiple times!
```

Do expensive operations in `populate_render_variables()` instead.

3. **Forget to Document Helpers**

```python
def mysterious_function(ctx, x, y):  # What does this do?
    return something
```

Add docstrings:
```python
def calculate_metric(ctx, metric_name: str, period: str) -> float:
    """Calculate the specified metric for the given time period."""
    return result
```

4. **Create Too Many Variables**

Don't pollute the render context with dozens of variables. Group related data:

```python
# Better
data["github_status"] = {
    "connected": True,
    "rate_limit": 5000,
    "user": "username"
}
```

5. **Mutate Context State**

```python
# Bad - don't modify context state
def bad_helper(ctx):
    context.chat_session.metadata["something"] = "value"  # NO!
```

Helpers should read, not write.