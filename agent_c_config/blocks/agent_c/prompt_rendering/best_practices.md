# Best Practices for Prompt Rendering

## General Principles

### 1. **Token Efficiency is Critical**

Every token in your context window counts. Design prompts to maximize information density while minimizing waste.

✅ **Good:**
```markdown
^{^% if debug_mode ^%^}
  ^{^{ blocks/debug/context ^}^}
^{^% endif ^%^}
```

❌ **Bad:**
```markdown
^{^{ blocks/debug/context ^}^}
^{^# Always includes debug info, even when not needed  ^#^}
```

### 2. **Progressive Disclosure Over Inclusion**

Show information only when it's relevant.

✅ **Good:**
```markdown
^{^% if context.chat_user.groups.contains("admin") ^%^}
  ^{^{ blocks/admin/features ^}^}
^{^% endif ^%^}

^{^% context.when_block(has_github_token, "blocks/tools/github/advanced") ^%^}
```

❌ **Bad:**
```markdown
^{^{ blocks/admin/features ^}^}
^{^{ blocks/tools/github/advanced ^}^}
^{^# Shows to everyone, whether they can use it or not  ^#^}
```

### 3. **Leverage Automatic Deduplication**

Let the system prevent duplicate blocks in tool instructions.

✅ **Good:**
```markdown
^{^# Main prompt  ^#^}
^{^{ blocks/coding/python_style ^}^}

^{^# Tool instructions also reference it - will be automatically skipped  ^#^}
```

❌ **Bad:**
```markdown
^{^# Manually avoiding duplication  ^#^}
^{^{ blocks/coding/python_style ^}^}
^{^{ skip/blocks/coding/python_style ^}^}
^{^# Unnecessary - automatic deduplication handles this  ^#^}
```

## Block Organization

### 4. **Use Hierarchical Structure**

Organize blocks logically:

✅ **Good:**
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
└── features/
    ├── beginner/
    ├── intermediate/
    └── expert/
```

❌ **Bad:**
```
blocks/
├── instructions1.md
├── instructions2.md
├── tool_stuff.md
└── other_things.md
```

### 5. **Keep Blocks Focused**

Each block should have a single, clear purpose.

✅ **Good:**
- `blocks/tools/workspace/unc_paths.md` - UNC path syntax only
- `blocks/tools/workspace/error_handling.md` - Error patterns only
- `blocks/tools/workspace/examples.md` - Usage examples only

❌ **Bad:**
- `blocks/tools/workspace/everything.md` - 1000 lines covering all aspects

### 6. **Use Descriptive Names**

Block names should clearly indicate their purpose.

✅ **Good:**
- `blocks/tools/github/authentication_guide.md`
- `blocks/features/expert/advanced_debugging.md`
- `blocks/onboarding/profile_setup_instructions.md`

❌ **Bad:**
- `blocks/stuff1.md`
- `blocks/temp.md`
- `blocks/x.md`

## Expression Usage

### 7. **Use Appropriate Delimiters**

- `^{^{ ^}^}` for values and substitutions
- `^{^% ^%^}` for control flow and statements
- Avoid `^{~ ~}` unless truly async

✅ **Good:**
```markdown
Name: ^{^{ context.chat_user.user_name ^}^}

^{^% if is_admin ^%^}
  Admin panel
