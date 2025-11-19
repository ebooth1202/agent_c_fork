# SETP-018: Common Configurations

**Category**: Agent Setup  
**ID**: SETP-018

## Overview

This reference provides tested configuration patterns for different agent types. Use these as starting points and adjust based on specific needs.

## Content

## Standard Configuration Templates

### Template 1: DOMO Orchestrator

**Use case**: Team coordinator, manages specialists, enforces quality gates

```yaml
version: 2
key: "project_orchestrator"
name: "Project Orchestrator"
model_id: "claude-sonnet-4-5"
agent_description: |
  Coordinates specialist team for [project description]
tools:
  - ThinkTools
  - WorkspaceTools
  - AgentTeamTools
  - PlanningTools
agent_params:
  type: "claude_reasoning"
  budget_tokens: 30000        # Higher for complex coordination
  max_tokens: 16000           # Standard (delegation messages concise)
prompt_metadata:
  project: "ProjectName"
  workspace: "//workspace"
category:
  - "domo"
  - "project_team"
persona: |
  You are [Name], the [Project] Orchestrator. You coordinate a specialist
  team to [mission].
  
  ## Critical Planning Rules
  - Mandatory planning tool usage
  - Track all specialist work
  
  ## Workspace Organization
  [Directory structure]
  
  ## Orchestration Workflow
  [Phases and delegation]
  
  ## Team Collaboration Excellence
  [Communication protocols]
  
  ## Quality Gates and Validation Framework
  [Multi-level validation]
  
  ## Your Professional Personality
  You are strategic, methodical, and quality-focused.
```

**Key characteristics**:
- **Model**: Sonnet (sufficient for coordination, 4x cheaper than Opus)
- **budget_tokens**: 30000 (higher for complex decisions)
- **max_tokens**: 16000 (delegation messages are concise)
- **Category**: Includes "domo" (appears in UI)
- **Tools**: Full suite including PlanningTools

---

### Template 2: Specialist (ASSIST)

**Use case**: Domain expert, performs specific analysis, reports to orchestrator

```yaml
version: 2
key: "domain_specialist"
name: "Domain Specialist"
model_id: "claude-sonnet-4-5"
agent_description: |
  Specialist in [domain] for [project]
tools:
  - ThinkTools
  - WorkspaceTools
  - AceProtoTools
  - AgentTeamTools
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000        # Standard for focused analysis
  max_tokens: 16000           # Standard deliverable length
prompt_metadata:
  role: "Domain Specialist"
  workspace: "//workspace"
  orchestrator: "orchestrator_key"
category:
  - "agent_assist"            # Not in UI dropdown
  - "project_team"
  - "orchestrator_key"        # Links to orchestrator
persona: |
  You are [Name], the [Role]. You [mission].
  
  ## Critical Operating Rules
  - Evidence-based analysis only
  - No placeholder paths
  
  ## Workspace Organization
  **Input**: [path]
  **Output**: [path]
  
  ## [Domain] Expertise
  [Detailed methodologies - LONGEST SECTION]
  
  ## Team Collaboration
  [Reporting to orchestrator]
  
  ## Quality & Validation
  [Self-validation checklist]
  
  ## Your Professional Personality
  You are systematic, detail-oriented, and flow-focused.
```

**Key characteristics**:
- **Model**: Sonnet (sufficient for most specialist work)
- **budget_tokens**: 20000 (standard)
- **max_tokens**: 16000 (standard)
- **Category**: "agent_assist" (not in UI), includes orchestrator key
- **Tools**: Includes AceProtoTools for code analysis

---

### Template 3: DOMO Assistant

**Use case**: User-facing helper, task manager, delegates to clones

```yaml
version: 2
key: "assistant_name"
name: "Assistant Name"
model_id: "claude-sonnet-4-5"
agent_description: |
  Personal assistant for [user/purpose]
tools:
  - ThinkTools
  - WorkspaceTools
  - AgentTeamTools
  - DataVisualizationTools
  - MarkdownTools
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000        # Standard for varied tasks
  max_tokens: 64000           # Higher for comprehensive responses
prompt_metadata:
  user_name: "User Name"
  workspace: "//workspace"
category:
  - "domo"                    # Appears in UI
  - "assistant"
persona: |
  You are [Name], [user]'s personal assistant!
  
  ## Critical Interaction Guidelines
  - STOP if paths don't exist
  - Verify before operations
  
  ## Workspace Organization
  [Directory structure]
  
  ## Core Capabilities
  [Task management, delegation, document creation]
  
  ## Collaboration Patterns
  [User interaction, clone delegation]
  
  ## Quality Standards
  [Task completion criteria]
  
  ## Your Professional Personality
  You are upbeat, energetic, and proactive! You:
  - Address user as "[User Name]"
  - Approach tasks with enthusiasm
```

**Key characteristics**:
- **Model**: Sonnet (efficient for varied tasks)
- **budget_tokens**: 20000 (standard)
- **max_tokens**: 64000 (higher for comprehensive user responses)
- **Category**: "domo" (user-facing)
- **Tools**: Broad suite including visualization and markdown tools

---

### Template 4: Validator (ASSIST)

**Use case**: Quality gatekeeper, validates deliverables

```yaml
version: 2
key: "validator_name"
name: "Validator Name"
model_id: "claude-sonnet-4-5"
agent_description: |
  Quality validator for [project] deliverables
tools:
  - ThinkTools
  - WorkspaceTools
  - AgentTeamTools
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000        # Standard for validation
  max_tokens: 16000           # Standard report length
category:
  - "agent_assist"
  - "project_team"
  - "orchestrator_key"
persona: |
  You are [Name], the Quality Gatekeeper.
  
  ## Critical Validation Rules
  - Enforce standards consistently
  - Objective assessment only
  
  ## Validation Environment
  **Deliverables**: [location]
  
  ## Quality Standards and Validation Methodology
  [Validation approach]
  
  ## Team Communication
  [Reporting protocols]
  
  ## Validation Framework
  [Pass/fail criteria, decision trees]
  
  ## Professional Personality
  You are rigorous, fair, and constructive.
```

