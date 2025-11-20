# Advanced Prompt Rendering Guide

## Introduction

The Agent C framework includes a powerful Jinja-like templating system designed for dynamic, context-aware prompt rendering. This guide covers advanced patterns for managing complex agent prompts, particularly when dealing with limited context windows and competition for agent attention.

### When to Use Advanced Rendering

Advanced rendering techniques become essential when:

- **Context Window Constraints**: You need to fit extensive instructions within token limits
- **Progressive Disclosure**: Information should appear only when relevant tools are active
- **Conditional Behavior**: Agent behavior needs to adapt based on state, user groups, or session type
- **Shared Instruction Blocks**: Common instructions are reused across multiple tools or agents
- **Dynamic Content**: Prompts need to incorporate runtime information like user data, workspace state, or machine states

## Expression Syntax

The templating system supports three types of expressions:

### Variable Expressions: `{{ expr }}`

Used for variable substitution and simple expressions:

```jinja
User: {{ context.chat_user.user_name }}
Session: {{ context.chat_session.session_id }}
Timestamp: {{ context.timestamp }}
```

### Statement Expressions: `{% expr %}`

Used for evaluating statements, including conditionals and function calls:

```jinja
{% context.when_block(context.chat_user.groups.contains("admin"), "blocks/admin/instructions") %}

{% context.iff(context.chat_session.is_clone_session, "Clone Session", "Prime Session") %}
```

### Async Expressions: `{~ expr ~}`

Used for asynchronous operations (rarely needed in prompt rendering):

```jinja
{~ some_async_function() ~}
```

Async expressions are automatically awaited.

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

```jinja
{{ blocks/core/instructions }}
{{ blocks/tools/workspace/usage_guidelines }}
{{ blocks/admin/special_capabilities }}
```

### Block Templates

Blocks themselves can contain template expressions, enabling recursive rendering:

**`blocks/tools/workspace/info.md`:**
```markdown
# Workspace Tools

Available workspaces for {{ context.chat_user.user_name }}:

{% for workspace in context.chat_user.workspace_list %}
- **{{ workspace.name }}**: {{ workspace.description }}
{% endfor %}

{{ blocks/tools/workspace/usage_examples }}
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

{{ blocks/core/formatting_rules }}

{{ blocks/admin/capabilities }}  (if user is admin)
```

**Pass 2:**
```
You are a helpful assistant.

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
```jinja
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

```jinja
{{ skip/blocks/path/to/block }}
```

This marks the block as "used" without rendering its content.

### Use Case: Reserved Instructions

You might want to reserve certain instructions for direct inclusion rather than block reference:

**Agent Template:**
```jinja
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

```jinja
{{ skip/blocks/common/intro }}
{{ skip/blocks/common/warnings }}
{{ skip/blocks/common/examples }}
```

## Conditional Rendering

The `InteractionContext` provides methods for conditional logic, accessible via `context.` in templates.

### Basic Conditionals

#### `iff(condition, true_value, false_value="")`

Inline if/else for values:

```jinja
Session Type: {% context.iff(context.chat_session.is_clone_session, "Clone", "Prime") %}

User Level: {% context.iff(context.chat_user.groups.contains("admin"), "Administrator", "Standard User") %}
```

#### `when(condition, text)`

Returns text if condition is truthy:

```jinja
{% context.when(context.chat_user.email, "Contact: " + context.chat_user.email) %}

{% context.when(len(context.chat_user.workspaces) > 1, "Multiple workspaces available") %}
```

#### `unless(condition, text)` / `if_not(condition, text)`

Returns text if condition is falsy:

```jinja
{% context.unless(context.chat_session.session_name, "⚠️ Session has no name! Use bridge_set_session_name.") %}
```

### Conditional Block Inclusion

#### `when_block(condition, block_path)` / `if_block(condition, block_path)`

Include a block only if condition is true:

```jinja
{% context.when_block(context.chat_user.groups.contains("admin"), "blocks/admin/tools") %}

