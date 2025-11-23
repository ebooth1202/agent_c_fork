# Toggles: Collapsible Prompt Sections

## What Are Toggles?

Toggles are **specialized state machines** that provide a simple way to show or hide sections of your prompt. They have just two states:

- **open**: Content is visible
- **closed**: Content is hidden (saves tokens)

### Why Toggles?

✅ **Context window management** - Hide verbose information when not needed  
✅ **Progressive disclosure** - Start minimal, expand on request  
✅ **Agent-controlled** - The agent decides what to show  
✅ **Token efficiency** - Show details only when needed  
✅ **User-friendly** - Simple on/off semantics  

## Toggles vs. State Machines

| Toggles                      | State Machines                |
|------------------------------|-------------------------------|
| 2 states (open/closed)       | Any number of states          |
| Simple on/off                | Complex workflows             |
| Built-in agent tools         | Custom tools needed           |
| Auto-created on first use    | Explicitly defined in YAML    |
| Best for: visibility control | Best for: workflow management |

**Use toggles when** you want simple show/hide behavior.  
**Use state machines when** you need multiple states or complex transitions.

## Creating and Using Toggles

### The `toggle()` Helper

Toggles are created automatically when first referenced:

```markdown
^{^% if toggle('debug_info') ^%^}
  ## Debug Information
  
  Session: ^{^{ context.chat_session.session_id ^}^}
  User: ^{^{ context.chat_user.user_name ^}^}
  Workspace: ^{^{ context.chat_session.active_workspace.name ^}^}
  
  *Use `toggle(debug_info)` to hide and save tokens.*
^{^% endif ^%^}
```

**What this does:**
1. Creates a toggle named "debug_info" if it doesn't exist
2. Defaults to 'closed' state
3. Shows content only when state is 'open'
4. Tells agent how to hide it

### Setting Default State

```markdown
^{^% if toggle('verbose_examples', default='open') ^%^}
  ## Detailed Examples
  
  ^{^{ blocks/examples/comprehensive_guide ^}^}
  
  *Use `toggle(verbose_examples)` to hide and save tokens.*
^{^% endif ^%^}
```

The toggle starts 'open' but can be closed by the agent.

## Agent Tools for Toggles

The agent has three tools for controlling toggles:

### `toggle(name)`

**Flip the toggle** between open and closed:

```python
# If currently closed → becomes open
# If currently open → becomes closed

toggle('debug_info')
```

**Returns:** `🟢 Toggled **debug_info** to: open` or `🔴 Toggled **debug_info** to: closed`

### `toggle_open(name, open_for=0)`

**Force open**, optionally for a limited time:

```python
# Open indefinitely
toggle_open('debug_info')

# Open for next 3 completions, then auto-close
toggle_open('debug_info', open_for=3)
```

**Returns:** `🟢 Opened toggle **debug_info**...`

### `toggle_closed(name)`

**Force closed**, cancelling any auto-close countdown:

```python
toggle_closed('debug_info')
```

**Returns:** `🔴 Closed toggle **debug_info**.`

## Collapsible Sections

The most common use of toggles is creating collapsible sections with built-in agent instructions.

### `collapsible_block()`

Creates a section that can be shown/hidden and starts open:

```markdown
^{^{ collapsible_block('debug_info',
                        'blocks/debug/verbose_context',
                        'Debug information available') ^}^}
```

**Parameters:**
- `toggle_name`: Name of the toggle to create
- `block_key`: Block to show when open
- `collapsed_message`: Message to show when closed

**When Open:**
```markdown
^{^{ blocks/debug/verbose_context ^}^}

*Use `toggle(debug_info)` to hide this info and save context space.*
```

**When Closed:**
```markdown
Debug information available - *Use `toggle(debug_info)` to display.*
```

### `collapsible()` - Inline Content

For inline content instead of a block:

```markdown
^{^{ collapsible('api_details',
               'API: https://api.example.com
Rate: 100/hour
Auth: Bearer token',
               'API configuration available',
               start_state='closed') ^}^}
```

### `expandable_block()` - Closed by Default

Does the same as `collapsible_block` with but starts closed.

```markdown
^{^{ expandable_block('advanced_tips',
                       'help/expert_guidance',
                       'Expert tips available') ^}^}
```

## Practical Examples

### Example 1: Debug Mode Toggle

```markdown
You are a coding assistant.

^{^{ blocks/coding/core_instructions ^}^}

^{^{ collapsible_block('debug_mode',
                       'blocks/debug/verbose_context',
                        'Verbose debug information available') ^}^}
```

