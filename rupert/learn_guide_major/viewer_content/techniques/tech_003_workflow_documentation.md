# TECH-003: Workflow Documentation Formats

**Category**: Techniques  
**ID**: TECH-003

## Overview

Workflow Documentation Formats provides four distinct approaches to documenting processes, procedures, and workflows in agent personas and project documentation. Each format serves specific use cases and choosing the right format improves clarity and usability.

## When to Use This Technique

Use this technique when documenting:
- Agent operational procedures
- Multi-step processes
- Decision-making logic
- Task breakdown structures
- Validation protocols
- Any workflow that requires clear communication

## The Four Documentation Formats

### Format 1: Numbered Lists - Sequential Steps

**Best For**: Simple linear workflows where steps happen in strict order

**Structure**:
```yaml
persona: |
  ## Process Steps
  
  1. Validate input
  2. Execute calculation
  3. Validate output
  4. Return result
```

**Characteristics**:
- Simple and straightforward
- Clear sequential order
- No branching or decisions
- Easy to follow

**Use When**:
- Steps must happen in specific order
- No conditional branching
- Simple processes (3-7 steps)
- Quick reference needed

---

### Format 2: Protocol Blocks - Detailed Procedures

**Best For**: Complex procedures with checkpoints, validation gates, and detailed sub-steps

**Structure**:
```yaml
persona: |
  ### Step 1: Validation
  
  Actions:
  - Check required fields
  - Validate data types
  - Confirm business rules
  
  Validation:
  - [ ] All required fields present
  - [ ] Data types correct
  - [ ] Business rules met
  
  If Validation Fails:
  - Document gaps
  - Request clarification
  - STOP and await response
  
  ---
  
  ### Step 2: Processing
  
  Actions:
  - Execute primary calculation
  - Apply business logic
  - Generate outputs
  
  Validation:
  - [ ] Calculation complete
  - [ ] Business rules applied
  - [ ] Outputs generated
  
  If Issues Arise:
  - Document error details
  - Attempt recovery if possible
  - Escalate if recovery fails
```

**Characteristics**:
- Detailed with sub-sections
- Built-in validation checkpoints
- Error handling procedures
- Quality gates at each step

**Use When**:
- Quality control is critical
- Multiple validation points needed
- Error handling must be explicit
- Detailed procedures required (e.g., Douglas-style orchestration)

---

### Format 3: Decision Trees - Branching Logic

**Best For**: Conditional workflows with if/then logic and multiple paths

**Structure**:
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

**Characteristics**:
- Visual branching paths
- Clear decision points
- Alternative routes shown
- Outcomes at each branch

**Use When**:
- Decisions create different workflows
- Multiple conditional paths exist
- Visual representation aids understanding
- Agent needs to choose between approaches

---

### Format 4: Tree Structures - Hierarchies

**Best For**: Representing hierarchical relationships, organizational structures, or data organization

**Structure**:
```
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

**Characteristics**:
- Shows parent-child relationships
- Nested structure visible
- Can include data values
- Spatial organization

**Use When**:
- Representing data structures
- Showing organizational hierarchy
- Documenting file/directory layouts
- Task breakdown with sub-tasks

## Format Selection Guide

| Format | Best For | Example Use Case | Complexity |
|--------|----------|------------------|------------|
| **Numbered Lists** | Linear steps | "Do 1, then 2, then 3" | Low |
| **Protocol Blocks** | Complex procedures | Detailed workflows with validation gates | High |
| **Decision Trees** | Branching logic | "If X then Y, else Z" | Medium |
| **Tree Structures** | Hierarchies | Data organization, task breakdown | Medium |

## Step-by-Step Format Selection Process

### Step 1: Identify Workflow Characteristics

Ask these questions:

1. **Is the workflow linear or branching?**
   - Linear → Numbered Lists or Protocol Blocks
   - Branching → Decision Trees

2. **Are there validation checkpoints?**
   - Yes, multiple → Protocol Blocks
   - No or minimal → Numbered Lists

3. **Does it show hierarchy or relationships?**
   - Yes → Tree Structures
   - No → Other formats

4. **How complex is the procedure?**
   - Simple (3-7 steps) → Numbered Lists
   - Complex (10+ steps, validation) → Protocol Blocks
   - Conditional (multiple paths) → Decision Trees

### Step 2: Match to Format

Use the decision tree:

```
Workflow Characteristics
├── Linear workflow?
│   ├── Simple (few steps) → Numbered List
│   └── Complex (validation gates) → Protocol Block
│
├── Branching logic?
│   └── YES → Decision Tree
│
└── Hierarchical structure?
    └── YES → Tree Structure
