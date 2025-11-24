# Process Tools

The Process Tools provide a structured way for agents to follow multi-step workflows with state management, progressive disclosure, and conditional branching.

## Overview

Processes are templates that define a series of steps an agent should follow to accomplish a task. Each process can have:

- **Sequential steps** - One step after another
- **Decision branches** - Choose different paths based on conditions
- **Subprocess calls** - Call other processes as steps
- **Parallel execution** - Run multiple steps concurrently
- **Rich instructions** - Template-based guidance using instruction blocks
- **State machines** - Automatic state management and conditional rendering

## For Agents: Using Processes

### Starting a Process

```python
# List available processes
result = process_list_processes()

# Start a process
result = process_start_process(
    "code_review_process",
    inputs={
        "repo": "agent_c",
        "branch": "main",
        "files": ["src/tool.py"]
    }
)
```

### Following the Process

```python
# Get current step details
result = process_get_current_step("code_review_process_abc123")

# Complete the current step and move to next
result = process_complete_step(
    "code_review_process_abc123",
    outputs={
        "files_changed": 5,
        "scope": "authentication module"
    }
)

# For decision steps, specify which branch to take
result = process_complete_step(
    "code_review_process_abc123",
    branch="needs_changes"
)
```

### Monitoring Progress

```python
# Get full process status
result = process_get_process_status("code_review_process_abc123")

# List all active processes
result = process_list_active_processes()

# Abandon a process if needed
result = process_abandon_process("code_review_process_abc123")
```

## For Designers: Creating Processes

### Process Definition Structure

Processes are defined in JSON format:

```json
{
  "name": "my_process_collection",
  "description": "Collection description",
  "version": "1.0.0",
  "processes": {
    "my_process": {
      "name": "my_process",
      "description": "What this process does",
      "steps": [
        {
          "name": "step_one",
          "description": "First step description",
          "step_type": "action",
          "next_step": "step_two"
        },
        {
          "name": "step_two",
          "description": "Second step description",
          "step_type": "action"
        }
      ],
      "initial_step": "step_one",
      "auto_generate_state_machine": true,
      "tags": ["category", "example"]
    }
  }
}
```

### Step Types

1. **action** - Regular step that performs an action
2. **decision** - Branches based on conditions (requires `branches` map)
3. **subprocess** - Calls another process (requires `subprocess_name`)
4. **parallel** - Runs multiple sub-steps concurrently (requires `parallel_steps`)
5. **wait** - Waits for external input or condition

### Decision Steps Example

```json
{
  "name": "evaluate_results",
  "step_type": "decision",
  "branches": {
    "pass": "finalize_report",
    "fail": "request_changes",
    "needs_review": "escalate_to_human"
  }
}
```

### Instruction Blocks

Instead of inline instructions, create instruction blocks for rich, template-based guidance:

**Block Locations:**
- System: `//project/agent_c_config/blocks/processes/{process_name}/`
- Workspace: `//[workspace]/.agent_c/blocks/processes/{process_name}/`

**Block Types:**
- `overview.md` - Shown when process starts
- `steps/{step_name}.md` - Shown for each step
- `completion.md` - Shown on successful completion
- `error.md` - Shown on process failure

### Template Variables

Instruction blocks support Jinja templating with these variables:

```jinja
{# Process information #}
{{ process_name }}
{{ instance_id }}
{{ status }}

{# Current step #}
{{ step.name }}
{{ step.description }}
{{ current_step_name }}

{# Progress tracking #}
{{ progress.completed }}
{{ progress.total }}
{{ progress.percentage }}
{{ completed_steps }}
{{ remaining_steps }}

{# Data #}
{{ inputs }}
{{ outputs }}
{{ context_vars }}

{# Full context #}
{{ interaction_context }}
{{ user }}
{{ session }}
```

### Progressive Disclosure with Toggles

Use toggles to hide optional information:

```markdown
## Current Step Instructions

Main instructions here...

{{toggle("detailed_context")}}
### Detailed Context
This content is hidden by default but agents can expand it.
- Context detail 1
- Context detail 2
{{/toggle}}

{{toggle("process_history")}}
### Completed Steps
{% for step in completed_steps %}
- ✓ {{ step }}
{% endfor %}
{{/toggle}}
```

### State Machine Integration

Processes automatically generate state machines when `auto_generate_state_machine: true`.

This enables:
- Conditional rendering based on process state
- State-aware instruction blocks
- Automatic state transitions

**In instruction blocks:**

```markdown
{% if machine.state == 'review_code' %}
Remember to check for security vulnerabilities!
{% endif %}
```

## Example Process: Code Review

See the example process at:
- Definition: `//project/agent_c_config/processes/code_review_example.json`
- Blocks: `//project/agent_c_config/blocks/processes/code_review_process/`

This demonstrates:
- Sequential steps
- Template-based instructions
- Progressive disclosure with toggles
- Input/output handling
- Progress tracking

## Best Practices

### For Process Designers

1. **Keep steps focused** - Each step should have a single, clear purpose
2. **Use descriptive names** - Step names should indicate what they do
3. **Provide context** - Use instruction blocks to give agents full context
4. **Progressive disclosure** - Hide optional details in toggles
5. **Define clear outputs** - Specify what data each step should produce
6. **Plan branches carefully** - Decision steps need clear, distinct options
7. **Test thoroughly** - Run through the process manually before deploying

### For Agents

1. **Read instructions carefully** - Each step has specific guidance
2. **Expand toggles when needed** - More context is available in hidden sections
3. **Provide complete outputs** - Fill in requested output data when completing steps
4. **Use status checks** - Monitor progress with `get_process_status()`
5. **Don't skip steps** - Follow the process in order unless branching

## Architecture

The process tool consists of:

- **ProcessTools** (`tool.py`) - Main toolset with agent-facing methods
- **ProcessBlockRenderer** (`block_renderer.py`) - Loads and renders instruction blocks
- **ProcessStateMachineBridge** (`state_machine_bridge.py`) - Manages state machine lifecycle
- **Process Models** (`//core/src/agent_c/models/process/`) - Data models
- **ProcessRegistry** (`//core/src/agent_c/util/registries/process_registry.py`) - Template registry

## Loading Processes

Processes are loaded from:
1. JSON files in `//project/agent_c_config/processes/`
2. Registered programmatically via ProcessRegistry
3. Loaded dynamically at runtime

To load processes on startup, add them to your config initialization.

## Future Enhancements

Planned features:
- ✓ Instruction block system (DONE)
- ✓ State machine integration (DONE)
- ✓ Progressive disclosure (DONE)
- ⏱️ Subprocess execution (PLANNED)
- ⏱️ Parallel step execution (PLANNED)
- ⏱️ Condition evaluator helper (PLANNED)
- ⏱️ Wait step with external triggers (PLANNED)
- ⏱️ Process templates with parameters (PLANNED)
- ⏱️ Visual process designer UI (PLANNED)

## Support

For questions or issues:
- Check the example process for reference
- Review the code comments in `tool.py`
- See the core process models for data structure details
- Consult the state machine documentation for advanced features
