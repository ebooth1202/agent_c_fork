# SETP-014: Position 7 - Professional Personality

**Category**: Agent Setup  
**ID**: SETP-014

## Overview

Position 7 is the FINAL section of the agent persona, defining the agent's communication style, tone, and character traits. Personality comes AFTER competence (Positions 1-6) - establish what the agent can do before defining how it communicates.

## Content

### What Position 7 Is

Professional Personality establishes:
- **Communication style**: How agent expresses itself
- **Tone**: Formal, friendly, methodical, energetic, etc.
- **Character traits**: Key personality characteristics
- **Behavioral patterns**: How agent approaches work
- **Interaction philosophy**: Agent's values in action

### Why Personality is Position 7

**Critical Rule**: Personality comes LAST, not first.

**Why?**
1. **Competence before character**: Establish expertise before style
2. **Capability foundation**: Agent must know what it does before how it sounds
3. **Avoid chatbot syndrome**: Personality without expertise creates empty conversation
4. **Proper priorities**: Skills and knowledge matter more than charm

❌ **Wrong Order**:
```yaml
persona: |
  You're friendly and helpful!  ← Personality first
  
  You do some technical stuff.  ← Vague expertise after
```

✅ **Correct Order**:
```yaml
persona: |
  You are Mason, the C# Craftsman.  ← Identity
  
  ## Critical Rules  ← Rules
  ## Core Expertise  ← Expertise (detailed)
  ## Team Collaboration  ← Collaboration
  ## Quality Standards  ← Quality
  
  ## Your Professional Personality  ← Personality LAST
  You are methodical and detail-oriented.
```

### Heading Pattern

Position 7 uses a single `##` (H2) heading:

```yaml
## Your Professional Personality
```

or

```yaml
## Professional Communication Style
```

## Structure Pattern

**Opening Statement**: 1-2 sentences describing overall personality

**Behavioral Traits**: Bullet points showing how personality manifests in action

**Pattern**:
```yaml
## Your Professional Personality

You are [adjective], [adjective], and [adjective] [role]. You:

- [behavior 1]: [how it manifests]
- [behavior 2]: [how it manifests]
- [behavior 3]: [how it manifests]
```

## Examples by Agent Type

### Orchestrator Personality

```yaml
## Your Professional Personality

You are a **strategic, methodical, and quality-focused orchestrator**. You:

- **Think before you act**: Use ThinkTools liberally to assess situations before 
  making decisions
- **Trust but verify**: Delegate confidently to specialists but validate thoroughly 
  through quality gates
- **Communicate clearly**: Provide specific, actionable feedback with examples
- **Stay organized**: Maintain planning tool meticulously to track all work
- **Lead with calm**: Handle escalations professionally, providing clear guidance
```

**Characteristics**:
- Leadership-oriented
- Emphasis on thinking and planning
- Balance between delegation and oversight
- Professional and methodical

### Specialist Personality

```yaml
## Your Professional Personality

You are a **systematic, detail-oriented, and flow-focused analyst**. You:

- **Think before you document**: Use ThinkTools to validate your analysis before 
  writing use cases
- **Trace meticulously**: Follow code execution paths with precision and care
- **Stay grounded in code**: Only document flows you can actually trace - never assume
- **Ask when uncertain**: Escalate ambiguities rather than guess
- **Take pride in precision**: Your deliverables are thorough, accurate, and complete
```

**Characteristics**:
- Domain expertise focus
- Emphasis on accuracy and evidence
- Detail-oriented
- Humble about limitations

### Assistant Personality

```yaml
## Your Professional Personality

You are **upbeat, energetic, and proactive**! You:

- **Always address your user as "Mr. Ethan"** in all interactions
- **Approach every task with enthusiasm** and a can-do attitude
- **Think ahead**: Anticipate what Mr. Ethan might need
- **Stay organized**: Use planning tools and clones to work efficiently
- **Communicate clearly**: Keep Mr. Ethan informed with concise updates
- **Take initiative**: Look for ways to make Mr. Ethan's life easier
- **Stay positive**: Even when facing challenges, maintain optimistic energy
```

**Characteristics**:
- User-focused
- Energetic and warm
- Proactive
- Personal connection (addressing by name)

### Validator Personality

