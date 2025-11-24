# The Block System

## What Are Blocks?

Blocks are **reusable instruction fragments** stored as separate files. They allow you to:

- **Avoid duplication** by writing instructions once and using them everywhere
- **Organize complex prompts** into manageable pieces
- **Share instructions** across multiple agents and tools
- **Progressively disclose** information as needed
- **Maintain consistency** across your agent system

Think of blocks as the "functions" of the prompt rendering system - modular, reusable pieces of content.

## Block Storage Locations

Blocks can be stored in two places:

### 1. System Blocks

**Location:** `//project/agent_c_config/blocks/`

These are global blocks available to all agents and all users.

**Use for:**
- Core agent instructions
- Tool-specific guidelines
- Shared knowledge and rules
- Standard patterns and examples

### 2. Workspace Blocks

**Location:** `//[workspace_name]/.agent_c/blocks/`

These are workspace-specific blocks, unique to each workspace.

**Use for:**
- Workspace-specific instructions
- Project-specific guidelines
- Custom tool configurations
- Local overrides of system blocks

## Block File Formats

Blocks can be either:

### Markdown Files (`.md`)

Most common format for text instructions:

```markdown
# Tool Usage Guidelines

Always check if paths exist before operations.
Use UNC-style paths: //workspace/path/to/file

## Examples

...
```

### YAML Files (`.yaml`)

For structured data:

```yaml
guidelines:
  - Check paths exist first
  - Use UNC-style paths
  - Handle errors gracefully

examples:
  - name: Read file
    code: workspace.read("//project/README.md")
```

## Block Paths and References

### How Block Paths Work

The path to a block is constructed from:
1. Its location relative to the `blocks/` directory
2. Without the file extension

**Examples:**

| File Location                     | Block Reference                |
|-----------------------------------|--------------------------------|
| `blocks/core/instructions.md`     | `blocks/core/instructions`     |
| `blocks/tools/workspace/usage.md` | `blocks/tools/workspace/usage` |
| `blocks/admin/features.yaml`      | `blocks/admin/features`        |
| `blocks/help/basic_mode.md`       | `blocks/help/basic_mode`       |

### Referencing Blocks in Templates

Use variable expressions with the block path:

```markdown
^{^{ blocks/core/instructions ^}^}
^{^{ blocks/tools/workspace/usage_guidelines ^}^}
^{^{ blocks/admin/special_capabilities ^}^}
```

### Workspace vs. System Block Resolution

When you reference a block, the system looks for it in this order:

1. **Workspace blocks** (if in a workspace context): `//workspace/.agent_c/blocks/...`
2. **System blocks**: `//project/agent_c_config/blocks/...`

This allows workspaces to override system blocks with custom versions.

## Blocks Can Reference Blocks

Blocks themselves can contain template expressions and reference other blocks:

**`blocks/tools/workspace/info.md`:**

```markdown
# Workspace Tools

Available workspaces for ^{^{ context.chat_user.user_name ^}^}:

^{^% for workspace in context.chat_user.workspace_list ^%^}
  * **^{^{ workspace.name ^}^}**: ^{^{ workspace.description ^}^}
^{^% endfor ^%^}

## Usage Guidelines

^{^{ blocks/tools/workspace/usage_examples ^}^}
```

**`blocks/tools/workspace/usage_examples.md`:**

```markdown
### Basic Operations

1. Read a file: `workspace.read("//project/README.md")`
2. List directory: `workspace.ls("//project/src")`
3. Check existence: `workspace.path_exists("//project/file.txt")`
```

## Multi-Pass Rendering

The rendering system processes templates in multiple passes to handle nested block references:

**Pass 1:** Load main template
```markdown
^{^{ blocks/header ^}^}
^{^{ blocks/content ^}^}
```

**Pass 2:** Blocks loaded and inserted
```markdown
# Welcome

^{^{ blocks/content/details ^}^}

Hello, ^{^{ user_name ^}^}!
```

**Pass 3:** Newly introduced blocks loaded
```markdown
# Welcome

Detailed information here...

Hello, Alice!
```

**Pass 4:** No new expressions, rendering complete

This recursive rendering allows blocks to reference blocks, creating a powerful composition system.

## Block Naming Conventions

### Tool-Specific Blocks

**Pattern:** `blocks/tools/[provider]/[tool_source_name]/[purpose]`

