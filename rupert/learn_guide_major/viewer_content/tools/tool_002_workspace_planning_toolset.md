# TOOL-009: WorkspacePlanningTools

**Category**: Tools  
**Type**: Toolset

## Overview

Enable agents to create structured plans, break work into tasks, and track progress across sessions. Planning tools provide persistent task management that survives interruptions and enables coordination between agents.

## Quick Navigation

Jump to specific tools:
- [wsp_create_plan](#wsp-create-plan)
- [wsp_create_task](#wsp-create-task)
- [wsp_update_task](#wsp-update-task)
- [wsp_delete_task](#wsp-delete-task)
- [wsp_list_tasks](#wsp-list-tasks)
- [wsp_get_task](#wsp-get-task)
- [wsp_get_plan](#wsp-get-plan)
- [wsp_add_lesson_learned](#wsp-add-lesson-learned)

## Core Capabilities

- Create project plans with clear objectives
- Break work into hierarchical tasks and subtasks
- Track progress and completion status
- Capture lessons learned from execution
- Enable multi-agent coordination
- Persist state across sessions

## When to Use This Suite

**✅ Good For:**
- Multi-step workflows requiring structure
- Work that needs to persist across sessions
- Delegation and coordination between agents
- Tracking progress on complex projects
- Quality gates and validation checkpoints
- State management during interruptions

**❌ Not Ideal For:**
- Simple single-step tasks
- Pure data collection (use **WorkspaceKnowledgeTools**)
- Exploratory thinking (use **WorkspaceSequentialThinkingTools**)

## Available Functions

| Function | Purpose | When to Use |
|----------|---------|-------------|
| **wsp_create_plan** | Create project plan | Starting new project or initiative |
| **wsp_create_task** | Add task to plan | Breaking down work into steps |
| **wsp_update_task** | Update task status/info | Marking progress, adding context |
| **wsp_get_plan** | View plan details | Checking current plan structure |
| **wsp_list_tasks** | See all tasks in plan | Getting overview of work |
| **wsp_add_lesson_learned** | Capture insights | Documenting key discoveries |
| **wsp_get_task** | Get specific task | Reviewing task details |
| **wsp_delete_task** | Remove task | Cleaning up obsolete tasks |

## The Planning Workflow

```
1. Create Plan
   ↓
2. Break into Tasks
   ↓
3. Work on Tasks (update as you go)
   ↓
4. Mark Complete
   ↓
5. Capture Lessons Learned
```

## Common Workflows

### Workflow 1: Analysis Project
```
Step 1: wsp_create_plan → "Code Analysis Project"
Step 2: wsp_create_task → "Analyze Module A"
Step 3: wsp_create_task → "Analyze Module B"
Step 4: Execute tasks, update status with wsp_update_task
Step 5: wsp_add_lesson_learned → Capture insights
```

### Workflow 2: Clone Coordination
```
Main Agent:
Step 1: Create plan with tasks
Step 2: Delegate tasks to clones

Clones:
Step 3: Execute assigned tasks

Main Agent:
Step 4: Update tasks with clone results
Step 5: Synthesize findings
```

## Why Use Planning Tools?

**Without Planning:**
```
Agent: "I need to analyze these modules..."
[Starts work]
[Gets interrupted]
[Forgets where they were]
[User asks "what's the status?"]
Agent: "Um... I was working on something..."
```

**With Planning:**
```
Agent: "Creating analysis plan..."
[Plan created with 3 tasks]
[Works on Task 1, marks complete]
[Gets interrupted]
[Returns later]
Agent: "Resuming Task 2 from plan..."
[User asks "what's the status?"]
Agent: "Task 1 complete, Task 2 in progress, Task 3 pending"
```

## Comparison with Other Tools

**Planning Tools vs Knowledge Graphs:**

| Aspect | Planning Tools | Knowledge Graphs |
|--------|----------------|------------------|
| **Purpose** | Track tasks | Store knowledge |
| **Structure** | Tasks + Subtasks | Entities + Relations |
| **Time-Based** | Yes (sequences, completion) | No |
| **Best For** | Short-term work | Long-term knowledge |

**Example:**
```python
# Planning Tool: What you NEED TO DO
"Task 1: Analyze PremiumCalculator"
"Task 2: Document dependencies"

# Knowledge Graph: What you KNOW
"PremiumCalculator depends on RatingEngine"
```

## Storage

- Plans stored in workspace metadata under `_plans` key
- Persists across sessions automatically
- Accessible to all agents in workspace
- No manual file management required

## Related Tools

- **WorkspaceKnowledgeTools** - For storing findings from tasks
- **AgentCloneTools** - For delegating tasks to clones
- **WorkspaceMetadataTools** - Underlying storage mechanism

## Related Techniques

- **SETP-018: Planning Coordination Guidelines** - Best practices for planning
- **TECH-002: Delegation Template Patterns** - Structuring delegated tasks

---

## wsp_create_plan {#wsp-create-plan}

**Tool Type**: Planning Function

## Function Name

`wsp_create_plan`

## Purpose

Creates a new structured plan in the workspace to organize and track multi-step work.

## Usage

```python
wsp_create_plan(
    plan_path="//workspace/analysis_project",
    title="Codebase Analysis Project",
    description="Comprehensive analysis of the codebase structure and dependencies"
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| plan_path | string | Yes | N/A | Path in format //workspace/plan_id |
| title | string | Yes | N/A | Human-readable plan title |
| description | string | No | None | Detailed plan description |

## Output

Returns plan metadata including:
- Plan ID
- Title and description
- Creation timestamp
- Empty task list

## When to Use

**✅ Use This Function When:**
- Starting a multi-step analysis project
- Breaking down complex work that requires tracking
- Coordinating work between multiple agents
- Work needs to persist across sessions
- User asks for project status

**❌ Don't Use This Function When:**
- Single-step task
- Simple operations that don't need tracking
- Pure exploration (use **WorkspaceSequentialThinkingTools**)

## Decision Criteria

**Use Planning Tools When Work Has:**
- 3+ distinct steps or phases
- Quality gates or validation points
- Delegation needs
- Risk of interruption
- Need for progress visibility

## Examples

### Example 1: Analysis Project
```python
wsp_create_plan(
    plan_path="//project/codebase_analysis",
    title="Codebase Analysis",
    description="Analyze architecture, dependencies, and code quality"
)
```

### Example 2: Migration Project
```python
wsp_create_plan(
    plan_path="//project/api_migration",
    title="API Migration to v2",
    description="Migrate endpoints from v1 to v2 API structure"
)
```

### Example 3: Research Project
```python
wsp_create_plan(
    plan_path="//workspace/tool_research",
    title="Tool Capability Research",
    description="Research and document available tool capabilities"
)
```

## Plan Naming Conventions

**Plan Path Format:** `//workspace/descriptive_plan_name`

**Good Names:**
- `//project/api_analysis`
- `//project/bug_investigation`
- `//workspace/refactor_auth_module`

**Bad Names:**
- `//project/plan1` (not descriptive)
- `//project/do_stuff` (vague)

## After Creating a Plan

```
Step 1: wsp_create_plan
         ↓
Step 2: wsp_create_task (add tasks)
         ↓
Step 3: Work on tasks
         ↓
Step 4: wsp_update_task (track progress)
```

## Best Practices

- Use clear, descriptive titles
- Include helpful description with context
- Create plan before delegating work to clones
- One plan per distinct project/initiative
- Use consistent naming conventions

## Storage Location

Plans are stored in workspace metadata under `_plans` key:
```
//workspace/meta/_plans/plan_id
```

No manual file management required.

## Related Functions

- **wsp_create_task** - Add tasks to plan
- **wsp_get_plan** - View plan details
- **wsp_list_tasks** - See all tasks

## Common Pitfall

❌ **Creating plan after starting work**
```python
# Agent starts work
# Gets interrupted
# User asks "what's the status?"
# Agent creates plan retroactively
```

✅ **Create plan BEFORE starting work**
```python
# Agent creates plan
# Adds tasks
# Starts work with clear structure
# Can always report status
```

---

## wsp_create_task {#wsp-create-task}

**Tool Type**: Planning Function

## Function Name

`wsp_create_task`

## Purpose

Creates a new task within a plan, breaking work into actionable steps with clear objectives and context.

## Usage

```python
wsp_create_task(
    plan_path="//workspace/plan_id",
    title="Analyze Authentication Module",
    description="Review auth module for security issues",
    context="Focus on token validation and session management",
    priority="high",
    parent_id=None,      # For subtasks
    sequence=1           # Display order
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| plan_path | string | Yes | N/A | Path to plan |
| title | string | Yes | N/A | Task title |
| description | string | No | None | What needs to be done |
| context | string | No | None | HOW to do it, resources, constraints |
| priority | string | No | "medium" | "low", "medium", or "high" |
| parent_id | string | No | None | Parent task ID for subtasks |
| sequence | integer | No | Auto | Display order |

## Output

Returns task metadata including:
- Task ID (auto-generated)
- Title, description, context
- Priority and sequence
- Creation timestamp
- Completion status (false)

## The Critical Difference: Description vs Context

**Description:** WHAT needs to be done  
**Context:** HOW to do it

### Example
```python
wsp_create_task(
    title="Research Project Management Tools",
    
    description="Identify top 5 PM tools and compare features",
    
    context="""
    HOW TO APPROACH:
    - Focus on tools for small teams (5-10 people)
    - Check pricing, integrations, ease of use
    - Create comparison table
    
    RESOURCES:
    - See //workspace/pm_tools_list.md for initial candidates
    
    CONSTRAINTS:
    - Max 30 minutes research time
    - Must support API integration
    """
)
```

## When to Use

**✅ Use This Function When:**
- Breaking plan into actionable steps
- Delegating work to clones
- Need clear success criteria
- Work can be completed in discrete units

**❌ Don't Use This Function When:**
- Task is too vague or open-ended
- No clear completion criteria
- Work is exploratory (use **WorkspaceSequentialThinkingTools**)

## Task Design Principles

### ✅ Good Task Design
```python
# SINGLE-FOCUSED
wsp_create_task(
    title="Analyze Authentication Module",
    description="Review security of auth module",
    context="Focus on: token validation, session mgmt, input sanitization"
)

# TIME-BOUNDED
wsp_create_task(
    title="Research Top 5 PM Tools",
    description="Create comparison table",
    context="Max 30 minutes. Focus on pricing and integrations."
)

# CLEAR SUCCESS CRITERIA
wsp_create_task(
    title="Document API Endpoints",
    description="Create markdown table of all endpoints",
    context="Include: method, path, params, response format"
)
```

### ❌ Bad Task Design
```python
# TASK SEQUENCE (causes context burnout)
wsp_create_task(
    title="Complete Project",
    description="Do steps 1-5: research, analyze, document, review, deploy"
)

# TOO VAGUE
wsp_create_task(
    title="Look into the code",
    description="Figure out what it does"
)

# OPEN-ENDED
wsp_create_task(
    title="Explore codebase",
    description="See what you can find"
)
```

## Hierarchical Tasks

Create parent-child relationships:

```python
# Parent task
parent = wsp_create_task(
    title="API Migration",
    description="Migrate all endpoints to v2"
)

# Child tasks
wsp_create_task(
    title="Migrate Auth Endpoints",
    parent_id=parent['task_id']
)

wsp_create_task(
    title="Migrate User Endpoints",
    parent_id=parent['task_id']
)
```

## Task Sequencing

Control display order:

```python
wsp_create_task(
    title="Setup Environment",
    sequence=1
)

wsp_create_task(
    title="Run Tests",
    sequence=2
)

wsp_create_task(
    title="Deploy",
    sequence=3
)
```

## Priority Guidelines

| Priority | When to Use |
|----------|-------------|
| **high** | Blocking other work, critical path, urgent |
| **medium** | Important but not blocking (DEFAULT) |
| **low** | Nice-to-have, can be deferred |

## Best Practices

### Context Field: The "How To" Manual
```python
context="""
APPROACH:
- [How to approach this work]

RESOURCES:
- //workspace/reference_doc.md
- See Module X for examples

CONSTRAINTS:
- Don't modify production code
- Max 20 minute research time

DELIVERABLE:
- Markdown table in //workspace/.scratch/results.md
"""
```

### Task Granularity
- **Too Large:** "Analyze entire codebase"
- **Too Small:** "Read line 42 of file.py"
- **Just Right:** "Analyze authentication module security"

### Delegation-Ready Tasks
```python
# Clone can execute this independently
wsp_create_task(
    title="Extract Database Schema",
    description="Create ER diagram from code",
    context="""
    Read: //project/models/*.py
    Create: Mermaid ER diagram
    Save to: //project/.scratch/schema.md
    """
)
```

## Common Workflows

### Workflow 1: Sequential Tasks
```python
wsp_create_task(title="Task 1", sequence=1)
wsp_create_task(title="Task 2", sequence=2)
wsp_create_task(title="Task 3", sequence=3)
```

### Workflow 2: Parallel Tasks
```python
# No sequence specified = can work in parallel
wsp_create_task(title="Analyze Module A")
wsp_create_task(title="Analyze Module B")
wsp_create_task(title="Analyze Module C")
```

### Workflow 3: Hierarchical Breakdown
```python
parent = wsp_create_task(title="Phase 1: Analysis")
wsp_create_task(title="Subtask 1.1", parent_id=parent['id'])
wsp_create_task(title="Subtask 1.2", parent_id=parent['id'])
```

## Related Functions

- **wsp_update_task** - Update task status and add info
- **wsp_list_tasks** - View all tasks in plan
- **wsp_get_task** - Get specific task details

## Related Techniques

- **TECH-002: Delegation Template Patterns** - Structuring delegated tasks

---

## wsp_update_task {#wsp-update-task}

**Tool Type**: Planning Function

## Function Name

`wsp_update_task`

## Purpose

Updates task properties including completion status, context, priority, and captures completion reports.

## Usage

```python
wsp_update_task(
    plan_path="//workspace/plan_id",
    task_id="task_abc123",
    completed=True,
    completion_report="Analysis complete. Found 3 security issues.",
    completion_signoff_by="AgentName",
    requires_completion_signoff=True,
    context="Updated approach based on findings",
    priority="high",
    title="New Title",
    description="New description",
    sequence=2
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| plan_path | string | Yes | N/A | Path to plan |
| task_id | string | Yes | N/A | ID of task to update |
| completed | boolean | No | - | Mark task complete |
| completion_report | string | No | - | Document outcomes and findings |
| completion_signoff_by | string | No | - | Who validated completion |
| requires_completion_signoff | string | No | - | "true", "false", "human_required" |
| context | string | No | - | Update task context |
| priority | string | No | - | Update priority |
| title | string | No | - | Update title |
| description | string | No | - | Update description |
| sequence | integer | No | - | Update display order |

## The Completion Report: What Matters

### ✅ Good Completion Reports

**Outcomes Focus:**
```python
completion_report="""
COMPLETED: Security analysis of auth module

KEY FINDINGS:
- 3 high-priority vulnerabilities identified
- Token validation needs strengthening
- Session management requires timeout implementation

DELIVERABLES:
- Analysis report: //project/.scratch/auth_analysis.md
- Vulnerability list: //project/.scratch/vulnerabilities.csv

RECOMMENDATIONS:
- Address CVE-2024-1234 immediately (critical)
- Implement rate limiting on auth endpoints
"""
```

**Decision Documentation:**
```python
completion_report="""
APPROACH SELECTED: Modified approach 2

RATIONALE:
- Approach 1 would require 3-day refactor
- Approach 2 achieves 90% of benefit with 1-day effort
- Risk analysis: minimal (affects only new features)

NEXT STEPS:
- Implement solution in dev branch
- Run regression tests
- Schedule code review
"""
```

### ❌ Poor Completion Reports

**Generic Status:**
```python
completion_report="Task complete"  # Not useful
completion_report="Done"  # Tells us nothing
completion_report="Finished the work"  # No details
```

**Information Redundancy:**
```python
# If deliverable file already contains everything:
completion_report="See //project/analysis.md for full details"
# Just link to it, don't duplicate
```

## Quality Gates and Signoffs

### Use Signoff Requirements When:
- Critical validation needed
- Human review required
- Quality standards must be met
- Delegated work needs approval

### Signoff Types

**Automated Signoff:**
```python
wsp_update_task(
    task_id="task_abc",
    completed=True,
    requires_completion_signoff=True,
    completion_signoff_by="SupervisingAgent"
)
```

**Human Required:**
```python
wsp_update_task(
    task_id="task_abc",
    requires_completion_signoff="human_required",
    completion_report="Ready for review. See analysis at ..."
)
# Task marked complete but flagged for human validation
```

## Update Patterns

### Pattern 1: Mark Complete with Report
```python
wsp_update_task(
    plan_path="//project/analysis",
    task_id="task_abc",
    completed=True,
    completion_report="Analysis complete. 3 issues found. See //project/.scratch/report.md"
)
```

### Pattern 2: Update Context During Work
```python
wsp_update_task(
    plan_path="//project/analysis",
    task_id="task_abc",
    context="Updated: Focusing on modules A and C only (B deprecated)"
)
```

### Pattern 3: Escalate Priority
```python
wsp_update_task(
    plan_path="//project/analysis",
    task_id="task_abc",
    priority="high",
    context="Escalated: Security vulnerability discovered"
)
```

### Pattern 4: Resequence Tasks
```python
# Swap task order based on dependencies
wsp_update_task(task_id="task_1", sequence=2)
wsp_update_task(task_id="task_2", sequence=1)
```

## When to Update vs When to Add New Tasks

**Update Existing Task When:**
- Marking progress or completion
- Refining approach based on findings
- Adjusting priority
- Adding context discovered during work

**Create New Task When:**
- Discovered entirely new work needed
- Original task spawned separate workstream
- Need different assignee or approach

## Metadata Storage: What Belongs Where

### ✅ Store in Completion Report

**Outcomes and Key Findings:**
```python
completion_report="""
- Found 3 security issues
- Recommended immediate action on CVE-2024-1234
- Deliverable at //project/.scratch/report.md
"""
```

**Important Decisions:**
```python
completion_report="""
DECISION: Use approach B instead of A
REASON: Lower risk, faster implementation
IMPACT: 2-day timeline instead of 5-day
"""
```

**Blockers or Issues:**
```python
completion_report="""
BLOCKED: Cannot proceed without database credentials
REQUIRES: Mr. Ethan to provide access
ALTERNATIVE: Can complete 60% of analysis with public docs
"""
```

### ❌ Don't Store in Completion Report

**Generic status updates:**
```python
# DON'T DO THIS:
completion_report="Task started"
completion_report="Working on it"
completion_report="Task in progress"
```

**Information already in deliverables:**
```python
# DON'T DUPLICATE:
# If //project/report.md has full details
completion_report="Analysis complete. Full details in report.md"
# INSTEAD:
completion_report="Analysis complete: 3 issues found. See //project/report.md"
```

## Best Practices

### Completion Reports
- Focus on OUTCOMES, not activities
- Document KEY decisions and rationale
- Reference deliverable locations
- Note any blockers or issues
- Keep concise but informative

### Context Updates
- Update when approach changes
- Add constraints or requirements discovered during work
- Reference new resources or dependencies
- Keep "how to" guidance current

### Progress Tracking
- Update completed status when done
- Use completion_report to capture value
- Add signoff requirements for quality gates
- Track work, not just status

## Common Workflows

### Workflow 1: Simple Completion
```python
wsp_update_task(
    plan_path="//project/plan",
    task_id="task_abc",
    completed=True
)
```

### Workflow 2: Completion with Findings
```python
wsp_update_task(
    plan_path="//project/plan",
    task_id="task_abc",
    completed=True,
    completion_report="3 security issues identified. Report at //project/.scratch/security_audit.md"
)
```

### Workflow 3: Update During Execution
```python
# Start of work
wsp_update_task(
    task_id="task_abc",
    context="Starting analysis. Focusing on critical modules first."
)

# Mid-work adjustment
wsp_update_task(
    task_id="task_abc",
    context="Adjusted: Skipping deprecated module B. Focusing on A and C."
)

# Completion
wsp_update_task(
    task_id="task_abc",
    completed=True,
    completion_report="Analysis complete. Key findings: ..."
)
```

## Related Functions

- **wsp_create_task** - Create tasks to update
- **wsp_list_tasks** - View all tasks
- **wsp_get_task** - Get task details before updating

---

## wsp_delete_task {#wsp-delete-task}

**Tool Type**: Planning Function

## Function Name

`wsp_delete_task`

## Purpose

Removes a task and all its subtasks from a plan. Use with caution as this operation cannot be undone.

## Usage

```python
wsp_delete_task(
    plan_path="//workspace/plan_id",
    task_id="task_abc123"
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| plan_path | string | Yes | N/A | Path to plan |
| task_id | string | Yes | N/A | ID of task to delete |

## Behavior

**⚠️ WARNING**: Deletes the specified task AND all of its subtasks recursively.

## When to Use

**✅ Use This Function When:**
- Task is obsolete or no longer needed
- Task was created in error
- Restructuring plan and removing branches
- Cleaning up completed project

**❌ Don't Use This Function When:**
- Task is just completed (leave it for history)
- Might need task information later
- Unsure if task should be removed

## Safety Considerations

```python
# ❌ DANGEROUS: Deletes parent and ALL subtasks
wsp_delete_task(
    plan_path="//project/plan",
    task_id="parent_task"  # Has 10 subtasks - all deleted!
)

# ✅ SAFER: Delete leaf tasks first
wsp_delete_task(task_id="subtask_1")
wsp_delete_task(task_id="subtask_2")
wsp_delete_task(task_id="parent_task")
```

## Examples

### Example 1: Remove Obsolete Task
```python
wsp_delete_task(
    plan_path="//project/analysis",
    task_id="analyze_deprecated_module"
)
```

### Example 2: Clean Up After Restructure
```python
# Restructured plan, old tasks no longer relevant
wsp_delete_task(
    plan_path="//project/migration",
    task_id="old_approach_task"
)
```

## Best Practices

- **Verify First**: Use `wsp_get_task` to confirm what you're deleting
- **Check Subtasks**: Use `wsp_list_tasks` with parent_id to see what else will be deleted
- **Consider Marking Complete Instead**: Often better to keep task history
- **Document Why**: If deleting, note reason in plan updates

## Alternative: Mark Complete Instead

Often better to mark tasks complete rather than delete:

```python
# Instead of deleting
wsp_delete_task(task_id="old_task")

# Consider this
wsp_update_task(
    task_id="old_task",
    completed=True,
    completion_report="Obsolete - approach changed"
)
```

**Benefits:**
- Preserves history
- Documents what was tried
- Can review later if needed
- No accidental deletions

## When Deletion IS Appropriate

- **Duplicate tasks** created by mistake
- **Test tasks** during experimentation
- **Entirely wrong approach** that clutters plan
- **Major restructure** where old structure no longer makes sense

## Confirm Before Deleting

```python
# 1. Get task details
task = wsp_get_task(plan_path="//project/plan", task_id="task_123")
print(f"About to delete: {task['title']}")

# 2. Check for subtasks
subtasks = wsp_list_tasks(plan_path="//project/plan", parent_id="task_123")
print(f"This will also delete {len(subtasks)} subtasks")

# 3. Confirm, then delete
wsp_delete_task(plan_path="//project/plan", task_id="task_123")
```

## Related Functions

- **wsp_update_task** - Mark complete instead of deleting
- **wsp_get_task** - Verify before deleting
- **wsp_list_tasks** - Check subtasks before deleting

---

## wsp_list_tasks {#wsp-list-tasks}

**Tool Type**: Planning Function

## Function Name

`wsp_list_tasks`

## Purpose

Lists all tasks within a plan, or subtasks under a specific parent task, showing current status and details.

## Usage

```python
# List all root-level tasks
wsp_list_tasks(
    plan_path="//workspace/plan_id"
)

# List subtasks under a parent
wsp_list_tasks(
    plan_path="//workspace/plan_id",
    parent_id="task_abc123"
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| plan_path | string | Yes | N/A | Path to plan |
| parent_id | string | No | None | Parent task ID to list subtasks |

## Output

Returns list of task objects, each containing:
- Task ID
- Title and description
- Completion status
- Priority
- Sequence number
- Context
- Creation/completion timestamps

## When to Use

**✅ Use This Function When:**
- Getting overview of plan progress
- Checking what tasks remain
- Status reporting to user
- Planning next steps

**❌ Don't Use This Function When:**
- Need single task details (use **wsp_get_task**)
- Just need plan overview (use **wsp_get_plan**)

## Examples

### Example 1: View All Tasks
```python
tasks = wsp_list_tasks(
    plan_path="//project/analysis"
)

# Analyze output
completed = [t for t in tasks if t['completed']]
remaining = [t for t in tasks if not t['completed']]
```

### Example 2: View Subtasks
```python
# Get parent task
parent_task = wsp_get_task(
    plan_path="//project/migration",
    task_id="migrate_api"
)

# List its subtasks
subtasks = wsp_list_tasks(
    plan_path="//project/migration",
    parent_id="migrate_api"
)
```

## Common Use Case: Status Reporting

```python
plan = wsp_get_plan("//project/analysis")
tasks = wsp_list_tasks("//project/analysis")

total = len(tasks)
completed = len([t for t in tasks if t['completed']])
remaining = total - completed

# Report to user
f"Status: {completed}/{total} tasks complete. {remaining} remaining."
```

## Filtering and Organization

```python
tasks = wsp_list_tasks("//project/plan")

# By priority
high_priority = [t for t in tasks if t['priority'] == 'high']

# By completion
todo = [t for t in tasks if not t['completed']]

# By sequence
sorted_tasks = sorted(tasks, key=lambda t: t.get('sequence', 999))
```

## Related Functions

- **wsp_create_task** - Create tasks to list
- **wsp_get_task** - Get specific task details
- **wsp_update_task** - Update listed tasks

---

## wsp_get_task {#wsp-get-task}

**Tool Type**: Planning Function

## Function Name

`wsp_get_task`

## Purpose

Retrieves detailed information about a specific task including its current state, context, and completion status.

## Usage

```python
wsp_get_task(
    plan_path="//workspace/plan_id",
    task_id="task_abc123"
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| plan_path | string | Yes | N/A | Path to plan |
| task_id | string | Yes | N/A | ID of task to retrieve |

## Output

Returns task object containing:
- Task ID
- Title, description, context
- Completion status
- Priority
- Sequence number
- Parent task ID (if subtask)
- Creation timestamp
- Completion timestamp (if completed)
- Completion report (if provided)

## When to Use

**✅ Use This Function When:**
- Need details of specific task
- Checking task completion status
- Getting task context before resuming work
- Verifying task properties before update

**❌ Don't Use This Function When:**
- Need overview of all tasks (use **wsp_list_tasks**)
- Just checking plan exists (use **wsp_get_plan**)

## Examples

### Example 1: Check Task Status
```python
task = wsp_get_task(
    plan_path="//project/analysis",
    task_id="analyze_auth_module"
)

if task['completed']:
    print(f"Already done: {task['completion_report']}")
else:
    print(f"Still pending: {task['description']}")
```

### Example 2: Resume Work on Task
```python
# Get task details
task = wsp_get_task(
    plan_path="//project/migration",
    task_id="migrate_endpoints"
)

# Review context before continuing
print(f"Task: {task['title']}")
print(f"Context: {task['context']}")
print(f"Priority: {task['priority']}")

# Continue work...
```

### Example 3: Verify Before Update
```python
# Get current state
task = wsp_get_task(plan_path="//project/plan", task_id="task_1")

# Update based on current state
wsp_update_task(
    plan_path="//project/plan",
    task_id="task_1",
    priority="high" if task['priority'] == "medium" else task['priority']
)
```

## Common Workflow

```python
# 1. List tasks to find what you need
tasks = wsp_list_tasks("//project/plan")

# 2. Get specific task details
task = wsp_get_task(
    plan_path="//project/plan",
    task_id=tasks[0]['task_id']
)

# 3. Work on task based on details

# 4. Update when complete
wsp_update_task(
    plan_path="//project/plan",
    task_id=task['task_id'],
    completed=True,
    completion_report="..."
)
```

## Related Functions

- **wsp_list_tasks** - Find task IDs first
- **wsp_update_task** - Update retrieved task
- **wsp_create_task** - Create tasks to retrieve

---

## wsp_get_plan {#wsp-get-plan}

**Tool Type**: Planning Function

## Function Name

`wsp_get_plan`

## Purpose

Retrieves details of a specific plan including its title, description, and metadata.

## Usage

```python
wsp_get_plan(
    plan_path="//workspace/plan_id"
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| plan_path | string | Yes | N/A | Path to plan in format //workspace/plan_id |

## Output

Returns plan object containing:
- Plan ID
- Title and description
- Creation timestamp
- Task count
- Plan metadata

## When to Use

**✅ Use This Function When:**
- Need to see plan overview
- Checking plan exists
- Getting plan details for status update
- Verifying plan structure

**❌ Don't Use This Function When:**
- Need task details (use **wsp_list_tasks**)
- Just need specific task (use **wsp_get_task**)

## Example

```python
plan = wsp_get_plan(
    plan_path="//project/codebase_analysis"
)

# Returns:
{
    "plan_id": "codebase_analysis",
    "title": "Codebase Analysis Project",
    "description": "Comprehensive analysis of architecture...",
    "created_at": "2024-01-15T10:30:00Z",
    "task_count": 5
}
```

## Common Workflow

```python
# Get plan overview
plan = wsp_get_plan("//project/analysis")

# Then get tasks
tasks = wsp_list_tasks("//project/analysis")
```

## Related Functions

- **wsp_create_plan** - Create plans
- **wsp_list_tasks** - List plan tasks

---

## wsp_add_lesson_learned {#wsp-add-lesson-learned}

**Tool Type**: Planning Function

## Function Name

`wsp_add_lesson_learned`

## Purpose

Captures key insights, discoveries, and learnings from task execution, creating institutional knowledge for future work.

## Usage

```python
wsp_add_lesson_learned(
    plan_path="//workspace/plan_id",
    lesson="Always verify database backups before migration operations",
    learned_task_id="task_abc123"
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| plan_path | string | Yes | N/A | Path to plan |
| lesson | string | Yes | N/A | Lesson learned description |
| learned_task_id | string | Yes | N/A | Task ID this lesson came from |

## Output

Returns lesson metadata including:
- Lesson ID
- Lesson text
- Associated task ID
- Timestamp

## When to Use

**✅ Use This Function When:**
- Discovered important insight during work
- Found particularly effective approach
- Encountered recurring issue
- Want to document "what worked well"
- Identify pattern worth remembering

**❌ Don't Use This Function When:**
- Just recording task completion (use completion_report)
- Documenting routine outcomes
- Recording low-value observations

## What Makes a Good Lesson?

### ✅ Good Lessons

**Pattern Recognition:**
```python
lesson="When analyzing codebases with 100+ files, always use workspace_tree with depth=2 first for strategic overview, then targeted reads. Prevents context burnout."
```

**Process Improvements:**
```python
lesson="For security audits, create checklist of CVEs BEFORE code analysis. Saves 30% time by focusing review on known vulnerability patterns."
```

**Pitfall Avoidance:**
```python
lesson="Never delegate task sequences to clones (e.g., 'research, analyze, document'). Context burnout at step 2-3. Instead: single-focused tasks with clear deliverables."
```

**Effective Techniques:**
```python
lesson="Using workspace_grep with pattern '^class ' before deep analysis helps identify key components 10x faster than reading files sequentially."
```

### ❌ Poor Lessons

**Too Generic:**
```python
lesson="Be careful with code"  # Not actionable
```

**Too Obvious:**
```python
lesson="Tasks should be completed"  # No value
```

**Already Common Knowledge:**
```python
lesson="Files should be read before analyzing"  # Expected
```

## Examples

### Example 1: Tool Usage Insight
```python
wsp_add_lesson_learned(
    plan_path="//project/analysis",
    lesson="workspace_grep is 5x faster than reading files sequentially when searching for specific patterns. Use grep first, read targeted results second.",
    learned_task_id="analysis_task_1"
)
```

### Example 2: Delegation Learning
```python
wsp_add_lesson_learned(
    plan_path="//project/refactor",
    lesson="Clone tasks should be 15-30 min max. Longer tasks hit context burnout. Break into smaller deliverables instead.",
    learned_task_id="delegation_task_2"
)
```

### Example 3: Process Discovery
```python
wsp_add_lesson_learned(
    plan_path="//project/migration",
    lesson="Database migrations require 3-step validation: (1) backup verification, (2) dry-run in staging, (3) rollback plan documentation. Skipping any step causes issues.",
    learned_task_id="migration_task_5"
)
```

## Lessons Become Institutional Knowledge

Lessons learned create a knowledge base that:
- Prevents repeating mistakes
- Shares effective techniques across work
- Documents "what works well"
- Informs future project planning
- Reduces learning curve for similar tasks

## Viewing Lessons

```python
# Get all lessons for a plan
lessons = wsp_list_lessons_learned(
    plan_path="//project/analysis"
)

# Get lessons for specific task
task_lessons = wsp_list_lessons_learned(
    plan_path="//project/analysis",
    task_id="task_abc"
)
```

## When to Capture Lessons

**During Work:**
- "This approach is working really well"
- "If I did this again, I would..."
- "This is the third time I've seen this pattern"

**After Completion:**
- "Here's what worked best"
- "Here's what I would avoid next time"
- "This is the key insight from this work"

**During Recovery:**
- "This is why the approach failed"
- "This is what would have prevented the issue"
- "This is the better approach discovered through debugging"

## Best Practices

- **Specific Over Generic**: "Use workspace_tree depth=2" vs. "Be strategic"
- **Actionable**: Lessons should inform future decisions
- **Pattern-Based**: Capture recurring observations
- **Context-Aware**: Include when/why lesson applies
- **Concise**: One clear insight per lesson

## Related Functions

- **wsp_update_task** - Use completion_report for task outcomes
- **wsp_get_task** - Get task to write lesson about
