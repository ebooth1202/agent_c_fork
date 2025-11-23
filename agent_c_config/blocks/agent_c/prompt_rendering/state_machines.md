# State Machines in Prompt Rendering

## What Are State Machines?

State machines provide **dynamic, adaptive agent behavior** by controlling which instruction blocks are rendered based on the current state of a conversation or workflow.

### Key Concepts

- **States**: Different modes the machine can be in (e.g., "basic", "detailed", "expert")
- **Transitions**: How to move between states (e.g., "increase_detail")
- **Triggers**: Methods that cause transitions (the agent can call these)
- **State-Based Blocks**: Different instruction blocks for different states

### Why Use State Machines?

✅ **Adaptive behavior** - Agent can adjust its own instructions  
✅ **Progressive complexity** - Start simple, add detail as needed  
✅ **Workflow management** - Guide multi-step processes  
✅ **Token efficiency** - Show only what's needed for current state  
✅ **User-controlled experience** - Different modes for different preferences  

## Defining State Machines

State machines are defined in agent configuration YAML:

```yaml
state_machines:
  # Instance name (how you reference it)
  help_level:
    # Template name (internal identifier)
    name: "help_detail_toggle"
    
    # Possible states
    states:
      - name: basic
      - name: detailed
      - name: expert
    
    # How to move between states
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
    
    # Starting state
    initial: basic
```

### Instance Name vs. Template Name

- **YAML key** (`help_level`): How you reference the machine in templates
  - Use as: `context.machines.help_level.state`
- **`name` field** (`help_detail_toggle`): Internal identifier
  - Becomes: `help_detail_toggle_machine` internally

## Using State Machines in Templates

### Accessing Machines

State machines are available through `context.machines`:

```markdown
Current help level: ^{^{ context.machines.help_level.state ^}^}

^{^% if context.machines.help_level.state == "expert" ^%^}
  You're in expert mode!
^{^% endif ^%^}
```

### State-Based Block Rendering

#### `machine_state_block(machine_name, prefix, suffix)`

Render different blocks based on the current state:

```markdown
^{^% context.machine_state_block('help_level', 'help/', '_mode') ^%^}
```

**What this does:**
- If state is "basic" → renders `^{^{ blocks/help/basic_mode ^}^}`
- If state is "detailed" → renders `^{^{ blocks/help/detailed_mode ^}^}`
- If state is "expert" → renders `^{^{ blocks/help/expert_mode ^}^}`

The block path is constructed as: `prefix + state_name + suffix`

#### `machine_when_block(machine_name, state_name, block_path)`

Include a block only when in a specific state:

```markdown
^{^% context.machine_when_block('help_level', 'expert', 'help/advanced_debugging') ^%^}
```

**What this does:**
- If `help_level` is in "expert" state → renders `^{^{ blocks/help/advanced_debugging ^}^}`
- Otherwise → renders nothing

#### `unless_machine_when_block(machine_name, state_name, block_path)`

Include a block when NOT in a specific state:

```markdown
^{^% context.unless_machine_when_block('onboarding_flow', 'completed', 'onboarding/progress_reminder') ^%^}
```

**What this does:**
- If `onboarding_flow` is NOT in "completed" state → renders `^{^{ blocks/onboarding/progress_reminder ^}^}`
- If in "completed" state → renders nothing

#### `machine_if_else_block(machine_name, state_name, if_block, else_block)`

Choose between two blocks based on state:

```markdown
^{^% context.machine_if_else_block(
    'user_mode',
    'advanced',
    'instructions/advanced',
    'instructions/basic'
) ^%^}
```

**What this does:**
- If `user_mode` is in "advanced" state → renders `^{^{ blocks/instructions/advanced ^}^}`
- Otherwise → renders `^{^{ blocks/instructions/basic ^}^}`

## Agent Tools for State Machines

Agents can control state machines using built-in tools:

### `machine_state(machine_name)`

Get the current state:

```python
# Agent calls:
machine_state("help_level")

# Returns:
"Machine **help_level** is currently in state: `basic`"
```

### `set_machine_state(machine_name, state)`

Force a specific state:

```python
# Agent calls:
set_machine_state("help_level", "expert")

# Returns:
"Machine **help_level** state set to: `expert`"
```

### `machine_trigger(machine_name, trigger)`

Trigger a transition:

```python
# Agent calls:
machine_trigger("help_level", "increase_detail")

# Returns:
"Machine **help_level** transitioned via 'increase_detail' to state: `detailed`"
```

### `list_machine_triggers(machine_name)`

See available triggers from current state:

```python
# Agent calls:
list_machine_triggers("help_level")

# Returns:
"Machine **help_level** triggers from state `basic`: `increase_detail`, `reset`"
```

## Complete Example: Adaptive Help System

### Configuration

```yaml
state_machines:
  help_level:
    name: "help_detail_toggle"
    states:
      - name: minimal
      - name: standard
      - name: detailed
    transitions:
      - trigger: more_detail
        source: [minimal, standard]
        dest: "^{^% if source == 'minimal' ^%^}standard^{^% else ^%^}detailed^{^% endif ^%^}"
      
      - trigger: less_detail
        source: [detailed, standard]
        dest: "^{^% if source == 'detailed' ^%^}standard^{^% else ^%^}minimal^{^% endif ^%^}"
      
      - trigger: reset
        source: [minimal, standard, detailed]
        dest: minimal
    initial: standard
```

### Agent Template

```markdown
You are a helpful assistant.

^{^{ blocks/core/instructions ^}^}

^{^% context.machine_state_block('help_level', 'help/', '_instructions') ^%^}

^{^% context.machine_when_block('help_level', 'detailed', 'help/advanced_examples') ^%^}
```

