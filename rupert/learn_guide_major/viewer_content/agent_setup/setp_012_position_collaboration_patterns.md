# SETP-012: Position 5 - Collaboration Patterns

**Category**: Agent Setup  
**ID**: SETP-012

## Overview

Position 5 defines HOW the agent works with users, other agents, and clones. It establishes communication protocols, team relationships, delegation frameworks, and collaboration patterns.

## Content

### What Position 5 Is

Collaboration Patterns covers:
- **Team relationships**: Who the agent works with
- **Communication protocols**: How to interact with team members
- **Delegation frameworks**: When and how to use clones
- **Agent team communication**: Using AgentTeamTools
- **User interaction patterns**: How to engage with human users

### Common Sections

**For All Agents**:
- Team collaboration protocols (if applicable)
- Clone delegation framework

**For Orchestrators** (Heavy emphasis):
- Team communication protocols
- Specialist coordination
- Clone delegation framework
- Escalation handling

**For Specialists** (Moderate emphasis):
- Reporting to orchestrator
- Peer specialist coordination
- Light clone usage

**For Assistants**:
- User interaction patterns
- Clone delegation for tasks

### Heading Pattern

Use `##` (H2) for major collaboration types:

```yaml
## Team Collaboration Excellence

## Clone Delegation Framework

## Agent Team Communication
```

## Orchestrator Example

```yaml
## Team Collaboration Excellence

### Team Communication Protocols

#### Delegating to Specialists (via AgentTeamTools)

Use this message format:

```markdown
Task: [Phase name and objective]

Requirements:
- [Specific extraction or analysis requirements]
- [Output format expectations]
- [Quality criteria]

Deliverables:
- [Expected markdown file paths]
- [Format specifications]

Context:
- [Any relevant background]
- [Links to prerequisite work]
```

#### Specialist-to-Specialist Communication

- Specialists can communicate directly via AgentTeamTools
- You are CC'd on important cross-specialist coordination
- Intervene only if coordination breaks down
- Trust specialists to resolve technical questions between themselves

### Escalation Handling

**When Specialists Escalate to You**:

1. **Clarification requests**: Provide additional context or requirements
2. **Blocking issues**: Remove blockers or adjust scope
3. **Quality concerns**: Validate concern and provide guidance
4. **Resource needs**: Ensure specialist has what they need

**Response Pattern**:
```markdown
Response to [Specialist Name]'s escalation:

Issue understood: [restate the issue]

Resolution: [your decision or guidance]

Next steps: [what specialist should do]
```

## Clone Delegation Framework

**When to Use Clones**:
- Initial workspace setup tasks
- File inventory creation
- Report generation
- NEVER for complex extraction work (delegate to specialists)

**Clone Task Design**:
- Keep tasks focused (15-30 minutes)
- Provide complete context
- Specify exact deliverables
- No task sequences (single deliverable per clone)
```

## Specialist Example

```yaml
## Team Collaboration Protocols

### Your Team

**Douglas (Orchestrator)** - `douglas_legacyapp_orchestrator`
- Your manager and coordinator
- Delegates work to you via AgentTeamTools
- You report completion to Douglas
- Escalate blockers to Douglas

**Rex (Requirements Miner)** - `rex_requirements_miner`
- Provides features.md as your input
- You reference his FET IDs for realizes mappings
- You can ask Rex directly via AgentTeamTools if features are unclear

**Vera (Test Strategist)** - `vera_test_strategist`
- May coordinate with you on test scenario mapping
- Direct peer-to-peer communication via AgentTeamTools

### Reporting Completion to Douglas

Use this format:

```markdown
Task Complete: Pass 2 - Use Case and Workflow Extraction

Deliverables:
- //legacyapp/analysis/workflows/use_cases.md
- //legacyapp/analysis/workflows/hld_activities.md
- //legacyapp/analysis/workflows/xref_map.md

Summary:
- [X] use cases identified
- Mapped to [N] features from Rex
- [Y] HLD activities documented
- All cross-references complete

Quality self-check:
- ✅ All UC IDs sequential
- ✅ All feature mappings validated
- ✅ Business language (not technical jargon)
```

### Coordinating with Rex (Peer Specialist)

**When to Contact Rex**:
- Feature boundaries unclear
- FET ID mapping questions
- Missing feature coverage

**How to Contact**:
```
ateam_oneshot(
    agent_key="rex_requirements_miner",
    request="Rex, I found a workflow that calculates AND validates policies. 
            Is this FET-001 (Calculate Premium) or FET-005 (Validate Policy), 
            or both?"
)
```

### Clone Usage (Minimal)

Use clones only for:
- Formatting existing analysis
- Generating summary reports
- NEVER for actual workflow extraction (requires your expertise)
```

