# Expression Syntax

## Three Types of Expressions

The prompt rendering system uses three delimiter types for different purposes:

### 1. Variable Expressions: `^{^{ expression ^}^}`

Used for **substituting values** into templates. The expression is evaluated and converted to a string.

**Examples:**

```markdown
User Name: ^{^{ context.chat_user.user_name ^}^}
Workspace Count: ^{^{ len(context.chat_user.workspace_list) ^}^}
Session Type: ^{^{ "Clone" if context.chat_session.is_clone_session else "Prime" ^}^}
Timestamp: ^{^{ context.timestamp ^}^}
```

**What You Can Put Inside:**

- Variable references: `^{^{ my_variable ^}^}`
- Attribute access: `^{^{ context.chat_user.email ^}^}`
- Method calls: `^{^{ len(workspaces) ^}^}`
- Python expressions: `^{^{ 5 + 3 ^}^}`
- Inline conditionals: `^{^{ "Yes" if condition else "No" ^}^}`
- String operations: `^{^{ user_name.upper() ^}^}`

### 2. Statement Expressions: `^{^% statement ^%^}`

Used for **control flow** (conditionals, loops) and **helper function calls**.

**Conditionals:**

```markdown
^{^% if context.chat_user.groups.contains("admin") ^%^}
  Administrator features enabled
^{^% elif context.chat_user.groups.contains("moderator") ^%^}
  Moderator features enabled
^{^% else ^%^}
  Standard features only
^{^% endif ^%^}
```

**Loops:**

```markdown
^{^% for workspace in context.chat_user.workspace_list ^%^}
  * ^{^{ workspace.name ^}^}: ^{^{ workspace.description ^}^}
^{^% endfor ^%^}
```

**Helper Functions:**

```markdown
^{^% context.when_block(condition, "blocks/path/to/block") ^%^}
^{^% context.machine_state_block('help_level', 'help/', '_mode') ^%^}
```

### 3. Async Expressions: `^{~ expression ~}`

Used for **asynchronous operations** (rarely needed in prompt rendering).

```markdown
^{~ await some_async_function() ~}
```

**Note:** You'll almost never need async expressions in prompt templates. The system handles async operations internally.

## Using Python in Expressions

You can use full Python syntax within expressions:

### Operators

```markdown
Math: ^{^{ 10 + 5 ^}^}
Comparison: ^{^{ count > 10 ^}^}
Boolean: ^{^{ has_admin and is_active ^}^}
String concat: ^{^{ first_name + " " + last_name ^}^}
```

### Built-in Functions

```markdown
Length: ^{^{ len(workspaces) ^}^}
Type check: ^{^{ isinstance(value, str) ^}^}
Any/All: ^{^{ any(ws.active for ws in workspaces) ^}^}
Range: ^{^% for i in range(1, 6) ^%^}Item ^{^{ i ^}^}^{^% endfor ^%^}
```

### Safe Navigation

Use `.get()` for dictionaries to avoid KeyError:

```markdown
^{^{ context.chat_user.metadata.get("experience_level", "beginner") ^}^}
^{^{ context.chat_session.metadata.get("debug_mode") ^}^}
```

Use `or` for fallback values:

```markdown
^{^{ context.chat_user.first_name or "User" ^}^}
^{^{ context.chat_session.session_name or "Unnamed Session" ^}^}
```

### Method Calls

```markdown
String methods: ^{^{ user_name.upper() ^}^}
List methods: ^{^{ ", ".join(workspace_names) ^}^}
Custom methods: ^{^{ context.workspace_tool.render_workspace_list() ^}^}
```

## Common Patterns

### Pattern: Optional Text

Show text only if a condition is true:

```markdown
^{^{ "Premium features enabled" if user.is_premium else "" ^}^}

^{^% if context.chat_user.email ^%^}
  Contact: ^{^{ context.chat_user.email ^}^}
^{^% endif ^%^}
```

### Pattern: Inline Conditional

Choose between two values:

```markdown
Session Type: ^{^{ context.iff(context.chat_session.is_clone_session, "Clone", "Prime") ^}^}
```

Or use Python's inline conditional:

```markdown
Status: ^{^{ "Active" if is_active else "Inactive" ^}^}
Level: ^{^{ "Expert" if experience > 5 else "Intermediate" if experience > 2 else "Beginner" ^}^}
```

### Pattern: Safe Defaults

Provide fallback values for missing data:

```markdown
Name: ^{^{ context.chat_user.first_name or "User" ^}^}
Description: ^{^{ workspace.description or "No description available" ^}^}
```

### Pattern: Count Items

