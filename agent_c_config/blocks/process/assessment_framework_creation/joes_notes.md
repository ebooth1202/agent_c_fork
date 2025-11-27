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

## Block Naming Conventions
- When creating documentation blocks for agents, use the following naming conventions to ensure clarity and organization:
  - `{filename}_structure.md` - primarily for layout defined structures teh agents should use.  Think workspace layout, maturity model, output layouts, etc... [Schemas, formats, layouts, templates]
  - `{filename)_instructions.md` - actionable instructions agents follow, think of step flows
  - `{filename}_rules.md` - rules that must be followed [Hard constraints, must-follow requirements]
  - `{filename}_guidelines.md` - Best practices, recommendations (softer than rules)
  - `{filename}_examples.md` - Sample outputs, reference implementations
- Rule of thumb:
  - If it shows a format → `_structure`
  - If it describes a process → `_instructions`
  - If it defines constraints → `_rules`
  - If it defines best practices → `_guidelines`
  - Does it demonstrate an expectation → `_examples`