# Process Management

Your agent can follow structured, multi-step workflows called processes. Processes provide a systematic way to complete complex tasks with clear stages and progress tracking.

## How Processes Work

A process is a template that defines:
- A series of steps to complete
- Instructions for each step
- How to move from one step to the next
- Optional branches for different paths

When the agent starts a process, it creates an instance that tracks:
- Which step is currently active
- Which steps have been completed
- Inputs and outputs from each step
- Overall progress through the workflow

## Using Processes

Ask the agent to:
- **See available processes**: "What processes are available?"
- **Start a process**: "Start the {process_name} process"
- **Check progress**: "Where are we in the process?"
- **View current step**: "What's the current step?"

The agent will automatically:
- Show you the current step's instructions
- Complete steps as work is done
- Track progress
- Move to the next step when ready

## Process Benefits

- **Consistency**: Same steps every time
- **Progress Tracking**: Always know where you are
- **Clear Instructions**: Each step has specific guidance
- **Completeness**: Nothing gets skipped
- **Repeatability**: Run the same process multiple times

## Example Processes

Your system may include processes for:
- Code review workflows
- Deployment procedures
- Data analysis pipelines
- Content creation workflows
- Research methodologies
- Quality assurance checklists

Ask the agent to list available processes to see what's configured for your use.
