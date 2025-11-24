# AgentC Core Tools

Essential tools for agent state management and control in the Agent C Framework.

## Overview

The `AgentCTools` toolset provides agents with the ability to manage their own behavior dynamically through state machines. This enables sophisticated agent workflows that can adapt their behavior, enable/disable features, and control conditional prompt rendering.

### Key Features

- **No Tool Prefix**: Tools are called directly (e.g., `list_toggles` not `agentc.list_toggles`)
- **State Machine Management**: Full control over state machine instances
- **Toggle Operations**: Simple on/off switches for behavioral control
- **Session Persistence**: State machines persist across interactions in a session

## Architecture

### State Machines

State machines in Agent C consist of:

- **Templates**: Pre-defined configurations (registered in `StateMachineRegistry`)
- **Instances**: Runtime instances managed by `StateMachineOrchestrator`
- **States**: Current state of each machine
- **Transitions**: Triggers that move machines between states

### Toggles

Toggles are a special type of state machine with:
- Two states: `open` and `closed`
- Standard transitions: `open`, `close`, `toggle`, `force_open`, `force_close`
- Commonly used for conditional prompt rendering
- Can auto-close after N completions

## Tool Categories

### General State Machine Tools

| Tool                | Description                                 |
|---------------------|---------------------------------------------|
| `get_machine_state` | Get the current state of a specific machine |


### Toggle-Specific Tools

| Tool               | Description                                            |
|--------------------|--------------------------------------------------------|
| `get_toggle_state` | Get the state of a specific toggle (creates if needed) |
| `toggle_open`      | Force a toggle to open (optionally for N completions)  |
| `toggle_closed`    | Force a toggle to closed                               |
| `toggle`           | Switch toggle between open/closed                      |


## Usage Examples

### Managing Toggles

```python
# Toggle expert mode on/off
await toggle(context, name="expert_mode")

# Enable verbose mode for 3 responses
await toggle_open(context, name="verbose", open_for=3)


# Close a toggle
await toggle_closed(context, name="verbose")
```

### Working with State Machines

```python
# Check its state
await get_machine_state(context, machine_name="my_workflow")
```

## Integration with Prompt Rendering

State machines control prompt rendering through several mechanisms:

### Template Helpers (in InteractionContext)

```jinja2
{# Check machine state and render different blocks #}
{{ context.machine_when_block("toggle_verbose_machine", "open", "blocks/verbose_instructions") }}

{# Render block based on current state #}
{{ context.machine_state_block("workflow_machine", "blocks/workflow_", "_instructions") }}

{# If-else based on machine state #}
{{ context.machine_if_else_block("mode_machine", "expert", 
                                  "blocks/expert_mode", 
                                  "blocks/normal_mode") }}
```

### Render Variables

The toolset provides these variables for templates:

- `machine_count`: Number of active machines
- `toggle_count`: Number of active toggles  
- `available_templates`: Comma-separated list of available templates

## Instruction Blocks

### Agent Instructions

Located at: `blocks/tools/agent_c/agentc/agent_instructions.md`

Provides agents with:
- Key concepts about state machines and toggles
- When to use each tool
- Best practices
- Example patterns

### User Instructions

Located at: `blocks/tools/agent_c/agentc/user_instructions.md`

Explains to users:
- What state machines are
- What toggles do
- When agents will use these tools
- Example interactions

## Implementation Notes

### No Prefix

This toolset explicitly sets `prefix_tool_names = False`, meaning tools are called directly by name without the "agentc_" prefix. This is appropriate for core functionality that should be easily accessible.

### Auto-Creation of Toggles

The `get_toggle_state` tool will automatically create a toggle if it doesn't exist, defaulting to the 'closed' state. This simplifies agent workflows by removing the need for explicit creation.

### Session Persistence

State machines are stored in both:
1. `context.machines` (StateMachineOrchestrator) - runtime instances
2. `context.chat_session.state_machines` - persistence layer

This ensures machines survive across interactions within a session.

### Countdown Feature

Toggles can be opened for a specific number of completions using `set_toggle_open(name="x", open_for=N)`. The ChatSession listens to `completion_started` events and automatically closes the toggle after N completions.

## Future Enhancements

Potential additions to this toolset:

1. **Trigger Custom Transitions**: Direct transition triggering on arbitrary machines
2. **Machine Introspection**: List available states and transitions for a machine
3. **Bulk Operations**: Set multiple toggles at once
4. **State History**: Track state change history for debugging
5. **Conditional Machine Creation**: Create machines only if templates exist

## Dependencies

- `agent_c.state_machines.registry.StateMachineRegistry`
- `agent_c.state_machines.models.toggle_machine.ToggleMachine`
- `agent_c.agent_runtimes.models.interaction_context.InteractionContext`

## See Also

- [State Machine Documentation](../../../../core/docs/state_machines.md)
- [Prompt Rendering Guide](../../../../core/docs/prompt_rendering.md)
- [Tool Development Guide](../../../../core/docs/tool_development.md)
