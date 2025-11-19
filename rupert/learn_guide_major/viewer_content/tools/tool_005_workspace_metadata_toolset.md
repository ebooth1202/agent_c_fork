# TOOL-038: WorkspaceMetadataTools

**Category**: Tools  
**Type**: Toolset

## Overview

Store and retrieve runtime data, agent state, and dynamic information in workspace metadata without managing files. Provides key-value style storage that persists across sessions and is accessible to all agents in a workspace.

## Quick Navigation

Jump to specific tools:
- [workspace_write_meta](#workspace-write-meta)
- [workspace_read_meta](#workspace-read-meta)
- [workspace_get_meta_keys](#workspace-get-meta-keys)

## What is Workspace Metadata?

Metadata is a structured storage layer built into Agent C workspaces:
- **Key-Value Storage**: Store data using hierarchical keys
- **Automatic Persistence**: Data survives session interruptions
- **Multi-Agent Access**: All agents in workspace can read/write
- **No File Management**: No need to create, name, or organize files

## Why Use Metadata Tools?

### Traditional File Storage
```python
# Store data in a file
data = {"status": "in_progress", "count": 42}
workspace_write(
    path="//project/.scratch/temp_data.json",
    data=json.dumps(data)
)

# Later, read it back
content = workspace_read(path="//project/.scratch/temp_data.json")
data = json.loads(content)
```

### Metadata Storage
```python
# Store data directly
workspace_write_meta(
    path="//project/meta/status",
    data={"status": "in_progress", "count": 42}
)

# Later, read it back
data = workspace_read_meta(path="//project/meta/status")
```

## Core Capabilities

- **Structured Storage**: Store dictionaries, lists, strings, numbers, booleans
- **Hierarchical Keys**: Organize with nested paths
- **Atomic Operations**: Read/write operations are consistent
- **Queryable**: List all keys in a namespace
- **Session-Independent**: Data persists automatically

## When to Use This Suite

**✅ Good For:**
- Agent state and progress tracking
- Runtime configuration or flags
- Temporary working data that needs persistence
- Counter or status values
- Simple key-value storage needs

**❌ Not Ideal For:**
- Large data files (use **TOOL-001: WorkspaceTools**)
- Complex relationships (use **TOOL-018: WorkspaceKnowledgeTools**)
- Task organization (use **TOOL-009: WorkspacePlanningTools**)
- Sequential reasoning (use **TOOL-030: WorkspaceSequentialThinkingTools**)

## Available Functions

| Function | Purpose |
|----------|---------|
| **TOOL-039** | workspace_write_meta | Store data in metadata |
| **TOOL-040** | workspace_read_meta | Retrieve data from metadata |
| **TOOL-041** | workspace_get_meta_keys | List available keys |

## Metadata Path Structure

### Hierarchical Paths
```python
//workspace/meta/top_level/sub_key/nested_key

# Examples:
//project/meta/agent_state/progress
//project/meta/analysis/module_counts
//project/meta/config/settings
```

### Reserved Paths
Some paths are used by other tools:
- `//workspace/meta/_plans` - Planning Tool storage
- `//workspace/meta/_knowledge_graphs` - Knowledge Graph storage
- `//workspace/meta/_thinkings` - Sequential Thinking storage

Avoid writing directly to reserved paths.

## Data Types Supported

```python
# Strings
workspace_write_meta(path="//project/meta/name", data="value")

# Numbers
workspace_write_meta(path="//project/meta/count", data=42)

# Booleans
workspace_write_meta(path="//project/meta/flag", data=True)

# Dictionaries
workspace_write_meta(path="//project/meta/config", data={
    "timeout": 30,
    "enabled": True,
    "mode": "production"
})

# Lists
workspace_write_meta(path="//project/meta/items", data=["a", "b", "c"])

# Null
workspace_write_meta(path="//project/meta/optional", data=None)
```

## Common Workflows

### Workflow 1: Agent State Tracking
```python
# Store progress
workspace_write_meta(
    path="//project/meta/agent_state/current_module",
    data="AuthController"
)

workspace_write_meta(
    path="//project/meta/agent_state/modules_analyzed",
    data=["HomeController", "UserController"]
)

# Later, resume from state
current = workspace_read_meta(path="//project/meta/agent_state/current_module")
completed = workspace_read_meta(path="//project/meta/agent_state/modules_analyzed")

print(f"Resuming analysis of {current}")
print(f"Already completed: {', '.join(completed)}")
```

### Workflow 2: Counters and Statistics
```python
# Initialize counter
workspace_write_meta(path="//project/meta/stats/files_analyzed", data=0)

# During work, increment
count = workspace_read_meta(path="//project/meta/stats/files_analyzed")
count += 1
workspace_write_meta(path="//project/meta/stats/files_analyzed", data=count)

# Report at end
total = workspace_read_meta(path="//project/meta/stats/files_analyzed")
print(f"Total files analyzed: {total}")
```

### Workflow 3: Configuration Management
```python
# Store configuration
workspace_write_meta(
    path="//project/meta/config/analysis_settings",
    data={
        "max_depth": 3,
        "include_tests": False,
        "complexity_threshold": 10
    }
)

# Read configuration
config = workspace_read_meta(path="//project/meta/config/analysis_settings")
max_depth = config['max_depth']
```

### Workflow 4: Results Collection
```python
# Initialize results
workspace_write_meta(path="//project/meta/results/findings", data=[])

# Add findings as discovered
findings = workspace_read_meta(path="//project/meta/results/findings")
findings.append({
    "module": "AuthController",
    "issue": "Missing input validation",
    "severity": "high"
})
workspace_write_meta(path="//project/meta/results/findings", data=findings)

# Retrieve all results
all_findings = workspace_read_meta(path="//project/meta/results/findings")
```

## Comparison with Other Storage

| Need | Use This | Not This |
|------|----------|----------|
| **Simple state** | Metadata | File |
| **Progress tracking** | Metadata | File |
| **Runtime counters** | Metadata | File |
| **Large files** | Files (TOOL-001) | Metadata |
| **Complex relationships** | Knowledge Graph | Metadata |
| **Task tracking** | Planning Tool | Metadata |

## Best Practices

### 1. Use Clear Namespace Organization
```python
# Good - organized by purpose
//project/meta/agent_state/...
//project/meta/results/...
//project/meta/config/...

# Less organized
//project/meta/data1
//project/meta/data2
//project/meta/thing
```

### 2. Store Structured Data
```python
# Good - structured object
workspace_write_meta(
    path="//project/meta/analysis/summary",
    data={
        "total_files": 42,
        "issues_found": 7,
        "high_severity": 2
    }
)

# Less useful - separate keys
workspace_write_meta(path="//project/meta/total_files", data=42)
workspace_write_meta(path="//project/meta/issues_found", data=7)
workspace_write_meta(path="//project/meta/high_severity", data=2)
```

### 3. Use Descriptive Key Names
```python
# Good
//project/meta/analysis/modules_completed
//project/meta/security_audit/findings

# Poor
//project/meta/data
//project/meta/stuff
```

## Storage Location

Metadata is stored in workspace metadata layer:
- Not visible as files in workspace
- Accessed only through metadata tools
- Persists across sessions automatically
- Shared across all agents in workspace

## Common Use Cases

### Agent Coordination
```python
# Agent 1 signals completion
workspace_write_meta(
    path="//project/meta/coordination/module_a_status",
    data="complete"
)

# Agent 2 checks before starting
status = workspace_read_meta(path="//project/meta/coordination/module_a_status")
if status == "complete":
    # Safe to proceed with module B
    pass
```

### Progress Persistence
```python
# Before potentially long operation
workspace_write_meta(
    path="//project/meta/progress/checkpoint",
    data={
        "module": "current_module",
        "step": 3,
        "timestamp": datetime.now().isoformat()
    }
)

# After interruption, resume from checkpoint
checkpoint = workspace_read_meta(path="//project/meta/progress/checkpoint")
resume_from_step(checkpoint['step'])
```

## Related Tools

- **TOOL-001: WorkspaceTools** - For file-based storage
- **TOOL-009: WorkspacePlanningTools** - Uses metadata internally
- **TOOL-018: WorkspaceKnowledgeTools** - Uses metadata internally

---

## workspace_write_meta {#workspace-write-meta}

**Tool Type**: Metadata Function

## Function Name

`workspace_write_meta`

## Purpose

Stores data in workspace metadata using hierarchical key paths, providing persistent key-value storage without file management.

## Usage

```python
workspace_write_meta(
    path="//workspace/meta/key/subkey",
    data={"status": "active", "count": 42}
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| path | string | Yes | N/A | UNC-style path to metadata key |
| data | any | Yes | N/A | Data to store (dict, list, string, number, bool, null) |

## Supported Data Types

```python
# String
workspace_write_meta(path="//project/meta/name", data="value")

# Number
workspace_write_meta(path="//project/meta/count", data=42)

# Boolean
workspace_write_meta(path="//project/meta/enabled", data=True)

# Dictionary
workspace_write_meta(path="//project/meta/config", data={
    "key": "value",
    "number": 123
})

# List
workspace_write_meta(path="//project/meta/items", data=[1, 2, 3])

# Null
workspace_write_meta(path="//project/meta/optional", data=None)
```

## When to Use

**✅ Use This Function When:**
- Storing agent state
- Tracking progress or counters
- Saving runtime configuration
- Persisting temporary data across sessions
- Simple key-value storage needs

**❌ Don't Use This Function When:**
- Large data files (use **TOOL-004: workspace_write**)
- Complex relationships (use **TOOL-018: WorkspaceKnowledgeTools**)
- Task tracking (use **TOOL-009: WorkspacePlanningTools**)

## Examples

### Example 1: Store Agent State
```python
workspace_write_meta(
    path="//project/meta/agent_state/current_task",
    data="analyzing_module_b"
)
```

### Example 2: Counter
```python
workspace_write_meta(
    path="//project/meta/stats/files_processed",
    data=15
)
```

### Example 3: Configuration
```python
workspace_write_meta(
    path="//project/meta/config/settings",
    data={
        "max_depth": 3,
        "include_tests": False,
        "threshold": 10
    }
)
```

### Example 4: Results Collection
```python
workspace_write_meta(
    path="//project/meta/results/findings",
    data=[
        {"module": "A", "issue": "validation"},
        {"module": "B", "issue": "security"}
    ]
)
```

## Overwriting Behavior

Writing to an existing key **overwrites** the previous value:

```python
# First write
workspace_write_meta(path="//project/meta/count", data=10)

# Second write - overwrites
workspace_write_meta(path="//project/meta/count", data=20)

# Result: count = 20 (not 30)
```

To append/increment, read first then write:

```python
# Read current value
count = workspace_read_meta(path="//project/meta/count")

# Increment
count += 1

# Write back
workspace_write_meta(path="//project/meta/count", data=count)
```

## Best Practices

1. **Organized Namespaces**: Use clear hierarchical paths
2. **Descriptive Keys**: Names should indicate purpose
3. **Structured Data**: Store dicts rather than many separate keys
4. **Avoid Reserved Paths**: Don't write to `_plans`, `_knowledge_graphs`, `_thinkings`

## Related Functions

- **TOOL-040: workspace_read_meta** - Read stored data
- **TOOL-041: workspace_get_meta_keys** - List available keys

---

## workspace_read_meta {#workspace-read-meta}

**Tool Type**: Metadata Function

## Function Name

`workspace_read_meta`

## Purpose

Retrieves data from workspace metadata using hierarchical key paths.

## Usage

```python
data = workspace_read_meta(
    path="//workspace/meta/key/subkey"
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| path | string | Yes | N/A | UNC-style path to metadata key |
| max_tokens | integer | No | 20000 | Maximum response size |

## Output

Returns the data stored at the specified path in its original type (dict, list, string, number, boolean, or null).

## When to Use

**✅ Use This Function When:**
- Retrieving stored agent state
- Reading configuration or settings
- Accessing counters or statistics
- Loading progress data
- Resuming work from saved state

**❌ Don't Use This Function When:**
- Reading file contents (use **TOOL-003: workspace_read**)
- Key doesn't exist (will error - check with **TOOL-041** first)

## Examples

### Example 1: Read Agent State
```python
current_task = workspace_read_meta(
    path="//project/meta/agent_state/current_task"
)

print(f"Resuming: {current_task}")
```

### Example 2: Read Configuration
```python
config = workspace_read_meta(
    path="//project/meta/config/settings"
)

max_depth = config['max_depth']
include_tests = config['include_tests']
```

### Example 3: Read Counter
```python
count = workspace_read_meta(
    path="//project/meta/stats/files_processed"
)

print(f"Files processed so far: {count}")
```

### Example 4: Read Results
```python
findings = workspace_read_meta(
    path="//project/meta/results/findings"
)

for finding in findings:
    print(f"{finding['module']}: {finding['issue']}")
```

## Handling Non-Existent Keys

```python
# Check if key exists first
keys = workspace_get_meta_keys(path="//project/meta/agent_state")

if "current_task" in keys:
    task = workspace_read_meta(path="//project/meta/agent_state/current_task")
else:
    # Key doesn't exist, use default
    task = "start_from_beginning"
```

## Common Workflows

### Workflow 1: Read-Modify-Write
```python
# Read current value
count = workspace_read_meta(path="//project/meta/count")

# Modify
count += 1

# Write back
workspace_write_meta(path="//project/meta/count", data=count)
```

### Workflow 2: Resume from State
```python
# Read checkpoint
checkpoint = workspace_read_meta(path="//project/meta/checkpoint")

current_module = checkpoint['module']
current_step = checkpoint['step']

# Resume work
process_from_step(current_module, current_step)
```

### Workflow 3: Configuration-Driven Behavior
```python
# Read settings
settings = workspace_read_meta(path="//project/meta/config/settings")

# Use settings
if settings['include_tests']:
    analyze_test_files()

if complexity > settings['threshold']:
    flag_as_complex()
```

## Best Practices

1. **Check Existence**: Use get_meta_keys to verify key exists
2. **Handle Types**: Remember the type you stored
3. **Namespace Organization**: Use clear hierarchical paths
4. **Error Handling**: Prepare for missing keys

## Related Functions

- **TOOL-039: workspace_write_meta** - Store data
- **TOOL-041: workspace_get_meta_keys** - Check if key exists

---

## workspace_get_meta_keys {#workspace-get-meta-keys}

**Tool Type**: Metadata Function

## Function Name

`workspace_get_meta_keys`

## Purpose

Lists all keys available in a metadata namespace, helping discover what data is stored.

## Usage

```python
keys = workspace_get_meta_keys(
    path="//workspace/meta/namespace"
)
```

## Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| path | string | Yes | N/A | UNC-style path to metadata namespace |
| max_tokens | integer | No | 20000 | Maximum response size |

## Output

Returns list of key names within the specified namespace.

## When to Use

**✅ Use This Function When:**
- Discovering what data is stored
- Checking if specific key exists
- Inventorying metadata contents
- Verifying key names before reading
- Debugging metadata issues

**❌ Don't Use This Function When:**
- Need actual data (use **TOOL-040: workspace_read_meta**)
- Listing workspace files (use **TOOL-005: workspace_ls**)

## Examples

### Example 1: Check if Key Exists
```python
keys = workspace_get_meta_keys(
    path="//project/meta/agent_state"
)

if "current_task" in keys:
    task = workspace_read_meta(path="//project/meta/agent_state/current_task")
else:
    print("No saved task state")
```

### Example 2: Inventory All Data
```python
keys = workspace_get_meta_keys(
    path="//project/meta"
)

print("Available metadata:")
for key in keys:
    print(f"- {key}")
```

### Example 3: Iterate Over All Stored Items
```python
# List all result keys
keys = workspace_get_meta_keys(
    path="//project/meta/results"
)

# Read each
for key in keys:
    data = workspace_read_meta(path=f"//project/meta/results/{key}")
    process(data)
```

### Example 4: Cleanup Check
```python
# Find all temporary keys
keys = workspace_get_meta_keys(path="//project/meta/temp")

print(f"Found {len(keys)} temporary data items")

# Could clean up old temp data
for key in keys:
    if "old" in key:
        # Delete logic here
        pass
```

## Hierarchical Listing

```python
# Top level
workspace_get_meta_keys(path="//project/meta")
# Returns: ["agent_state", "config", "results", "stats"]

# Sub-level
workspace_get_meta_keys(path="//project/meta/agent_state")
# Returns: ["current_task", "modules_completed", "checkpoint"]

# Deeper level
workspace_get_meta_keys(path="//project/meta/agent_state/checkpoint")
# Returns: ["module", "step", "timestamp"]
```

## Common Workflows

### Workflow 1: Safe Read Pattern
```python
# Check before reading
keys = workspace_get_meta_keys(path="//project/meta/config")

if "settings" in keys:
    config = workspace_read_meta(path="//project/meta/config/settings")
else:
    # Use defaults
    config = default_settings
```

### Workflow 2: Discovery
```python
# Discover what's stored
all_namespaces = workspace_get_meta_keys(path="//project/meta")

print("Metadata namespaces:")
for ns in all_namespaces:
    keys = workspace_get_meta_keys(path=f"//project/meta/{ns}")
    print(f"  {ns}: {len(keys)} keys")
```

### Workflow 3: Validation
```python
# Verify expected structure
required_keys = ["status", "progress", "timestamp"]
actual_keys = workspace_get_meta_keys(path="//project/meta/state")

missing = [k for k in required_keys if k not in actual_keys]
if missing:
    print(f"WARNING: Missing keys: {missing}")
```

## Best Practices

1. **Check Before Reading**: Prevent errors by checking existence
2. **Inventory Periodically**: Review what data is accumulating
3. **Validate Structure**: Ensure expected keys are present
4. **Namespace Organization**: Use clear hierarchical structure

## Related Functions

- **TOOL-040: workspace_read_meta** - Read keys found by listing
- **TOOL-039: workspace_write_meta** - Create keys to list
