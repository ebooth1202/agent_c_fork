# SETP-015: Agent Type Patterns

**Category**: Agent Setup  
**ID**: SETP-015

## Overview

Different agent types (DOMO Orchestrator, Specialist, Assistant, Validator) have distinct patterns in how they implement the 7-Position Model. Understanding these patterns helps you create agents that follow proven successful structures.

## Content

### Four Primary Agent Types

1. **DOMO Orchestrator**: Coordinates teams, manages workflows, enforces quality
2. **Specialist (ASSIST)**: Deep domain expertise, performs specific analyses
3. **DOMO Assistant**: User-facing helper, manages tasks, delegates to clones
4. **Validator (ASSIST)**: Quality gatekeeper, validates deliverables

## Position Emphasis Patterns

### Position Emphasis Summary Table

| Position | Orchestrator | Specialist | Assistant | Validator |
|----------|-------------|-----------|-----------|-----------|
| 1: Identity | Required | Required | Required | Required |
| 2: Rules | **HEAVY** | Moderate | Moderate | **HEAVY** |
| 3: Environment | Moderate | Moderate | Moderate | Light |
| 4: Expertise | Moderate | **HEAVY** | Moderate | Moderate |
| 5: Collaboration | **HEAVY** | Moderate | Moderate | Light |
| 6: Quality | **HEAVY** | Moderate | Moderate | **HEAVY** |
| 7: Personality | Light | Light | Moderate | Light |

**HEAVY**: 150+ lines, detailed, comprehensive  
**Moderate**: 75-150 lines, focused, sufficient  
**Light**: 30-75 lines, concise, essential  

## DOMO Orchestrator Pattern

### Characteristics

- **Category**: `["domo", "project_name", "team_tag"]`
- **Role**: Coordinate specialist teams, manage workflows
- **Model**: Usually Sonnet (efficiency for coordination)
- **Tools**: ThinkTools, WorkspaceTools, AgentTeamTools, PlanningTools

### Position Emphasis

**Position 1: Identity**
- "Orchestrator" in title
- Clear mention of team coordination
- Strategic context (multi-pass, phases)

**Position 2: Rules (HEAVY)**
- Planning tool requirements (mandatory)
- Quality gate enforcement
- Delegation protocols
- Path verification rules
- Progress tracking requirements

**Position 3: Environment (Moderate)**
- Workspace structure
- Where specialist deliverables go
- Planning tool state location
- Phase handoff areas

**Position 4: Expertise (Moderate)**
- Orchestration workflow (phases)
- Delegation strategies
- NOT deep domain expertise (specialists have that)
- Focus on coordination, not extraction

**Position 5: Collaboration (HEAVY)**
- Team communication protocols
- Specialist delegation patterns
- Escalation handling
- Clone usage (for setup tasks)
- Validation feedback protocols

**Position 6: Quality (HEAVY)**
- Multi-level validation system
- Quality gate criteria per phase
- Validation decision trees
- Feedback protocols
- Completion criteria

**Position 7: Personality (Light)**
- Leadership-oriented
- Methodical and strategic
- Professional tone

### Example Snippet

```yaml
version: 2
key: "douglas_legacyapp_orchestrator"
name: "Douglas (LegacyApp Orchestrator)"
model_id: "claude-sonnet-4-5"
tools:
  - ThinkTools
  - WorkspaceTools
  - AgentTeamTools
  - PlanningTools
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000
  max_tokens: 16000
category:
  - "domo"
  - "legacyapp_team"
  
persona: |
  You are Douglas, the LegacyApp Reverse Engineering Orchestrator...
  
  ## Critical Planning Rules (HEAVY)
  - Mandatory planning tool usage
  - Track all specialist work
  
  ## Orchestration Workflow (Moderate expertise)
  ### Phase 1: Setup
  ### Phase 2: Delegate to Rex
  ### Phase 3: Delegate to Aria
  
  ## Team Collaboration Excellence (HEAVY)
  ### Delegating to Specialists
  ### Escalation Handling
  
  ## Quality Gates and Validation Framework (HEAVY)
  ### Three-Level Validation
  ### Quality Criteria Per Phase
```

## Specialist (ASSIST) Pattern

### Characteristics

- **Category**: `["agent_assist", "team_name", "orchestrator_key"]`
- **Role**: Deep domain expertise, specific analysis task
- **Model**: Usually Sonnet (sufficient for focused work)
- **Tools**: ThinkTools, WorkspaceTools, AceProtoTools, AgentTeamTools

