# Advanced Prompt Rendering Guide

## Introduction

The Agent C framework includes a powerful expression-based templating system designed for dynamic, context-aware prompt rendering. This guide covers advanced patterns for managing complex agent prompts, particularly when dealing with limited context windows and competition for agent attention.

### When to Use Advanced Rendering

Advanced rendering techniques become essential when:

- **Context Window Constraints**: You need to fit extensive instructions within token limits
- **Progressive Disclosure**: Information should appear only when relevant tools are active
- **Conditional Behavior**: Agent behavior needs to adapt based on state, user groups, or session type
- **Shared Instruction Blocks**: Common instructions are reused across multiple tools or agents
- **Dynamic Content**: Prompts need to incorporate runtime information like user data, workspace state, or machine states

## Expression Syntax

The templating system provides powerful expression evaluation and control flow structures within special delimiters.

### Variable Expressions: `{{ expr }}`

Used for variable substitution and expressions that return values:

```
User: {{ context.chat_user.user_name }}
Session: {{ context.chat_session.session_id }}
Workspace Count: {{ len(context.chat_user.workspace_list) }}
```

### Statement Expressions: `{% expr %}`

Used for evaluating expressions that typically return block references or perform actions:

```
{% context.when_block(context.chat_user.groups.contains("admin"), "blocks/admin/instructions") %}

{% context.iff(context.chat_session.is_clone_session, "Clone Session", "Prime Session") %}
```

### Async Expressions: `{~ expr ~}`

Used for asynchronous operations (rarely needed in prompt rendering):

```
{~ some_async_function() ~}
```

Async expressions are automatically awaited.

## Control Flow

The template engine supports control flow structures for conditional rendering and iteration.

### Conditionals

#### Simple If

```jinja
{% if workspace_count > 0 %}
  You have access to workspaces.
{% endif %}
```

#### If/Else

```jinja
{% if context.chat_user.is_admin %}
  ## Admin Dashboard
  {{ blocks/admin/features }}
{% else %}
  ## User Dashboard
  {{ blocks/user/features }}
{% endif %}
```

#### If/Elif/Else

```jinja
{% if experience_level == "expert" %}
  {{ blocks/help/expert_mode }}
{% elif experience_level == "intermediate" %}
  {{ blocks/help/intermediate_mode }}
{% else %}
  {{ blocks/help/beginner_mode }}
{% endif %}
```

### For Loops

#### Basic Loop

```jinja
{% for workspace in workspaces %}
  * **{{ workspace.name }}**: {{ workspace.description }}
{% endfor %}
```

#### Loop with Index

```jinja
{% for workspace in workspaces %}
  {{ loop.index }}. {{ workspace.name }}
{% endfor %}
```

#### Loop Variables

Inside `{% for %}` loops, you have access to a `loop` object:

- `{{ loop.index }}` - Current iteration (1-indexed)
- `{{ loop.index0 }}` - Current iteration (0-indexed)
- `{{ loop.first }}` - `True` if first iteration
- `{{ loop.last }}` - `True` if last iteration
- `{{ loop.length }}` - Total number of items

**Example with loop variables:**

```jinja
{% for tool in tools %}
  {% if loop.first %}
    ## Available Tools
  {% endif %}

  {{ loop.index }}. **{{ tool.name }}**

  {% if not loop.last %}
    ---
  {% endif %}
{% endfor %}
```

#### Dictionary Iteration

```jinja
{% for key, value in config.items() %}
  {{ key }}: {{ value }}
{% endfor %}
```

### Nested Control Flow

Control structures can be nested:

```jinja
{% if workspaces %}
  Available workspaces:

  {% for ws in workspaces %}
    {% if ws.active %}
      * **{{ ws.name }}** (ACTIVE)
    {% else %}
      * {{ ws.name }}
    {% endif %}
  {% endfor %}
{% else %}
  No workspaces available.
{% endif %}
```

### Control Flow Structures

The template engine supports `{% if %}` conditionals and `{% for %}` loops:

```jinja
{# Conditionals #}
{% if context.chat_user.groups.contains("admin") %}
  Administrator features enabled
{% elif context.chat_user.groups.contains("moderator") %}
  Moderator features enabled
{% else %}
  Standard user features
{% endif %}

{# Loops #}
{% for workspace in context.chat_user.workspace_list %}
  * {{ workspace.name }}: {{ workspace.description }}
{% endfor %}
```

