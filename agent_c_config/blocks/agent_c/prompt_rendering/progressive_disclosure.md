# Progressive Disclosure

## What Is Progressive Disclosure?

Progressive disclosure is the technique of **showing instructions only when they're relevant and needed**. This is critical for managing limited context windows efficiently.

### Why It Matters

Context windows have token limits. Every token counts. Progressive disclosure ensures:

- ✅ **Essential instructions** always appear
- ✅ **Tool-specific instructions** appear only when tools are active
- ✅ **Advanced features** appear only for qualified users
- ✅ **Conditional content** appears based on session state
- ❌ **Irrelevant information** is excluded
- ❌ **Duplicate instructions** are prevented

## How the System Works

### Rendering Sequence

The prompt is built in a specific order to enable progressive disclosure:

```
1. Main Agent Template Renders
   ↓ (marks all referenced blocks as "used")
2. Tool Instructions Render
   ↓ (skips blocks already marked as "used")
3. Final Prompt Assembly
   ↓
4. Agent Receives Complete, Deduplicated Prompt
```

### Automatic Deduplication

The `PromptBuilder` tracks which blocks have been rendered:

**Example:**

```python
# Main agent template references:
blocks_used = {"blocks/coding/python_style", "blocks/core/general_rules"}

# Tool tries to reference:
tool_blocks = {"blocks/coding/python_style", "blocks/tools/linter/usage"}

# Actual tool blocks rendered:
{"blocks/tools/linter/usage"}  # python_style is skipped!
```

## Example: Automatic Progressive Disclosure

### Setup

**Agent Template (`agent_config.yaml`):**

```yaml
agent:
  template: |
    You are a coding assistant.
    
    ^{^{ blocks/coding/general_guidelines ^}^}
    ^{^{ blocks/coding/python_style ^}^}
```

**Tool Source:**

```python
class PythonLinterTools(Toolset):
    agent_instructions = "blocks/tools/linting/python_instructions"
```

**`blocks/tools/linting/python_instructions.md`:**

```markdown
# Python Linting Instructions

^{^{ blocks/coding/python_style ^}^}

When using lint tools:
- Always run linting before committing
- Fix errors before warnings
```

### What Happens

**Pass 1 - Main Prompt:**
```markdown
You are a coding assistant.

## General Guidelines
...

## Python Style Guide
- Use type hints
- Follow PEP 8
...
```

Blocks marked as used: `blocks/coding/general_guidelines`, `blocks/coding/python_style`

**Pass 2 - Tool Instructions:**
```markdown
# Python Linting Instructions

When using lint tools:
- Always run linting before committing
- Fix errors before warnings
```

The `blocks/coding/python_style` reference is **automatically skipped** because it was already included in the main prompt!

### Result

The agent sees:
1. General coding guidelines
2. Python style guide (once, not twice)
3. Linting-specific instructions

**No duplication. No wasted tokens.**

## Conditional Progressive Disclosure

You can combine automatic deduplication with conditional rendering for even more control:

### Based on User Properties

```markdown
^{^% if context.chat_user.groups.contains("senior") ^%^}
  ^{^{ blocks/coding/advanced_patterns ^}^}
^{^% endif ^%^}
```

Senior developers get advanced patterns. Others don't.

### Based on Session State

```markdown
^{^% if context.chat_session.metadata.get("debug_mode") ^%^}
  ^{^{ blocks/debug/verbose_output ^}^}
^{^% endif ^%^}
```

Debug information appears only when debug mode is enabled.

### Based on Workspace

```markdown
^{^% if context.chat_session.active_workspace.name == "production" ^%^}
  ^{^{ blocks/warnings/production_safety ^}^}
^{^% endif ^%^}
```

Production warnings appear only in production workspace.

### Based on Tool Availability

```markdown
^{^% if any(s.name == "github" for s in context.tool_collection.tool_source_instance_list) ^%^}
  ^{^{ blocks/tools/github/workflow_integration ^}^}
^{^% endif ^%^}
```

GitHub instructions appear only when GitHub tools are active.

## Skip Blocks: Explicit Control

While automatic deduplication handles most cases, sometimes you need explicit control.

### The Problem

You want to:
1. Include instructions **directly** in the main prompt (not via block reference)
2. Prevent those instructions from appearing in tool blocks

### The Solution: `skip/` Prefix

```markdown
# Main Agent Template

Always use UNC paths: //workspace/path/to/file

^{^{ skip/blocks/tools/workspace/unc_path_guidelines ^}^}
```

This:
- ✅ Doesn't render the block content here
- ✅ Marks the block as "used"
- ✅ Prevents it from rendering in tool instructions later

### When to Use Skip Blocks

**Scenario 1: Direct Inclusion**

You write the instructions directly rather than referencing a block:

```markdown
## Workspace Guidelines

- Use UNC paths
- Check existence before operations
- Handle errors gracefully

^{^{ skip/blocks/tools/workspace/basic_guidelines ^}^}
```

**Scenario 2: Merged Content**

You combine multiple blocks into custom content:

```markdown
## Combined Guidelines

Here's a summary:
- (content from multiple sources merged manually)

^{^{ skip/blocks/tools/tool1/guidelines ^}^}
^{^{ skip/blocks/tools/tool2/guidelines ^}^}
```

**Scenario 3: Tool-Specific Override**

You want different instructions in main prompt vs. tool instructions:

```markdown
Brief overview for main prompt...

^{^{ skip/blocks/tools/mytool/detailed_instructions ^}^}
```

The tool will have its own detailed version that doesn't duplicate.

### Multiple Skip Blocks

