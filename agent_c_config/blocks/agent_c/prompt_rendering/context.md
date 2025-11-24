# Context Objects

## What Is the Context?

The `context` object provides access to **runtime information** in your templates. It's your window into:

- User information (name, groups, metadata)
- Session details (ID, name, type)
- Workspace information (active workspace, available workspaces)
- Tool availability (active tools, tool sources)
- Agent configuration (current agent, model)
- Helper methods (conditional rendering, state machines)

Think of `context` as the "API" for accessing everything about the current interaction.

## Accessing Context

In templates, context is always available as `context`:

```markdown
User: ^{^{ context.chat_user.user_name ^}^}
Session: ^{^{ context.chat_session.session_name ^}^}
Workspace: ^{^{ context.chat_session.active_workspace.name ^}^}
```

## User Information: `context.chat_user`

### Basic Properties

```markdown
User Name: ^{^{ context.chat_user.user_name ^}^}
Email: ^{^{ context.chat_user.email ^}^}
First Name: ^{^{ context.chat_user.first_name ^}^}
Last Name: ^{^{ context.chat_user.last_name ^}^}
```

### User Groups

```markdown
Groups: ^{^{ context.chat_user.groups ^}^}

^{^% if context.chat_user.groups.contains("admin") ^%^}
  Administrator features enabled
^{^% endif ^%^}

^{^% if "developer" in context.chat_user.groups ^%^}
  Developer tools available
^{^% endif ^%^}
```

### User Metadata

Arbitrary data stored with the user:

```markdown
Experience Level: ^{^{ context.chat_user.metadata.get("experience_level", "beginner") ^}^}

^{^% if context.chat_user.metadata.get("premium_user") ^%^}
  Premium features enabled
^{^% endif ^%^}
```

### User Environment Variables

```markdown
API Token: ^{^{ context.chat_user.get_env("API_TOKEN", "not configured") ^}^}

^{^% if context.chat_user.get_env("DEBUG_MODE") ^%^}
  Debug mode is enabled
^{^% endif ^%^}
```

### Workspaces

```markdown
Workspace Count: ^{^{ len(context.chat_user.workspace_list) ^}^}

^{^% for workspace in context.chat_user.workspace_list ^%^}
  * **^{^{ workspace.name ^}^}**: ^{^{ workspace.description ^}^}
^{^% endfor ^%^}
```

Access specific workspace:
```markdown
^{^{ context.chat_user.workspaces["project"].description ^}^}
```

## Session Information: `context.chat_session`

### Basic Properties

```markdown
Session ID: ^{^{ context.chat_session.session_id ^}^}
Session Name: ^{^{ context.chat_session.session_name ^}^}
```

### Session Type

```markdown
^{^% if context.chat_session.is_clone_session ^%^}
  This is a cloned session for focused work.
^{^% else ^%^}
  This is the main conversation session.
^{^% endif ^%^}

Type: ^{^{ context.iff(context.chat_session.is_clone_session, "Clone", "Prime") ^}^}
```

### Active Workspace

```markdown
Active Workspace: ^{^{ context.chat_session.active_workspace.name ^}^}
Description: ^{^{ context.chat_session.active_workspace.description ^}^}

^{^% if context.chat_session.active_workspace.name == "production" ^%^}
  ⚠️ **PRODUCTION ENVIRONMENT** - Exercise caution!
^{^% endif ^%^}
```

### Session Metadata

Arbitrary data stored with the session:

```markdown
Debug Mode: ^{^{ context.chat_session.metadata.get("debug_mode", False) ^}^}

^{^% if context.chat_session.metadata.get("experimental_features") ^%^}
  Experimental features enabled
^{^% endif ^%^}
```

### Agent Configuration

```markdown
Current Agent: ^{^{ context.chat_session.agent_config.name ^}^}
Model: ^{^{ context.chat_session.agent_config.model_id ^}^}
```

## Current Agent: `context.current_agent`

