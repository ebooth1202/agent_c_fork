# State Machines in Agent C Framework

## Overview

State machines in Agent C provide a powerful way to create dynamic, context-aware agent behaviors. They allow you to conditionally render different instruction blocks based on the current state of a conversation or workflow, enabling agents to adapt their behavior as interactions progress.

## The StateMachineTemplate Model

The `StateMachineTemplate` is the configuration blueprint for creating state machines. Here's what each component does:

### Core Fields

**`name`** (required)

- The template's internal identifier
- Automatically normalized to `snake_case`
- Automatically appends `_machine` suffix if not present
- Example: `"MyToggle"` becomes `"my_toggle_machine"`

**`states`** (required)

- List of `StateConfig` objects defining each state
- Each state can have:
  - `name`: The state identifier
  - `on_enter`: Method/template to run when entering this state
  - `on_exit`: Method/template to run when exiting this state
  - `children`: Nested states (for hierarchical machines)

**`transitions`** (required)

- List of `TransitionConfig` objects defining how to move between states
- Each transition includes:
  - `trigger`: The method name that triggers this transition
  - `source`: Starting state(s) - can be a single state or list
  - `dest`: Destination state
  - `conditions`: Optional list of condition methods
  - `unless`: Optional list of blocking conditions
  - `before`/`after`: Optional callbacks

**`initial`** (required)

- The starting state when the machine is first created

**`context_vars`** (optional)

- Dictionary of variables available in Jinja templates
- Accessible as `session.context.[instance_name]` in templates

**`hierarchical`** (optional, default: `false`)

- If `true`, uses HierarchicalMachine for nested states

**`saved_state`** (optional)

- Persisted current state (managed automatically)

## Adding State Machines to Agent Config YAML

State machines are defined in your agent configuration under the `state_machines` key. The **important distinction**: the YAML key is the **instance name** (how you'll reference it), while the template's `name` field is internal.

```yaml
state_machines:
  # Instance name: "help_visibility"
  # This is what you use in context.machines.help_visibility
  help_visibility:
    name: "toggle_help"  # Template name (becomes toggle_help_machine)
    states:
      - name: open
      - name: closed
    transitions:
      - trigger: show
        source: closed
        dest: open
      - trigger: hide
        source: open
        dest: closed
      - trigger: toggle
        source: [open, closed]
        dest: "{% if source == 'open' %}closed{% else %}open{% endif %}"
    initial: closed
    context_vars:
      description: "Controls help text visibility"

  # Instance name: "onboarding_flow"  
  onboarding_flow:
    name: "user_onboarding"
    states:
      - name: start
        on_enter: welcome_message
      - name: profile_setup
      - name: preferences
      - name: completed
    transitions:
      - trigger: begin_setup
        source: start
        dest: profile_setup
      - trigger: save_profile
        source: profile_setup
        dest: preferences
      - trigger: finish
        source: preferences
        dest: completed
    initial: start
```

## The ToggleMachine Pattern

The `ToggleMachine` is a pre-built template for simple on/off states. It's ideal for controlling visibility of instruction blocks:

```yaml
state_machines:
  advanced_mode:
    # Using the ToggleMachine class (if supported in YAML)
    type: ToggleMachine
    default_state: closed

  # Or define manually with the same pattern:
  debug_output:
    name: "toggle_debug"
    states:
      - name: open
      - name: closed
    transitions:
      - trigger: open
        source: closed
        dest: open
      - trigger: close
        source: open
        dest: closed
      - trigger: toggle
        source: [open, closed]
        dest: "{% if source == 'open' %}closed{% else %}open{% endif %}"
      - trigger: force_open
        source: [open, closed]
        dest: open
      - trigger: force_close
        source: [open, closed]
        dest: closed
    initial: closed
```

## Using State Machines in Prompts

State machines are accessed in your Jinja-like templates through the `InteractionContext`. The orchestrator is available as `context.machines`, and individual machines use dot notation: `context.machines.<instance_name>`.

### Available Context Methods

#### 1. `machine_state_block`

Renders a block based on the machine's current state:

```jinja
{% context.machine_state_block('help_visibility', 'help/', '_instructions') %}
```

This will render `{{ blocks/help/open_instructions }}` if the machine is in 'open' state, or `{{ blocks/help/closed_instructions }}` if in 'closed' state.

- **machine_name**: Instance name from YAML key
- **prefix**: Block path prefix (e.g., `'help/'`)
- **suffix**: Block path suffix (e.g., `'_instructions'`)

#### 2. `machine_when_block`

Conditionally include a block only when in a specific state:

```jinja
{% context.machine_when_block('onboarding_flow', 'profile_setup', 'onboarding/profile_form') %}
```

Returns `{{ blocks/onboarding/profile_form }}` only if `onboarding_flow` is in `profile_setup` state, otherwise returns empty string.

#### 3. `unless_machine_when_block`

Conditionally include a block when NOT in a specific state:

```jinja
{% context.unless_machine_when_block('onboarding_flow', 'completed', 'onboarding/progress_reminder') %}
```

Returns `{{ blocks/onboarding/progress_reminder }}` unless `onboarding_flow` is in `completed` state.

#### 4. `machine_if_else_block`

Choose between two blocks based on state:

```jinja
{% context.machine_if_else_block('advanced_mode', 'open', 'instructions/advanced', 'instructions/basic') %}
```

Returns `{{ blocks/instructions/advanced }}` if in 'open' state, otherwise `{{ blocks/instructions/basic }}`.

### Direct Machine Access

You can also directly access machine state and trigger transitions in templates:

```jinja
Current state: {{ context.machines.help_visibility.state }}

{% if context.machines.onboarding_flow.state == 'completed' %}
  {{ blocks/welcome_back }}
{% else %}
  {{ blocks/continue_onboarding }}
{% endif %}
```

## Practical Example

Here's a complete example showing an agent with adaptive help system:

**agent_config.yaml:**

```yaml
state_machines:
  help_level:
    name: "toggle_help_detail"
    states:
      - name: basic
      - name: detailed
      - name: expert
    transitions:
      - trigger: increase_detail
        source: basic
        dest: detailed
      - trigger: increase_detail
        source: detailed
        dest: expert
      - trigger: decrease_detail
        source: expert
        dest: detailed
      - trigger: decrease_detail
        source: detailed
        dest: basic
      - trigger: reset
        source: [basic, detailed, expert]
        dest: basic
    initial: basic
```

**prompt_template.jinja:**

```jinja
You are a helpful assistant.

{{ blocks/core_instructions }}

{% context.machine_state_block('help_level', 'help/', '_mode') %}

{% context.machine_when_block('help_level', 'expert', 'help/advanced_debugging') %}
```

This will dynamically include:

- `{{ blocks/help/basic_mode }}` when in basic state
- `{{ blocks/help/detailed_mode }}` when in detailed state  
- `{{ blocks/help/expert_mode }}` when in expert state
- Plus `{{ blocks/help/advanced_debugging }}` only in expert mode

## Key Points

1. **Instance Name vs Template Name**: The YAML key is how you reference the machine (`context.machines.help_level`), the `name` field is internal metadata
2. **State Persistence**: Machine states are automatically saved with chat sessions and restored on load
3. **Multi-pass Rendering**: The context methods return template placeholders (`{{ blocks/... }}`) that get rendered in subsequent passes
4. **No Direct State Changes in Templates**: Templates read state; state changes happen through triggers (typically via agent tools or user actions)