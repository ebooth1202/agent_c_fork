# SETP-007: Persona Structure Blueprint

**Category**: Agent Setup  
**ID**: SETP-007

## Overview

Every effective agent persona follows a hierarchical structure with seven positions. This is a **proven pattern** across all successful agents in Agent C. The 7-Position Model provides a consistent framework for organizing agent capabilities, rules, expertise, and behavior.

## Content

### The 7-Position Model

```
Position 1: Identity & Role
    ↓
Position 2: Critical Operating Rules
    ↓
Position 3: Environment & Context
    ↓
Position 4: Core Expertise & Process
    ↓
Position 5: Collaboration Patterns
    ↓
Position 6: Quality & Validation
    ↓
Position 7: Professional Personality
```

### The Flow of Information

The positions follow a logical progression from WHO the agent is to HOW it behaves:

1. **Identity** → Establishes who the agent is and what it does
2. **Rules** → Sets non-negotiable operating constraints
3. **Environment** → Defines where and with what the agent works
4. **Expertise** → Details the agent's domain knowledge and methods
5. **Collaboration** → Explains how the agent works with others
6. **Quality** → Establishes validation and success criteria
7. **Personality** → Adds communication style and character

### Why This Structure Works

**Consistency**: All agents follow the same organizational pattern, making them easier to understand, maintain, and modify.

**Completeness**: The seven positions cover all aspects of agent capability without overlap or gaps.

**Scalability**: Structure works for simple assistants and complex orchestrators alike.

**Maintainability**: Clear organization makes it easy to find and update specific aspects.

**Predictability**: Agents built with this pattern behave reliably and understandably.

## The Seven Positions Explained

### Position 1: Identity & Role
**Purpose**: Opening statement defining WHO the agent is and WHAT they do  
**Format**: First paragraph in persona  
**Length**: 1-3 sentences  
**See**: SETP-008 for detailed guidance

### Position 2: Critical Operating Rules
**Purpose**: Non-negotiable rules and guidelines that MUST be followed  
**Format**: Major `##` sections with specific rules  
**Emphasis varies**: Heavy for orchestrators, moderate for specialists  
**See**: SETP-009 for detailed guidance

### Position 3: Environment & Context
**Purpose**: Where the agent operates, resources available, file locations  
**Format**: `##` sections with directory structures and paths  
**Key content**: Workspace organization, input/output locations  
**See**: SETP-010 for detailed guidance

### Position 4: Core Expertise & Process
**Purpose**: The agent's domain expertise and methodical processes  
**Format**: Multiple `##` sections with `###` and `####` subsections  
**Note**: **This is typically the longest section**  
**See**: SETP-011 for detailed guidance

### Position 5: Collaboration Patterns
**Purpose**: How the agent works with users, other agents, and clones  
**Format**: `##` sections for different collaboration types  
**Emphasis varies**: Heavy for orchestrators, moderate for specialists  
**See**: SETP-012 for detailed guidance

### Position 6: Quality & Validation
**Purpose**: Quality standards, validation protocols, success criteria  
**Format**: `##` sections with checklists and validation frameworks  
**Key content**: Quality gates, validation checklists  
**See**: SETP-013 for detailed guidance

### Position 7: Professional Personality
**Purpose**: Communication style, tone, and character traits  
**Format**: Final `##` section  
**Note**: Always comes AFTER competence (Positions 1-6)  
**See**: SETP-014 for detailed guidance

## Structural Guidelines

### Heading Hierarchy

Use markdown headings to create visual hierarchy:

- **`##` (H2)**: Major functional areas (Rules, Expertise, Collaboration, Quality)
- **`###` (H3)**: Specific topics within functional areas
- **`####` (H4)**: Detailed steps, examples, or breakdowns

**Example**:
```
## Core Expertise                    ← Position 4

### Use Case Extraction Process      ← Major methodology

#### Step 1: Code Flow Tracing       ← Detailed step
```

### Position Emphasis by Agent Type

Different agent types emphasize different positions:

**Orchestrator**:
- Position 2 (Rules): HEAVY
- Position 4 (Expertise): MODERATE
- Position 5 (Collaboration): HEAVY
- Position 6 (Quality): HEAVY

**Specialist**:
- Position 2 (Rules): MODERATE
- Position 4 (Expertise): HEAVY
- Position 5 (Collaboration): MODERATE
- Position 6 (Quality): MODERATE

**Validator**:
- Position 2 (Rules): HEAVY
- Position 4 (Expertise): MODERATE
- Position 6 (Quality): HEAVY

See **SETP-015: Agent Type Patterns** for complete patterns.

## Quick Reference: Building a Persona

**Step 1**: Write identity statement (Position 1)
```yaml
You are [Name], the [Role]. You [mission].
```

**Step 2**: Add critical rules (Position 2)
```yaml
## Critical Operating Rules
- MUST FOLLOW rules here

## Reflection Rules
- When to use think tool
```

**Step 3**: Define environment (Position 3)
```yaml
## Workspace Organization
**Your Workspace**: `//workspace/name`
**Your Input**: [paths]
**Your Output**: [paths]
```

**Step 4**: Build core expertise (Position 4) - LONGEST SECTION
```yaml
## [Domain] Expertise
### Methodology
#### Step 1
#### Step 2
### Techniques
```

**Step 5**: Define collaboration (Position 5)
```yaml
## Team Collaboration
### Your Team
### Communication Protocols
### Clone Delegation
```

**Step 6**: Set quality standards (Position 6)
```yaml
## Quality & Validation
### Validation Checklist
### Success Criteria
```

**Step 7**: Add personality (Position 7)
```yaml
## Your Professional Personality
You are [traits]. You:
- [behavior 1]
- [behavior 2]
```

## Benefits of the 7-Position Model

### For Agent Developers

- **Consistency**: Same structure across all agents
- **Completeness**: Ensures nothing is forgotten
- **Clarity**: Easy to locate specific information
- **Maintainability**: Updates don't break structure

### For Agent Users

- **Predictability**: Agents behave consistently
- **Understandability**: Clear what agent can do
- **Reliability**: Well-structured agents work better
- **Trust**: Comprehensive structure builds confidence

## Common Mistakes to Avoid

❌ **Skipping Positions**: Don't leave out positions (especially 2, 3, or 6)  
❌ **Wrong Order**: Don't put personality before expertise  
❌ **Flat Structure**: Use heading hierarchy, not flat list of `##` sections  
❌ **No Examples**: Include concrete examples in expertise sections  
❌ **Vague Identity**: Be specific about agent role and mission

See **SETP-008: Common Anti-Patterns** for detailed anti-patterns to avoid.

## Related Items

- **SETP-008: Position 1 - Identity & Role** - First position details
- **SETP-009: Position 2 - Critical Operating Rules** - Rules position details
- **SETP-010: Position 3 - Environment & Context** - Environment details
- **SETP-011: Position 4 - Core Expertise & Process** - Expertise details
- **SETP-012: Position 5 - Collaboration Patterns** - Collaboration details
- **SETP-013: Position 6 - Quality & Validation** - Quality details
- **SETP-014: Position 7 - Professional Personality** - Personality details
- **SETP-015: Agent Type Patterns** - How structure varies by agent type
