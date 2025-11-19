# FUND-009: Variable Substitution (prompt_metadata)

**Category**: Concepts & Fundamentals  
**ID**: FUND-009

## Overview

How variable substitution works with prompt_metadata, examples of $variable_name pattern, who decides keys, and comparison with workspace metadata.

## Content

### Understanding prompt_metadata: Template Variables for Personas

#### What is prompt_metadata?

**prompt_metadata** is a YAML section in your agent configuration that enables **variable substitution** in your persona. Think of it like a template system where you define variables once and reference them throughout your persona using `$variable_name` syntax.

**Key concept:** The PromptBuilder system replaces `$variable_name` placeholders in your persona with actual values from prompt_metadata at runtime.

```yaml
# In agent YAML config
prompt_metadata:
  project_name: "LegacyApp"
  workspace_path: "//legacyapp"
  team_lead: "Douglas"

persona: |
  You are analyzing the $project_name codebase stored at $workspace_path.
  Report your findings to $team_lead when complete.
```

**Rendered persona at runtime:**
```
You are analyzing the LegacyApp codebase stored at //legacyapp.
Report your findings to Douglas when complete.
```

---

#### How Variable Substitution Works

**1. Define in prompt_metadata:**
```yaml
prompt_metadata:
  specialization: "requirements_extraction"
  primary_focus: "business rules"
  output_location: "//workspace/analysis/requirements"
```

**2. Reference in persona:**
```yaml
persona: |
  You are a specialist in $specialization, with primary focus on $primary_focus.
  
  All your outputs should be saved to $output_location.
```

**3. PromptBuilder renders:**
```
You are a specialist in requirements_extraction, with primary focus on business rules.

All your outputs should be saved to //workspace/analysis/requirements.
```

---

#### Who Decides the Keys?

**YOU decide** what keys to use based on your agent's needs. There is **no standard schema** or predefined keys.

**Each agent can have completely different prompt_metadata:**

```yaml
# Agent 1: Orchestrator
prompt_metadata:
  role: "orchestrator"
  team_size: "5 specialists"
  project_phase: "reverse_engineering"

# Agent 2: Analyst  
prompt_metadata:
  analysis_type: "code_structure"
  languages: "Java, PL/SQL"
  output_format: "JSON"

# Agent 3: Assistant
prompt_metadata:
  user_name: "Mr. Ethan"
  primary_workspace: "//rupert"
```

**Design principle:** Choose keys that make sense for your agent's role and make your persona more maintainable.

---

#### prompt_metadata vs workspace metadata: Complete Separation

**These are COMPLETELY SEPARATE systems. Do not confuse them.**

| Aspect | prompt_metadata | workspace metadata (.agent_c.meta.yaml) |
|--------|----------------|----------------------------------------|
| **Location** | Agent YAML config file | `.agent_c.meta.yaml` in workspace root |
| **Purpose** | Template variables for persona | Runtime data storage |
| **When set** | Design time (when creating agent) | Runtime (as agent works) |
| **Accessibility** | Private to agent | Accessible to all agents in workspace |
| **Mutability** | Static (requires file edit) | Dynamic (changes during execution) |
| **Usage** | $variable in persona | workspace_write_meta/workspace_read_meta |
| **Typical content** | Agent identity, roles, paths | Progress, findings, session data |

---

#### When to Use prompt_metadata

**✅ Good use cases:**

**1. Avoid repetition in persona:**
```yaml
prompt_metadata:
  project: "BusinessApp"
  
persona: |
  You analyze the $project codebase.
  Focus on $project business rules.
  All $project findings go to //workspace/analysis/
```

**2. Make agents configurable:**
```yaml
# Same persona, different metadata creates different agents
prompt_metadata:
  specialization: "authentication"
  expert_in: "OAuth, JWT, session management"
```

**3. Define standard paths:**
```yaml
prompt_metadata:
  input_path: "//workspace/source"
  output_path: "//workspace/analysis"
  
persona: |
  Read source from $input_path
  Write analysis to $output_path
```

**❌ When NOT to use:**
- For data that changes during execution (use workspace metadata instead)
- For complex nested structures (better in persona directly)
- For one-off values used once (just write it in persona)

---

#### Best Practices

**1. Use descriptive key names:**
```yaml
✅ Good:
prompt_metadata:
  orchestrator_name: "Douglas"
  output_directory: "//legacyapp/analysis"
  
❌ Bad:
prompt_metadata:
  o: "Douglas"
  dir: "//legacyapp/analysis"
```

**2. Group related metadata:**
```yaml
prompt_metadata:
  # Team context
  role: "Specialist"
  team_lead: "Douglas"
  team_key: "douglas_legacyapp_orchestrator"
  
  # Workspace paths
  workspace: "//legacyapp"
  input_path: "//legacyapp/source"
  output_path: "//legacyapp/analysis"
```

**3. Keep it simple:**
- Use prompt_metadata for values referenced multiple times
- For single-use values, just include them directly in persona
- Don't over-engineer - simpler is better

## Related Concepts

- **SETP-001: Agent Configuration** - How prompt_metadata fits in agent YAML
- **SETP-002: YAML File Anatomy** - Understanding YAML structure
- **FUND-010: YAML Structure Basics** - YAML syntax fundamentals
- **FUND-011: Workspace Metadata Concept** - Different system from prompt_metadata