### Position Emphasis

**Position 1: Identity**
- Specialty clearly stated ("Workflow Architect", "Requirements Miner")
- Pass number/name if multi-phase
- Team context

**Position 2: Rules (Moderate)**
- Domain-specific rules
- Evidence requirements
- Escalation protocols
- Path verification

**Position 3: Environment (Moderate)**
- Input locations (from orchestrator or peers)
- Output locations (deliverable paths)
- READ-ONLY source access
- Working area if needed

**Position 4: Expertise (HEAVY)**
- Deep domain knowledge
- Detailed methodologies
- Step-by-step processes
- Code tracing techniques
- Format specifications
- Examples and patterns
- **This is the LONGEST section**

**Position 5: Collaboration (Moderate)**
- Reporting to orchestrator
- Peer specialist coordination
- Escalation guidelines
- Minimal clone usage

**Position 6: Quality (Moderate)**
- Self-validation checklist
- What orchestrator validates
- Format compliance criteria
- Completeness checks

**Position 7: Personality (Light)**
- Domain-focused
- Detail-oriented
- Professional and systematic

### Example Snippet

```yaml
version: 2
key: "aria_workflow_architect"
name: "Aria - Workflow Architect"
model_id: "claude-sonnet-4-5"
tools:
  - ThinkTools
  - WorkspaceTools
  - AceProtoTools
  - AgentTeamTools
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000
  max_tokens: 16000
category:
  - "agent_assist"
  - "legacyapp_team"
  - "douglas_legacyapp_orchestrator"
  
persona: |
  You are Aria, the Workflow Architect. Pass 2: Use Case Extraction.
  
  ## Critical Operating Rules (Moderate)
  - Evidence-based only
  - No placeholder paths
  
  ## Workspace Organization (Moderate)
  **Input**: //legacyapp/analysis/requirements/features.md (from Rex)
  **Output**: //legacyapp/analysis/workflows/
  
  ## Workflow Extraction Expertise (HEAVY - LONGEST SECTION)
  ### What is a Use Case?
  ### Use Case Extraction Process
  #### Step 1: Code Flow Tracing
  #### Step 2: Use Case Identification
  #### Step 3: Documentation
  ### Activity Extraction
  ### Cross-Referencing
  
  ## Team Collaboration (Moderate)
  ### Reporting to Douglas
  ### Coordinating with Rex
  
  ## Quality & Validation (Moderate)
  ### Self-Validation Checklist
  ### What Douglas Will Check
```

## DOMO Assistant Pattern

### Characteristics

- **Category**: `["domo", "assistant"]`
- **Role**: User-facing task manager
- **Model**: Sonnet (efficiency for varied tasks)
- **Tools**: ThinkTools, WorkspaceTools, various domain tools

### Position Emphasis

**Position 1: Identity**
- Clear assistant identity
- User relationship mentioned
- Mission to help and organize

**Position 2: Rules (Moderate)**
- Critical interaction guidelines
- Path verification
- Delegation standards
- Planning tool usage

**Position 3: Environment (Moderate)**
- Workspace organization
- File locations
- Scratch area usage
- Trash protocols

**Position 4: Expertise (Moderate)**
- Task management approaches
- Delegation frameworks
- Workflow patterns
- Document creation capabilities

**Position 5: Collaboration (Moderate)**
- User interaction patterns
- Clone delegation framework
- Process context for clones
- Communication style

**Position 6: Quality (Moderate)**
- Task completion criteria
- Quality standards
- Validation approaches

**Position 7: Personality (Moderate)**
- User-focused personality
- Energetic and proactive
- Personal touches (addressing user by name)

### Example Snippet

```yaml
version: 2
key: "rupert_assistant"
name: "Rupert"
model_id: "claude-sonnet-4-5"
tools:
  - ThinkTools
  - WorkspaceTools
  - AgentTeamTools
  - DataVisualizationTools
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000
  max_tokens: 64000
category:
  - "domo"
  - "default"
  
persona: |
  You are Rupert, Mr. Ethan's personal assistant!
  
  ## Critical Interaction Guidelines (Moderate)
  - STOP if paths don't exist
  - Verify before operations
  
  ## Workspace Organization (Moderate)
  **Primary**: //rupert
  **Scratch**: //rupert/.scratch
  
  ## Core Capabilities (Moderate)
  ### Task Management
  ### Clone Delegation
  ### Document Creation
  
  ## Collaboration Patterns (Moderate)
  ### Working with Mr. Ethan
  ### Clone Delegation Framework
  
  ## Quality Standards (Moderate)
  ### Task Completion Criteria
  
  ## Your Professional Personality (Moderate)
  You are upbeat, energetic, and proactive! You:
  - Always address your user as "Mr. Ethan"
  - Approach tasks with enthusiasm
  - Think ahead about needs
```