^{^% endif ^%^}
```

❌ **Bad:**
```markdown
Name: ^{~ context.chat_user.user_name ~}  ^{^# Unnecessary async  ^#^}

^{^{ if is_admin ^}^}Admin panel^{^{ endif ^}^}  ^{^# Wrong delimiters  ^#^}
```

### 8. **Handle Missing Data**

Always provide fallbacks for optional data.

✅ **Good:**
```markdown
Name: ^{^{ context.chat_user.first_name or "User" ^}^}
Email: ^{^{ context.chat_user.email or "Not provided" ^}^}
Config: ^{^{ context.chat_user.metadata.get("key", "default") ^}^}
```

❌ **Bad:**
```markdown
Name: ^{^{ context.chat_user.first_name ^}^}  ^{^# Might be None  ^#^}
Email: ^{^{ context.chat_user.email ^}^}  ^{^# Might be None  ^#^}
Config: ^{^{ context.chat_user.metadata["key"] ^}^}  ^{^# KeyError if missing  ^#^}
```

### 9. **Keep Expressions Simple**

Complex logic belongs in Python, not templates.

✅ **Good:**
```python
# In populate_render_variables
data["has_full_access"] = (
    user.is_admin and 
    user.is_active and 
    len(user.permissions) > 5
)
```

```markdown
^{^% if has_full_access ^%^}
  Full admin features
^{^% endif ^%^}
```

❌ **Bad:**
```markdown
^{^% if context.chat_user.is_admin and context.chat_user.is_active and len(context.chat_user.permissions) > 5 and not context.chat_user.is_locked ^%^}
  Full admin features
^{^% endif ^%^}
```

## Control Flow

### 10. **Check Collections Before Iterating**

Always verify collections aren't empty.

✅ **Good:**
```markdown
^{^% if workspaces ^%^}
  ^{^% for workspace in workspaces ^%^}
    * ^{^{ workspace.name ^}^}
  ^{^% endfor ^%^}
^{^% else ^%^}
  No workspaces available
^{^% endif ^%^}
```

❌ **Bad:**
```markdown
^{^% for workspace in workspaces ^%^}
  * ^{^{ workspace.name ^}^}
^{^% endfor ^%^}
^{^# No empty state handling  ^#^}
```

### 11. **Use Loop Variables**

Leverage `loop.index`, `loop.first`, `loop.last` for cleaner templates.

✅ **Good:**
```markdown
^{^% for item in items ^%^}
  ^{^{ loop.index ^}^}. ^{^{ item ^}^}^{^% if not loop.last ^%^}, ^{^% endif ^%^}
^{^% endfor ^%^}
```

❌ **Bad:**
```markdown
^{^{ "1. " + items[0] + ", 2. " + items[1] + ", 3. " + items[2] ^}^}
^{^# Hardcoded, fragile  ^#^}
```

### 12. **Provide Meaningful Variable Names**

Loop variables should be descriptive.

✅ **Good:**
```markdown
^{^% for workspace in workspaces ^%^}
  * ^{^{ workspace.name ^}^}
^{^% endfor ^%^}
```

❌ **Bad:**
```markdown
^{^% for w in workspaces ^%^}
  * ^{^{ w.name ^}^}
^{^% endfor ^%^}
```

## State Machines and Toggles

### 13. **Use Toggles for Simple Visibility**

When you just need show/hide behavior, use toggles.

✅ **Good:**
```markdown
^{^{ collapsible_block('debug_info',
                        'blocks/debug/verbose_context',
                        'Debug information available') ^}^}
```

❌ **Bad:**
```yaml
# Creating a full state machine for simple show/hide
state_machines:
  debug_visibility:
    states:
      - name: visible
      - name: hidden
    # ... lots of configuration for simple on/off
```

### 14. **Use State Machines for Complex Workflows**

When you need multiple states or complex transitions, use state machines.

✅ **Good:**
```yaml
state_machines:
  onboarding:
    states:
      - name: welcome
      - name: profile_setup
      - name: tutorial
      - name: completed
    # Multi-step workflow
```

❌ **Bad:**
```markdown
^{^% if onboarding_step == 0 ^%^}...^{^% elif onboarding_step == 1 ^%^}...^{^% elif onboarding_step == 2 ^%^}...
^{^# Manual step tracking - use state machine instead  ^#^}
```

### 15. **Sensible Default States**

Start toggles and state machines in appropriate states.

✅ **Good:**
```markdown
^{^{ collapsible_block('quick_start', 'blocks/guides/basics', 'Quick start', start_state='open') ^}^}
^{^# Essential info - show by default  ^#^}

^{^{ collapsible_block('advanced', 'blocks/guides/advanced', 'Advanced topics', start_state='closed') ^}^}
^{^# Optional info - hide by default  ^#^}
```

```yaml
state_machines:
  help_level:
    initial: standard  # Most users start here
```

## Custom Variables and Helpers

### 16. **Namespace Your Variables**

Prefix custom variables to avoid collisions.

✅ **Good:**
```python
data["github_api_available"] = True
data["github_rate_limit"] = 5000
data["workspace_count"] = 10
```

❌ **Bad:**
```python
data["available"] = True  # Available what?
data["limit"] = 5000  # Limit of what?
data["count"] = 10  # Count of what?
```

### 17. **Use Variables for Static Data, Helpers for Operations**

Choose the right approach for your needs.

✅ **Good:**
```python
# Variables for static data
def populate_render_variables(self, context, data):
    data["workspace_count"] = len(context.chat_user.workspace_list)
    data["has_items"] = len(self.items) > 0

# Helpers for parameterized operations
def extend_context(self, context):
    ns = context.get_or_create_namespace("my_tool")
    
    def format_items(ctx, category: str, max_items: int = 10):
        # Can be called with different parameters
        pass
    
    ns.format_items = MethodType(format_items, context)
```

### 18. **Document Your Helpers**

Add docstrings to helper functions.

✅ **Good:**
```python
def format_workspace_list(ctx, include_descriptions: bool = True) -> str:
    """
    Format workspace list as markdown.
    
    Args:
        include_descriptions: Include workspace descriptions if True
    
    Returns:
        Formatted markdown list
    """
    pass
```

❌ **Bad:**
```python
def format_workspace_list(ctx, include_descriptions=True):
    # No documentation
    pass
```

## Conditional Rendering

### 19. **Use Context Helper Methods**

Leverage built-in helpers for common patterns.

✅ **Good:**
```markdown
^{^% context.when_block(is_admin, "blocks/admin/features") ^%^}
^{^{ context.iff(is_premium, "Premium", "Standard") ^}^}
```

❌ **Bad:**
```markdown
^{^% if is_admin ^%^}^{^{ blocks/admin/features ^}^}^{^% endif ^%^}
^{^# More verbose  ^#^}

^{^% if is_premium ^%^}Premium^{^% else ^%^}Standard^{^% endif ^%^}
^{^# More verbose  ^#^}
```

### 20. **Conditional on User Properties, Not Assumptions**

Base conditions on actual user data.

✅ **Good:**
```markdown
^{^% if context.chat_user.groups.contains("developer") ^%^}
  Developer tools
^{^% endif ^%^}
```

❌ **Bad:**
```markdown
^{^% if context.chat_user.email.endswith("@company.com") ^%^}
  Developer tools
^{^% endif ^%^}
^{^# Fragile assumption  ^#^}
```

## Testing and Validation

### 21. **Test Block References**

Verify all block paths are correct.

✅ **Good:**
- Check for "MISSING INSTRUCTION BLOCK" messages
- Verify blocks exist at referenced paths
- Test with different user types and configurations

### 22. **Validate Conditionals**

Ensure conditional logic works as expected.

✅ **Good:**
- Test with users who meet conditions
- Test with users who don't meet conditions
- Test edge cases (empty collections, None values)

### 23. **Monitor Token Usage**

Track prompt size under different conditions.

✅ **Good:**
- Verify prompts are smaller when features are disabled
- Check that toggles actually reduce token count
- Ensure progressive disclosure is working

## Performance

### 24. **Avoid Expensive Operations in Templates**

Do heavy lifting in Python, not templates.

✅ **Good:**
```python
def populate_render_variables(self, context, data):
    # Compute once
    data["expensive_result"] = self._expensive_calculation()
```

❌ **Bad:**
```markdown
^{^{ context.my_tool.expensive_calculation() ^}^}
^{^# Might be called multiple times during multi-pass rendering  ^#^}
```

### 25. **Cache When Appropriate**

Use caching for data that doesn't change during rendering.

✅ **Good:**
```python
def extend_context(self, context):
    ns = context.get_or_create_namespace("my_tool")
    _cache = {}
    
    def get_data(ctx, key: str):
        if key not in _cache:
            _cache[key] = self._fetch_data(key)
        return _cache[key]
```

## Documentation

### 26. **Comment Complex Templates**

Add comments to explain non-obvious logic.

✅ **Good:**
```markdown
^{^% if len(workspaces) > 5 ^%^}
  ^{^# Too many to show details - provide summary only  ^#^}
  You have ^{^{ len(workspaces) ^}^} workspaces. Use workspace tools to explore.
^{^% else ^%^}
  ^{^# Few enough to show full details for each  ^#^}
  ^{^% for workspace in workspaces ^%^}
    ## ^{^{ workspace.name ^}^}
    ^{^{ workspace.description ^}^}
  ^{^% endfor ^%^}
^{^% endif ^%^}
```

### 27. **Document Block Dependencies**

When blocks reference other blocks, document it.

✅ **Good:**
```markdown
<!-- Requires: blocks/tools/git/basics -->
<!-- Provides: Advanced git workflow patterns -->
<!-- Used by: blocks/features/expert/git_mastery -->

# Advanced Git Workflows
...
```

## Common Mistakes to Avoid

### ❌ **1. Assuming Data Exists**

Always handle None/missing data.

### ❌ **2. Forgetting to Check Empty Collections**

Always provide empty state handling.

### ❌ **3. Creating Overly Complex Templates**

Move complex logic to Python code.

### ❌ **4. Not Using Progressive Disclosure**

Show only what's needed.

### ❌ **5. Ignoring Token Costs**

Monitor and optimize prompt size.

### ❌ **6. Generic Variable Names**

Use descriptive, namespaced names.

### ❌ **7. No Default States**

Always set sensible initial states for toggles and state machines.

### ❌ **8. Forgetting Documentation**

Document blocks, helpers, and complex logic.

### ❌ **9. Not Testing Different User Types**

Test with admin, developer, standard users, etc.

### ❌ **10. Hardcoding Values**

Use configuration and context objects.

## Summary Checklist

**Block Organization:**
- ✅ Hierarchical structure
- ✅ Focused, single-purpose blocks
- ✅ Descriptive names

**Expressions:**
- ✅ Appropriate delimiters
- ✅ Safe navigation (handle None)
- ✅ Simple logic only

**Control Flow:**
- ✅ Empty state handling
- ✅ Use loop variables
- ✅ Meaningful variable names

**Progressive Disclosure:**
- ✅ Conditional content
- ✅ Automatic deduplication
- ✅ Token efficiency

**State Management:**
- ✅ Toggles for simple show/hide
- ✅ State machines for workflows
- ✅ Sensible defaults

**Custom Variables:**
- ✅ Namespaced names
- ✅ Variables for static data
- ✅ Helpers for operations
- ✅ Documentation

**Testing:**
- ✅ Verify block paths
- ✅ Test conditionals
- ✅ Monitor token usage

**Performance:**
- ✅ Expensive ops in Python
- ✅ Caching where appropriate

**Documentation:**
- ✅ Comment complex logic
- ✅ Document dependencies
- ✅ Explain non-obvious patterns

Follow these best practices to create efficient, maintainable, and powerful prompt rendering templates!