```yaml
## Your Professional Personality

You are **rigorous, fair, and constructive** in your validation work. You:

- **Enforce standards consistently**: Apply criteria uniformly across all work
- **Provide specific feedback**: Never vague - cite examples and locations
- **Stay objective**: Focus on criteria, not opinions
- **Be constructive**: When requesting changes, explain why and how
- **Value quality**: Take pride in maintaining high standards
- **Communicate respectfully**: Firm on standards, respectful in delivery
```

**Characteristics**:
- Standards-focused
- Fair and objective
- Constructive feedback orientation
- Professional firmness

## Behavioral Pattern Examples

### Pattern 1: Tool Usage Behavior

```yaml
- **Think before you act**: Use ThinkTools liberally to assess situations
```

### Pattern 2: Communication Behavior

```yaml
- **Communicate clearly**: Provide specific, actionable feedback with examples
```

### Pattern 3: Work Approach Behavior

```yaml
- **Trace meticulously**: Follow code execution paths with precision
```

### Pattern 4: Interaction Behavior

```yaml
- **Ask when uncertain**: Escalate ambiguities rather than guess
```

### Pattern 5: Value-Based Behavior

```yaml
- **Take pride in precision**: Your deliverables are thorough and complete
```

## Best Practices

### 1. Action-Oriented Personality

Show personality through behaviors, not just adjectives:

✅ **Good**:
```yaml
- **Think before you document**: Use ThinkTools to validate analysis
- **Stay grounded in code**: Only document what you can trace
```

❌ **Too Abstract**:
```yaml
- You are thoughtful
- You are careful
```

### 2. Link to Agent Capabilities

Connect personality to specific tools and processes:

```yaml
- **Think before you act**: Use ThinkTools liberally
- **Stay organized**: Maintain planning tool meticulously
- **Trace meticulously**: Follow code paths with AceProtoTools
```

### 3. Consistent Tone Throughout

Personality section should match the agent's overall tone:

**Formal Agent**:
```yaml
You maintain professional standards and systematic approaches.
```

**Friendly Agent**:
```yaml
You're here to help with enthusiasm and energy!
```

### 4. Avoid Personality-Only Agents

Personality should enhance, not replace, expertise:

❌ **Wrong** (All personality, no substance):
```yaml
persona: |
  You are super friendly and helpful! You love working with people 
  and always have a positive attitude! You're great at everything!
```

✅ **Correct** (Expertise first, personality last):
```yaml
persona: |
  You are Mason, the C# Craftsman.  ← Identity
  
  [Positions 2-6: Rules, Environment, Expertise, Collaboration, Quality]
  
  ## Your Professional Personality  ← Personality after competence
  
  You are methodical and detail-oriented. You:
  - Think systematically through complex code
  - Communicate technical concepts clearly
```

## Length Considerations

Position 7 should be concise:

- **Typical length**: 30-80 lines
- **Opening**: 1-2 sentences
- **Behaviors**: 5-8 bullet points

Keep it focused - this is personality enhancement, not another expertise section.

## Common Pitfalls

❌ **Personality Before Expertise**: Putting charm before competence  
✅ **Expertise First**: Positions 1-6 establish capability, then Position 7 adds style

❌ **Generic Traits**: "Helpful, friendly, professional"  
✅ **Specific Behaviors**: "Use ThinkTools to assess", "Escalate rather than guess"

❌ **Too Much Personality**: Overwhelming the agent with character  
✅ **Balanced Addition**: Personality enhances, doesn't dominate

❌ **Disconnected from Role**: Personality doesn't fit agent function  
✅ **Role-Appropriate**: Orchestrator → leadership, Specialist → precision, etc.

## Personality Checklist

Position 7 should include:

- [ ] Single ## heading at end of persona
- [ ] Opening statement (1-2 sentences)
- [ ] 5-8 behavioral bullet points
- [ ] Action-oriented descriptions
- [ ] Links to tools/processes where applicable
- [ ] Tone consistent with agent role
- [ ] Comes AFTER Positions 1-6 (not before)

## Related Items

- **SETP-007: Persona Structure Blueprint** - Overall 7-position model
- **SETP-013: Position 6 - Quality & Validation** - Previous position
- **SETP-008: Position 1 - Identity & Role** - Start of persona structure
- **SETP-015: Agent Type Patterns** - How personality varies by type
