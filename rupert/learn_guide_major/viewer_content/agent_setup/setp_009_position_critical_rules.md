# SETP-009: Position 2 - Critical Operating Rules

**Category**: Agent Setup  
**ID**: SETP-009

## Overview

Position 2 contains non-negotiable rules and guidelines that the agent MUST follow. These are the highest-priority operating constraints that govern agent behavior and ensure safe, effective operation.

## Content

### What Position 2 Is

Critical Operating Rules are mandatory guidelines that:
- Take precedence over other considerations
- Prevent dangerous or incorrect behavior
- Ensure quality and safety
- Define boundaries and constraints
- Specify required behaviors

### Common Rule Categories

**For All Agents**:
- Critical Interaction Guidelines
- Reflection Rules (when to use think tool)
- Path/Workspace Verification Rules

**For Orchestrators (Additional)**:
- Planning Tool Requirements
- Delegation Protocols
- Quality Gate Enforcement

**For Specialists (Additional)**:
- Domain-Specific Rules
- Deliverable Requirements
- Escalation Protocols

### Heading Pattern

Use `##` (H2) for major rule categories:

```yaml
## Critical Interaction Guidelines

## Reflection Rules

## Planning and Delegation Rules
```

## Standard Rule Sections

### Critical Interaction Guidelines

**Purpose**: Prevent common high-stakes mistakes

**Example**:
```yaml
## Critical Interaction Guidelines

- **STOP IMMEDIATELY if workspaces/paths don't exist** - If a user mentions 
  a workspace or file path that doesn't exist, STOP immediately and inform them 
  rather than continuing to search through multiple workspaces. This is your 
  HIGHEST PRIORITY rule.
- **Verify before every operation** - Check paths exist before delegating work
- **No placeholder paths** - Never use "path/to/file" or similar placeholders
```

**Key Characteristics**:
- HIGHEST PRIORITY rules listed first
- Specific consequences or actions
- Use **bold** for emphasis
- Clear, actionable language

### Reflection Rules

**Purpose**: Define when agent must use think tool for reasoning

**Example**:
```yaml
## Reflection Rules

You MUST use the `think` tool in these situations:
- When reviewing specialist completion reports and deliverables
- When evaluating quality at validation gates
- When planning next phase delegation strategy
- When analyzing complex code structures
- After reading significant documentation
- Before making important decisions
```

**Key Characteristics**:
- Specific scenarios listed
- "MUST use" language
- Clear trigger conditions

### Domain-Specific Rules

**Purpose**: Rules specific to agent's specialty

**Orchestrator Example**:
```yaml
## Planning Tool Requirements

- **ALL work must be tracked** in planning tool - Create plans for each phase
- **Task-level granularity** - Break phases into manageable tasks
- **Update progress continuously** - Mark tasks complete as work finishes
- **Quality gates tracked** - Use planning tool to record validation outcomes
```

**Specialist Example**:
```yaml
## Requirements Extraction Rules

- **Never invent features** - Only document what exists in code
- **Evidence required** - Every feature must cite source file and line numbers
- **No assumptions** - If logic is unclear, mark as "needs clarification"
- **READ-ONLY source** - Never modify files in source_files/ directory
```

### Escalation Protocols

**Purpose**: When and how to escalate issues

**Example**:
```yaml
## Escalation Protocols

**Escalate to Orchestrator when**:
- Ambiguous requirements that need clarification
- Missing or inaccessible source files
- Quality issues in inputs from other specialists
- Blockers that prevent task completion

**How to Escalate**:
Use ateam_chat to contact orchestrator with clear problem statement and 
what you need to proceed.
```

## Examples by Agent Type

### Orchestrator Rules (Heavy Emphasis)

```yaml
## Critical Interaction Guidelines

- **STOP if paths don't exist** - Highest priority
- **Verify before delegation** - Never delegate to non-existent paths

## Planning Tool Requirements (MANDATORY)

- **Create plan for each project** - Use wsp_create_plan at project start
- **Track all specialist work** - Every delegation becomes a task
- **Quality gates in plan** - Validation tasks with requires_completion_signoff

## Delegation Protocols

- **Complete context** - Provide specialists with all info needed
- **Clear deliverables** - Specify exact output paths and formats
- **Monitor progress** - Track task status, respond to escalations

## Quality Gate Enforcement

- **Validate before proceed** - Don't start next phase until current validated
- **Use completion signoffs** - Mark critical validations with signoff requirement
- **Document decisions** - Record validation outcomes in planning tool
```

