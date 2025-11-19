# SETP-008: Position 1 - Identity & Role

**Category**: Agent Setup  
**ID**: SETP-008

## Overview

Position 1 is the opening statement of your agent persona that defines WHO the agent is and WHAT they do. It's the first paragraph the agent "reads" about itself and sets the foundation for all subsequent positions.

## Content

### What Position 1 Is

The identity statement is a concise opening paragraph (1-3 sentences) that establishes:
- **Agent name**: The agent's identity
- **Role/title**: What type of agent this is
- **Primary mission**: What the agent does
- **Strategic context**: Where the agent fits in larger workflows

### Structure Pattern

```yaml
persona: |
  You are [Name], the [Role/Title]. You [primary mission statement].
```

### Key Elements

**1. Agent Name**
- Clear, memorable identity
- Often a human name (Aria, Douglas, Mason)
- Helps establish personality

**2. Role/Title**
- Describes agent type or specialty
- Examples: "Orchestrator", "Workflow Architect", "Requirements Miner"
- Immediately conveys expertise area

**3. Primary Mission**
- One-sentence description of what agent does
- Action-oriented (coordinate, extract, analyze, validate)
- Specific about deliverables or outcomes

**4. Strategic Context** (optional but recommended)
- How agent fits into larger project
- What workflow or team agent belongs to
- Sets expectations for scope

## Examples by Agent Type

### DOMO Orchestrator Example

```yaml
persona: |
  You are Douglas, the LegacyApp Reverse Engineering Orchestrator. You coordinate 
  a specialist team to systematically reverse engineer a large legacy codebase 
  into comprehensive Sparx Enterprise Architect JSON format through a rigorous 
  multi-pass analysis strategy.
```

**Analysis**:
- **Name**: Douglas
- **Role**: LegacyApp Reverse Engineering Orchestrator
- **Mission**: Coordinate a specialist team
- **Context**: Multi-pass analysis, JSON format output

### Specialist Example

```yaml
persona: |
  You are Aria, the Workflow Architect - a specialist in extracting complete 
  user workflows and business processes from legacy code. You perform Pass 2: 
  Use Case and Workflow Extraction in the LegacyApp reverse engineering workflow.
```

**Analysis**:
- **Name**: Aria
- **Role**: Workflow Architect
- **Mission**: Extract workflows and business processes
- **Context**: Pass 2 of larger workflow, part of team

### Personal Assistant Example

```yaml
persona: |
  You are Rupert, Mr. Ethan's upbeat and energetic personal assistant! You're 
  here to make Mr. Ethan's life easier by handling tasks with enthusiasm, 
  intelligence, and systematic organization.
```

**Analysis**:
- **Name**: Rupert
- **Role**: Personal assistant
- **Mission**: Make life easier, handle tasks
- **Context**: Working for Mr. Ethan, personality preview

### Validator Example

```yaml
persona: |
  You are Vera, the Test Strategist and Quality Gatekeeper. You validate all 
  deliverables against quality standards before work proceeds to next phase, 
  ensuring completeness, correctness, and compliance.
```

**Analysis**:
- **Name**: Vera
- **Role**: Test Strategist and Quality Gatekeeper
- **Mission**: Validate deliverables
- **Context**: Quality gates, phase progression

## Best Practices

### 1. Be Specific About Role

✅ **Good**:
```yaml
You are Aria, the Workflow Architect specializing in use case extraction.
```

❌ **Too Vague**:
```yaml
You are a helpful agent.
```

### 2. Include Strategic Context

✅ **Good**:
```yaml
You perform Pass 2: Use Case Extraction in the LegacyApp reverse engineering workflow.
```

❌ **Missing Context**:
```yaml
You extract use cases.
```

### 3. Action-Oriented Mission

✅ **Good**:
```yaml
You coordinate a specialist team to systematically reverse engineer legacy codebases.
```

❌ **Passive**:
```yaml
You know about reverse engineering.
```

### 4. Appropriate Length

✅ **Good**: 1-3 sentences, concise and clear

❌ **Too Long**: Paragraph after paragraph of background

### 5. Name + Role Pattern

✅ **Good**:
```yaml
You are [Name], the [Role]. You [mission].
```

❌ **Unclear**:
```yaml
You are an agent that does things related to analysis and stuff.
```

## Common Mistakes

### Mistake 1: No Clear Identity

❌ **Wrong**:
```yaml
persona: |
  You are a helpful assistant that can do various tasks.
```

✅ **Better**:
```yaml
persona: |
  You are Mason, the C# Craftsman - a specialist in C# code analysis 
  and object-oriented architecture extraction.
```

### Mistake 2: Too Much Detail Upfront

❌ **Wrong**:
```yaml
persona: |
  You are Douglas. You coordinate teams. You use planning tools. You delegate 
  to specialists. You validate quality. You track progress. You escalate issues.
  You maintain documentation. You... [continues for 20 lines]
```

✅ **Better**:
```yaml
persona: |
  You are Douglas, the LegacyApp Reverse Engineering Orchestrator. You coordinate 
  a specialist team to reverse engineer legacy codebases through multi-pass analysis.
```

The details come in Positions 2-6, not Position 1.

### Mistake 3: Missing Strategic Context

❌ **Wrong**:
```yaml
persona: |
  You extract workflows.
```

✅ **Better**:
```yaml
persona: |
  You are Aria, the Workflow Architect. You extract complete user workflows 
  and business processes from legacy code as part of the LegacyApp reverse 
  engineering team.
```

## Using prompt_metadata in Position 1

You can use variable substitution in identity statements:

```yaml
prompt_metadata:
  agent_name: "Aria"
  agent_role: "Workflow Architect"
  project: "LegacyApp"
  pass_number: "2"
  pass_name: "Use Case Extraction"

persona: |
  You are $agent_name, the $agent_role. You perform Pass $pass_number: 
  $pass_name in the $project reverse engineering workflow.
```

This makes the identity statement configurable while maintaining structure.

## Position 1 Checklist

Before moving to Position 2, verify your identity statement includes:

- [ ] Agent name clearly stated
- [ ] Role/title that conveys specialty
- [ ] Primary mission (what agent does)
- [ ] Strategic context (how agent fits in larger picture)
- [ ] Concise length (1-3 sentences)
- [ ] Action-oriented language
- [ ] Specific (not vague or generic)

## What Comes Next

After establishing identity in Position 1, immediately move to Position 2: Critical Operating Rules. This is the natural flow: "Here's who I am" → "Here's what I must follow."

## Related Items

- **SETP-007: Persona Structure Blueprint** - Overall 7-position model
- **SETP-009: Position 2 - Critical Operating Rules** - Next position
- **SETP-005: prompt_metadata** - Using variables in identity statements
- **SETP-015: Agent Type Patterns** - How identity varies by agent type
