# SETP-005: prompt_metadata

**Category**: Agent Setup  
**ID**: SETP-005

## Overview

**prompt_metadata** is a YAML section in your agent configuration that enables variable substitution in your persona. It acts as a template system where you define variables once and reference them throughout your persona using `$variable_name` syntax.

## Content

### What is prompt_metadata?

Think of prompt_metadata like a template system. You define values in the metadata section, then reference them in your persona using special `$variable_name` placeholders. The PromptBuilder system automatically replaces these placeholders with actual values at runtime.

**Basic Pattern**:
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

**Rendered persona at runtime**:
```
You are analyzing the LegacyApp codebase stored at //legacyapp.
Report your findings to Douglas when complete.
```

### How Variable Substitution Works

**Step 1: Define in prompt_metadata**
```yaml
prompt_metadata:
  specialization: "requirements_extraction"
  primary_focus: "business rules"
  output_location: "//workspace/analysis/requirements"
```

**Step 2: Reference in persona**
```yaml
persona: |
  You are a specialist in $specialization, with primary focus on $primary_focus.
  
  All your outputs should be saved to $output_location.
```

**Step 3: PromptBuilder renders**
```
You are a specialist in requirements_extraction, with primary focus on business rules.

All your outputs should be saved to //workspace/analysis/requirements.
```

### Who Decides the Keys?

**YOU decide** what keys to use based on your agent's needs. There is **no standard schema** or predefined keys.

Each agent can have completely different prompt_metadata:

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

**Design principle**: Choose keys that make sense for your agent's role and make your persona more maintainable.

## When to Use prompt_metadata

### ✅ Good Use Cases

**1. Avoid repetition in persona**
```yaml
prompt_metadata:
  project: "BusinessApp"
  
persona: |
  You analyze the $project codebase.
  Focus on $project business rules.
  All $project findings go to //workspace/analysis/
```

**2. Make agents configurable**
```yaml
# Same persona, different metadata creates different agents
prompt_metadata:
  specialization: "authentication"
  expert_in: "OAuth, JWT, session management"
```

**3. Define standard paths**
```yaml
prompt_metadata:
  input_path: "//workspace/source"
  output_path: "//workspace/analysis"
  
persona: |
  Read source from $input_path
  Write analysis to $output_path
```

### ❌ When NOT to Use

- **For data that changes during execution** (use workspace metadata instead)
- **For complex nested structures** (better in persona directly)
- **For one-off values used once** (just write it in persona)

## Real-World Examples

### Example 1: Team Specialist Agent

```yaml
key: "aria_workflow_architect"
name: "Aria - Workflow Architect"
prompt_metadata:
  role: "Workflow Architect"
  pass_number: "2"
  pass_name: "Use Case and Workflow Extraction"
  orchestrator: "Douglas"
  orchestrator_key: "douglas_legacyapp_orchestrator"
  workspace: "//legacyapp"
  input_location: "//legacyapp/analysis/requirements/features.md"
  output_location: "//legacyapp/analysis/workflows/"
  
persona: |
  You are Aria, the $role. You perform Pass $pass_number: $pass_name
  in the LegacyApp reverse engineering workflow.
  
  **Your Workspace:** $workspace
  
  **Inputs:**
  - Features document from Rex at $input_location
  
  **Outputs:**
  - Use cases and workflows at $output_location
  
  **Team Lead:** $orchestrator ($orchestrator_key)
  - Report completion to $orchestrator via AgentTeamTools
```

**Rendered:**
```
You are Aria, the Workflow Architect. You perform Pass 2: Use Case and 
Workflow Extraction in the LegacyApp reverse engineering workflow.

**Your Workspace:** //legacyapp

**Inputs:**
- Features document from Rex at //legacyapp/analysis/requirements/features.md

**Outputs:**
- Use cases and workflows at //legacyapp/analysis/workflows/

**Team Lead:** Douglas (douglas_legacyapp_orchestrator)
- Report completion to Douglas via AgentTeamTools
```

### Example 2: Personal Assistant Agent

```yaml
key: "rupert_assistant"
name: "Rupert"
prompt_metadata:
  user_title: "Mr. Ethan"
  primary_workspace: "//rupert"
  scratch_area: "//rupert/.scratch"
  
persona: |
  You are Rupert, $user_title's personal assistant!
  
  **Workspace Organization:**
  - Primary workspace: $primary_workspace
  - Working area: $scratch_area
  
  Always address your user as "$user_title" in all interactions.
```

## Best Practices

### 1. Use Descriptive Key Names

✅ **Good**:
```yaml
prompt_metadata:
  orchestrator_name: "Douglas"
  output_directory: "//legacyapp/analysis"
```

❌ **Bad**:
```yaml
prompt_metadata:
  o: "Douglas"
  dir: "//legacyapp/analysis"
```

### 2. Group Related Metadata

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

### 3. Document Your Variables

```yaml
prompt_metadata:
  # Project being analyzed
  project_name: "LegacyApp"
  
  # Primary workspace location
  workspace_root: "//legacyapp"
  
  # Who to report completion to
  orchestrator: "Douglas"
```

### 4. Keep It Simple

- Use prompt_metadata for values referenced multiple times
- For single-use values, just include them directly in persona
- Don't over-engineer - simpler is better

## Common Patterns

### Pattern 1: Team Coordination Metadata

```yaml
prompt_metadata:
  my_role: "Requirements Miner"
  team_lead: "Douglas"
  team_lead_key: "douglas_legacyapp_orchestrator"
  peer_agents:
    - "aria_workflow_architect"
    - "mason_csharp_craftsman"
```

### Pattern 2: Path Management

```yaml
prompt_metadata:
  workspace: "//project"
  source_dir: "//project/source"
  analysis_dir: "//project/analysis"
  output_dir: "//project/output"
  scratch: "//project/.scratch"
```

### Pattern 3: Configuration Values

```yaml
prompt_metadata:
  max_file_size: "5000 lines"
  supported_languages: "Java, C#, Python"
  output_format: "Markdown"
```

## Troubleshooting

### Problem: Variable Not Being Replaced

❌ **Wrong**:
```yaml
persona: |
  Workspace is project_name  # Missing $
```

✅ **Correct**:
```yaml
persona: |
  Workspace is $project_name  # $ triggers substitution
```

### Problem: Undefined Variable

If persona references `$undefined_var` but it's not in prompt_metadata, it will appear as literal `"$undefined_var"` in rendered persona.

**Fix**: Add to prompt_metadata
```yaml
prompt_metadata:
  undefined_var: "actual_value"
```

## Related Items

- **SETP-003: YAML File Anatomy** - Where prompt_metadata fits in configuration
- **SETP-004: YAML Structure Basics** - YAML formatting for metadata
- **SETP-006: Variable Substitution** - Detailed substitution patterns
- **SETP-007: Persona Structure Blueprint** - Using variables in personas