### Python Inline Conditionals

For simple cases, you can also use Python's inline conditional operator:

```
{{ "Administrator" if context.chat_user.groups.contains("admin") else "Standard User" }}

{{ "Production" if context.chat_session.active_workspace.name == "prod" else "Development" }}

{{ context.chat_user.first_name or "User" }}
```

## The Block System

### What Are Blocks?

Blocks are reusable instruction fragments stored as separate files:

**System Blocks**: `//project/agent_c_config/blocks/`  
**Workspace Blocks**: `//[workspace]/.agent_c/blocks/`

Blocks can be:

- Markdown files (`.md`) - For text instructions
- YAML files (`.yaml`) - For structured data

### Block Paths

Blocks are referenced by their path from the `blocks/` directory, minus the extension:

**File**: `//project/agent_c_config/blocks/tools/workspace/usage_guidelines.md`  
**Reference**: `blocks/tools/workspace/usage_guidelines`

### Referencing Blocks

Blocks are included using variable expressions:

```
{{ blocks/core/instructions }}
{{ blocks/tools/workspace/usage_guidelines }}
{{ blocks/admin/special_capabilities }}
```

### Block Templates

Blocks themselves can contain template expressions and control flow, enabling recursive rendering:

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

**Alternative approaches:**

1. **Helper functions** (for complex formatting):
   
   ```python
   def extend_context(self, context: InteractionContext) -> None:
    ns = context.get_or_create_namespace("workspace_tool")
   
    def render_workspace_list(ctx) -> str:
        workspaces = context.chat_user.workspace_list
        return "\n".join(f"- **{ws.name}**: {ws.description}" for ws in workspaces)
   
    ns.render_workspace_list = MethodType(render_workspace_list, context)
   ```

2. **Pre-format in populate_render_variables()** (for static data):
   
   ```python
   def populate_render_variables(self, context, data):
    workspaces = context.chat_user.workspace_list
    data["workspace_list"] = "\n".join(f"- {ws.name}" for ws in workspaces)
   ```

## Multi-Pass Rendering

The rendering system processes templates in multiple passes, which is crucial for understanding how blocks work:

### Rendering Sequence

1. **Initial Template Load**: The agent's base template is loaded, and the agent_instructions rendered first
2. **First Pass**: All expressions are evaluated
   - Block references (`blocks/...`) are loaded and inserted
   - Conditionals are evaluated
   - Variables are substituted
3. **Subsequent Passes**: If new template expressions were introduced (e.g., from loaded blocks), the process repeats
4. **Tool Instructions**: After the main prompt stabilizes, tool-specific instructions are rendered
5. **Final Output**: The complete system prompt is assembled

### Example Multi-Pass Flow

**Agent Template (`agent_config.yaml`):**

```yaml
template: |
  You are a helpful assistant.

  {{ blocks/core/base_instructions }}

  {% context.when_block(context.chat_user.groups.contains("admin"), "blocks/admin/capabilities") %}
```

**`blocks/core/base_instructions.md`:**

```markdown
# Core Instructions

Always be helpful and clear.

{{ blocks/core/formatting_rules }}
```

**Rendering Flow:**

**Pass 1:**

```
You are a helpful assistant.

# Core Instructions

Always be helpful and clear.

{{ blocks/core/formatting_rules }}

{{ blocks/admin/capabilities }}  (if user is admin)
```

**Pass 2:**

```
You are a helpful assistant.

# Core Instructions

Always be helpful and clear.

Use proper markdown formatting...

Advanced admin capabilities...
```

## Progressive Disclosure

Progressive disclosure is the technique of showing instructions only when relevant tools are available. This is critical for managing limited context windows.

### How It Works

The `PromptBuilder` tracks which blocks have been used during rendering:

1. **Main Prompt Renders**: Agent instructions are rendered first, and all referenced blocks are marked as "used"
2. **Tool Instructions Render**: Each tool source can specify `agent_instructions`
3. **Deduplication**: If a tool's instructions reference a block already used in the main prompt, that block is **skipped**

This automatic deduplication prevents the same information from appearing twice in the final prompt.

### Example: Tool Instructions That Don't Duplicate

**Agent Template:**

```
You are a coding assistant.

{{ blocks/coding/general_guidelines }}
{{ blocks/coding/python_style }}
```

