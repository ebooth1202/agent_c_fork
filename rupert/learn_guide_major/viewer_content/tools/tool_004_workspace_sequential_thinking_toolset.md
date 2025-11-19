# TOOL-030: WorkspaceSequentialThinkingTools

**Category**: Tools  
**Type**: Toolset

## Overview

Enable agents to capture exploratory thinking, create branching thought processes, and build persistent reasoning chains that survive across sessions. Think of this as "showing your work" in a way that can be referenced, branched, and refined.

## What is Sequential Thinking?

Sequential Thinking Tools let you:
- **Capture reasoning steps** as you explore problems
- **Branch thought processes** when considering alternatives
- **Revise thinking** as understanding evolves
- **Persist thinking across sessions** for later reference
- **Share reasoning** with other agents or users

## Why Use Sequential Thinking Tools?

### Without Sequential Thinking

```
Agent: "Let me figure this out..."
[Thinks through problem]
[Reaches conclusion]
Agent: "The answer is X"

User: "How did you reach that conclusion?"
Agent: "Um... I reasoned through it?"
[Can't show the steps]
```

### With Sequential Thinking

```
Agent: "Let me think through this systematically..."
[Creates thinking object]
[Adds thought: "Initial observation..."]
[Adds thought: "This suggests..."]
[Creates branch: "Alternative approach"]
[Adds thought to branch: "If we consider..."]
[Revises earlier thought based on new insight]

Agent: "The answer is X, and here's my reasoning..."
[Shows complete thought chain]

User: "Why didn't you choose Y?"
Agent: "I explored that in branch 2..."
[Shows alternative reasoning path]
```

## Core Capabilities

- **Linear Thought Chains**: Build sequential reasoning steps
- **Branching Logic**: Explore multiple approaches simultaneously
- **Thought Revision**: Update understanding as knowledge grows
- **Persistent Reasoning**: Thinking survives session interruptions
- **Shareable Logic**: Export reasoning for review or handoff

## When to Use This Suite

**✅ Good For:**
- Complex problem-solving requiring exploration
- Reasoning that needs to be documented and reviewed
- Decision-making processes with multiple options
- Exploratory analysis where approach isn't predetermined
- Thinking that builds iteratively over time

**❌ Not Ideal For:**
- Simple, straightforward operations
- Tasks with clear, predetermined steps (use **TOOL-009: WorkspacePlanningTools**)
- Storing structured knowledge (use **TOOL-018: WorkspaceKnowledgeTools**)
- File operations (use **TOOL-001: WorkspaceTools**)

## Available Functions

### Thinking Management
| Function | Purpose |
|----------|---------|
| **TOOL-031** | create_thinking | Create new thinking object |
| **TOOL-035** | get_thinking | Retrieve thinking details |
| **TOOL-036** | list_thinkings | List all thinking objects |
| **TOOL-037** | delete_thinking | Remove thinking object |

### Building Thought Chains
| Function | Purpose |
|----------|---------|
| **TOOL-032** | add_thought | Add thought to chain |
| **TOOL-033** | revise_thought | Update existing thought |
| **TOOL-034** | create_branch | Create alternative reasoning path |

## Sequential Thinking vs Other Tools

| Need | Use This | Not This |
|------|----------|----------|
| **Explore problem space** | Sequential Thinking | Planning Tool |
| **Document reasoning** | Sequential Thinking | Text file |
| **Branch alternatives** | Sequential Thinking | Multiple files |
| **Track execution tasks** | Planning Tool | Sequential Thinking |
| **Store structured facts** | Knowledge Graph | Sequential Thinking |

## Thought Structure

### Thoughts
Individual reasoning steps in a chain:
```python
{
  "thought_id": "thought_1",
  "content": "Initial observation: System has 3 modules...",
  "sequence": 1,
  "timestamp": "...",
  "parent_branch": "main"
}
```

### Branches
Alternative reasoning paths:
```python
{
  "branch_id": "alternative_approach",
  "parent_branch": "main",
  "diverges_at_thought": "thought_3",
  "description": "What if we optimize for speed instead?"
}
```

## Common Workflows

### Workflow 1: Linear Reasoning
```python
# 1. Create thinking object
create_thinking(
    workspace="project",
    thinking_id="security_analysis",
    title="Security Analysis of Auth Module"
)

# 2. Add thoughts sequentially
add_thought(
    thinking_id="security_analysis",
    content="Step 1: Examining token validation..."
)

add_thought(
    thinking_id="security_analysis",
    content="Step 2: Token validation uses HS256, which is secure..."
)

add_thought(
    thinking_id="security_analysis",
    content="Step 3: However, no expiration checking found..."
)

# 3. Revise earlier thought
revise_thought(
    thinking_id="security_analysis",
    thought_id="thought_2",
    new_content="Step 2: Token validation uses HS256, but secret key is hardcoded..."
)
```