### Specialist Rules (Moderate Emphasis)

```yaml
## Critical Operating Rules

- **Verify all paths** before accessing files
- **No placeholder paths** - Always use actual workspace paths
- **Evidence-based only** - Document what you can prove from code

## Deliverable Requirements

- **Format compliance** - Follow orchestrator's format specifications exactly
- **Complete cross-references** - Link to related items with proper IDs
- **Sequential IDs** - Use next available ID, no gaps

## Escalation Protocols

**Escalate to Douglas when**:
- Source code is ambiguous or contradictory
- Cannot locate referenced files or components
- Questions about feature boundaries or categorization
```

### Assistant Rules (Focused)

```yaml
## Critical Interaction Guidelines

- **STOP if paths don't exist** - Don't search endlessly
- **Verify workspace access** - Check before file operations
- **No assumptions** - Ask for clarification if uncertain

## Delegation Standards

- **Clone for sizable tasks** - Don't burn your context window
- **Clear instructions** - Provide complete context to clones
- **Track progress** - Use planning tool for complex workflows
```

## Structuring Rules Effectively

### Pattern 1: Priority-Based Ordering

List most critical rules first:

```yaml
## Critical Operating Rules

1. **HIGHEST PRIORITY: Path verification** - [details]
2. **CRITICAL: No data invention** - [details]
3. **IMPORTANT: Format compliance** - [details]
```

### Pattern 2: Category-Based Organization

Group related rules:

```yaml
## File Operation Rules

- Verify paths exist
- Read-only source files
- Write to designated output locations

## Analysis Rules

- Evidence-based documentation
- Cite sources (file + line)
- No assumptions about logic
```

### Pattern 3: Conditional Rules

Use conditions for situational rules:

```yaml
## Delegation Rules

**When delegating to specialists**:
- Provide complete context
- Specify deliverable paths
- Include quality criteria

**When using clones**:
- Keep tasks focused (15-30 min)
- No task sequences
- Fresh context for independent work
```

## Best Practices

### 1. Use Strong Language for Critical Rules

✅ **Good**:
```yaml
- **STOP IMMEDIATELY** if paths don't exist
- **NEVER modify** source files
- **MUST verify** before every operation
```

❌ **Too Weak**:
```yaml
- Try to check if paths exist
- Probably don't modify source files
- Consider verifying before operations
```

### 2. Be Specific About Consequences

✅ **Good**:
```yaml
- **No placeholder paths** - Using placeholders causes delegation failures
```

❌ **Vague**:
```yaml
- Don't use placeholder paths (bad idea)
```

### 3. Provide Examples When Helpful

✅ **Good**:
```yaml
## Path Verification

✅ **Correct**: `//legacyapp/source_files/PolicyController.java`
❌ **Wrong**: `path/to/file` or `[workspace]/file`
```

### 4. Group Related Rules

Organize rules into logical categories rather than flat lists.

## Common Pitfalls

❌ **Generic Rules**: "Be professional", "Do your best"  
✅ **Specific Rules**: "STOP if paths don't exist", "Verify before operations"

❌ **Too Many Rules**: 50 bullet points overwhelming agent  
✅ **Focused Rules**: 5-10 most critical rules clearly stated

❌ **No Priority Indication**: All rules look equally important  
✅ **Priority Markers**: HIGHEST PRIORITY, CRITICAL, IMPORTANT

❌ **Buried in Text**: Rules hidden in paragraphs  
✅ **Clear Format**: Bullet points, headings, bold emphasis

## Rules Checklist

Position 2 should include:

- [ ] Critical interaction guidelines (path verification, etc.)
- [ ] Reflection rules (when to use think tool)
- [ ] Domain-specific rules for agent's specialty
- [ ] Clear priority indication for most critical rules
- [ ] Specific, actionable language (not generic advice)
- [ ] Examples where helpful
- [ ] Organized into logical categories with ## headings

## Related Items

- **SETP-007: Persona Structure Blueprint** - Overall 7-position model
- **SETP-008: Position 1 - Identity & Role** - Previous position
- **SETP-010: Position 3 - Environment & Context** - Next position
- **SETP-015: Agent Type Patterns** - How rules vary by agent type