```markdown
Agent Name: ^{^{ context.current_agent.name ^}^}
Model ID: ^{^{ context.current_agent.model_id ^}^}
Provider: ^{^{ context.current_agent.provider ^}^}
```

Agent metadata:
```markdown
^{^{ context.current_agent.metadata.get("specialized_for") ^}^}
```

## Tool Collection: `context.tool_collection`

### Tool Sources

```markdown
Active Tool Sources: ^{^{ len(context.tool_collection.tool_source_instance_list) ^}^}

^{^% for tool_source in context.tool_collection.tool_source_instance_list ^%^}
  ^{^% if tool_source.valid ^%^}
    * ^{^{ tool_source.name ^}^} (^{^{ tool_source.provider ^}^})
  ^{^% endif ^%^}
^{^% endfor ^%^}
```

### Individual Tools

```markdown
Available Tools: ^{^{ len(context.tool_collection.tool_list) ^}^}

^{^% for tool in context.tool_collection.tool_list ^%^}
  * ^{^{ tool.name ^}^}: ^{^{ tool.description ^}^}
^{^% endfor ^%^}
```

### Checking Tool Availability

```markdown
^{^% if any(s.name == "workspace" for s in context.tool_collection.tool_source_instance_list) ^%^}
  Workspace tools are active
^{^% endif ^%^}

^{^% if any(s.name == "github" for s in context.tool_collection.tool_source_instance_list) ^%^}
  GitHub integration available
^{^% endif ^%^}
```

## State Machines: `context.machines`

### Accessing Machines

```markdown
Help Level State: ^{^{ context.machines.help_level.state ^}^}

^{^% if context.machines.onboarding.state == "completed" ^%^}
  Welcome back!
^{^% else ^%^}
  Let's continue your onboarding...
^{^% endif ^%^}
```

### Available States

```markdown
Available States: ^{^{ context.machines.help_level.states ^}^}
```

## Timestamp: `context.timestamp`

```markdown
Current Time: ^{^{ context.timestamp ^}^}
```

Returns a platform-appropriate timestamp string.

## Helper Methods

The context provides many helper methods for common patterns.

### Conditional Rendering

**`iff(condition, true_value, false_value="")`**

Inline if/else:

```markdown
Status: ^{^{ context.iff(is_active, "Active", "Inactive") ^}^}
User Type: ^{^{ context.iff(is_admin, "Administrator", "User") ^}^}
```

**`when(condition, text)`**

Return text if condition is truthy:

```markdown
^{^{ context.when(has_email, "Contact: " + email) ^}^}
^{^{ context.when(len(warnings) > 0, f"You have {len(warnings)} warnings") ^}^}
```

**`unless(condition, text)`** / **`if_not(condition, text)`**

Return text if condition is falsy:

```markdown
^{^{ context.unless(session_name, "⚠️ Session has no name!") ^}^}
```

### Conditional Block Inclusion

**`when_block(condition, block_path)`**

Include block only if condition is true:

```markdown
^{^% context.when_block(is_admin, "blocks/admin/features") ^%^}
^{^% context.when_block(debug_mode, "blocks/debug/info") ^%^}
```

**`unless_block(condition, block_path)`**

Include block only if condition is false:

```markdown
^{^% context.unless_block(onboarding_complete, "blocks/onboarding/welcome") ^%^}
```

**`if_block_else(condition, true_block, false_block="")`**

Choose between two blocks:

```markdown
^{^% context.if_block_else(
    is_developer,
    "blocks/instructions/developer",
    "blocks/instructions/standard"
) ^%^}
```

### Session Type Helpers

**`if_clone_block(block_path)`**

Include block only in clone sessions:

```markdown
^{^% context.if_clone_block("blocks/clone/focused_mode") ^%^}
```

**`if_prime_block(block_path)`**

Include block only in prime sessions:

```markdown
^{^% context.if_prime_block("blocks/prime/full_features") ^%^}
```

**`clone_prime_block(prefix)`**

