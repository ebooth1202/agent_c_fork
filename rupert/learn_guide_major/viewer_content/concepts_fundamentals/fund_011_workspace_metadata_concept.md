# FUND-011: Workspace Metadata Concept

**Category**: Concepts & Fundamentals  
**ID**: FUND-011

## Overview

What workspace metadata is, file location (.agent_c.meta.yaml), structure explanation, and comparison with prompt_metadata.

## Content

### What is Workspace Metadata?

**Workspace metadata** is a runtime data storage system that lives in `.agent_c.meta.yaml` at the root of each workspace. It's completely separate from agent configuration and provides persistent, shared storage for agents working in the same workspace.

**Mental model:** Think of it as a shared filing cabinet where agents can store and retrieve information during their work. It persists across sessions and is accessible to all agents working in that workspace.

```yaml
# File: .agent_c.meta.yaml (auto-created in workspace root)
# Example content:
project_context:
  name: "BusinessApp Modernization"
  phase: "Requirements Analysis"
  start_date: "2024-01-15"
  
analysis_progress:
  modules_analyzed: 23
  modules_remaining: 45
  last_module: "PremiumCalculator"
  
session_data:
  current_focus: "Authentication Module"
  blockers:
    - "Missing documentation for legacy auth flow"
  key_findings:
    - "OAuth not implemented, using custom tokens"
```

**Path format:** `//workspace/meta/your/nested/keys`

---

### Workspace Metadata vs prompt_metadata: Critical Distinction

**THESE ARE COMPLETELY DIFFERENT SYSTEMS:**

| Aspect | workspace metadata | prompt_metadata |
|--------|-------------------|----------------|
| **File location** | `.agent_c.meta.yaml` in workspace | Agent YAML config |
| **Purpose** | Runtime data storage | Template variables for persona |
| **Scope** | Shared across all agents in workspace | Private to single agent |
| **When populated** | Runtime (as work progresses) | Design time (agent creation) |
| **Mutability** | Changes frequently during work | Static until agent config edited |
| **Access method** | workspace_write_meta, workspace_read_meta | $variable in persona (auto-substituted) |
| **Typical content** | Progress, findings, session state | Agent identity, roles, paths |
| **Visibility** | All workspace agents can read/write | Only readable by PromptBuilder |

**Simple rule:**
- **prompt_metadata** = Part of agent's **identity** (who they are)
- **workspace metadata** = **Working memory** (what they've discovered)

## Related Concepts

- **FUND-009: Variable Substitution (prompt_metadata)** - Different system from workspace metadata
- **WorkspaceTools** - Tools that manage workspace metadata
- **SETP-010: Workspace Organization Guidelines** - How to use workspaces effectively
