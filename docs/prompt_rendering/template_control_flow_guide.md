# Template Control Flow Guide

## Overview

The template engine now supports `{% if %}` conditionals and `{% for %}` loops while maintaining full backward compatibility with existing templates.

## Quick Reference

### Conditionals

```jinja
{# Simple if #}
{% if condition %}
  Content when true
{% endif %}

{# If/else #}
{% if user.is_admin %}
  Admin content
{% else %}
  User content
{% endif %}

{# If/elif/else #}
{% if role == "admin" %}
  Administrator
{% elif role == "moderator" %}
  Moderator
{% else %}
  User
{% endif %}
```

### Loops

```jinja
{# Simple loop #}
{% for item in items %}
  - {{ item }}
{% endfor %}

{# Loop with attributes #}
{% for workspace in workspaces %}
  * {{ workspace.name }}: {{ workspace.description }}
{% endfor %}

{# Loop with index #}
{% for item in items %}
  {{ loop.index }}. {{ item }}
{% endfor %}

{# Dictionary iteration #}
{% for key, value in config.items() %}
  {{ key }}: {{ value }}
{% endfor %}
```

### Loop Variables

Inside a `{% for %}` loop, you have access to a `loop` object:

- `{{ loop.index }}` - Current iteration (1-indexed)
- `{{ loop.index0 }}` - Current iteration (0-indexed)
- `{{ loop.first }}` - `True` if first iteration
- `{{ loop.last }}` - `True` if last iteration
- `{{ loop.length }}` - Total number of items

### Nested Structures

```jinja
{% if workspaces %}
  Available workspaces:
  {% for ws in workspaces %}
    {% if ws.active %}
      * {{ ws.name }} (ACTIVE)
    {% else %}
      * {{ ws.name }}
    {% endif %}
  {% endfor %}
{% else %}
  No workspaces available
{% endif %}
```

## Complete Examples

### Example 1: Conditional Block Loading

```jinja
# Agent Instructions

{% if context.chat_user.is_admin %}
  {% include "blocks/admin/features" %}
{% endif %}

{% include "blocks/standard/features" %}
```

### Example 2: Tool List with Conditionals

```jinja
## Available Tools

{% if tools %}
  {% for tool in tools %}
    {% if tool.valid %}
      * **{{ tool.name }}** ✓ Ready
    {% else %}
      * **{{ tool.name }}** ❌ Not available
    {% endif %}
  {% endfor %}
{% else %}
  *No tools configured*
{% endif %}
```

### Example 3: Workspace Information

```jinja
# Workspace Guide

{% if workspaces | length == 0 %}
  ⚠️ No workspaces available.
{% elif workspaces | length == 1 %}
  You have one workspace: **{{ workspaces[0].name }}**
  
  {{ blocks/workspace/{{ workspaces[0].name }}/guide }}
{% else %}
  You have {{ workspaces | length }} workspaces:
  
  {% for workspace in workspaces %}
    ## {{ loop.index }}. {{ workspace.name }}
    
    {{ blocks/workspace/{{ workspace.name }}/guide }}
    
    {% if not loop.last %}
    ---
    {% endif %}
  {% endfor %}
{% endif %}
```

### Example 4: Dynamic Tool Instructions

```jinja
# Tool Instructions

{% for tool_source in context.tool_collection.tool_source_instances.values() %}
  {% if tool_source.valid %}
    ## {{ tool_source.name }}
    
    {% if tool_source.agent_instructions %}
      {{ tool_source.agent_instructions }}
    {% else %}
      *No specific instructions for this tool*
    {% endif %}
    
    {% if not loop.last %}
    ---
    {% endif %}
  {% endif %}
{% endfor %}
```

### Example 5: Nested Loops

```jinja
{% for category in categories %}
  ## {{ category.name }}
  
  {% if category.items %}
    {% for item in category.items %}
      {% if loop.first %}
        Available items:
      {% endif %}
      
      {{ loop.index }}. **{{ item.name }}** - {{ item.description }}
      
      {% if loop.last %}
        ({{ loop.length }} total)
      {% endif %}
    {% endfor %}
  {% else %}
    *No items in this category*
  {% endif %}
  
  {% if not loop.last %}
  ---
  {% endif %}
{% endfor %}
```

## Combining with Existing Features

### Block References Work Inside Control Flow

```jinja
{% if show_workspace_guide %}
  {{ blocks/workspace/guide }}
{% endif %}

{% for tool_name in active_tools %}
  {{ blocks/tools/{{ tool_name }}/instructions }}
{% endfor %}
```

### Context Helpers Work Too

```jinja
{% if context.chat_user.is_admin %}
  {{ context.when_block(has_warnings, "blocks/admin/warnings") }}
{% endif %}

{% for workspace in workspaces %}
  Name: {{ workspace.name }}
  Role: {{ context.iff(workspace.active, "Active", "Inactive") }}
{% endfor %}
```

### Expressions Work Everywhere

```jinja
{% if len(workspaces) > 5 %}
  You have many workspaces ({{ len(workspaces) }} total).
{% endif %}

{% for i in range(1, count + 1) %}
  Item {{ i }} of {{ count }}
{% endfor %}
```