### Workflow 2: Branching Exploration
```python
# 1. Build main reasoning chain
add_thought(content="Approach: Refactor module for better performance")
add_thought(content="Benefit: 50% speed improvement")
add_thought(content="Drawback: Requires 2 weeks refactor")

# 2. Create branch to explore alternative
create_branch(
    thinking_id="refactor_analysis",
    branch_id="alternative",
    parent_branch="main",
    diverges_at_thought="thought_1",
    description="What if we optimize without full refactor?"
)

# 3. Add thoughts to branch
add_thought(
    thinking_id="refactor_analysis",
    content="Alternative: Use caching layer instead",
    branch="alternative"
)

add_thought(
    thinking_id="refactor_analysis",
    content="Benefit: 30% speed improvement, only 3-day implementation",
    branch="alternative"
)

# 4. Compare branches and decide
```

### Workflow 3: Iterative Refinement
```python
# Session 1: Initial exploration
create_thinking(thinking_id="analysis")
add_thought(content="Initial hypothesis: Module is slow due to database calls")

# Session 2: Continue after interruption
get_thinking(thinking_id="analysis")  # Review where you left off
add_thought(content="After profiling: Database is fine, issue is in rendering")

# Session 3: Revise understanding
revise_thought(
    thought_id="thought_1",
    new_content="REVISED: Original hypothesis was wrong. Real issue is rendering."
)
```

## Visualization Example

```
Main Branch:
├─ Thought 1: "Analyzing authentication system..."
├─ Thought 2: "Found potential issue with token expiration"
├─ Thought 3: "Need to decide: Quick fix or full refactor?"
│   ├─── Branch "quick_fix":
│   │    ├─ Thought 4a: "Quick fix: Add expiration check"
│   │    ├─ Thought 5a: "Pros: Fast implementation"
│   │    └─ Thought 6a: "Cons: Technical debt remains"
│   │
│   └─── Branch "full_refactor":
│        ├─ Thought 4b: "Full refactor: Redesign auth module"
│        ├─ Thought 5b: "Pros: Clean architecture"
│        └─ Thought 6b: "Cons: 2-week timeline"
│
└─ Thought 7: "Decision: Quick fix for now, schedule refactor"
```

## Best Practices

### 1. Meaningful Thought Content
```python
# ❌ Too vague
add_thought(content="Looking at the code")

# ✅ Specific
add_thought(content="Examining PremiumCalculator.calculate() method for complexity issues")
```

### 2. Use Branches for Alternatives
```python
# When you reach a decision point, branch:
add_thought(content="Need to choose between approaches A and B")

create_branch(branch_id="approach_a", description="Exploring approach A")
create_branch(branch_id="approach_b", description="Exploring approach B")
```

### 3. Revise Don't Delete
```python
# ❌ Don't hide incorrect reasoning
# (Deleting thoughts loses valuable context)

# ✅ Revise to show evolution
revise_thought(
    thought_id="thought_3",
    new_content="REVISED: Initial assumption was incorrect. Actually..."
)
```

### 4. Document Decisions
```python
# After exploring branches, document choice:
add_thought(content="DECISION: Choosing approach B because [specific reasons]")
```

## Real-World Example

```python
# Analyzing a security issue

create_thinking(
    thinking_id="security_investigation",
    title="Token Validation Security Analysis"
)

# Build understanding
add_thought(content="1. Token validation is in AuthController.validate()")
add_thought(content="2. Uses HS256 algorithm - standard choice")
add_thought(content="3. Wait - secret key is hardcoded in source!")

# Branch to explore severity
create_branch(
    branch_id="severity_high",
    description="If we treat as critical"
)

add_thought(
    content="High severity: Requires immediate hotfix",
    branch="severity_high"
)

create_branch(
    branch_id="severity_medium",
    description="If we treat as medium priority"
)

add_thought(
    content="Medium severity: Can fix in next sprint",
    branch="severity_medium"
)

# Make decision
add_thought(content="DECISION: HIGH severity. Key is exposed in version control history")
```

## Storage

- Thinking objects stored in workspace metadata under `_thinkings` key
- Persists across sessions automatically
- Accessible to all agents in workspace

## Related Tools

- **TOOL-009: WorkspacePlanningTools** - For execution tracking (not exploration)
- **TOOL-018: WorkspaceKnowledgeTools** - For structured knowledge (not reasoning)
- **TOOL-001: WorkspaceTools** - For file operations

## Related Techniques

- **TECH-005: Progressive Discovery** - Building understanding incrementally
- **TECH-008: Decision Documentation** - Capturing reasoning for decisions

## Note on Individual Functions

Individual function documentation for this toolset (TOOL-031 through TOOL-037) is not currently available in the source files. Refer to the overview above for usage patterns and examples.