Auto-select block based on session type:

```markdown
^{^% context.clone_prime_block("blocks/instructions/mode") ^%^}
```

Renders:
- `blocks/instructions/mode_clone` in clone sessions
- `blocks/instructions/mode_prime` in prime sessions

### State Machine Helpers

**`machine_state_block(machine_name, prefix, suffix)`**

Render block based on machine state:

```markdown
^{^% context.machine_state_block('help_level', 'help/', '_mode') ^%^}
```

**`machine_when_block(machine_name, state_name, block_path)`**

Include block when machine is in specific state:

```markdown
^{^% context.machine_when_block('help_level', 'expert', 'help/advanced_debugging') ^%^}
```

**`unless_machine_when_block(machine_name, state_name, block_path)`**

Include block when machine is NOT in specific state:

```markdown
^{^% context.unless_machine_when_block('onboarding', 'completed', 'onboarding/progress') ^%^}
```

**`machine_if_else_block(machine_name, state_name, if_block, else_block)`**

Choose between two blocks based on machine state:

```markdown
^{^% context.machine_if_else_block(
    'user_mode',
    'advanced',
    'instructions/advanced',
    'instructions/basic'
) ^%^}
```

## Custom Context Helpers

Tool sources can add custom helper methods via `extend_context()`:

### Adding Helpers

```python
from types import MethodType

class MyTool(Toolset):
    def extend_context(self, context: InteractionContext) -> None:
        """Add custom helpers to the rendering context."""
        ns = context.get_or_create_namespace("my_tool")

        def format_items(ctx) -> str:
            """Format items as a list."""
            items = self.get_items(context)
            return "\n".join(f"- {item}" for item in items)

        def get_status(ctx, item_id: str) -> str:
            """Get status for an item."""
            status = self.check_status(item_id)
            return f"Status: {status}"

        ns.format_items = MethodType(format_items, context)
        ns.get_status = MethodType(get_status, context)
```

### Using Custom Helpers

```markdown
## Items

^{^{ context.my_tool.format_items() ^}^}

## Item Status

^{^{ context.my_tool.get_status("item_123") ^}^}
```

## Common Patterns

### Pattern: User-Specific Content

```markdown
Welcome, ^{^{ context.chat_user.first_name or "User" ^}^}!

^{^% if context.chat_user.groups.contains("premium") ^%^}
  ## Premium Features
  ^{^{ blocks/premium/features ^}^}
^{^% endif ^%^}
```

### Pattern: Workspace-Aware Instructions

```markdown
Active Workspace: **^{^{ context.chat_session.active_workspace.name ^}^}**

^{^% if context.chat_session.active_workspace.name == "production" ^%^}
  ^{^{ blocks/production/safety_warnings ^}^}
^{^% elif context.chat_session.active_workspace.name == "staging" ^%^}
  ^{^{ blocks/staging/test_guidelines ^}^}
^{^% else ^%^}
  ^{^{ blocks/development/standard_guidelines ^}^}
^{^% endif ^%^}
```

### Pattern: Tool-Dependent Instructions

```markdown
^{^% if any(s.name == "github" for s in context.tool_collection.tool_source_instance_list) ^%^}
  ## GitHub Integration
  
  You have access to GitHub tools for repository management.
  ^{^{ blocks/tools/github/workflow ^}^}
^{^% endif ^%^}
```

### Pattern: Experience-Based Complexity

```markdown
^{^% if context.chat_user.metadata.get("experience_level", 0) >= 5 ^%^}
  ^{^{ blocks/help/expert_mode ^}^}
^{^% elif context.chat_user.metadata.get("experience_level", 0) >= 3 ^%^}
  ^{^{ blocks/help/intermediate_mode ^}^}
^{^% else ^%^}
  ^{^{ blocks/help/beginner_mode ^}^}
^{^% endif ^%^}
```

### Pattern: Session-Specific Behavior