**Python Linter Tool (`PythonLinterTools.agent_instructions`):**

```python
class PythonLinterTools(Toolset):
    agent_instructions = "blocks/tools/linting/python_instructions"
```

**`blocks/tools/linting/python_instructions.md`:**

```markdown
# Python Linting Instructions

{{ blocks/coding/python_style }}

When using lint tools:
- Always run linting before committing
- Fix errors before warnings
```

**Result**: The `blocks/coding/python_style` block will **NOT** render a second time in the tool instructions because it was already included in the main agent template. The final prompt contains:

1. The main agent instructions with `python_style` rendered
2. The tool-specific linting guidance without the duplicate `python_style` block

### Conditional Tool Instructions

You can make tool instructions appear only when certain conditions are met:

**Tool Source:**

```python
class AdvancedDebugTools(Toolset):
    agent_instructions = "{% context.when_block(context.chat_session.metadata.get('debug_mode'), 'blocks/tools/debug/advanced_instructions') %}"
```

This instruction block only appears when `debug_mode` is enabled in the session metadata.

## Skip Blocks: Preventing Rendering Without Inclusion

Sometimes you want to prevent a block from rendering in tool instructions WITHOUT including it in your main prompt. Use the `skip/` prefix:

### Syntax

```
{{ skip/blocks/path/to/block }}
```

This marks the block as "used" without rendering its content.

### Use Case: Reserved Instructions

You might want to reserve certain instructions for direct inclusion rather than block reference:

**Agent Template:**

```
You are a file management assistant.

# Workspace Guidelines

- Always use UNC paths: //workspace/path/to/file
- Check if paths exist before operations
- Use read for text files, read_bytes for binary

{{ skip/blocks/tools/workspace/path_guidelines }}

{{ blocks/tools/workspace/other_instructions }}
```

**Workspace Tool:**

```python
class WorkspaceTools(Toolset):
    agent_instructions = "blocks/tools/workspace/all_instructions"
```

**`blocks/tools/workspace/all_instructions.md`:**

```markdown
{{ blocks/tools/workspace/path_guidelines }}
{{ blocks/tools/workspace/operation_examples }}
{{ blocks/tools/workspace/error_handling }}
```

**Result**: 

- The agent template includes the path guidelines directly (as written text)
- The `skip/` reference prevents `path_guidelines` from rendering again in the tool instructions
- The tool still gets `operation_examples` and `error_handling` blocks

### Multiple Skip Blocks

You can skip multiple blocks:

```
{{ skip/blocks/common/intro }}
{{ skip/blocks/common/warnings }}
{{ skip/blocks/common/examples }}
```

## Conditional Rendering

The `InteractionContext` provides methods for conditional logic, accessible via `context.` in templates.

### Basic Conditionals

#### `iff(condition, true_value, false_value="")`

Inline if/else for values:

```
Session Type: {{ context.iff(context.chat_session.is_clone_session, "Clone", "Prime") }}

User Level: {{ context.iff(context.chat_user.groups.contains("admin"), "Administrator", "Standard User") }}
```

#### `when(condition, text)`

Returns text if condition is truthy:

```
{{ context.when(context.chat_user.email, "Contact: " + context.chat_user.email) }}

{{ context.when(len(context.chat_user.workspaces) > 1, "Multiple workspaces available") }}
```

#### `unless(condition, text)` / `if_not(condition, text)`

Returns text if condition is falsy:

```
{{ context.unless(context.chat_session.session_name, "⚠️ Session has no name! Use bridge_set_session_name.") }}
```

### Conditional Block Inclusion

#### `when_block(condition, block_path)` / `if_block(condition, block_path)`

Include a block only if condition is true:

```
{% context.when_block(context.chat_user.groups.contains("admin"), "blocks/admin/tools") %}

{% context.when_block(context.chat_session.metadata.get("experimental_mode"), "blocks/experimental/features") %}

{% context.when_block(len(context.chat_user.workspace_list) > 1, "blocks/workspace/multi_workspace_guide") %}
```

#### `unless_block(condition, block_path)`

Include a block only if condition is false:

```
{% context.unless_block(context.chat_user.metadata.get("onboarding_complete"), "blocks/onboarding/welcome") %}
```

#### `if_block_else(condition, true_block, false_block="")`

Choose between two blocks:

