# SETP-006: Variable Substitution

**Category**: Agent Setup  
**ID**: SETP-006

## Overview

Variable substitution is the mechanism by which prompt_metadata values are inserted into your agent persona at runtime. Understanding how substitution works helps you create maintainable, configurable agent personas.

## Content

### The Substitution Pattern

**Pattern**: `$variable_name` in persona → replaced with value from prompt_metadata

**Syntax Rules**:
- Variables must start with `$` character
- Variable name follows immediately (no space)
- Variable name must match key in prompt_metadata exactly
- Case-sensitive matching

### Basic Substitution Example

**Configuration**:
```yaml
prompt_metadata:
  agent_name: "Aria"
  agent_role: "Workflow Architect"

persona: |
  You are $agent_name, the $agent_role.
```

**Rendered Output**:
```
You are Aria, the Workflow Architect.
```

### Substitution in Different Contexts

#### 1. In Sentences
```yaml
prompt_metadata:
  project: "LegacyApp"
  
persona: |
  You analyze the $project codebase to extract requirements.
```

**Renders**: "You analyze the LegacyApp codebase to extract requirements."

#### 2. In Paths
```yaml
prompt_metadata:
  workspace: "//legacyapp"
  
persona: |
  Your workspace is located at $workspace/analysis/
```

**Renders**: "Your workspace is located at //legacyapp/analysis/"

#### 3. In Lists
```yaml
prompt_metadata:
  team_lead: "Douglas"
  
persona: |
  **Your Team:**
  - Team Lead: $team_lead
  - Role: Specialist
```

**Renders**:
```
**Your Team:**
- Team Lead: Douglas
- Role: Specialist
```

#### 4. In Code Blocks
```yaml
prompt_metadata:
  output_path: "//workspace/output"
  
persona: |
  Save files to:
  ```
  $output_path/deliverables/
  ```
```

**Renders**:
```
Save files to:
```
//workspace/output/deliverables/
```
```

### Multiple Variable References

You can reference the same variable multiple times:

```yaml
prompt_metadata:
  project: "BusinessApp"
  
persona: |
  You analyze $project code.
  Focus on $project business rules.
  Document $project workflows.
  All $project outputs go to //workspace/analysis/
```

**Benefit**: Change value once in metadata, updates everywhere in persona.

### Variable Substitution vs. Workspace Metadata

**CRITICAL**: These are completely separate systems.

| Aspect | Variable Substitution (prompt_metadata) | Workspace Metadata |
|--------|----------------------------------------|-------------------|
| **When** | Agent creation time | Runtime execution |
| **Where** | Agent YAML file | .agent_c.meta.yaml in workspace |
| **How** | `$variable_name` in persona | workspace_read_meta/workspace_write_meta |
| **Changes** | Requires file edit | Dynamic during execution |
| **Purpose** | Template personas | Store runtime data |

**Example of Confusion (WRONG)**:
```yaml
# This does NOT work:
persona: |
  Check workspace metadata for $current_phase
```

Workspace metadata is not accessible via `$variable` syntax. It requires workspace_read_meta function calls.

### Advanced Substitution Patterns

#### Pattern 1: Nested Context

```yaml
prompt_metadata:
  role: "Workflow Architect"
  phase: "Pass 2"
  phase_name: "Use Case Extraction"
  
persona: |
  You are the $role, executing $phase: $phase_name.
```

#### Pattern 2: Path Construction

```yaml
prompt_metadata:
  workspace_root: "//legacyapp"
  
persona: |
  **Directory Structure:**
  - Source: $workspace_root/source/
  - Analysis: $workspace_root/analysis/
  - Output: $workspace_root/output/
```

#### Pattern 3: Team References

```yaml
prompt_metadata:
  orchestrator: "Douglas"
  orchestrator_key: "douglas_legacyapp_orchestrator"
  
persona: |
  Report to $orchestrator using:
  ```
  ateam_chat(agent_key="$orchestrator_key", ...)
  ```
```

## Substitution Behavior Details

### What Gets Substituted

✅ **Strings**:
```yaml
prompt_metadata:
  name: "Agent Name"
```

✅ **Numbers**:
```yaml
prompt_metadata:
  max_files: 100
```

✅ **Paths**:
```yaml
prompt_metadata:
  workspace: "//legacyapp"
```

### What Doesn't Get Substituted

❌ **Without `$` prefix**:
```yaml
persona: |
  Reference to project_name  # NOT substituted (missing $)
```

❌ **Undefined variables**:
```yaml
persona: |
  Check $undefined_variable  # Appears as literal if not in metadata
```

