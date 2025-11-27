# Control Flow in Templates

## Overview

The template engine supports control flow structures that allow you to conditionally render content and iterate over collections. This makes prompts dynamic and context-aware.

## Conditional Rendering: `^{^% if ^%^}`

### Basic If Statement

```markdown
^{^% if context.chat_user.groups.contains("admin") ^%^}
  ## Administrator Panel
  
  You have access to administrative features.
^{^% endif ^%^}
```

### If/Else

```markdown
^{^% if context.chat_session.is_clone_session ^%^}
  This is a focused work session cloned from the main conversation.
^{^% else ^%^}
  This is the main conversation session.
^{^% endif ^%^}
```

### If/Elif/Else

```markdown
^{^% if experience_level == "expert" ^%^}
  ## Expert Mode
  ^{^{ blocks/help/expert_guidance ^}^}
^{^% elif experience_level == "intermediate" ^%^}
  ## Intermediate Mode
  ^{^{ blocks/help/intermediate_guidance ^}^}
^{^% else ^%^}
  ## Beginner Mode
  ^{^{ blocks/help/beginner_guidance ^}^}
^{^% endif ^%^}
```

### Nested Conditionals

```markdown
^{^% if workspaces ^%^}
  ^{^% if len(workspaces) == 1 ^%^}
    You have one workspace: **^{^{ workspaces[0].name ^}^}**
  ^{^% else ^%^}
    You have ^{^{ len(workspaces) ^}^} workspaces available.
  ^{^% endif ^%^}
^{^% else ^%^}
  ⚠️ No workspaces configured.
^{^% endif ^%^}
```

## Iteration: `^{^% for ^%^}`

### Basic Loop

```markdown
^{^% for workspace in context.chat_user.workspace_list ^%^}
  * **^{^{ workspace.name ^}^}**: ^{^{ workspace.description ^}^}
^{^% endfor ^%^}
```

### Loop with Attributes

```markdown
^{^% for tool in context.tool_collection.tool_list ^%^}
  * ^{^{ tool.name ^}^} - ^{^{ tool.description ^}^}
^{^% endfor ^%^}
```

### Dictionary Iteration

```markdown
^{^% for key, value in config.items() ^%^}
  ^{^{ key ^}^}: ^{^{ value ^}^}
^{^% endfor ^%^}
```

### Iteration with Index

```markdown
^{^% for item in items ^%^}
  ^{^{ loop.index ^}^}. ^{^{ item.name ^}^}
^{^% endfor ^%^}
```

## Loop Variables

Inside a `^{^% for ^%^}` loop, you have access to a special `loop` object with useful properties:

### Available Properties

- **`^{^{ loop.index ^}^}`** - Current iteration (1-indexed)
- **`^{^{ loop.index0 ^}^}`** - Current iteration (0-indexed)
- **`^{^{ loop.first ^}^}`** - `True` if this is the first iteration
- **`^{^{ loop.last ^}^}`** - `True` if this is the last iteration
- **`^{^{ loop.length ^}^}`** - Total number of items in the collection

### Examples Using Loop Variables

**Numbered List:**

```markdown
^{^% for task in tasks ^%^}
  ^{^{ loop.index ^}^}. ^{^{ task.title ^}^}
^{^% endfor ^%^}
```

Output:
```
1. Review code
2. Write tests
3. Deploy
```

**Separators Between Items:**

```markdown
^{^% for workspace in workspaces ^%^}
  ## ^{^{ workspace.name ^}^}
  
  ^{^{ workspace.description ^}^}
  
  ^{^% if not loop.last ^%^}
  ---
  ^{^% endif ^%^}
^{^% endfor ^%^}
```

**First Item Special Handling:**

```markdown
^{^% for item in items ^%^}
  ^{^% if loop.first ^%^}
    **Primary**: ^{^{ item.name ^}^}
  ^{^% else ^%^}
    ^{^{ item.name ^}^}
  ^{^% endif ^%^}
^{^% endfor ^%^}
```

**Show Count on Last Item:**

```markdown
^{^% for feature in features ^%^}
  * ^{^{ feature ^}^}
  ^{^% if loop.last ^%^}
  
  (^{^{ loop.length ^}^} features total)
  ^{^% endif ^%^}
^{^% endfor ^%^}
```

## Combining Control Flow

### If Inside For

```markdown
^{^% for workspace in workspaces ^%^}
  ^{^% if workspace.active ^%^}
    * **^{^{ workspace.name ^}^}** ✓ (Active)
  ^{^% else ^%^}
    * ^{^{ workspace.name ^}^}
  ^{^% endif ^%^}
^{^% endfor ^%^}
```

### For Inside If

```markdown
^{^% if len(warnings) > 0 ^%^}
  ## Warnings
  
  ^{^% for warning in warnings ^%^}
    ⚠️ ^{^{ warning.message ^}^}
  ^{^% endfor ^%^}
^{^% endif ^%^}
```

### Nested Loops