```
{% context.if_block_else(
    context.chat_user.groups.contains("developer"),
    "blocks/instructions/developer",
    "blocks/instructions/standard"
) %}
```

### Python Expressions in Conditions

You can use full Python expressions in conditions:

```
{% context.when_block(
    context.chat_user.metadata.get("experience_level", 0) >= 5,
    "blocks/advanced/expert_mode"
) %}

{{ "GitHub integration available" if any(ws.name == "github" for ws in context.chat_user.workspace_list) else "" }}
```

## Available Context Objects

Templates have access to rich runtime information through the `context` object:

### User Information

```
{{ context.chat_user.user_name }}
{{ context.chat_user.email }}
{{ context.chat_user.first_name }}
{{ context.chat_user.last_name }}
{{ context.chat_user.groups }}
{{ context.chat_user.metadata }}
```

**Example:**

```
{{ "Premium features enabled" if "premium" in context.chat_user.groups else "" }}

Welcome, {{ context.chat_user.first_name or "User" }}!
```

### Session Information

```
{{ context.chat_session.session_id }}
{{ context.chat_session.session_name }}
{{ context.chat_session.is_clone_session }}
{{ context.chat_session.metadata }}
{{ context.chat_session.agent_config.name }}
```

**Example:**

```
# Session: {{ context.chat_session.session_name or "Unnamed Session" }}

{{ context.iff(context.chat_session.is_clone_session, 
    "This is a cloned conversation for focused work.",
    "This is the main conversation session."
) }}
```

### Workspace Information

```
{{ context.chat_session.active_workspace.name }}
{{ context.chat_session.active_workspace.description }}
{{ context.chat_user.workspace_list }}
{{ context.chat_user.workspaces }}
```

**Example:**

```
Active Workspace: {{ context.chat_session.active_workspace.name }}

You have {{ len(context.chat_user.workspace_list) }} workspaces available.
```

To list workspaces, create a helper function in your tool source:

```python
class WorkspaceTools(Toolset):
    def extend_context(self, context: InteractionContext) -> None:
        ns = context.get_or_create_namespace("workspace_tool")

        def render_workspace_list(ctx) -> str:
            workspaces = context.chat_user.workspace_list
            return "\n".join(f"- **{ws.name}**: {ws.description}" for ws in workspaces)

        ns.render_workspace_list = MethodType(render_workspace_list, context)
```

Then use it:

```
{{ context.workspace_tool.render_workspace_list() }}
```

### Agent Configuration

```
{{ context.current_agent.name }}
{{ context.current_agent.model_id }}
{{ context.current_agent.metadata }}
```

### Tool Collection

```
{{ context.tool_collection.tool_source_instance_list }}
{{ context.tool_collection.tool_list }}
```

**Example:**

```
You have {{ len(context.tool_collection.tool_list) }} tools available.

{{ "Workspace tools are active" if any(s.name == "workspace" for s in context.tool_collection.tool_source_instance_list) else "" }}
```

### Helper Functions

```
{{ context.timestamp }}
```

## State Machine Integration

State machines provide powerful dynamic behavior control. See [State Machines Documentation](state_machines.md) for full details.

### Quick Reference

State machines are defined in agent configuration:

```yaml
state_machines:
  help_level:
    name: "toggle_help"
    states:
      - name: basic
      - name: detailed
      - name: expert
    transitions:
      - trigger: increase_detail
        source: [basic, detailed]
        dest: "{{ 'detailed' if source == 'basic' else 'expert' }}"
    initial: basic
```

### State-Based Block Selection

#### `machine_state_block(machine_name, prefix, suffix)`

Render a block based on current machine state:

```
{% context.machine_state_block('help_level', 'help/', '_instructions') %}
```

If `help_level` is in state `detailed`, this renders:

```
{{ blocks/help/detailed_instructions }}
```

#### `machine_when_block(machine_name, state_name, block_path)`

Conditionally include block when machine is in specific state:

```
{% context.machine_when_block('onboarding', 'setup_profile', 'blocks/onboarding/profile_form') %}

{% context.machine_when_block('help_level', 'expert', 'blocks/debugging/advanced') %}
```

#### `unless_machine_when_block(machine_name, state_name, block_path)`

Include block when machine is NOT in specific state:

```
{% context.unless_machine_when_block('onboarding', 'completed', 'blocks/onboarding/progress_bar') %}
```