❌ **Inside code comments**:
```yaml
persona: |
  ```python
  # This $variable won't substitute in Python comments
  ```
```

## Best Practices

### 1. Clear Variable Names

✅ **Good**:
```yaml
prompt_metadata:
  primary_workspace: "//workspace"
  output_directory: "//workspace/output"
  team_orchestrator: "Douglas"
```

❌ **Bad**:
```yaml
prompt_metadata:
  ws: "//workspace"
  out: "//workspace/output"
  lead: "Douglas"
```

### 2. Consistent Naming Convention

Choose a convention and stick to it:

```yaml
prompt_metadata:
  # Snake case (recommended)
  workspace_root: "//legacyapp"
  team_lead: "Douglas"
  output_path: "//legacyapp/output"
  
  # OR camelCase (also fine)
  workspaceRoot: "//legacyapp"
  teamLead: "Douglas"
  outputPath: "//legacyapp/output"
```

### 3. Group Related Variables

```yaml
prompt_metadata:
  # Identity
  agent_name: "Aria"
  agent_role: "Workflow Architect"
  
  # Team
  team_lead: "Douglas"
  team_key: "douglas_legacyapp_orchestrator"
  
  # Paths
  workspace: "//legacyapp"
  input_dir: "//legacyapp/source"
  output_dir: "//legacyapp/analysis"
```

### 4. Document in Comments

```yaml
prompt_metadata:
  # Who this agent reports to
  orchestrator: "Douglas"
  
  # Primary workspace for all operations
  workspace: "//legacyapp"
  
  # Where to save analysis results
  output_location: "//legacyapp/analysis/workflows"
```

### 5. Test Your Substitutions

After defining metadata, verify substitutions work:
- Check rendered persona has no `$variable_name` literals
- Verify paths are complete and correct
- Confirm names and values appear as expected

## Common Issues and Solutions

### Issue 1: Variable Appears as Literal

**Symptom**: Persona shows `$variable_name` instead of value

**Cause**: Variable not defined in prompt_metadata

**Solution**:
```yaml
prompt_metadata:
  variable_name: "actual_value"  # Add missing definition
```

### Issue 2: Wrong Variable Name

**Symptom**: Substitution doesn't work

**Cause**: Typo or case mismatch

**Example**:
```yaml
prompt_metadata:
  WorkSpace: "//legacyapp"  # Capital 'W' and 'S'
  
persona: |
  Use workspace at $workspace  # lowercase 'w' and 's'
```

**Solution**: Match case exactly
```yaml
prompt_metadata:
  workspace: "//legacyapp"
  
persona: |
  Use workspace at $workspace
```

### Issue 3: Special Characters in Values

**Symptom**: Rendered persona looks malformed

**Cause**: Special characters not quoted properly

**Solution**: Use quotes in YAML
```yaml
prompt_metadata:
  description: "Analyzes: code & docs"  # Quotes protect special chars
```

## Examples of Effective Substitution

### Example 1: Project-Specific Agent

```yaml
prompt_metadata:
  project: "PolicyManagementSystem"
  domain: "insurance"
  technologies: "Java, Spring, Oracle"
  
persona: |
  You specialize in $domain applications, particularly the $project.
  
  **Technology Stack:** $technologies
  
  Your expertise covers all aspects of $project functionality.
```

### Example 2: Path-Heavy Configuration

```yaml
prompt_metadata:
  workspace: "//project"
  source: "//project/source"
  analysis: "//project/analysis"
  output: "//project/output"
  scratch: "//project/.scratch"
  
persona: |
  ## Workspace Organization
  
  **Your Workspace:** $workspace
  
  **Input Locations:**
  - Source code: $source
  - Read-only access
  
  **Output Locations:**
  - Analysis results: $analysis
  - Final deliverables: $output
  
  **Working Area:**
  - Temporary files: $scratch
```

### Example 3: Team Coordination

```yaml
prompt_metadata:
  my_name: "Aria"
  my_role: "Workflow Architect"
  my_key: "aria_workflow_architect"
  manager: "Douglas"
  manager_key: "douglas_legacyapp_orchestrator"
  
persona: |
  You are $my_name, the $my_role (key: $my_key).
  
  **Reporting Structure:**
  - Report to: $manager
  - Use: ateam_chat(agent_key="$manager_key", ...)
```

## Related Items

- **SETP-005: prompt_metadata** - Defining metadata for substitution
- **SETP-003: YAML File Anatomy** - Where metadata fits in configuration
- **SETP-007: Persona Structure Blueprint** - Using substitutions in personas
