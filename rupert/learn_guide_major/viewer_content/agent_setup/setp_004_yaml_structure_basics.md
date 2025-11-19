# SETP-004: YAML Structure Basics

**Category**: Agent Setup  
**ID**: SETP-004

## Overview

YAML (YAML Ain't Markup Language) is the configuration format used for Agent C agent definitions. Understanding YAML's basic structures is essential for creating and modifying agent configuration files correctly.

## Content

### Nested Dictionaries (Objects)

YAML uses indentation to represent nested data structures. Dictionaries (key-value pairs) can be nested to create hierarchical organization.

**Example**:
```yaml
active_delegations:
  task_001:
    assigned_task: "Analyze requirements"
    status: "in_progress"
    priority: "high"
```

**Structure**:
- `active_delegations` is the top-level key
- `task_001` is nested inside `active_delegations`
- `assigned_task`, `status`, and `priority` are nested inside `task_001`

### Lists (Arrays)

Lists in YAML are denoted by hyphens (`-`) at the same indentation level.

**Simple List**:
```yaml
tools:
  - WorkspaceTools
  - AgentTeamTools
  - AceProtoTools
```

**List of Objects**:
```yaml
team_members:
  - name: "Aria"
    role: "Architect"
  - name: "Mason"
    role: "Developer"
```

### The Hierarchy

YAML supports multiple levels of nesting to create complex hierarchical structures.

```yaml
root_level:
  nested_level_1:
    nested_level_2:
      key: "value"
```

**Visual Representation**:
```
root_level
└── nested_level_1
    └── nested_level_2
        └── key: "value"
```

### Multiline Strings

YAML provides two ways to handle multiline strings:

**Literal Block (`|`)**: Preserves line breaks
```yaml
persona: |
  You are an agent.
  This is line 2.
  This is line 3.
```

**Folded Block (`>`)**: Folds lines into single line
```yaml
description: >
  This long text
  will be folded
  into one line.
```

**In Agent Configuration**: Always use `|` for persona sections to preserve formatting.

## Critical YAML Rules

### Rule 1: Indentation with Spaces Only
✅ **Correct**:
```yaml
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000
```

❌ **Wrong** (using tabs):
```yaml
agent_params:
→ type: "claude_reasoning"
→ budget_tokens: 20000
```

**Rule**: Use 2 spaces for indentation. Never use tabs.

### Rule 2: Consistent Spacing
All items at the same level must have identical indentation.

✅ **Correct**:
```yaml
tools:
  - WorkspaceTools
  - AgentTeamTools
  - AceProtoTools
```

❌ **Wrong** (inconsistent spacing):
```yaml
tools:
  - WorkspaceTools
   - AgentTeamTools
  - AceProtoTools
```

### Rule 3: Colon Spacing
Always include a space after colons in key-value pairs.

✅ **Correct**:
```yaml
key: "value"
name: "Agent Name"
```

❌ **Wrong** (no space):
```yaml
key:"value"
name:"Agent Name"
```

### Rule 4: Quotes for Strings
Use quotes for string values, especially when they contain special characters.

```yaml
name: "Agent Name"              # Good practice
key: "agent_unique_key"         # Good practice
description: "Does: this & that"  # Required (special chars)
```

## Common YAML Patterns in Agent Config

### Pattern 1: Simple Key-Value
```yaml
version: 2
key: "agent_key"
name: "Agent Name"
```

### Pattern 2: Nested Configuration
```yaml
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000
  max_tokens: 64000
```

### Pattern 3: List of Strings
```yaml
tools:
  - WorkspaceTools
  - AgentTeamTools
  - AceProtoTools
```

### Pattern 4: List of Objects
```yaml
category:
  - "domo"
  - "project_team"
  - "other_agent_key"
```

### Pattern 5: Dictionary with Mixed Types
```yaml
prompt_metadata:
  project_name: "LegacyApp"
  workspace: "//legacyapp"
  max_file_size: 5000
  enabled: true
```

### Pattern 6: Multiline String (Most Common in Personas)
```yaml
persona: |
  You are Agent Name. You do X.
  
  ## Section 1
  Content here.
  
  ## Section 2
  More content here.
```

## Troubleshooting Common YAML Errors

### Error 1: Indentation Mismatch
**Symptom**: YAML parser error about indentation

**Cause**:
```yaml
tools:
  - WorkspaceTools
   - AgentTeamTools  # Wrong indentation
```

**Fix**:
```yaml
tools:
  - WorkspaceTools
  - AgentTeamTools   # Correct indentation
```

### Error 2: Missing Space After Colon
**Symptom**: Parser error or unexpected parsing

**Cause**:
```yaml
key:"value"  # No space after colon
```

**Fix**:
```yaml
key: "value"  # Space after colon
```

### Error 3: Tab Characters
**Symptom**: Indentation error even though it "looks" correct

**Cause**: Editor inserted tabs instead of spaces

**Fix**: Configure editor to use spaces, not tabs

### Error 4: Broken Multiline String
**Symptom**: Persona content appears malformed

**Cause**:
```yaml
persona: |
Content starts here  # Not indented properly
```

**Fix**:
```yaml
persona: |
  Content starts here  # Properly indented
  More content here
```

## Best Practices

- ✅ **Use 2 spaces** for indentation (consistent standard)
- ✅ **Never use tabs** (configure editor to convert tabs to spaces)
- ✅ **Include space after colons** in key-value pairs
- ✅ **Use quotes for strings** with special characters
- ✅ **Use `|` for multiline strings** to preserve formatting
- ✅ **Keep consistent indentation** at each level
- ✅ **Validate YAML** with parser before using

## YAML in Agent Configuration Context

**Where YAML Appears**:
- Agent definition files (`.yaml` files)
- Configuration sections within agents
- Metadata structures

**Critical Sections Using YAML**:
- `agent_params`: Nested dictionary
- `tools`: Simple list
- `category`: List of strings
- `prompt_metadata`: Dictionary of variables
- `persona`: Multiline string (using `|`)

## Related Items

- **SETP-001: Agent Configuration** - Overall configuration overview
- **SETP-003: YAML File Anatomy** - Complete file structure
- **SETP-005: prompt_metadata** - Using YAML for template variables
- **SETP-007: Persona Structure Blueprint** - Markdown within YAML multiline strings