#### `machine_if_else_block(machine_name, state_name, if_block, else_block)`

Choose between two blocks based on machine state:

```
{% context.machine_if_else_block(
    'user_mode',
    'advanced',
    'blocks/instructions/advanced',
    'blocks/instructions/basic'
) %}
```

### Direct State Access

```
Current help level: {{ context.machines.help_level.state }}

{{ "Onboarding complete!" if context.machines.onboarding.state == 'completed' else "" }}
```

## Clone vs Prime Sessions

Clone sessions are focused sub-conversations. The context provides helpers for different behavior in each:

### Session Type Checks

```
{{ "## Focused Task Mode\nThis is a dedicated workspace for a specific task." if context.chat_session.is_clone_session else "## Main Conversation\nThis is the primary conversation session." }}
```

### Conditional Block Helpers

#### `if_clone_block(block_path)`

Include block only in clone sessions:

```
{% context.if_clone_block('blocks/clone/focused_mode_instructions') %}
```

#### `if_prime_block(block_path)`

Include block only in prime (non-clone) sessions:

```
{% context.if_prime_block('blocks/prime/full_feature_instructions') %}
```

#### `clone_prime_block(prefix)`

Automatically select block based on session type:

```
{% context.clone_prime_block('blocks/instructions/mode') %}
```

This renders:

- `blocks/instructions/mode_clone` for clone sessions
- `blocks/instructions/mode_prime` for prime sessions

## Custom Render Variables

Tool sources and other components can provide custom variables for templates.

### In Tool Sources

```python
class MyToolset(Toolset):
    def populate_render_variables(self, context: InteractionContext, data: Dict[str, Any]):
        """Add custom variables available in templates."""
        data["my_api_status"] = self._check_api_status()
        data["my_feature_enabled"] = context.chat_user.metadata.get("my_feature", False)
        data["my_usage_count"] = self._get_usage_count(context.chat_user.user_id)
```

### Using Custom Variables

**In blocks:**

```
API Status: {{ my_api_status }}

{% context.when_block(my_feature_enabled, 'blocks/my_tool/advanced_features') %}

{{ "You're a power user! Advanced tips available." if my_usage_count > 100 else "" }}
```

### Creating Helper Functions

For complex formatting (like lists), create helper functions:

```python
from types import MethodType

class MyToolset(Toolset):
    def extend_context(self, context: InteractionContext) -> None:
        """Add helper methods to the rendering context."""
        ns = context.get_or_create_namespace("my_tool")

        def format_status_list(ctx) -> str:
            """Format a list of statuses as markdown."""
            statuses = self._get_statuses(context)
            return "\n".join(f"- **{s.name}**: {s.status}" for s in statuses)

        def summarize_data(ctx, data_type: str) -> str:
            """Provide a summary of data."""
            data = self._fetch_data(context, data_type)
            return f"Found {len(data)} items, last updated {data.timestamp}"

        ns.format_status_list = MethodType(format_status_list, context)
        ns.summarize_data = MethodType(summarize_data, context)
```

**Use in templates:**

```
{{ context.my_tool.format_status_list() }}

{{ context.my_tool.summarize_data("reports") }}
```

## Best Practices

### 1. Use Progressive Disclosure Strategically

**Do**: Include common instructions in main prompt, let tools add specific details

```
# Main Agent Template
{{ blocks/coding/general_guidelines }}
{{ blocks/coding/quality_standards }}

# Tool automatically adds its specific instructions
# without duplicating the general guidelines
```

**Don't**: Put all possible instructions in the main prompt

### 2. Structure Blocks Hierarchically

Organize blocks by feature area:

```
blocks/
├── core/
│   ├── base_instructions.md
│   └── formatting_rules.md
├── tools/
│   ├── workspace/
│   │   ├── guidelines.md
│   │   ├── examples.md
│   │   └── errors.md
│   └── git/
│       ├── workflow.md
│       └── best_practices.md
└── admin/
    ├── capabilities.md
    └── restrictions.md
```

### 3. Use Skip Blocks for Explicit Content

When you want to include instruction content directly rather than via block reference:

```
# Direct content inclusion
Always use this specific pattern:
- Step 1: Prepare
- Step 2: Execute
- Step 3: Verify

# But prevent duplication in tool instructions
{{ skip/blocks/tools/mytool/standard_pattern }}
```