```markdown
^{^% for category in categories ^%^}
  ## ^{^{ category.name ^}^}
  
  ^{^% if category.items ^%^}
    ^{^% for item in category.items ^%^}
      ^{^% if loop.first ^%^}
        Available items:
      ^{^% endif ^%^}
      
      ^{^{ loop.index ^}^}. **^{^{ item.name ^}^}** - ^{^{ item.description ^}^}
      
      ^{^% if loop.last ^%^}
        (^{^{ loop.length ^}^} total)
      ^{^% endif ^%^}
    ^{^% endfor ^%^}
  ^{^% else ^%^}
    *No items in this category*
  ^{^% endif ^%^}
  
  ^{^% if not loop.last ^%^}
  ---
  ^{^% endif ^%^}
^{^% endfor ^%^}
```

## Common Patterns

### Pattern: Empty State Handling

```markdown
^{^% if items ^%^}
  ^{^% for item in items ^%^}
    * ^{^{ item ^}^}
  ^{^% endfor ^%^}
^{^% else ^%^}
  *No items to display*
^{^% endif ^%^}
```

### Pattern: Conditional Section

```markdown
^{^% if section_enabled ^%^}
  ## Section Title
  
  ^{^{ blocks/section/content ^}^}
^{^% endif ^%^}
```

### Pattern: List with Comma Separators

```markdown
Workspaces: ^{^% for ws in workspaces ^%^}^{^{ ws.name ^}^}^{^% if not loop.last ^%^}, ^{^% endif ^%^}^{^% endfor ^%^}
```

Output: `Workspaces: alpha, beta, gamma`

### Pattern: Tiered Information

```markdown
^{^% if user_level >= 3 ^%^}
  ^{^{ blocks/advanced/features ^}^}
  
  ^{^% if user_level >= 5 ^%^}
    ^{^{ blocks/expert/features ^}^}
  ^{^% endif ^%^}
^{^% endif ^%^}
```

### Pattern: Progressive Disclosure by Count

```markdown
^{^% if len(workspaces) <= 3 ^%^}
  ^{^% for workspace in workspaces ^%^}
    ## ^{^{ workspace.name ^}^}
    ^{^{ blocks/workspace/^{^{ workspace.name ^}^}/detailed_info ^}^}
  ^{^% endfor ^%^}
^{^% else ^%^}
  You have ^{^{ len(workspaces) ^}^} workspaces. Use workspace tools to see details.
^{^% endif ^%^}
```

### Pattern: Grouped Content

```markdown
^{^% for group in groups ^%^}
  ### ^{^{ group.title ^}^}
  
  ^{^% for item in group.items ^%^}
    * ^{^{ item ^}^}
  ^{^% endfor ^%^}
  
  ^{^% if not loop.last ^%^}
  ---
  ^{^% endif ^%^}
^{^% endfor ^%^}
```

## Working with Context Objects

### Iterating Over Workspaces

```markdown
^{^% for workspace in context.chat_user.workspace_list ^%^}
  * **^{^{ workspace.name ^}^}**: ^{^{ workspace.description ^}^}
  ^{^% if workspace.name == context.chat_session.active_workspace.name ^%^}
    (Active)
  ^{^% endif ^%^}
^{^% endfor ^%^}
```

### Iterating Over Tool Sources

```markdown
^{^% for tool_source in context.tool_collection.tool_source_instances.values() ^%^}
  ^{^% if tool_source.valid ^%^}
    ## ^{^{ tool_source.name ^}^}
    
    ^{^% if tool_source.agent_instructions ^%^}
      ^{^{ tool_source.agent_instructions ^}^}
    ^{^% endif ^%^}
  ^{^% endif ^%^}
^{^% endfor ^%^}
```

### Conditional on User Groups

```markdown
^{^% if context.chat_user.groups.contains("developer") ^%^}
  ## Developer Tools
  
  ^{^% for tool in developer_tools ^%^}
    * ^{^{ tool.name ^}^}
  ^{^% endfor ^%^}
^{^% endif ^%^}
```

## Conditions with Expressions

You can use full Python expressions in conditions:

### Complex Conditions

```markdown
^{^% if len(workspaces) > 1 and context.chat_user.groups.contains("admin") ^%^}
  Multi-workspace admin features available
^{^% endif ^%^}
```

### Method Calls

```markdown
^{^% if context.chat_user.get_env("DEBUG_MODE") ^%^}
  Debug mode is enabled
^{^% endif ^%^}
```

### Membership Testing

```markdown
^{^% if "github" in enabled_integrations ^%^}
  GitHub integration is active
^{^% endif ^%^}
```

### Comparisons

```markdown
^{^% if experience_level >= 5 ^%^}
  ^{^{ blocks/expert/content ^}^}
^{^% elif experience_level >= 3 ^%^}
  ^{^{ blocks/intermediate/content ^}^}
^{^% else ^%^}
  ^{^{ blocks/beginner/content ^}^}
^{^% endif ^%^}
```