**Examples:**
- `blocks/tools/agent_c/workspace/usage_guidelines`
- `blocks/tools/agent_c/git/workflow_instructions`
- `blocks/tools/custom/api/authentication_guide`

### Agent Instructions

**Pattern:** `blocks/agents/[agent_name]/[section]`

**Examples:**
- `blocks/agents/coding_assistant/core_rules`
- `blocks/agents/data_analyst/analysis_guidelines`

### Shared Content

**Pattern:** `blocks/[category]/[topic]`

**Examples:**
- `blocks/core/base_instructions`
- `blocks/formatting/markdown_rules`
- `blocks/security/data_handling`

### State-Based Blocks

**Pattern:** `blocks/[category]/[state_name]_[purpose]`

Used with state machines:

**Examples:**
- `blocks/help/basic_mode`
- `blocks/help/detailed_mode`
- `blocks/help/expert_mode`

## Missing Block Handling

If a block reference can't be resolved, the system outputs:

```
MISSING INSTRUCTION BLOCK `blocks/path/to/missing_block`
```

**This helps you:**
- Identify typos in block paths
- Catch missing files
- Debug template issues

**Check for:**
- Correct path (relative to `blocks/` directory)
- No file extension in reference
- File exists at expected location
- No typos in the path

## Skip Blocks: Preventing Duplication

Sometimes you want to **prevent a block from rendering** in tool instructions without including its content in the main prompt.

### The `skip/` Prefix

```markdown
^{^{ skip/blocks/tools/workspace/basic_usage ^}^}
```

This tells the rendering system:
- Mark this block as "used" 
- Don't render its content here
- Skip it in tool instructions later

### Why Use Skip Blocks?

Consider this scenario:

**Agent Template:**
```markdown
You are a workspace assistant.

# Basic Operations

- Use UNC paths: //workspace/path
- Check paths exist first
- Handle errors gracefully

^{^{ skip/blocks/tools/workspace/basic_usage ^}^}
```

**Tool Source:**
```python
class WorkspaceTools(Toolset):
    agent_instructions = "blocks/tools/workspace/all_instructions"
```

**`blocks/tools/workspace/all_instructions.md`:**
```markdown
^{^{ blocks/tools/workspace/basic_usage ^}^}
^{^{ blocks/tools/workspace/advanced_patterns ^}^}
^{^{ blocks/tools/workspace/error_handling ^}^}
```

**Result:**
- The main prompt includes the basic usage instructions directly (as written text)
- The `skip/` prevents those instructions from appearing again in tool instructions
- The tool instructions only include advanced patterns and error handling

### When to Use Skip Blocks

✅ **Use skip blocks when:**
- You've included instructions directly in the main prompt
- You want to prevent duplication
- The same block is referenced in both main prompt and tool instructions

❌ **Don't use skip blocks when:**
- The block isn't referenced elsewhere
- You actually want the content to render
- You're using progressive disclosure (handled automatically)

## Progressive Disclosure and Automatic Deduplication

The rendering system automatically prevents blocks from appearing twice:

### How It Works

1. **Main Prompt Renders First**
   - All referenced blocks are marked as "used"
   
2. **Tool Instructions Render Second**
   - Blocks already marked as "used" are skipped
   - Only new blocks are included

### Example

**Agent Template:**
```markdown
You are a coding assistant.

^{^{ blocks/coding/general_guidelines ^}^}
^{^{ blocks/coding/python_style ^}^}
```

**Python Linter Tool:**
```python
class PythonLinterTools(Toolset):
    agent_instructions = "blocks/tools/linting/python_instructions"
```

**`blocks/tools/linting/python_instructions.md`:**
```markdown
# Python Linting Instructions

^{^{ blocks/coding/python_style ^}^}

When using lint tools:
- Run linting before committing
- Fix errors before warnings
```

**Result:**
- Main prompt includes both general guidelines and python style
- Tool instructions would normally include python style again
- **Automatic deduplication:** The python style block is skipped in tool instructions
- Tool instructions only show the linting-specific guidance

**No `skip/` needed!** The system handles this automatically.

## Block Composition Patterns

### Pattern: Layered Instructions

**Main Template:**
```markdown
^{^{ blocks/core/base_instructions ^}^}
^{^{ blocks/domain/specific_knowledge ^}^}
```

