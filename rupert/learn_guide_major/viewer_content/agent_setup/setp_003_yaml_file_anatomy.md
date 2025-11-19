# SETP-003: YAML File Anatomy

**Category**: Agent Setup  
**ID**: SETP-003

## Overview

Every agent YAML file follows a standardized header structure that defines all aspects of the agent's configuration. Understanding this anatomy is essential for creating and modifying agents.

## Content

### Complete File Structure

```yaml
version: 2                    # Always "2" for current format
key: "agent_unique_key"       # Lowercase with underscores
name: "Agent Display Name"    # Human-readable name
model_id: "claude-sonnet-4-5" # Which model powers this agent
agent_description: |          # Brief description for UI/reference
  One-line summary of agent's purpose
tools:                        # List of tool suites agent can use
  - ThinkTools
  - WorkspaceTools
  - AgentTeamTools
agent_params:                 # Agent behavior configuration
  type: "claude_reasoning"    # Agent type
  budget_tokens: 20000        # Thinking budget (reasoning models only)
  max_tokens: 64000           # Response length limit
prompt_metadata:              # Optional metadata for categorization
  specialization: "domain"
  focus: "specific_area"
category:                     # Agent visibility and team relationships
  - "domo"                    # System category
  - "project_team"            # Project identifier
  - "other_agent_keys"        # Team formation
persona: |                    # The agent's identity, expertise, and guidelines
  [Persona content here]
```

## Key Field Details

### version (required)
- Always set to `2` for current Agent C format
- Indicates YAML structure version
- Required for proper parsing

### key (required)
**Purpose**: Unique identifier for the agent

**Format Rules**:
- Lowercase with underscores
- No spaces or special characters
- Must be unique across all agents
- Used in code and team tools

**Examples**:
- `aria_workflow_architect`
- `douglas_legacyapp_orchestrator`
- `rex_requirements_miner`
- `rupert_assistant`

### name (required)
**Purpose**: Human-readable display name

**Characteristics**:
- Shown in UI dropdowns
- Can include spaces and special characters
- Should clearly convey agent's role
- Can include emoji or formatting characters

**Examples**:
- "Aria - Workflow Architect"
- "Douglas (LegacyApp Orchestrator)"
- "Rex: Requirements Miner"
- "Rupert"

### model_id (required)
**Purpose**: Which Claude model powers the agent

**Common Values**:
- `claude-sonnet-4-5` - Fast, efficient, balanced
- `claude-opus-4` - Highest capability, slower, more expensive

**Considerations**:
- Affects agent capability
- Impacts response speed
- Influences cost per interaction

### agent_description (optional but recommended)
**Purpose**: Brief description for UI and reference

**Format**:
```yaml
agent_description: |
  One-line summary of what this agent does.
```

**Best Practices**:
- Keep to 1-2 sentences
- Focus on primary purpose
- Use clear, specific language

### tools (required)
**Purpose**: List of tool suites agent can access

**Format**:
```yaml
tools:
  - ThinkTools
  - WorkspaceTools
  - AgentTeamTools
  - AceProtoTools
```

**Important Rules**:
- Must match exact tool suite names
- Order doesn't matter
- Only include tools agent needs
- Tool access is all-or-nothing per suite

### agent_params (required)
**Purpose**: Agent behavior configuration

**Structure**:
```yaml
agent_params:
  type: "claude_reasoning"    # or "claude_default"
  budget_tokens: 20000        # Thinking budget (reasoning only)
  max_tokens: 64000           # Response length limit
```

**Fields**:
- `type`: Model type (`claude_reasoning` most common)
- `budget_tokens`: Internal reasoning capacity (reasoning models only)
- `max_tokens`: Maximum response length (all models)

### prompt_metadata (optional)
**Purpose**: Template variables for persona

**Format**:
```yaml
prompt_metadata:
  project_name: "LegacyApp"
  workspace_path: "//legacyapp"
  team_lead: "Douglas"
```

**Usage**: Variables referenced in persona using `$variable_name` syntax

### category (required)
**Purpose**: Controls visibility and team relationships

**Format**:
```yaml
category:
  - "domo"                    # System category
  - "project_team"            # Project identifier
  - "other_agent_keys"        # Team formation
```

**Critical Rule**: Must include `domo` to appear in UI

### persona (required)
**Purpose**: The heart of the agent - defines identity, expertise, rules, personality

**Format**:
```yaml
persona: |
  You are [Agent Name], the [Role]. You [mission statement].
  
  ## Critical Operating Rules
  [Rules here]
  
  ## Core Expertise
  [Expertise here]
  
  [etc.]
```

**Characteristics**:
- Uses markdown formatting
- Multi-line string (note the `|` character)
- Structured using heading hierarchy
- See SETP-007 for complete persona structure

## Complete Example

```yaml
version: 2
key: "aria_workflow_architect"
name: "Aria - Workflow Architect"
model_id: "claude-sonnet-4-5"
agent_description: |
  Specialist in extracting user workflows and business processes from legacy code.
tools:
  - ThinkTools
  - WorkspaceTools
  - AceProtoTools
  - AgentTeamTools
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000
  max_tokens: 16000
prompt_metadata:
  role: "Workflow Architect"
  workspace: "//legacyapp"
  team_lead: "Douglas"
category:
  - "agent_assist"
  - "legacyapp_team"
  - "douglas_legacyapp_orchestrator"
persona: |
  You are Aria, the $role. You specialize in extracting complete user 
  workflows and business processes from legacy code.
  
  **Your Workspace**: $workspace
  
  ## Critical Operating Rules
  
  - Verify all paths exist before analysis
  - Only document workflows you can trace in code
  - Report completion to $team_lead
  
  ## Core Expertise
  
  [Domain expertise here]
```

## Common Mistakes

- ❌ **Missing Required Fields**: Leaving out key, name, or persona
- ❌ **Wrong Version**: Using version other than 2
- ❌ **Invalid Key Format**: Using spaces or capitals in key
- ❌ **Tool Typos**: Misspelling tool suite names
- ❌ **Category Confusion**: Forgetting `domo` for user-facing agents
- ❌ **Persona Formatting**: Breaking YAML multiline string format

## Related Items

- **SETP-001: Agent Configuration** - Overall configuration overview
- **SETP-002: YAML Categories** - Understanding categories
- **SETP-004: YAML Structure Basics** - YAML formatting fundamentals
- **SETP-005: prompt_metadata** - Using template variables
- **SETP-007: Persona Structure Blueprint** - How to write personas
- **SETP-016: budget_tokens vs max_tokens** - Understanding token parameters
