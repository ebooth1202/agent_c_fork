# TOOL-054: AgentCloneTools

**Category**: Tools  
**Type**: Toolset

## Overview

Create specialized agent clones for delegating focused tasks, enabling parallel work and context management. Clone tools provide the ability to spawn temporary agents that execute specific tasks and return results.

## Core Concept

**Agent Clones** are temporary, specialized instances of agents created to handle specific tasks:
- **Fresh Context**: Start with clean context window
- **Task-Focused**: Designed for single, specific deliverable
- **Disposable**: Exist only for task duration
- **Result-Oriented**: Return deliverables to parent agent

## Why Use Agent Clones?

### Without Clones
```
Main Agent:
├─ Task 1 (uses 20% context)
├─ Task 2 (uses 25% context)
├─ Task 3 (uses 30% context)
└─ Task 4 (CONTEXT BURNOUT - can't complete)
```

### With Clones
```
Main Agent:
├─ Delegates Task 1 → Clone A (fresh context) ✅
├─ Delegates Task 2 → Clone B (fresh context) ✅  
├─ Delegates Task 3 → Clone C (fresh context) ✅
└─ Delegates Task 4 → Clone D (fresh context) ✅

Main Agent context: Still available!
```

## When to Use Clone Tools

**✅ Good For:**
- Tasks requiring significant context
- Parallel execution of independent tasks
- Focused work with clear deliverable
- Preserving main agent context
- Specialized task execution

**❌ Not Ideal For:**
- Simple, quick operations
- Tasks requiring main agent state
- Highly interdependent work
- Conversational interactions

## Available Functions

| ID | Function | Purpose | Use Case |
|----|----------|---------|----------|
| **TOOL-055** | act_oneshot | Single request-response | Quick, focused tasks |
| **TOOL-056** | act_chat | Multi-turn conversation | Iterative refinement |

## Clone Types

### Oneshot Clones (act_oneshot)
- Single request, single response
- No memory between calls
- Fast and efficient
- Best for independent tasks

### Chat Clones (act_chat)
- Multi-turn conversations
- Maintains context within session
- Can refine and iterate
- Best for complex tasks needing back-and-forth

## Clone Task Design Principles

### ✅ Good Clone Tasks

**Single-Focused Deliverable:**
```
"Analyze the AuthController class and create a security assessment report in markdown format. Save to //project/.scratch/auth_security.md"
```

**Clear Success Criteria:**
```
"Extract all API endpoints from the controllers and create a table with: Method, Path, Parameters. Save as CSV."
```

**Time-Bounded (15-30 minutes):**
```
"Research top 5 project management tools and create comparison table focusing on pricing and integrations."
```

### ❌ Poor Clone Tasks

**Task Sequences:**
```
❌ "Research tools, analyze features, compare prices, create recommendations, and generate presentation"
```

**Open-Ended:**
```
❌ "Explore the codebase and see what you find"
```

**Requires Main Agent State:**
```
❌ "Continue the analysis we were doing earlier"
```

## Common Workflows

### Workflow 1: Parallel Analysis
```python
# Delegate multiple independent tasks
clone_a_result = act_oneshot(
    request="Analyze Module A for security issues",
    agent_key="security_analyst"
)

clone_b_result = act_oneshot(
    request="Analyze Module B for security issues",
    agent_key="security_analyst"
)

clone_c_result = act_oneshot(
    request="Analyze Module C for security issues",
    agent_key="security_analyst"
)

# Synthesize results
combined_analysis = synthesize_findings([
    clone_a_result,
    clone_b_result,
    clone_c_result
])
```

### Workflow 2: Iterative Refinement
```python
# Start chat session
session_id = act_chat(
    message="Create initial draft of API documentation",
    agent_key="technical_writer"
)['session_id']

# Refine
act_chat(
    message="Add code examples to each endpoint",
    agent_key="technical_writer",
    session_id=session_id
)

# Final polish
result = act_chat(
    message="Format as markdown and add table of contents",
    agent_key="technical_writer",
    session_id=session_id
)
```

## Best Practices

### 1. Complete Task Context
Provide everything the clone needs:

```python
act_oneshot(
    request="""
    Analyze the AuthController class for security issues.
    
    File location: //project/src/controllers/AuthController.py
    
    Focus areas:
    - Input validation
    - Authentication logic
    - Token handling
    
    Deliverable: Markdown report saved to //project/.scratch/auth_analysis.md
    """,
    agent_key="security_analyst"
)
```

### 2. Clear Deliverable Location
Always specify where outputs go:

```python
"Save results to //project/.scratch/results.csv"
"Create report at //project/docs/analysis.md"
```

### 3. Single Focused Deliverable
One task = one output:

```python
# ✅ Good
"Create comparison table of tools"

# ❌ Bad
"Research tools, compare them, write recommendations, and create presentation"
```

## Context Management

### Preserving Main Agent Context
```python
# Main agent has valuable context built up
# Don't burn it on large task

# Instead, delegate:
result = act_oneshot(
    request="[Large task that would burn context]",
    agent_key="specialist"
)

# Main agent context preserved!
```

### Fresh Context Advantage
```python
# Clone starts fresh, no context pollution
# Perfect for:
- Large file analysis
- Complex research
- Multi-step processing
```

## Integration with Planning Tools

```python
# Create plan with tasks
wsp_create_plan(plan_id="analysis")
wsp_create_task(
    task_id="task1",
    title="Analyze Module A"
)

# Delegate to clone
result = act_oneshot(
    request="Analyze Module A - see //project/.scratch/task1_context.md",
    agent_key="analyst"
)

# Update task with results
wsp_update_task(
    task_id="task1",
    completed=True,
    completion_report=f"Analysis complete. {result['summary']}"
)
```

## Error Handling

```python
try:
    result = act_oneshot(request="[task]", agent_key="agent")
except Exception as e:
    # Clone failed - context burnout or error
    # Break task into smaller pieces
    result_part1 = act_oneshot(request="[part 1]", agent_key="agent")
    result_part2 = act_oneshot(request="[part 2]", agent_key="agent")
```

## Related Tools

- **TOOL-009: WorkspacePlanningTools** - Plan clone delegation
- **TOOL-057: AgentTeamTools** - For coordinating multiple agents

## Related Techniques

- **TECH-004: Delegation Template Patterns** - Structuring clone tasks

## Note on Individual Functions

Individual function documentation for this toolset (TOOL-055, TOOL-056) is not currently available in the source files. Refer to the overview above for usage patterns and examples.