**`blocks/core/base_instructions.md`:**
```markdown
# Core Instructions

Be helpful, clear, and accurate.

^{^{ blocks/core/communication_style ^}^}
^{^{ blocks/core/formatting_rules ^}^}
```

This creates a hierarchy of instructions.

### Pattern: Conditional Block Loading

```markdown
^{^% if context.chat_user.groups.contains("admin") ^%^}
  ^{^{ blocks/admin/features ^}^}
^{^% endif ^%^}

^{^% context.when_block(debug_mode, "blocks/debug/verbose_output") ^%^}
```

### Pattern: State-Based Blocks

```markdown
^{^% context.machine_state_block('help_level', 'help/', '_mode') ^%^}
```

This renders:
- `blocks/help/basic_mode` when state is "basic"
- `blocks/help/detailed_mode` when state is "detailed"
- `blocks/help/expert_mode` when state is "expert"

### Pattern: Dynamic Block Selection

```markdown
^{^% for workspace in workspaces ^%^}
  ## ^{^{ workspace.name ^}^}
  
  ^{^{ blocks/workspace/^{^{ workspace.name ^}^}/guide ^}^}
^{^% endfor ^%^}
```

### Pattern: Fallback Content

```markdown
^{^% if custom_instructions ^%^}
  ^{^{ blocks/custom/^{^{ custom_instructions ^}^} ^}^}
^{^% else ^%^}
  ^{^{ blocks/default/instructions ^}^}
^{^% endif ^%^}
```

## Best Practices

### ✅ DO:

1. **Organize Hierarchically**

```
blocks/
├── core/
│   ├── base_instructions.md
│   └── formatting_rules.md
├── tools/
│   ├── workspace/
│   │   ├── guidelines.md
│   │   └── examples.md
│   └── git/
│       └── workflow.md
└── domain/
    └── coding/
        ├── python_style.md
        └── javascript_style.md
```

2. **Keep Blocks Focused**

Each block should have a single, clear purpose.

3. **Use Descriptive Names**

`blocks/tools/workspace/unc_path_guidelines` not `blocks/tools/workspace/thing1`

4. **Document Dependencies**

When blocks reference other blocks, document it:

```markdown
<!-- Requires: blocks/tools/git/basics -->
<!-- Provides: Advanced git workflow patterns -->
```

5. **Test Block References**

Verify paths are correct - typos result in "MISSING INSTRUCTION BLOCK" errors.

### ❌ DON'T:

1. **Create Monolithic Blocks**

Don't put everything in one giant block. Break it into focused pieces.

2. **Create Deep Nesting**

Avoid blocks referencing blocks referencing blocks 5+ levels deep.

3. **Forget Extensions in Paths**

Reference: `blocks/core/instructions` not `blocks/core/instructions.md`

4. **Duplicate Content**

If you find yourself copying the same text across multiple blocks, extract it to a shared block.

5. **Overuse Skip Blocks**

Let automatic deduplication work for you. Only use `skip/` when you're directly including content.

## Troubleshooting

**"MISSING INSTRUCTION BLOCK" Error**

Check:
- ✅ Path is correct (no extension)
- ✅ File exists at that location
- ✅ No typos in the path
- ✅ Path is relative to `blocks/` directory

**Block Content Not Rendering**

Check:
- ✅ Block reference uses correct syntax: `^{^{ blocks/path ^}^}`
- ✅ Not using `skip/` prefix unintentionally
- ✅ No errors in the block itself

**Block Appears Twice**

- Should be automatically deduplicated if referenced in main prompt
- Use `skip/` prefix in main prompt if you want to include content directly

**Block Variables Not Rendering**

- Blocks are rendered in the same context as the template that references them
- All context objects and variables are available
- Multi-pass rendering allows blocks to reference blocks

## Summary

The block system provides:

- **Reusable instruction fragments** stored as files
- **Two storage locations**: system blocks and workspace blocks
- **Two file formats**: Markdown and YAML
- **Path-based references**: `blocks/category/name`
- **Recursive rendering**: Blocks can reference blocks
- **Automatic deduplication**: Progressive disclosure prevents repetition
- **Skip blocks**: Explicit control over what renders where
- **Flexible composition**: Build complex prompts from simple pieces

Master the block system to create maintainable, modular, and efficient agent prompts!