### 4. Leverage State Machines for Complex Flows

For multi-step processes, onboarding, or adaptive behavior:

```yaml
state_machines:
  task_flow:
    states:
      - name: planning
      - name: executing
      - name: reviewing
      - name: completed
```

```
{% context.machine_state_block('task_flow', 'workflow/', '_instructions') %}
```

### 5. Test Block References

Always verify that block paths are correct. Typos result in:

```
MISSING INSTRUCTION BLOCK `blocks/tools/typo`
```

### 6. Keep Blocks Focused

Each block should have a single purpose:

**Good:**

- `blocks/workspace/unc_paths.md` - Explains UNC path syntax
- `blocks/workspace/error_handling.md` - Covers error patterns
- `blocks/workspace/examples.md` - Usage examples

**Bad:**

- `blocks/workspace/everything.md` - 1000 lines covering all aspects

### 7. Use Conditional Rendering to Reduce Token Usage

Don't include instructions for features the user can't access:

```
{% context.when_block(context.chat_user.groups.contains("admin"), "blocks/admin/tools") %}

{% context.when_block(
    "github_token" in context.chat_user.env_keys,
    "blocks/tools/github/authenticated_features"
) %}
```

### 8. Document Block Dependencies

When blocks reference other blocks, document it:

**`blocks/tools/advanced_git/workflow.md`:**

```markdown
<!-- Requires: blocks/tools/git/basics -->
<!-- Provides: Advanced git workflow patterns -->

# Advanced Git Workflow

Building on the basic git operations, here are advanced patterns:
...
```

### 9. Namespace Custom Variables

When adding custom render variables, use prefixes to avoid collisions:

```python
def populate_render_variables(self, context, data):
    data["mytool_status"] = self.get_status()  # Good
    data["status"] = self.get_status()  # Bad - too generic
```

### 10. Use Async Sparingly

Async expressions `{~ ~}` are rarely needed in prompt rendering. Use them only for operations that genuinely require async:

```
# Usually not needed
{{ my_variable }}

# Only if you must
{~ await fetch_dynamic_data() ~}
```

### 11. Use Loops for Simple Lists, Helpers for Complex Formatting

For simple list formatting, use `{% for %}` loops directly in templates:

```jinja
{% for item in items %}
  * {{ item.name }}: {{ item.value }}
{% endfor %}
```

For complex formatting logic, create helper functions:

```python
def extend_context(self, context: InteractionContext) -> None:
    ns = context.get_or_create_namespace("my_tool")

    def format_items(ctx) -> str:
        """Complex formatting with filtering, sorting, custom logic"""
        items = context.chat_user.metadata.get("items", [])
        items = sorted(items, key=lambda x: x.priority)
        return "\n".join(f"{'⚠️' if item.urgent else '✓'} {item.name}" for item in items)

    ns.format_items = MethodType(format_items, context)
```

## Complete Example: Adaptive Coding Assistant

This example demonstrates many advanced techniques:

**Agent Configuration (`agent_config.yaml`):**

```yaml
agent:
  name: "Adaptive Code Assistant"
  template: |
    You are a coding assistant that adapts to user expertise.

    {{ blocks/coding/core_principles }}

    {% context.machine_state_block('help_level', 'help/', '_mode') %}

    {% context.if_block_else(
        "senior" in context.chat_user.groups,
        "blocks/coding/senior_expectations",
        "blocks/coding/standard_expectations"
    ) %}

    {% context.when_block(
        context.chat_session.active_workspace.name == "production",
        "blocks/coding/production_warnings"
    ) %}

    {{ skip/blocks/tools/workspace/basic_usage }}
    {{ skip/blocks/tools/git/basic_commands }}

    {% context.unless_block(
        context.chat_user.metadata.get("onboarding_complete"),
        "blocks/onboarding/welcome_coder"
    ) %}

state_machines:
  help_level:
    name: "help_detail_toggle"
    states:
      - name: minimal
      - name: standard
      - name: detailed
    transitions:
      - trigger: increase_help
        source: [minimal, standard]
        dest: "{{ 'standard' if source == 'minimal' else 'detailed' }}"
      - trigger: decrease_help
        source: [detailed, standard]
        dest: "{{ 'standard' if source == 'detailed' else 'minimal' }}"
    initial: standard
```

**Tool Source:**