### Block Files

**`blocks/help/minimal_instructions.md`:**
```markdown
## Help Mode: Minimal

Concise responses. Key points only.
```

**`blocks/help/standard_instructions.md`:**
```markdown
## Help Mode: Standard

Clear explanations with examples when helpful.
```

**`blocks/help/detailed_instructions.md`:**
```markdown
## Help Mode: Detailed

Comprehensive explanations with multiple examples, edge cases, and best practices.
```

**`blocks/help/advanced_examples.md`:**
```markdown
## Advanced Examples

(Only shown in detailed mode)

- Complex edge cases
- Performance considerations
- Advanced patterns
```

### User Interaction

1. **Initial state: "standard"**
   - Agent sees standard instructions

2. **User: "I need more detailed explanations"**
   - Agent calls: `machine_trigger("help_level", "more_detail")`
   - State changes to "detailed"
   - Next completion shows detailed instructions + advanced examples

3. **User: "That's too much information"**
   - Agent calls: `machine_trigger("help_level", "less_detail")`
   - State changes to "standard"
   - Next completion shows standard instructions only

## Common State Machine Patterns

### Pattern: Multi-Step Workflow

```yaml
state_machines:
  task_flow:
    states:
      - name: planning
      - name: executing
      - name: reviewing
      - name: completed
    transitions:
      - trigger: start_execution
        source: planning
        dest: executing
      - trigger: finish_execution
        source: executing
        dest: reviewing
      - trigger: approve
        source: reviewing
        dest: completed
      - trigger: revise
        source: reviewing
        dest: planning
    initial: planning
```

```markdown
^{^% context.machine_state_block('task_flow', 'workflow/', '_phase') ^%^}
```

### Pattern: User Onboarding

```yaml
state_machines:
  onboarding:
    states:
      - name: welcome
      - name: profile_setup
      - name: tutorial
      - name: completed
    transitions:
      - trigger: next_step
        source: welcome
        dest: profile_setup
      - trigger: next_step
        source: profile_setup
        dest: tutorial
      - trigger: finish_onboarding
        source: tutorial
        dest: completed
    initial: welcome
```

```markdown
^{^% context.unless_machine_when_block('onboarding', 'completed', 'onboarding/current_step') ^%^}
```

### Pattern: Feature Phases

```yaml
state_machines:
  feature_access:
    states:
      - name: trial
      - name: basic
      - name: premium
    transitions:
      - trigger: upgrade
        source: trial
        dest: basic
      - trigger: upgrade
        source: basic
        dest: premium
      - trigger: downgrade
        source: premium
        dest: basic
    initial: trial
```

```markdown
^{^% context.machine_state_block('feature_access', 'features/', '_available') ^%^}
```

### Pattern: Debug Levels

```yaml
state_machines:
  debug_level:
    states:
      - name: off
      - name: basic
      - name: verbose
    transitions:
      - trigger: enable_debug
        source: off
        dest: basic
      - trigger: increase_verbosity
        source: basic
        dest: verbose
      - trigger: disable_debug
        source: [basic, verbose]
        dest: off
    initial: off
```

```markdown
^{^% if context.machines.debug_level.state != 'off' ^%^}
  ^{^% context.machine_state_block('debug_level', 'debug/', '_output') ^%^}
^{^% endif ^%^}
```

## Advanced Features

### Conditional Transitions

Use Jinja expressions in transition destinations:

```yaml
transitions:
  - trigger: next_level
    source: [beginner, intermediate, advanced]
    dest: "^{^% if source == 'beginner' ^%^}intermediate^{^% elif source == 'intermediate' ^%^}advanced^{^% else ^%^}expert^{^% endif ^%^}"
```

### Multiple Source States

Transitions can apply to multiple source states:

```yaml
transitions:
  - trigger: reset
    source: [state1, state2, state3, state4]
    dest: initial_state
```

### State with Callbacks

States can have `on_enter` and `on_exit` callbacks:

```yaml
states:
  - name: active
    on_enter: log_activation
    on_exit: cleanup_resources
```

## State Persistence

State machines persist throughout the chat session:

- ✅ State survives across multiple agent completions
- ✅ State is specific to the session
- ✅ State is saved with the session
- ✅ Cloned sessions inherit state from parent at clone time

## Best Practices

### ✅ DO:

1. **Use Meaningful State Names**

```yaml
states:
  - name: planning  # Good
  - name: executing  # Good
  - name: state1  # Bad
  - name: mode_a  # Bad
```

2. **Provide Clear Transitions**

```yaml
transitions:
  - trigger: start_work  # Good - clear intent
  - trigger: go  # Bad - unclear
```

3. **Start with Sensible Initial State**

```yaml
initial: standard  # Most users start here
```

4. **Document State Purpose**

```markdown
<!-- States: minimal, standard, detailed -->
<!-- minimal: Concise responses only -->
<!-- standard: Normal detail level -->
<!-- detailed: Comprehensive with examples -->
```

5. **Use State-Based Blocks**

Let the state machine control which blocks appear:

```markdown
^{^% context.machine_state_block('help_level', 'help/', '_mode') ^%^}
```

### ❌ DON'T:

1. **Create Too Many States**

Keep it manageable. 3-5 states is often enough.

2. **Make Complex Transition Logic**

If transitions are complex, simplify the state machine design.

3. **Forget Initial State**

Always set an `initial` state.

4. **Change States Without Agent Control**

Let the agent trigger transitions based on user needs.