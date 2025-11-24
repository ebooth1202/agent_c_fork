# Step: Check Style

Review the code for style consistency and adherence to guidelines.

## Instructions

1. **Check formatting**: Verify indentation, spacing, line length
2. **Naming conventions**: Ensure variables, functions, classes follow project standards
3. **Code organization**: Check imports, file structure, function ordering
4. **Documentation**: Verify docstrings, comments are present and helpful
5. **Linting**: Check for any linting errors or warnings

## Style Guidelines to Check

- ✓ Consistent indentation (spaces vs tabs)
- ✓ Meaningful variable and function names
- ✓ Proper docstrings for functions and classes
- ✓ Comments explain "why" not "what"
- ✓ Import statements are organized
- ✓ No unused imports or variables

{{toggle("progress_summary")}}
### Progress So Far
**Completed Steps:**
{% for step in completed_steps %}
- ✓ {{ step }}
{% endfor %}

**Current Progress:** {{ progress.completed }}/{{ progress.total }} ({{ progress.percentage }}%)
{{/toggle}}

## Findings Format

When complete, record your findings:
```
complete_step('{{ instance_id }}', outputs={
    'style_issues': <number>,
    'style_severity': '<low|medium|high>',
    'needs_formatting': <boolean>
})
```

## Common Issues to Watch For

- Inconsistent naming (camelCase vs snake_case mixed)
- Missing or inadequate docstrings
- Overly long functions (>50 lines)
- Magic numbers without explanation
- Commented-out code blocks