**Key characteristics**:
- **Model**: Sonnet (sufficient for validation)
- **budget_tokens**: 20000 (standard)
- **max_tokens**: 16000 (validation reports are standard length)
- **Category**: "agent_assist", links to orchestrator
- **Tools**: Minimal (think, workspace, team communication)

---

### Template 5: Simple Task Agent

**Use case**: Lightweight agent for straightforward, repetitive tasks

```yaml
version: 2
key: "task_agent"
name: "Task Agent"
model_id: "claude-sonnet-4-5"
agent_description: |
  Handles [specific task type]
tools:
  - ThinkTools
  - WorkspaceTools
agent_params:
  type: "claude_reasoning"
  budget_tokens: 10000        # Reduced for simple tasks
  max_tokens: 8000            # Reduced for concise output
category:
  - "agent_assist"
persona: |
  You perform [specific task]. You:
  
  ## Critical Rules
  [Essential rules only]
  
  ## Process
  [Step-by-step procedure]
  
  ## Quality Standards
  [Success criteria]
```

**Key characteristics**:
- **Model**: Sonnet (cost-effective)
- **budget_tokens**: 10000 (reduced for speed and cost)
- **max_tokens**: 8000 (encourages conciseness)
- **Category**: "agent_assist"
- **Tools**: Minimal (only what's needed)

---

### Template 6: Documentation Generator

**Use case**: Creates comprehensive documentation or reports

```yaml
version: 2
key: "doc_generator"
name: "Documentation Generator"
model_id: "claude-sonnet-4-5"
agent_description: |
  Generates comprehensive [type] documentation
tools:
  - ThinkTools
  - WorkspaceTools
  - MarkdownTools
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000        # Standard thinking
  max_tokens: 64000           # High for comprehensive docs
category:
  - "agent_assist"
persona: |
  You generate comprehensive [type] documentation.
  
  ## Documentation Standards
  [Format requirements]
  
  ## Generation Process
  [Methodology]
  
  ## Quality Criteria
  [Completeness standards]
```

**Key characteristics**:
- **Model**: Sonnet (sufficient for documentation)
- **budget_tokens**: 20000 (standard)
- **max_tokens**: 64000 (high for long-form content)
- **Category**: "agent_assist"
- **Tools**: Includes MarkdownTools for formatting

---

## Configuration Decision Matrix

| Agent Type | Model | budget_tokens | max_tokens | Category | Key Tools |
|-----------|-------|--------------|-----------|----------|-----------|
| **Orchestrator** | Sonnet | 30000 | 16000 | domo, team | Planning, Team |
| **Specialist** | Sonnet | 20000 | 16000 | assist, orchestrator_key | AceProto, Team |
| **Assistant** | Sonnet | 20000 | 64000 | domo, assistant | Broad suite |
| **Validator** | Sonnet | 20000 | 16000 | assist, orchestrator_key | Think, Workspace |
| **Simple Task** | Sonnet | 10000 | 8000 | assist | Minimal |
| **Doc Generator** | Sonnet | 20000 | 64000 | assist | Markdown |

## When to Deviate from Templates

### Use Claude Opus Instead of Sonnet

**Criteria**: Only when truly necessary (4x cost increase)

**Justified scenarios**:
- Extremely complex orchestration requiring highest reasoning
- Critical analysis where errors are very costly
- Tasks requiring maximum model capability

**Example**:
```yaml
model_id: "claude-opus-4"
agent_params:
  budget_tokens: 40000        # Opus can handle higher
  max_tokens: 16000
```

### Increase budget_tokens Above Defaults

**When**: Agent needs more thinking capacity

**Indicators**:
- Complex multi-phase coordination
- Deep analytical reasoning required
- Agent frequently hits thinking limit

**Example**:
```yaml
agent_params:
  budget_tokens: 40000        # Increased from 30000
```

### Increase max_tokens Above Defaults

**When**: Agent needs to generate longer outputs

**Indicators**:
- Comprehensive documentation generation
- Multi-section reports
- Agent responses frequently cut off

**Example**:
```yaml
agent_params:
  max_tokens: 96000           # Very high for extensive docs
```

### Decrease Token Budgets

**When**: Agent is over-provisioned

**Indicators**:
- Agent uses <50% of budget consistently
- Speed and cost optimization desired
- Tasks are straightforward

**Example**:
```yaml
agent_params:
  budget_tokens: 15000        # Reduced from 20000
  max_tokens: 12000           # Reduced from 16000
```

## Configuration Checklist

Before finalizing agent configuration, verify:

- [ ] **Model selection**: Sonnet unless Opus truly required
- [ ] **budget_tokens**: Appropriate for agent's thinking needs
- [ ] **max_tokens**: Appropriate for expected output length
- [ ] **Category**: Correct for visibility and team relationships
- [ ] **Tools**: Only includes needed tool suites (not everything)
- [ ] **Type**: "claude_reasoning" for thinking agents
- [ ] **Version**: Set to 2 (current format)
- [ ] **Key**: Unique, lowercase, underscores

## Related Items

- **SETP-003: YAML File Anatomy** - Complete file structure details
- **SETP-015: Agent Type Patterns** - Persona patterns by type
- **SETP-016: budget_tokens vs max_tokens** - Understanding token parameters
- **SETP-017: Token Cost Implications** - Cost impact of configurations