{% context.when_block(context.chat_session.metadata.get("experimental_mode"), "blocks/experimental/features") %}

{% context.when_block(len(context.chat_user.workspace_list) > 1, "blocks/workspace/multi_workspace_guide") %}
```

#### `unless_block(condition, block_path)`

Include a block only if condition is false:

```jinja
{% context.unless_block(context.chat_user.metadata.get("onboarding_complete"), "blocks/onboarding/welcome") %}
```

#### `if_block_else(condition, true_block, false_block="")`

Choose between two blocks:

```jinja
{% context.if_block_else(
    context.chat_user.groups.contains("developer"),
    "blocks/instructions/developer",
    "blocks/instructions/standard"
) %}
```

### Python Expressions in Conditions

You can use full Python expressions in conditions:

```jinja
{% context.when_block(
    context.chat_user.metadata.get("experience_level", 0) >= 5,
    "blocks/advanced/expert_mode"
) %}

{% context.when_block(
    "github" in [ws.name for ws in context.chat_user.workspace_list],
    "blocks/tools/github/integration_guide"
) %}
```

## Available Context Objects

Templates have access to rich runtime information through the `context` object:

### User Information

```jinja
{{ context.chat_user.user_name }}
{{ context.chat_user.email }}
{{ context.chat_user.first_name }}
{{ context.chat_user.last_name }}
{{ context.chat_user.groups }}  # List of group names
{{ context.chat_user.metadata }}  # Dict of user metadata
```

**Example:**
```jinja
{% if "premium" in context.chat_user.groups %}
{{ blocks/premium/features }}
{% endif %}

Welcome, {{ context.chat_user.first_name }}!
```

### Session Information

```jinja
{{ context.chat_session.session_id }}
{{ context.chat_session.session_name }}
{{ context.chat_session.is_clone_session }}
{{ context.chat_session.metadata }}  # Dict of session metadata
{{ context.chat_session.agent_config.name }}
```

**Example:**
```jinja
# Session: {{ context.chat_session.session_name or "Unnamed Session" }}

{% context.iff(context.chat_session.is_clone_session, 
    "This is a cloned conversation for focused work.",
    "This is the main conversation session."
) %}
```

### Workspace Information

```jinja
{{ context.chat_session.active_workspace.name }}
{{ context.chat_session.active_workspace.description }}
{{ context.chat_user.workspace_list }}  # List of all workspaces
{{ context.chat_user.workspaces }}  # Dict mapping names to workspaces
```

**Example:**
```jinja
Active Workspace: {{ context.chat_session.active_workspace.name }}

Available Workspaces:
{% for ws in context.chat_user.workspace_list %}
- {{ ws.name }}: {{ ws.description }}
{% endfor %}
```

### Agent Configuration

```jinja
{{ context.current_agent.name }}
{{ context.current_agent.model_id }}
{{ context.current_agent.metadata }}
```

### Tool Collection

```jinja
{{ context.tool_collection.tool_source_instance_list }}
{{ context.tool_collection.tool_list }}
```

**Example:**
```jinja
You have access to {{ len(context.tool_collection.tool_list) }} tools.

{% if "workspace" in [source.name for source in context.tool_collection.tool_source_instance_list] %}
{{ blocks/tools/workspace/guidelines }}
{% endif %}
```

### Helper Functions

```jinja
{{ context.timestamp }}  # Current timestamp in ISO format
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
        dest: "{% if source == 'basic' %}detailed{% else %}expert{% endif %}"
    initial: basic
```

### State-Based Block Selection

#### `machine_state_block(machine_name, prefix, suffix)`

Render a block based on current machine state:

```jinja
{% context.machine_state_block('help_level', 'help/', '_instructions') %}
```

If `help_level` is in state `detailed`, this renders:
```jinja
{{ blocks/help/detailed_instructions }}
```

#### `machine_when_block(machine_name, state_name, block_path)`

Conditionally include block when machine is in specific state:

```jinja
{% context.machine_when_block('onboarding', 'setup_profile', 'blocks/onboarding/profile_form') %}

