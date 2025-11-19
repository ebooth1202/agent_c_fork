# FUND-010: YAML Structure Basics

**Category**: Concepts & Fundamentals  
**ID**: FUND-010

## Overview

Fundamental YAML syntax including nested dictionaries, lists/arrays, hierarchy, and indentation rules.

## Content

### Nested Dictionaries (Objects)

```yaml
active_delegations:
  task_001:
    assigned_task: "Analyze requirements"
    status: "in_progress"
    priority: "high"
```

### Lists (Arrays)

```yaml
team_members:
  - name: "Aria"
    role: "Architect"
  - name: "Mason"
    role: "Developer"
```

### The Hierarchy

```yaml
root_level:
  nested_level_1:
    nested_level_2:
      key: "value"
```

**Rules:**
- Use 2 spaces for indentation
- Never use tabs
- Consistent spacing throughout

## Related Concepts

- **SETP-001: Agent Configuration** - YAML used in agent configuration
- **SETP-002: YAML File Anatomy** - Agent YAML structure details
- **FUND-009: Variable Substitution** - prompt_metadata uses YAML structure