```markdown
You have ^{^{ len(context.chat_user.workspace_list) ^}^} workspace(s) available.
Found ^{^{ len(search_results) ^}^} result(s).
```

### Pattern: Check Membership

```markdown
^{^% if "admin" in context.chat_user.groups ^%^}
  Admin panel available
^{^% endif ^%^}

^{^{ "Yes" if "github" in enabled_integrations else "No" ^}^}
```

## Context Helper Methods

The context object provides convenient helper methods designed for use in expressions:

### Conditional Rendering

**`iff(condition, true_value, false_value="")`**

Inline if/else for values:

```markdown
^{^{ context.iff(is_admin, "Administrator", "User") ^}^}
^{^{ context.iff(has_email, "Contact: " + email, "") ^}^}
```

**`when(condition, text)`**

Return text if condition is truthy:

```markdown
^{^{ context.when(debug_mode, "Debug mode is ON") ^}^}
^{^{ context.when(len(warnings) > 0, f"You have {len(warnings)} warnings") ^}^}
```

**`unless(condition, text)`**

Return text if condition is falsy:

```markdown
^{^{ context.unless(context.chat_session.session_name, "⚠️ Session has no name!") ^}^}
```

### Conditional Block Inclusion

**`when_block(condition, block_path)`**

Include a block only if condition is true:

```markdown
^{^% context.when_block(context.chat_user.groups.contains("admin"), "blocks/admin/features") ^%^}
^{^% context.when_block(debug_mode, "blocks/debug/verbose_info") ^%^}
```

**`unless_block(condition, block_path)`**

Include a block only if condition is false:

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

This renders:
- `blocks/instructions/mode_clone` in clone sessions
- `blocks/instructions/mode_prime` in prime sessions

## Escape Sequences

### When to Escape

When you're writing **documentation** or **examples within blocks** that contain template syntax, you need to escape the braces to prevent them from being evaluated.

### How to Escape

Use `^{` and `^}` instead of regular braces. During the final rendering pass, these are converted to regular braces:

```markdown
To reference a block, use: ^^{ blocks/path/to/block }

A variable expression looks like: ^^{^{ variable_name ^}^}
```

**Important:** This is ONLY needed when writing examples within blocks. Regular template usage doesn't require escaping.

## Expression Evaluation Order

1. **Expressions are evaluated left-to-right, top-to-bottom**
2. **Block references are loaded** and their content inserted
3. **Newly introduced expressions** are evaluated in the next pass
4. **This repeats** until no new expressions remain

Example:

**Pass 1:**
```markdown
^{^{ blocks/header ^}^}
^{^{ greeting ^}^}
```

**After Pass 1:**
```markdown
# Welcome

Hello, ^{^{ context.chat_user.user_name ^}^}!
```

**Pass 2:**
```markdown
# Welcome

Hello, Alice!
```

## Best Practices

### ✅ DO:

- Use `^{^{ ^}^}` for values and substitutions
- Use `^{^% ^%^}` for control flow
- Use `.get()` for safe dictionary access
- Provide fallback values with `or`
- Keep expressions simple and readable
- Use context helper methods for common patterns

### ❌ DON'T:

- Use async expressions unless absolutely necessary
- Put complex logic in templates (use helper functions instead)
- Forget to handle missing data (KeyError, AttributeError)
- Mix expression types unnecessarily
- Create overly complex nested expressions

## Troubleshooting

**Error: `name 'X' is not defined`**

The variable doesn't exist in the render context. Check:
- Is it provided via `populate_render_variables()`?
- Is the path correct? (`context.chat_user.user_name` not `context.user.name`)
- Use `.get()` for optional values

**Error: `NoneType has no attribute...`**

You're accessing an attribute on a None value. Use:
```markdown
^{^{ context.chat_user.email or "No email" ^}^}
^{^{ workspace.description if workspace else "No workspace" ^}^}
```

**Expression Not Evaluating**

Check:
- Correct delimiters? `^{^{ ^}^}` not `^{ }`
- Properly closed? Every `^{^{` needs a matching `}^}`
- Valid Python syntax?

**Value Shows as `~@@ ERROR evaluating...`**

There was an exception during evaluation. Check the error message for details about what went wrong.

## Summary

- **`^{^{ expression ^}^}`** - Substitute values
- **`^{^% statement ^%^}`** - Control flow and helpers
- **`^{~ async ~}`** - Async operations (rare)
- Use full Python syntax within expressions
- Context provides helper methods for common patterns
- Escape with `^{` and `^}` when showing examples
- Keep expressions simple and handle missing data gracefully
