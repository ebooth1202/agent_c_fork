# TECH-002: ASCII Tree Structures

**Category**: Techniques  
**ID**: TECH-002

## Overview

ASCII Tree Structures use box-drawing characters to create visual hierarchies in text documents, particularly useful for representing data structures, decision trees, and hierarchical relationships in agent personas and documentation.

## When to Use This Technique

**✅ Good For:**
- Decision trees with branching logic
- Hierarchical relationships (organizational charts, file structures)
- Data/metadata structures
- Task decomposition showing parent-child relationships
- Visual workflow representation

**❌ Not Ideal For:**
- Sequential steps (use numbered lists instead)
- Linear workflows (use protocol blocks instead)
- Complex diagrams requiring multiple dimensions
- Time-based sequences (use timelines or Gantt-style representations)

## Box-Drawing Characters

The fundamental characters for creating ASCII trees:

```
├──  Branch (has siblings below)
└──  Last branch (no siblings)
│    Vertical line (continuation)
     Four spaces (indent for nesting)
```

## Creating Trees in YAML

When embedding tree structures in YAML personas or configurations, use multiline strings with the pipe `|` operator:

```yaml
persona: |
  ## Metadata Structure
  
  The workspace metadata follows this structure:
  
  //workspace/meta/tracking/
  ├── active_tasks/
  │   ├── task_001/
  │   │   ├── status: "in_progress"
  │   │   └── assigned_to: "clone_abc"
  │   │
  │   └── task_002/
  │       └── status: "pending"
  │
  └── completed_tasks/
      └── task_003/
          └── completed_at: "2025-01-10"
```

**Key Points**:
- Use pipe `|` to preserve literal formatting including newlines
- Maintain consistent indentation (typically 2 or 4 spaces)
- Blank lines between branches improve readability for complex trees

## Step-by-Step Construction

### Step 1: Define the Hierarchy

Identify the levels and relationships before drawing:

```
Root
├── First Branch (has siblings)
├── Second Branch (has siblings)
└── Third Branch (last sibling)
```

### Step 2: Add Sub-Levels

Extend branches with nested items using vertical lines:

```
Root
├── First Branch
│   ├── Sub-item 1
│   └── Sub-item 2
│
├── Second Branch
│   └── Sub-item 3
│
└── Third Branch
```

### Step 3: Add Detail Content

Include descriptive content after branch labels:

```
Workspace Structure
├── .scratch/ - Temporary working files
│   ├── analysis/ - Analysis outputs
│   └── temp/ - Session files
│
├── docs/ - Documentation
│   ├── guides/ - User guides
│   └── api/ - API documentation
│
└── src/ - Source code
    ├── core/ - Core functionality
    └── plugins/ - Plugin modules
```

## Examples

### Example 1: Decision Tree

**Use Case**: Representing agent decision-making logic

```
Task Analysis
├── Simple task?
│   └── YES → Execute directly
│       ├── Validate inputs
│       ├── Perform work
│       └── Return results
│
└── Complex task?
    └── YES → Delegate to clones
        ├── Break into subtasks
        ├── Assign to clones
        ├── Monitor progress
        └── Synthesize results
```

**Why This Works**: Clearly shows branching logic with YES/NO paths and subsequent actions at each level.

---

### Example 2: Data Structure Representation

**Use Case**: Documenting metadata organization

```
//workspace/meta/
├── agent_tracking/
│   ├── clone_sessions/
│   │   ├── session_001/
│   │   │   ├── created: "2025-01-10T10:00:00Z"
│   │   │   ├── agent_id: "rex_specialist"
│   │   │   └── status: "active"
│   │   │
│   │   └── session_002/
│   │       └── status: "completed"
│   │
│   └── task_assignments/
│       └── current_task: "analysis_phase_2"
│
└── project_state/
    ├── current_phase: "requirements"
    └── completion_percentage: 45
```

**Why This Works**: Provides both structure and data values in a single visual representation.

---

### Example 3: Workflow Hierarchy

**Use Case**: Showing task breakdown structure