**User Flow:**
1. Initially: "Verbose debug information available - Use `toggle(debug_mode)` to display."
2. User encounters issue
3. Agent calls: `toggle('debug_mode')`
4. Next completion shows full debug context + hide instruction
5. Issue resolved, agent calls: `toggle('debug_mode')` to conserve tokens

### Example 2: Progressive Help

```markdown
You are a data analysis assistant.

^{^{ blocks/data/core_features ^}^}

## Additional Resources

^{^{ collapsible_block('basic_examples',
                        'blocks/examples/basic_usage',
                        'Basic usage examples available') ^}^}

^{^{ collapsible_block('advanced_examples',
                        'blocks/examples/advanced_patterns',
                        'Advanced usage examples available'^}^}

^{^{ collapsible_block('troubleshooting',
                        'blocks/help/common_issues',
                        'Troubleshooting guide available') ^}^}
```

**Result:**
- Basic examples shown by default
- Agent can hide basics when user is ready
- Agent can show advanced examples on request
- Troubleshooting available when needed

### Example 3: Conditional Detail Level

```markdown
You are a SQL query assistant.

^{^% if toggle('detailed_mode') ^%^}
  ## Detailed SQL Guidelines
  
  ^{^{ blocks/sql/detailed_best_practices ^}^}
  ^{^{ blocks/sql/performance_tips ^}^}
  ^{^{ blocks/sql/security_considerations ^}^}
  
  *Use `toggle(detailed_mode)` to switch to brief mode and save context.*
^{^% else ^%^}
  ## SQL Guidelines
  
  ^{^{ blocks/sql/brief_guidelines ^}^}
  
  *Use `toggle(detailed_mode)` for detailed best practices, performance tips, and security info.*
^{^% endif ^%^}
```

**Flow:**
1. Starts in brief mode (default='closed')
2. User asks complex question
3. Agent calls: `toggle_open('detailed_mode')`
4. Detailed guidelines appear
5. User finishes, agent calls: `toggle_closed('detailed_mode')`

### Example 4: Multi-Level Progressive Disclosure

```markdown
You are a Python development assistant.

^{^{ blocks/python/core_instructions ^}^}

## Additional Information

^{^{ collapsible_block('style_guide',
                        'blocks/python/pep8_summary',
                        'PEP 8 style guide available') ^}^}

^{^{ collapsible_block('type_hints',
                        'blocks/python/typing_guide',
                        'Type hints guide available') ^}^}

^{^{ collapsible_block('async_patterns',
                        'blocks/python/async_best_practices',
                        'Async/await patterns available') ^}^}

^{^{ collapsible_block('testing_tips',
                        'blocks/python/testing_guide',
                        'Unit testing guidance available') ^}^}
```

**Result:** Each topic can be expanded independently. Agent accesses only what's needed for current task.

## Toggle Naming

### Internal Names

Toggle names are automatically prefixed internally:

- **Your reference:** `toggle('debug_info')`
- **Internal name:** `toggle_debug_info_machine`

You don't need to include the prefix in your code.

### Naming Conventions

✅ **Good names:**
- `debug_mode`
- `verbose_examples`
- `advanced_features`
- `api_reference`

❌ **Bad names:**
- `thing1`
- `extra`
- `toggle` (too generic)
- `x` (not descriptive)

Choose names that make sense when the agent calls the tool.

## Toggle State Persistence

Toggles persist throughout a chat session:

- ✅ State survives across multiple completions
- ✅ State is session-specific
- ✅ State is saved with session
- ✅ Cloned sessions inherit toggle states from parent at clone time
- ✅ After cloning, toggle states are independent

## Advanced Patterns

### Temporary Expansion

Open a toggle for a limited time:

```markdown
^{^% if toggle('temp_help')^%^}
  ## Temporary Help
  
  This will auto-close after a few completions.
  
  ^{^{ blocks/help/temporary_guidance ^}^}
^{^% endif ^%^}
```

**Agent calls:**
```python
toggle_open('temp_help', open_for=2)
```

The toggle automatically closes after 2 completions.

### Conditional Toggle Creation

Create toggles only for certain users:

```markdown
^{^% if context.chat_user.groups.contains('developer') ^%^}
  ^{^{ collapsible_block('api_internals',
                         'blocks/api/implementation_details',
                         'Implementation details available') ^}^}
^{^% endif ^%^}
```

The toggle only exists if the user is in 'developer' group.

