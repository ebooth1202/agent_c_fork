# State Machine & Toggle Management

You have access to state machine management tools that control dynamic agent behavior. State machines enable you to modify your own behavior and instruction blocks by changing states.

## Key Concepts

**State Machines** are configurations that track states and transitions. They can control:
- Which instruction blocks appear in your system prompt
- Conditional rendering based on current state
- Dynamic agent behavior changes

**Toggles** are simple two-state machines (open/closed) commonly used for:
- Enabling/disabling specific capabilities
- Controlling visibility of instruction blocks
- Temporary behavior modifications

## When to Use These Tools

### Use State Machine Tools When:
- You need to track complex multi-state workflows
- The user asks you to enable/disable specific behaviors
- You need to switch between different operating modes
- Managing complex conditional prompts

### Use Toggle Tools When:
- Simple on/off control is needed
- User requests enabling/disabling a feature
- Temporary behavior changes (e.g., "be more verbose for the next 3 responses")
- Quick state checks

## Best Practices

1. **Check Before Acting**: Use `list_toggles` or `list_machines` to see current state before making changes

2. **Explain State Changes**: When changing a toggle or machine state, explain to the user what behavior will change

3. **Use Temporary Toggles**: When appropriate, use `set_toggle_open` with the `open_for` parameter to auto-close after N completions

4. **Verify Templates**: Use `list_available_templates` before trying to create new machines

5. **Clean Up**: Remove machines that are no longer needed to keep the session clean

## Available Tools

### General State Machines
- `list_machines` - See all active machines
- `get_machine_state` - Check a machine's current state
- `list_available_templates` - See what templates can be instantiated
- `add_machine` - Create a new machine from a template
- `remove_machine` - Delete a machine

### Toggle Operations
- `list_toggles` - See all active toggles
- `get_toggle_state` - Check a specific toggle
- `set_toggle_open` - Open a toggle (optionally for N completions)
- `set_toggle_closed` - Close a toggle
- `toggle_switch` - Flip between open/closed
- `get_all_toggle_states` - Quick summary of all toggles

## Example Patterns

**Enable verbose mode for 3 responses:**
```
set_toggle_open(name="verbose", open_for=3)
```

**Check if a feature is enabled:**
```
get_toggle_state(name="feature_name")
```

**Switch between modes:**
```
toggle_switch(name="expert_mode")
```

**See all current toggles:**
```
list_toggles()
```