```
Project: Legacy System Analysis
├── Phase 1: Discovery
│   ├── Task 1.1: Map directory structure
│   ├── Task 1.2: Identify file types
│   └── Task 1.3: Document architecture
│
├── Phase 2: Feature Extraction
│   ├── Task 2.1: Extract API endpoints
│   ├── Task 2.2: Document business logic
│   └── Task 2.3: Map data flows
│
└── Phase 3: Requirements Synthesis
    ├── Task 3.1: Compile findings
    ├── Task 3.2: Create requirements document
    └── Task 3.3: Stakeholder review
```

**Why This Works**: Clear visual hierarchy from project to phases to tasks.

## Best Practices

**Consistent Indentation**: Use the same number of spaces (typically 4) for each level
```
Root
├── Level 1 (4 spaces after ├──)
│   ├── Level 2 (4 spaces after │ plus 4 after ├──)
│   └── Level 2
└── Level 1
```

**Blank Lines for Readability**: Add blank lines between major branches
```
Section A
├── Item 1
└── Item 2

Section B
├── Item 3
└── Item 4
```

**Descriptive Labels**: Include context after structure elements
```
✅ GOOD:
├── controllers/ - API endpoint handlers
└── services/ - Business logic layer

❌ LESS HELPFUL:
├── controllers/
└── services/
```

**Appropriate Depth**: Limit nesting to 3-4 levels for readability
```
✅ MANAGEABLE (3 levels):
Root
├── Level 1
│   └── Level 2
│       └── Level 3

❌ HARD TO READ (5+ levels):
Root
├── Level 1
│   └── Level 2
│       └── Level 3
│           └── Level 4
│               └── Level 5
```

## Common Pitfalls

### Pitfall 1: Incorrect Branch Characters

**Symptom**: Tree structure appears broken or misaligned  
**Cause**: Using `├──` for last items instead of `└──`  
**Solution**: Last sibling at each level uses `└──`, others use `├──`

```
❌ WRONG:
Parent
├── Child 1
├── Child 2
├── Child 3  (should use └── since it's last)

✅ CORRECT:
Parent
├── Child 1
├── Child 2
└── Child 3
```

---

### Pitfall 2: Inconsistent Indentation

**Symptom**: Tree structure looks jagged and confusing  
**Cause**: Mixing different indent sizes (2 spaces, 4 spaces, tabs)  
**Solution**: Choose one indent size (4 spaces recommended) and use consistently

---

### Pitfall 3: Missing Vertical Lines

**Symptom**: Sub-items appear disconnected from parent branches  
**Cause**: Forgetting `│` continuation line when parent has multiple children  
**Solution**: Use `│` at same column as parent `├` for all lines until `└`

```
❌ MISSING VERTICAL LINE:
Parent
├── Child 1
    └── Grandchild 1  (looks disconnected)

✅ WITH VERTICAL LINE:
Parent
├── Child 1
│   └── Grandchild 1
└── Child 2
```

## Format Selection Guide

When to use trees vs other formats:

| Use Case | Format | Rationale |
|----------|--------|-----------|
| Hierarchical relationships | **Tree Structure** | Shows parent-child nesting visually |
| Sequential steps | **Numbered Lists** | Linear flow is clearer without branching |
| Complex procedures | **Protocol Blocks** | Detailed steps with validation gates |
| Conditional logic | **Decision Trees** | Branching paths with if/then logic |
| Time sequences | **Timeline** | Shows temporal relationships |

## Related Techniques

- **TECH-003: Workflow Documentation Formats** - When to use trees vs other documentation approaches
- **TECH-004: Delegation Template Patterns** - Trees can represent task delegation hierarchies

## Tools Supporting This Technique

- **WorkspaceTools** - Reading and writing files containing tree structures
  - **workspace_tree** - Generates ASCII tree representation of directory structures

## Prerequisites

- Understanding of the hierarchy you're representing
- Basic YAML syntax knowledge (for embedding in personas)
- Text editor that preserves whitespace and special characters