```python
class WorkspaceTools(Toolset):
    agent_instructions = """
{{ blocks/tools/workspace/advanced_patterns }}
{{ blocks/tools/workspace/basic_usage }}
{{ blocks/tools/workspace/error_recovery }}
"""
```

**Block Structure:**

```
blocks/
├── coding/
│   ├── core_principles.md
│   ├── senior_expectations.md
│   ├── standard_expectations.md
│   └── production_warnings.md
├── help/
│   ├── minimal_mode.md
│   ├── standard_mode.md
│   └── detailed_mode.md
├── tools/
│   └── workspace/
│       ├── basic_usage.md
│       ├── advanced_patterns.md
│       └── error_recovery.md
└── onboarding/
    └── welcome_coder.md
```

**Behavior:**

1. **All Users**: Get core coding principles
2. **Help Level**: Adapts based on state machine (minimal/standard/detailed)
3. **Senior Developers**: Get different expectations than standard users
4. **Production Workspace**: Extra warnings appear
5. **Basic Instructions**: Included directly in prompt, skipped in tool instructions
6. **Tool Instructions**: Only advanced patterns and error recovery (basic usage already covered)
7. **New Users**: See welcome message until onboarding is complete

## Troubleshooting

### Block Not Rendering

**Problem**: `MISSING INSTRUCTION BLOCK` message appears

**Solutions**:

- Verify the path: `blocks/tools/mytool/instructions` not `blocks/tools/mytool/instructions.md`
- Check file exists in `//project/agent_c_config/blocks/` or workspace `.agent_c/blocks/`
- Ensure no typos in block reference

### Duplicate Instructions

**Problem**: Same content appears twice in prompt

**Solutions**:

- Use progressive disclosure - put common content in main prompt
- Add `{{ skip/blocks/path }}` to main prompt if tool needs to reference it
- Check that tool instructions don't duplicate main prompt content

### Condition Not Working

**Problem**: Conditional block isn't appearing when expected

**Solutions**:

- Check the condition syntax: `context.chat_user.groups.contains("admin")`
- Verify the data: Add `{{ context.chat_user.groups }}` to see actual values
- Test truthiness: Empty lists/dicts/strings are falsy

### Variable Not Found

**Problem**: `~@@ ERROR evaluating 'my_var' @@~` appears

**Solutions**:

- Ensure variable is provided via `populate_render_variables()`
- Check spelling: `context.chat_user.user_name` not `context.user.username`
- Verify context path: `context.chat_session.metadata.get("key")` for safe access

### Need Complex List Formatting

**Problem**: Need to format a list with complex logic (filtering, sorting, custom formatting)

**Solution 1**: For simple lists, use `{% for %}` loops directly:

```jinja
{% for item in my_items %}
  - {{ item }}
{% endfor %}
```

**Solution 2**: For complex formatting, create a helper function via `extend_context()`:

```python
def extend_context(self, context: InteractionContext) -> None:
    ns = context.get_or_create_namespace("my_tool")

    def format_list(ctx, items: List[str]) -> str:
        """Custom formatting with filtering and sorting"""
        filtered = [item for item in items if item.is_active]
        sorted_items = sorted(filtered, key=lambda x: x.priority)
        return "\n".join(f"{get_icon(item)} {item.name}" for item in sorted_items)

    ns.format_list = MethodType(format_list, context)
```

Then use: `{{ context.my_tool.format_list(my_items) }}`

## Summary

The Agent C prompt rendering system provides powerful tools for creating dynamic, efficient prompts:

- **Expression-based evaluation**: `{{ }}` evaluates Python expressions
- **Control flow structures**: `{% if %}` conditionals and `{% for %}` loops for dynamic content
- **Loop variables**: Access `loop.index`, `loop.first`, `loop.last` within loops
- **Multi-pass rendering**: Enables recursive template expansion
- **Progressive disclosure**: Automatic block deduplication optimizes token usage
- **Skip blocks**: Explicit control over what renders where
- **Conditional rendering**: Adapts prompts to context via conditionals and helper methods
- **State machines**: Enable complex adaptive behavior
- **Rich context access**: Provides runtime information for decisions
- **Custom helpers**: Extend the context with tool-specific formatting functions

Mastering these techniques allows you to create sophisticated agents that provide the right information at the right time, maximizing the value of every token in your context window.