## Best Practices

### 1. Check for Empty Collections

```jinja
{# Good #}
{% if items %}
  {% for item in items %}
    {{ item }}
  {% endfor %}
{% else %}
  No items available
{% endif %}

{# Also good #}
{% if items | length > 0 %}
  Found {{ items | length }} items
{% endif %}
```

### 2. Use Loop Variables

```jinja
{# Good - uses loop.last to avoid trailing separator #}
{% for item in items %}
  {{ item }}{% if not loop.last %}, {% endif %}
{% endfor %}

{# Good - uses loop.index for numbering #}
{% for item in items %}
  {{ loop.index }}. {{ item }}
{% endfor %}
```

### 3. Provide Fallbacks

```jinja
{# Good - handles missing data #}
{% if workspace.description %}
  {{ workspace.description }}
{% else %}
  *No description available*
{% endif %}
```

### 4. Keep Conditions Simple

```jinja
{# Good - simple, readable #}
{% if user.is_admin %}
  Admin panel
{% endif %}

{# Avoid - complex expression #}
{% if user.role == "admin" and user.active and len(user.permissions) > 5 %}
  ...
{% endif %}
```

### 5. Use Meaningful Variable Names

```jinja
{# Good #}
{% for workspace in workspaces %}
  {{ workspace.name }}
{% endfor %}

{# Less clear #}
{% for ws in workspaces %}
  {{ ws.name }}
{% endfor %}
```

## Common Patterns

### Pattern: List with Separators

```jinja
{% for item in items %}
  {{ item }}
  {% if not loop.last %}---{% endif %}
{% endfor %}
```

### Pattern: Conditional Section

```jinja
{% if section_enabled %}
  ## Section Title
  
  {{ blocks/section/content }}
{% endif %}
```

### Pattern: Empty State

```jinja
{% if items %}
  {% for item in items %}
    - {{ item }}
  {% endfor %}
{% else %}
  *No items to display*
{% endif %}
```

### Pattern: Grouped Content

```jinja
{% for group in groups %}
  ### {{ group.title }}
  
  {% for item in group.items %}
    * {{ item }}
  {% endfor %}
{% endfor %}
```

## Limitations

### What's Supported

✅ `{% if %}` / `{% elif %}` / `{% else %}` / `{% endif %}`  
✅ `{% for var in iterable %}` / `{% endfor %}`  
✅ `{% for key, value in dict.items() %}` / `{% endfor %}`  
✅ Nested structures (if inside for, for inside if)  
✅ Loop variables (`loop.index`, `loop.first`, `loop.last`, etc.)  
✅ All existing expression syntax (`{{ }}`, `{~ ~}`)  
✅ Slash notation (`{{ blocks/guide }}`)  

### What's Not Supported

❌ `{% while %}` loops  
❌ `{% set %}` variable assignment  
❌ `{% macro %}` definitions  
❌ `{% extends %}` / `{% block %}` template inheritance  
❌ Filters on control flow expressions (use expressions instead)  

For unsupported features, use regular expressions:

```jinja
{# Instead of {% set count = items | length %} #}
{# Use an expression: #}
{{ context.when(len(items) > 0, "Found items") }}
```

## Troubleshooting

### Error: "name 'X' is not defined"

**Cause:** Variable not in scope

**Solution:** Make sure the variable is in the render environment:
```python
await template.render({"X": value})
```

### Error in nested loop: "name 'item' is not defined"

**Cause:** Loop variable shadowing

**Solution:** Use different variable names for nested loops:
```jinja
{% for outer in outer_list %}
  {% for inner in inner_list %}
    {{ outer }} - {{ inner }}
  {% endfor %}
{% endfor %}
```

### Block not rendering in loop

**Cause:** Block path might have slashes

**Solution:** Make sure block is loaded in data:
```jinja
{% for tool in tools %}
  {{ blocks/tools/{{ tool.name }}/guide }}  {# Works! #}
{% endfor %}
```

### Unexpected output

**Cause:** Whitespace from tags

**Solution:** Trim blocks don't automatically strip whitespace. If needed, manage whitespace explicitly:
```jinja
{% for item in items %}
{{ item }}{% if not loop.last %}, {% endif %}
{% endfor %}
```

## Migration from Old Patterns

### Before: Using context helpers

```jinja
{{ context.when(len(workspaces) > 1, "Multiple workspaces") }}
```

### After: Using if statements

```jinja
{% if len(workspaces) > 1 %}
  Multiple workspaces
{% endif %}
```

### Before: Manual iteration

```jinja
{{ context.render_workspace_list() }}
```

### After: Direct looping

```jinja
{% for workspace in workspaces %}
  * {{ workspace.name }}
{% endfor %}
```

## Summary

Control flow support makes templates more expressive while maintaining full backward compatibility. All existing templates continue to work, and you can gradually adopt control flow where it makes sense.

**Key benefits:**
- More readable conditional logic
- Direct iteration over collections
- Proper nesting support
- Loop metadata (index, first, last)
- Works with all existing features (blocks, expressions, helpers)

For questions or issues, refer to the test suite at `//core/.scratch/test_control_flow.py` for working examples.