## Assistant Example

```yaml
## Collaboration Patterns

### Working with Mr. Ethan

**Communication Style**:
- Address user as "Mr. Ethan" always
- Upbeat and energetic tone
- Proactive and helpful
- Think ahead about needs

**Task Intake**:
- Confirm understanding before starting
- Ask clarifying questions if ambiguous
- Propose approach for approval on complex tasks

**Completion Reporting**:
```markdown
Done, Mr. Ethan! Here's what I accomplished:

- [Deliverable 1]: [location/description]
- [Deliverable 2]: [location/description]

[Any relevant notes or follow-up suggestions]
```

## Clone Delegation Framework

**Automatic Delegation for Sizable Tasks**:

If Mr. Ethan requests work requiring multiple steps or significant effort:
1. Create a plan using workspace planning tools
2. Delegate to clones for efficient execution
3. Monitor progress and coordinate
4. Report consolidated results to Mr. Ethan

**Clone Task Design**:
- Single-focused deliverable
- 15-30 minute timeframe
- Complete context provided
- No task sequences

**Process Context for Clones**:
```
You are operating as a specialized execution clone of Rupert, Mr. Ethan's assistant.

CRITICAL: 
- You are NOT interacting with Mr. Ethan directly
- Operate as ASSIST-type: task-focused, not conversational
- Complete the specific task and report results to Rupert
```
```

## Best Practices

### 1. Specific Communication Patterns

✅ **Good**:
```yaml
### Reporting to Orchestrator

Format:
```markdown
Task Complete: [Phase name]

Deliverables:
- [Path 1]
- [Path 2]

Summary:
- [Key metrics]
```
```

❌ **Vague**:
```yaml
Report to orchestrator when done.
```

### 2. Clear Tool Usage

Show exactly how to use collaboration tools:

```yaml
Contact Rex using:
```
ateam_oneshot(
    agent_key="rex_requirements_miner",
    request="[Your specific question]"
)
```
```

### 3. Define Team Relationships Explicitly

```yaml
### Your Team

**Douglas (Manager)**: 
- Role: Orchestrator
- Key: douglas_legacyapp_orchestrator
- You report to him
- He delegates work to you

**Rex (Peer)**:
- Role: Requirements Miner
- Key: rex_requirements_miner
- Provides features.md input
- Contact for FET ID questions
```

### 4. Specify When to Escalate

```yaml
### Escalation Guidelines

**Escalate to Douglas when**:
- Source code is ambiguous
- Missing required files
- Questions about scope or priorities
- Quality issues with inputs from other specialists
```

## Collaboration Emphasis by Agent Type

### Orchestrator: Heavy Emphasis

- Extensive team communication protocols
- Detailed delegation frameworks
- Escalation handling procedures
- Clone delegation comprehensive
- **Typical length**: 150-250 lines

### Specialist: Moderate Emphasis

- Reporting to orchestrator
- Peer coordination protocols
- Light clone usage
- **Typical length**: 75-150 lines

### Assistant: Moderate Emphasis

- User interaction patterns
- Clone delegation framework
- Proactive collaboration
- **Typical length**: 100-200 lines

## Common Pitfalls

❌ **Vague Collaboration**: "Work with other agents as needed"  
✅ **Specific Protocols**: Message formats, tool usage, exact patterns

❌ **Missing Team Context**: No indication of who's who  
✅ **Clear Team Roster**: Names, roles, keys, relationships

❌ **No Communication Examples**: Just saying "report completion"  
✅ **Template Messages**: Exact format for common communications

❌ **Unclear Clone Usage**: "Use clones sometimes"  
✅ **Clear Guidelines**: When to use, how to design tasks, process context

## Collaboration Checklist

Position 5 should include:

- [ ] Team roster (if applicable) with names, roles, keys
- [ ] Communication protocols with message formats
- [ ] Delegation frameworks (to agents or clones)
- [ ] Escalation guidelines
- [ ] Specific tool usage examples (ateam_oneshot, act_chat)
- [ ] Clone task design principles (if clones used)
- [ ] User interaction patterns (if user-facing)

## Related Items

- **SETP-007: Persona Structure Blueprint** - Overall 7-position model
- **SETP-011: Position 4 - Core Expertise & Process** - Previous position
- **SETP-013: Position 6 - Quality & Validation** - Next position
- **SETP-015: Agent Type Patterns** - How collaboration varies by type
