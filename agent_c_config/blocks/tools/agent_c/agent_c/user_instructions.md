# State Machine Management Tools

These tools allow the agent to manage its own behavior dynamically through state machines. 

## What Are State Machines?

State machines are configurations that track different states and control:
- Which instructions the agent receives
- What capabilities are enabled/disabled
- How the agent behaves in different modes

## Toggles

Toggles are simple on/off switches (open/closed states) that the agent can use to:
- Enable or disable specific features
- Modify its behavior temporarily
- Control which instruction blocks it sees

## When Will The Agent Use These?

The agent may use state machine tools when you:
- Ask it to enable or disable specific behaviors
- Request temporary changes (e.g., "be more concise for the next few messages")
- Need it to switch between different operating modes
- Want to check what toggles or states are currently active

## Examples

**"Enable verbose mode for your next 3 responses"**
- Agent uses `set_toggle_open(name="verbose", open_for=3)`

**"What toggles do you have active?"**
- Agent uses `list_toggles()` to show current configuration

**"Turn off expert mode"**
- Agent uses `set_toggle_closed(name="expert_mode")`

These tools give the agent fine-grained control over its own behavior, allowing it to adapt to your needs dynamically.