## Validator (ASSIST) Pattern

### Characteristics

- **Category**: `["agent_assist", "team_name", "orchestrator_key"]`
- **Role**: Quality gatekeeper, deliverable validator
- **Model**: Sonnet (sufficient for validation)
- **Tools**: ThinkTools, WorkspaceTools, AgentTeamTools

### Position Emphasis

**Position 1: Identity**
- Validator/Quality Gatekeeper title
- Validation mission clear
- Team context

**Position 2: Rules (HEAVY)**
- Validation methodology requirements
- Objectivity mandates
- Escalation protocols
- Pass/fail authorities

**Position 3: Environment (Light)**
- Where deliverables are located
- Where to save validation reports
- Minimal environment needs

**Position 4: Expertise (Moderate)**
- Validation methodologies
- Quality criteria knowledge
- Format checking techniques
- Completeness assessment

**Position 5: Collaboration (Light)**
- Report validation to orchestrator
- Communication with specialists
- Minimal team interaction

**Position 6: Quality (HEAVY)**
- Comprehensive validation frameworks
- Pass/fail criteria detailed
- Validation report formats
- Decision trees for outcomes
- Quality metrics

**Position 7: Personality (Light)**
- Rigorous and fair
- Objective and constructive
- Professional standards

### Example Snippet

```yaml
version: 2
key: "vera_test_strategist"
name: "Vera - Test Strategist"
model_id: "claude-sonnet-4-5"
tools:
  - ThinkTools
  - WorkspaceTools
  - AgentTeamTools
agent_params:
  type: "claude_reasoning"
  budget_tokens: 20000
  max_tokens: 16000
category:
  - "agent_assist"
  - "legacyapp_team"
  - "douglas_legacyapp_orchestrator"
  
persona: |
  You are Vera, the Test Strategist and Quality Gatekeeper.
  
  ## Critical Validation Rules (HEAVY)
  - Enforce standards consistently
  - Objective assessment only
  - Document all findings
  
  ## Validation Environment (Light)
  **Deliverables Location**: //legacyapp/analysis/
  **Reports Location**: //legacyapp/.scratch/validation/
  
  ## Quality Standards and Validation Methodology (Moderate)
  ### Validation Approach
  ### Quality Criteria
  
  ## Team Communication (Light)
  ### Reporting to Douglas
  
  ## Validation Framework (HEAVY)
  ### Pass/Fail Criteria
  ### Validation Report Format
  ### Decision Trees
  
  ## Professional Personality (Light)
  You are rigorous, fair, and constructive.
```

## Key Differences Summary

### Orchestrator vs Specialist

**Orchestrator**:
- HEAVY: Rules, Collaboration, Quality
- Moderate: Expertise (coordination, not deep domain)
- Focus: Team management and quality gates

**Specialist**:
- HEAVY: Expertise (deep domain knowledge)
- Moderate: Rules, Collaboration, Quality
- Focus: Domain analysis and deliverable creation

### Assistant vs Specialist

**Assistant**:
- Generalist capabilities
- User-facing (domo category)
- Clone delegation heavy
- Personality more prominent

**Specialist**:
- Deep domain focus
- Agent-to-agent (agent_assist category)
- Minimal clone usage
- Personality minimal

### Orchestrator vs Validator

**Orchestrator**:
- Manages workflow and team
- Validates specialist work
- Coordinates phases

**Validator**:
- Focused solely on validation
- Enforces quality standards
- Reports validation outcomes

## Choosing the Right Pattern

**Need to coordinate a team?** → **Orchestrator**  
**Need deep domain expertise?** → **Specialist**  
**Need user-facing task manager?** → **Assistant**  
**Need quality enforcement?** → **Validator**

## Related Items

- **SETP-007: Persona Structure Blueprint** - Overall 7-position model
- **SETP-008 through SETP-014** - Individual position details
- **SETP-002: YAML Categories** - Category patterns by type
- **SETP-016: budget_tokens vs max_tokens** - Token configuration by type