You can skip multiple blocks at once:

```markdown
^{^{ skip/blocks/common/intro ^}^}
^{^{ skip/blocks/common/warnings ^}^}
^{^{ skip/blocks/common/examples ^}^}
```

## Tool-Level Progressive Disclosure

Tools can conditionally provide instructions:

### Conditional Tool Instructions

```python
class AdvancedDebugTools(Toolset):
    @property
    def agent_instructions(self) -> Optional[str]:
        # Only provide instructions if debug mode is enabled
        if self.context.chat_session.metadata.get("debug_mode"):
            return "blocks/tools/debug/advanced_instructions"
        return None
```

### Dynamic Tool Instructions

```python
class WorkspaceTools(Toolset):
    def populate_render_variables(self, context: InteractionContext, data: Dict[str, Any]):
        workspace_count = len(context.chat_user.workspace_list)
        data["has_multiple_workspaces"] = workspace_count > 1
```

**In tool instructions:**

```markdown
^{^% if has_multiple_workspaces ^%^}
  ## Multi-Workspace Operations
  
  ^{^{ blocks/tools/workspace/multi_workspace_guide ^}^}
^{^% endif ^%^}
```

## State-Based Progressive Disclosure

Use state machines to control what appears:

### Toggle-Based Disclosure

```markdown
^{^% if toggle('debug_info') == 'open' ^%^}
  ## Debug Information
  
  ^{^{ blocks/debug/verbose_context ^}^}
  
  *Use `toggle(debug_info)` to hide and save tokens.*
^{^% else ^%^}
  *Use `toggle(debug_info)` to show debug info.*
^{^% endif ^%^}
```

The agent can control what appears in its own prompt!

### State Machine-Based Disclosure

```markdown
^{^% context.machine_state_block('help_level', 'help/', '_mode') ^%^}
```

Different blocks appear based on the current state:
- State "basic" → `blocks/help/basic_mode`
- State "detailed" → `blocks/help/detailed_mode`
- State "expert" → `blocks/help/expert_mode`

## Progressive Disclosure Patterns

### Pattern: Tiered Information

```markdown
## Core Instructions

^{^{ blocks/core/essentials ^}^}

^{^% if context.chat_user.experience_level >= 3 ^%^}
  ## Intermediate Features
  
  ^{^{ blocks/features/intermediate ^}^}
  
  ^{^% if context.chat_user.experience_level >= 5 ^%^}
    ## Expert Features
    
    ^{^{ blocks/features/expert ^}^}
  ^{^% endif ^%^}
^{^% endif ^%^}
```

### Pattern: Conditional Tool Groups

```markdown
^{^% if "developer" in context.chat_user.groups ^%^}
  ## Developer Tools
  
  ^{^{ blocks/tools/dev/overview ^}^}
^{^% endif ^%^}

^{^% if "admin" in context.chat_user.groups ^%^}
  ## Admin Tools
  
  ^{^{ blocks/tools/admin/overview ^}^}
^{^% endif ^%^}
```

### Pattern: Context-Aware Examples

```markdown
## Examples

^{^% if len(context.chat_user.workspace_list) == 1 ^%^}
  ^{^{ blocks/examples/single_workspace ^}^}
^{^% else ^%^}
  ^{^{ blocks/examples/multi_workspace ^}^}
^{^% endif ^%^}
```

### Pattern: Workspace-Specific Instructions

```markdown
^{^% if context.chat_session.active_workspace.name == "production" ^%^}
  ^{^{ blocks/production/safety_guidelines ^}^}
^{^% elif context.chat_session.active_workspace.name == "staging" ^%^}
  ^{^{ blocks/staging/test_guidelines ^}^}
^{^% else ^%^}
  ^{^{ blocks/development/experimental_ok ^}^}
^{^% endif ^%^}
```

## Best Practices

### ✅ DO:

1. **Use Automatic Deduplication**

Let the system handle common blocks referenced in both main prompt and tool instructions.

2. **Put Common Instructions in Main Prompt**

```markdown
# Main Template
^{^{ blocks/coding/general_rules ^}^}
^{^{ blocks/coding/python_style ^}^}
```

Tools that reference these blocks won't duplicate them.

3. **Conditionally Load Expensive Content**

```markdown
^{^% if needs_detailed_examples ^%^}
  ^{^{ blocks/examples/comprehensive_guide ^}^}
^{^% endif ^%^}
```

4. **Use State Machines for Adaptive Behavior**

Allow the agent to control its own prompt via state machines.

5. **Provide Fallback Content**

```markdown
^{^% if advanced_feature_enabled ^%^}
  ^{^{ blocks/advanced/detailed_guide ^}^}
^{^% else ^%^}
  ^{^{ blocks/basic/simple_guide ^}^}
^{^% endif ^%^}
```

### ❌ DON'T:

1. **Manually Duplicate Content**

```markdown
# DON'T DO THIS:
^{^{ blocks/common/guidelines ^}^}

# And then in tool instructions:
^{^{ blocks/common/guidelines ^}^}  ^{^# Duplicate!  ^#^}
```

Let automatic deduplication handle it.

2. **Include Everything by Default**

```markdown
# DON'T:
^{^{ blocks/feature1 ^}^}
^{^{ blocks/feature2 ^}^}
^{^{ blocks/feature3 ^}^}
^{^{ blocks/feature4 ^}^}
...
```

Only include what's needed.

3. **Forget About Token Costs**

Be mindful of how much content you're including. Every token counts.

4. **Overuse Skip Blocks**

Use `skip/` only when necessary. Let automatic deduplication work for you.