## Limitations

### What's Supported

✅ `^{^% if ^%^}` / `^{^% elif ^%^}` / `^{^% else ^%^}` / `^{^% endif ^%^}`  
✅ `^{^% for var in iterable ^%^}` / `^{^% endfor ^%^}`  
✅ `^{^% for key, value in dict.items() ^%^}` / `^{^% endfor ^%^}`  
✅ Nested structures (if inside for, for inside if)  
✅ Loop variables (`loop.index`, `loop.first`, `loop.last`, etc.)  
✅ All Python expressions in conditions  

### What's NOT Supported

❌ `^{^% while ^%^}` loops  
❌ `^{^% set ^%^}` variable assignment within templates  
❌ `^{^% macro ^%^}` definitions  
❌ `^{^% extends ^%^}` / `^{^% block ^%^}` template inheritance  

For features that aren't supported, use:
- Python helper functions via `extend_context()`
- Pre-computed values via `populate_render_variables()`

## Best Practices

### ✅ DO:

1. **Check for Empty Collections:**

```markdown
^{^% if items ^%^}
  ^{^% for item in items ^%^}
    * ^{^{ item ^}^}
  ^{^% endfor ^%^}
^{^% else ^%^}
  No items available
^{^% endif ^%^}
```

2. **Use Loop Variables:**

```markdown
^{^% for item in items ^%^}
  ^{^{ loop.index ^}^}. ^{^{ item ^}^}^{^% if not loop.last ^%^}, ^{^% endif ^%^}
^{^% endfor ^%^}
```

3. **Provide Fallbacks:**

```markdown
^{^% if workspace.description ^%^}
  ^{^{ workspace.description ^}^}
^{^% else ^%^}
  *No description available*
^{^% endif ^%^}
```

4. **Keep Conditions Simple:**

```markdown
^{^% if user.is_admin ^%^}
  Admin content
^{^% endif ^%^}
```

5. **Use Meaningful Variable Names:**

```markdown
^{^% for workspace in workspaces ^%^}
  ^{^{ workspace.name ^}^}
^{^% endfor ^%^}
```

### ❌ DON'T:

1. **Create Overly Complex Conditions:**

```markdown
^{^% if user.role == "admin" and user.active and len(user.permissions) > 5 and not user.locked ^%^}
  ...
^{^% endif ^%^}
```

Instead, compute this in Python:
```python
def populate_render_variables(self, context, data):
    data["has_full_admin_access"] = self._check_full_admin_access(context.chat_user)
```

2. **Forget to Handle Empty Cases:**

```markdown
^{^% for item in items ^%^}
  * ^{^{ item ^}^}
^{^% endfor ^%^}
```

Better:
```markdown
^{^% if items ^%^}
  ^{^% for item in items ^%^}
    * ^{^{ item ^}^}
  ^{^% endfor ^%^}
^{^% else ^%^}
  No items found
^{^% endif ^%^}
```

3. **Shadow Loop Variables:**

```markdown
^{^% for item in outer_list ^%^}
  ^{^% for item in inner_list ^%^}  ^{^# Don't reuse 'item'!  ^#^}
    ...
  ^{^% endfor ^%^}
^{^% endfor ^%^}
```

Use different names:
```markdown
^{^% for outer in outer_list ^%^}
  ^{^% for inner in inner_list ^%^}
    ^{^{ outer ^}^} - ^{^{ inner ^}^}
  ^{^% endfor ^%^}
^{^% endfor ^%^}
```

## Troubleshooting

**Error: "name 'X' is not defined"**

The variable doesn't exist in scope. Make sure:
- The variable is provided in the render context
- You're not trying to access a variable outside its loop

**Loop Variable Not Working**

Make sure you're inside a `^{^% for ^%^}` loop. `loop.index` is only available within loops.

**Condition Always True/False**

Check your logic:
```markdown
^{^% if workspaces ^%^}  ^{^# Truthy if list is not empty  ^#^}
^{^% if len(workspaces) > 0 ^%^}  ^{^# Explicit length check  ^#^}
```

**Nested Loop Variables Conflict**

Each nested loop has its own `loop` object. If you need the outer loop's index, save it:

```markdown
^{^% for outer in outer_list ^%^}
  Outer index: ^{^{ loop.index ^}^}
  ^{^% for inner in inner_list ^%^}
    Inner index: ^{^{ loop.index ^}^}
  ^{^% endfor ^%^}
^{^% endfor ^%^}
```

## Summary

Control flow makes templates dynamic and context-aware:

- **`^{^% if ^%^}`** - Conditional rendering
- **`^{^% for ^%^}`** - Iteration over collections
- **`loop` object** - Metadata about current iteration
- **Nesting** - Combine structures for complex logic
- **Python expressions** - Full power of Python in conditions
- **Best practices** - Handle empty states, use loop variables, keep conditions simple

Master control flow to create prompts that adapt to any situation!