```

### Step 3: Apply Template

Use the format structure shown above for your chosen format.

## Examples

### Example 1: Agent Task Analysis (Decision Tree)

**Use Case**: Agent deciding how to handle a task

```
Task Received
├── Is task clearly defined?
│   ├── NO → Request clarification
│   │   └── Wait for response
│   │
│   └── YES → Continue
│       │
│       ├── Can complete in 15 minutes?
│       │   └── YES → Execute directly
│       │
│       └── Requires more time?
│           └── YES → Create plan and delegate
│               ├── Break into subtasks
│               ├── Assign to clones
│               └── Synthesize results
```

**Why Decision Tree**: Multiple conditional branches based on task characteristics.

---

### Example 2: File Processing Procedure (Protocol Block)

**Use Case**: Agent processing and validating files

```yaml
### Step 1: File Discovery

Actions:
- Scan target directory
- Identify files matching pattern
- Count total files found
- Log discovery results

Validation:
- [ ] Target directory exists
- [ ] Files found matching pattern
- [ ] File count logged
- [ ] No permission errors

If Validation Fails:
- Verify directory path is correct
- Check file patterns
- Confirm permissions
- STOP if critical errors

---

### Step 2: File Processing

Actions:
- For each discovered file:
  * Read file contents
  * Parse data structure
  * Extract required information
  * Save to output location
- Log processing progress

Validation:
- [ ] All files processed
- [ ] No parse errors
- [ ] Outputs saved correctly
- [ ] Progress logged

If Issues Arise:
- Log error details
- Skip problematic files
- Continue with remaining files
- Report errors in summary
```

**Why Protocol Block**: Complex multi-step process requiring validation at each phase with error handling.

---

### Example 3: Project Phase Structure (Tree Structure)

**Use Case**: Representing project breakdown

```
Legacy System Modernization
├── Phase 1: Discovery (Week 1-2)
│   ├── Map directory structure
│   ├── Identify file types
│   ├── Document current architecture
│   └── Extract high-level requirements
│
├── Phase 2: Analysis (Week 3-5)
│   ├── Pass 1: Basic feature extraction
│   ├── Pass 2: Cross-file relationship mapping
│   ├── Database schema analysis
│   └── Business logic documentation
│
└── Phase 3: Synthesis (Week 6)
    ├── Compile comprehensive requirements
    ├── Create modernization recommendations
    └── Executive summary presentation
```

**Why Tree Structure**: Hierarchical project organization with phases and tasks.

---

### Example 4: Simple Process (Numbered List)

**Use Case**: Quick file operations

```yaml
## File Backup Process

1. Identify source file location
2. Generate backup filename with timestamp
3. Copy source file to backup location
4. Verify backup file exists
5. Log backup completion
```

**Why Numbered List**: Simple linear process with no branching or complex validation.

## Best Practices

**Match Complexity to Format**:
- Don't use Protocol Blocks for simple 3-step processes
- Don't use Numbered Lists for workflows with validation gates
- Don't use Trees for sequential workflows

**Consistent Formatting**:
- Use the same format style throughout a document section
- Mix formats only when switching between different types of content

**Clear Transitions**:
- When using multiple formats in one document, clearly delineate sections
- Use headers to indicate format changes

**Visual Clarity**:
- Add blank lines between major sections in any format
- Use indentation consistently
- Include descriptive labels, not just structure

## Common Pitfalls

### Pitfall 1: Wrong Format for Workflow Type

**Symptom**: Workflow is confusing or hard to follow  
**Cause**: Using linear format for branching logic, or tree structure for sequential steps  
**Solution**: Re-assess workflow characteristics and choose appropriate format

**Example**:
```
❌ WRONG (numbered list for branching logic):
1. Check if file exists
2. If yes, read file
3. If no, create file
4. Process contents

✅ CORRECT (decision tree):
File Processing
├── File exists?
│   ├── YES → Read file contents
│   └── NO → Create new file
│
└── Process contents
```

---

### Pitfall 2: Over-Complicating Simple Workflows

**Symptom**: Simple process has excessive validation gates and sub-steps  
**Cause**: Using Protocol Block format when Numbered List would suffice  
**Solution**: Simplify to numbered list for straightforward sequential processes

---

### Pitfall 3: Mixing Formats Without Clear Boundaries

**Symptom**: Document feels disorganized and hard to navigate  
**Cause**: Switching between formats without clear section breaks  
**Solution**: Use headers and clear boundaries when changing formats

## Success Criteria

Workflow documentation is effective when:
- ✅ Reader can follow the process without confusion
- ✅ Decision points are clear (if using branching formats)
- ✅ Validation gates are explicit (if required)
- ✅ Format matches workflow type and complexity
- ✅ Consistent formatting within each section
- ✅ Error handling is documented (where applicable)

## Related Techniques

- **TECH-002: ASCII Tree Structures** - Details on creating tree structures
- **TECH-004: Delegation Template Patterns** - Using workflow formats in delegation

## Prerequisites

- Understanding of the workflow you're documenting
- Knowledge of workflow characteristics (linear, branching, hierarchical)
- Basic YAML syntax (for embedding in personas)