```markdown
^{^% if context.chat_session.is_clone_session ^%^}
  ## Focused Task Mode
  
  This is a dedicated session for a specific task.
  Stay focused on the current objective.
^{^% else ^%^}
  ## Full Conversation Mode
  
  This is the main conversation. Feel free to explore multiple topics.
^{^% endif ^%^}
```

### Pattern: Conditional Features Based on Environment

```markdown
^{^% if context.chat_user.get_env("FEATURE_FLAG_ADVANCED") ^%^}
  ## Advanced Features
  
  Experimental features enabled via FEATURE_FLAG_ADVANCED
  ^{^{ blocks/features/experimental ^}^}
^{^% endif ^%^}
```

## Best Practices

### ✅ DO:

1. **Use Safe Navigation**

```markdown
^{^{ context.chat_user.email or "No email" ^}^}
^{^{ context.chat_session.session_name or "Unnamed Session" ^}^}
^{^{ context.chat_user.metadata.get("key", "default") ^}^}
```

2. **Check Before Iterating**

```markdown
^{^% if context.chat_user.workspace_list ^%^}
  ^{^% for workspace in context.chat_user.workspace_list ^%^}
    * ^{^{ workspace.name ^}^}
  ^{^% endfor ^%^}
^{^% else ^%^}
  No workspaces available
^{^% endif ^%^}
```

3. **Use Descriptive Conditions**

```markdown
^{^% if context.chat_user.groups.contains("admin") ^%^}  ^{^# Clear  ^#^}
^{^% if is_admin ^%^}  ^{^# If set via populate_render_variables  ^#^}
```

4. **Cache Repeated Calculations**

```python
def populate_render_variables(self, context, data):
    # Compute once, use many times in template
    data["workspace_count"] = len(context.chat_user.workspace_list)
    data["has_multiple_workspaces"] = data["workspace_count"] > 1
```

5. **Leverage Helper Methods**

Use `context.when()`, `context.iff()`, `context.when_block()` instead of verbose conditionals.

### ❌ DON'T:

1. **Assume Data Exists**

```markdown
^{^{ context.chat_user.email ^}^}  ^{^# Might be None!  ^#^}
```

Use: `^{^{ context.chat_user.email or "No email" ^}^}`

2. **Create Complex Logic in Templates**

```markdown
^{^# Bad - complex logic in template  ^#^}
^{^% if user.role == "admin" and user.active and len(user.permissions) > 5 ^%^}
```

Better:
```python
def populate_render_variables(self, context, data):
    data["has_full_admin"] = self._check_full_admin(context.chat_user)
```

3. **Forget to Handle Empty Collections**

Always check if collections are non-empty before iterating.

4. **Access Undefined Attributes**

```markdown
^{^{ context.some_undefined_thing ^}^}  ^{^# Will error!  ^#^}
```

## Troubleshooting

**Error: `name 'X' is not defined`**

Check:
- ✅ Correct path: `context.chat_user.user_name` not `context.user.name`
- ✅ Variable exists in context
- ✅ Spelled correctly (case-sensitive)

**Error: `NoneType has no attribute...`**

You're accessing an attribute on None:
```markdown
^{^{ context.chat_user.email or "No email" ^}^}  ^{^# Safe  ^#^}
```

**Empty Output**

Check:
- ✅ Conditional logic - is condition actually true?
- ✅ Collection has items?
- ✅ Expression returns something?

**Context Helper Not Found**

Check:
- ✅ Helper is provided via `extend_context()`
- ✅ Namespace name matches
- ✅ Method name matches

## Summary

The context object provides comprehensive access to runtime information:

- **`context.chat_user`** - User information, groups, metadata
- **`context.chat_session`** - Session details, type, workspace
- **`context.current_agent`** - Agent configuration
- **`context.tool_collection`** - Available tools and tool sources
- **`context.machines`** - State machine access
- **Helper methods** - Conditional rendering, block inclusion
- **Custom helpers** - Tool-specific formatting and data access

Master the context to create templates that adapt to any user, session, or situation!