### Multiple Toggles for Organization

```markdown
## Documentation

^{^{ collapsible_block('api_reference', 'blocks/api/endpoints', 'API reference') ^}^}
^{^{ collapsible_block('data_models', 'blocks/api/models', 'Data models') ^}^}
^{^{ collapsible_block('auth_guide', 'blocks/api/auth', 'Auth guide') ^}^}

## Examples

^{^{ collapsible_block('basic_examples', 'blocks/examples/basic', 'Basic examples') ^}^}
^{^{ collapsible_block('advanced_examples', 'blocks/examples/advanced', 'Advanced examples') ^}^}
```

Agent can open exactly what's needed.

## Best Practices

### ✅ DO:

1. **Start with Sensible Defaults**

```markdown
^{^# Critical info - show by default  ^#^}
^{^{ collapsible_block('quick_start', 'blocks/guides/quick_start', 'Quick start', start_state='open') ^}^}

^{^# Optional details - hide by default  ^#^}
^{^{ collapsible_block('advanced_config', 'blocks/config/advanced', 'Advanced options', start_state='closed') ^}^}
```

2. **Provide Clear Collapsed Messages**

```markdown
^{^# Good - specific  ^#^}
^{^{ collapsible_block('git_workflow', 'blocks/git/branching', 'Git branching and merge strategy available') ^}^}

^{^# Bad - vague  ^#^}
^{^{ collapsible_block('git_workflow', 'blocks/git/branching', 'More info') ^}^}
```

3. **Group Related Toggles**

```markdown
## Reference Documentation

^{^{ collapsible_block('api_ref', 'blocks/api/endpoints', 'API reference') ^}^}
^{^{ collapsible_block('models', 'blocks/api/models', 'Data models') ^}^}
^{^{ collapsible_block('auth', 'blocks/api/auth', 'Authentication') ^}^}
```

4. **Use for Substantial Content**

Toggles are most valuable when:
- Hidden content is 50+ tokens
- Content is situationally needed
- Collapsed message is much shorter than full content

```markdown
^{^# Good - 300 tokens vs. 10 token message  ^#^}
^{^{ collapsible_block('sql_ref', 'blocks/sql/functions', 'SQL function reference (100+ functions)') ^}^}

^{^# Questionable - 20 tokens vs. 15 token message  ^#^}
^{^{ collapsible_block('note', 'blocks/brief', 'Brief note') ^}^}
```

5. **Tell Agent How to Toggle**

Collapsed messages should mention the toggle tool:

```markdown
Debug info available - *Use `toggle(debug_info)` to display.*
```

### ❌ DON'T:

1. **Toggle Everything**

Not everything needs to be collapsible:
- ✅ Verbose debug info
- ✅ Optional examples
- ✅ Advanced features
- ❌ Critical instructions
- ❌ Already concise content

2. **Create Ambiguous Names**

```markdown
^{^# Bad  ^#^}
^{^{ collapsible_block('section1', ...) ^}^}
^{^{ collapsible_block('extra', ...) ^}^}

^{^# Good  ^#^}
^{^{ collapsible_block('debug_info', ...) ^}^}
^{^{ collapsible_block('advanced_examples', ...) ^}^}
```

3. **Forget Default State**

Always consider whether content should start open or closed.

4. **Make Messages Too Long**

```markdown
^{^# Bad - message almost as long as content  ^#^}
collapsed_message='There is additional information available about advanced configuration options that you can display'

^{^# Good - concise  ^#^}
collapsed_message='Advanced configuration options available'
```

## When to Use Toggles vs. Other Approaches

### Use Toggles When:

✅ Content visibility should be **agent-controlled** during conversation  
✅ You want to **start hidden** but make available on request  
✅ Agent needs to **toggle back and forth** between states  

```markdown
^{^{ collapsible_block('debug_info', 'blocks/debug/context', 'Debug info available') ^}^}
```

### Use State Machines When:

✅ You need **more than two states**  
✅ State transitions follow **complex logic**  
✅ State affects **multiple aspects** of behavior  

```markdown
^{^% context.machine_state_block('help_level', 'blocks/help/', '_mode') ^%^}
```

### Use Conditional Blocks When:

✅ Visibility depends on **user properties** or **configuration**  
✅ Content should appear based on **external conditions**  
✅ No need for **runtime toggling**  

```markdown
^{^% context.when_block(context.chat_user.groups.contains('admin'), 'blocks/admin/features') ^%^}
```
