# Step: Analyze Changes

Your task is to understand what code changes were made and why.

## Instructions

1. **Get the diff**: Use workspace tools to see what files changed
2. **Identify the scope**: Understand which components/modules are affected
3. **Read commit messages**: Look for context about why these changes were made
4. **Note key changes**: Identify the most significant modifications

## Tips

- Focus on understanding the "what" and "why" before diving into details
- Look for patterns in the changes (refactoring, new features, bug fixes, etc.)
- Consider the broader impact on the codebase

{{toggle("example_analysis")}}
### Example Analysis Format

**Changes Detected:**
- Modified: `auth/login.py` - Updated authentication logic
- Added: `tests/test_auth.py` - New test cases
- Modified: `requirements.txt` - Added new dependency

**Scope:** Authentication module  
**Type:** Feature enhancement + bug fix  
**Impact:** Medium - affects user login flow
{{/toggle}}

## When Complete

Once you've thoroughly analyzed the changes and understand their scope, use:
```
complete_step('{{ instance_id }}', outputs={
    'files_changed': <number>,
    'scope': '<brief description>',
    'change_type': '<feature|bugfix|refactor|etc>'
})
```

{{toggle("process_roadmap")}}
### Remaining Steps
{% for step_name in remaining_steps %}
- {{ step_name }}
{% endfor %}
{{/toggle}}