{% context.machine_when_block('help_level', 'expert', 'blocks/debugging/advanced') %}
```

#### `unless_machine_when_block(machine_name, state_name, block_path)`

Include block when machine is NOT in specific state:

```jinja
{% context.unless_machine_when_block('onboarding', 'completed', 'blocks/onboarding/progress_bar') %}
```

#### `machine_if_else_block(machine_name, state_name, if_block, else_block)`

Choose between two blocks based on machine state:

```jinja
{% context.machine_if_else_block(
    'user_mode',
    'advanced',
    'blocks/instructions/advanced',
    'blocks/instructions/basic'
) %}
```

### Direct State Access

```jinja
Current help level: {{ context.machines.help_level.state }}

{% if context.machines.onboarding.state == 'completed' %}
{{ blocks/welcome/returning_user }}
{% endif %}
```

## Clone vs Prime Sessions

Clone sessions are focused sub-conversations. The context provides helpers for different behavior in each:

### Session Type Checks

```jinja
{% if context.chat_session.is_clone_session %}
## Focused Task Mode
This is a dedicated workspace for a specific task.
{% else %}
## Main Conversation
This is the primary conversation session.
{% endif %}
```

### Conditional Block Helpers

#### `if_clone_block(block_path)`

Include block only in clone sessions:

```jinja
{% context.if_clone_block('blocks/clone/focused_mode_instructions') %}
```

#### `if_prime_block(block_path)`

Include block only in prime (non-clone) sessions:

```jinja
{% context.if_prime_block('blocks/prime/full_feature_instructions') %}
```

#### `clone_prime_block(prefix)`

Automatically select block based on session type:

```jinja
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
```jinja
API Status: {{ my_api_status }}

{% context.when_block(my_feature_enabled, 'blocks/my_tool/advanced_features') %}

{% if my_usage_count > 100 %}
You're a power user! Here are some advanced tips:
{{ blocks/my_tool/power_user_tips }}
{% endif %}
```

## Best Practices

### 1. Use Progressive Disclosure Strategically

**Do**: Include common instructions in main prompt, let tools add specific details

```jinja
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

```jinja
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

```jinja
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

```jinja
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

```jinja
# Usually not needed
{{ my_variable }}

# Only if you must
{~ await fetch_dynamic_data() ~}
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
        dest: "{% if source == 'minimal' %}standard{% else %}detailed{% endif %}"
      - trigger: decrease_help
        source: [detailed, standard]
        dest: "{% if source == 'detailed' %}standard{% else %}minimal{% endif %}"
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
- Check the condition syntax: `context.chat_user.groups.contains("admin")` (Python list method)
- Verify the data: Add `{{ context.chat_user.groups }}` to see actual values
- Test truthiness: Empty lists/dicts/strings are falsy

### Variable Not Found

**Problem**: `ERROR evaluating 'my_var'` appears

**Solutions**:
- Ensure variable is provided via `populate_render_variables()`
- Check spelling: `context.chat_user.user_name` not `context.user.username`
- Verify context path: `context.chat_session.metadata.get("key")` for safe access

## Summary

The Agent C prompt rendering system provides powerful tools for creating dynamic, efficient prompts:

- **Multi-pass rendering** enables recursive template expansion
- **Progressive disclosure** via automatic block deduplication optimizes token usage
- **Skip blocks** allow explicit control over what renders where
- **Conditional rendering** adapts prompts to context
- **State machines** enable complex adaptive behavior
- **Rich context access** provides runtime information for decisions

Mastering these techniques allows you to create sophisticated agents that provide the right information at the right time, maximizing the value of every token in your context window.
