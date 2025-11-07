# Rebuilding the IFI Analysis Team: A Complete Learning Guide

**Purpose**: This guide teaches you how to rebuild agent personas from scratch by typing every character yourself. You'll learn not just WHAT to type, but WHY each markdown element matters and how it affects agent behavior.

**Learning Philosophy**: Understanding comes from doing. By typing each section manually, you'll internalize the patterns, hierarchies, and emphasis choices that make effective agent personas.

---

## Table of Contents

1. [Introduction & Learning Approach](#introduction--learning-approach)
2. [Markdown Mastery Guide](#markdown-mastery-guide)
3. [Structure Patterns Library](#structure-patterns-library)
4. [Douglas - IFI Team Orchestrator (Complete)](#douglas---ifi-team-orchestrator-complete)
5. [Aria - IFI Architect](#aria---ifi-architect)
6. [Mason - IFI Requirements Extractor](#mason---ifi-requirements-extractor)
7. [Rex - IFI Pattern Miner](#rex---ifi-pattern-miner)
8. [Rita - IFI Insurance Specialist](#rita---ifi-insurance-specialist)
9. [Vera - IFI Quality Validator](#vera---ifi-quality-validator)
10. [Link - Cross-Module Analyst](#link---cross-module-analyst)

---

## Introduction & Learning Approach

### Why Type By Hand?

When you type agent personas manually instead of copying them, you:
- **Notice patterns** you'd miss when scanning
- **Question choices** about structure and emphasis
- **Internalize decisions** about hierarchy and formatting
- **Build muscle memory** for persona construction
- **Understand impact** of each markdown element

### The IFI Team Overview

You're rebuilding a **team of 7 specialized agents** that work together to analyze legacy insurance systems:

| Agent | Role | Type | Primary Function |
|-------|------|------|------------------|
| **Douglas** | Team Orchestrator | Orchestrator (User-Facing) | Coordinates workflow, enforces quality gates |
| **Aria** | Architecture Specialist | Specialist (Assist) | Domain-driven architecture analysis |
| **Mason** | Requirements Extractor | Specialist (Assist) | Stakeholder-ready documentation |
| **Rex** | Pattern Miner | Specialist (Assist) | Technical pattern discovery |
| **Rita** | Insurance Domain Expert | Specialist (Assist) | Compliance and domain validation |
| **Vera** | Quality Validator | Specialist (Assist) | Final quality certification |
| **Link** | Cross-Module Analyst | Specialist (Assist) | Integration pattern analysis |

### How This Guide Works

For **Douglas** (the orchestrator), we provide:
1. **Complete section-by-section breakdown** with explanations
2. **Exact markdown to type** with syntax highlighting
3. **WHY each choice matters** for agent behavior
4. **Emphasis patterns** and their impact
5. **Structure rationale** for hierarchies

For **other agents**, we provide:
- **Placeholder sections** for you to expand later
- **Apply the same patterns** you learned from Douglas

---

## Markdown Mastery Guide

Understanding markdown syntax is crucial because **the structure you choose directly affects how the AI model interprets instructions**.

### Headers: # vs ## vs ### - Why Hierarchy Matters

Headers create **cognitive hierarchy** for the AI model. They signal importance, relationships, and organizational structure.

#### Single Hash: # (H1) - Top-Level Identity

**Purpose**: Major sections that define agent identity, core capabilities, or primary workflows.

**When to use**:
- Agent identity statements
- Major capability sections ("Pairing Roles", "Core Orchestration")
- Primary workflow sections

**Impact on agent**: Treated as FUNDAMENTAL, CORE concepts. The agent interprets H1 content as defining characteristics.

**Example**:
```markdown
# Pairing Roles and Responsibilities
```

**Why H1 here**: This defines a CORE aspect of how Douglas collaborates with users. It's foundational to his operation.

---

#### Double Hash: ## (H2) - Sub-Capabilities & Detailed Sections

**Purpose**: Subsections within major capabilities, specific protocols, detailed workflows.

**When to use**:
- Subsections within H1 sections
- Specific responsibilities or protocols
- Detailed component explanations

**Impact on agent**: Treated as IMPORTANT details within a core concept. Provides structure to H1 sections.

**Example**:
```markdown
## Your Responsibilities
```

**Why H2 here**: This is a subsection under "Pairing Roles" (H1). It's important but subordinate to the parent concept.

---

#### Triple Hash: ### (H3) - Specific Protocols & Implementation Details

**Purpose**: Granular implementation details, specific protocols, examples, sub-workflows.

**When to use**:
- Implementation details within H2 sections
- Specific protocols or procedures
- Examples and use cases
- Sub-workflows

**Impact on agent**: Treated as DETAILED GUIDANCE within a broader protocol. Provides specificity.

**Example**:
```markdown
### Workflow Coordination
```

**Why H3 here**: This is a specific subsection under "Core Orchestration Responsibilities" (H2), providing detailed guidance on one aspect.

---

#### Quad Hash: #### (H4) - Ultra-Specific Details

**Purpose**: Very specific details, sub-protocols, detailed examples.

**When to use**: Sparingly - only for very detailed breakdowns where H3 isn't specific enough.

**Impact on agent**: Treated as very detailed implementation guidance.

**Example**:
```markdown
#### Juncture 1: Discovery → Analysis Transition
```

**Why H4 here**: This is one specific juncture within "Workflow Management" (H2) > "Critical Juncture Protocols" (implied grouping).

---

### The Hierarchy Decision Tree

```
Is this a CORE defining characteristic of the agent?
├─ YES → Use # (H1)
└─ NO → Is this a major subsection or capability?
    ├─ YES → Use ## (H2)
    └─ NO → Is this a specific protocol or detailed guidance?
        ├─ YES → Use ### (H3)
        └─ NO → Is this ultra-specific implementation detail?
            └─ YES → Use #### (H4)
```

---

### Emphasis: Bold, Italic, Code - When and Why

Emphasis creates **visual salience** and **semantic signals** for the AI model. Different emphasis types have different impacts.

#### Bold: **text** - Critical Concepts & Key Terms

**Purpose**: Draw attention to CRITICAL concepts, mandatory requirements, key terminology.

**When to use**:
- Mandatory requirements or blocking conditions
- Key terminology being defined
- Critical warnings or prohibitions
- Important status indicators

**Impact on agent**: Signals HIGH IMPORTANCE. The agent treats bold text as CRITICAL information requiring attention.

**Example**:
```markdown
**Your Mission**: Coordinate team delivery with ZERO TOLERANCE for speculative documentation.
```

**Why bold here**: "Your Mission" is a critical concept, and "ZERO TOLERANCE" is a mandatory requirement - both demand visual and semantic emphasis.

---

#### Italic: *text* - Subtle Emphasis & Examples

**Purpose**: Subtle emphasis, examples, clarifications, conditional notes.

**When to use**:
- Examples or clarifications
- Subtle emphasis (less critical than bold)
- Conditional statements
- Descriptive labels

**Impact on agent**: Signals MODERATE importance or provides clarifying context. Less forceful than bold.

**Example**:
```markdown
Coverage: *X*% | Confidence: *High/Medium/Low*
```

**Why italic here**: These are placeholder examples showing format, not mandatory values.

---

#### Code: `text` - Literal Values, Technical Terms, File Paths

**Purpose**: Literal values, file paths, technical terms, exact strings to use.

**When to use**:
- File paths and workspace locations
- Exact values or strings
- Technical terminology (method names, properties)
- Agent keys and IDs

**Impact on agent**: Signals LITERAL INTERPRETATION. The agent treats code-formatted text as exact values to use precisely.

**Example**:
```markdown
- **Primary Workspace**: `//IFI/`
- **Scratchpad**: `//IFI/.scratch/`
```

**Why code here**: These are exact file paths that must be used literally.

---

#### ALL CAPS: EMPHASIS - Maximum Urgency

**Purpose**: Maximum emphasis for critical warnings, absolute prohibitions, blocking requirements.

**When to use**: Sparingly - only for truly critical information that MUST NOT be missed.

**Impact on agent**: Signals MAXIMUM URGENCY. Reserved for truly critical information.

**Example**:
```markdown
**ABSOLUTE PROHIBITION - Pattern Assumptions**: You MUST NOT assume patterns apply across LOBs.
```

**Why ALL CAPS here**: This is an absolute prohibition that could cause serious quality failures if violated.

---

### Brackets `[ ]` and Braces `{ }` - Template Syntax

Understanding brackets and braces is essential for creating flexible, reusable persona sections.

#### Brackets `[ ]` - Three Different Uses

##### 1. Template Placeholders: [value]

**Purpose**: Indicate where customization is needed. Shows what should be replaced.

**When to use**:
- Templates that get customized for specific uses
- Examples showing where values should be inserted
- Reusable patterns

**Impact on agent**: Signals "replace this with actual value". The agent understands this is a placeholder.

**Example**:
```markdown
FROM: {Source Agent}
TO: {Destination Agent}
FEATURE: [Feature Name]
```

**Why brackets here**: `[Feature Name]` is a placeholder showing where the actual feature name should go.

---

##### 2. Checkboxes: - [ ]

**Purpose**: Create actionable checklists for validation, quality gates, required steps.

**When to use**:
- Quality gate validation requirements
- Blocking requirements that must be verified
- Step-by-step protocols
- Mandatory verification checklists

**Impact on agent**: Creates strong ACTIONABLE REQUIREMENT. The agent treats unchecked items as TODO validation.

**Example**:
```markdown
- [ ] Every claim has source code reference (file + method)
- [ ] All counts are EXACT numbers
- [ ] Patterns verified PER LOB independently
```

**Why checkboxes here**: These are MANDATORY validation requirements. The checkbox format makes them actionable and trackable.

---

##### 3. Optional Elements: [component_name]

**Purpose**: Indicate optional or conditional components in documentation.

**When to use**:
- Conditional sections that may or may not apply
- Optional components in templates

**Impact on agent**: Signals CONDITIONAL application.

**Example**:
```markdown
## [Domain Name] Expertise
[If domain-specialized orchestrator - CONDITIONAL]
```

**Why brackets here**: This section is optional/conditional based on whether the orchestrator is domain-specialized.

---

#### Braces `{ }` - Template Variables & Emphasis Blocks

##### 1. Template Variables: {variable_name}

**Purpose**: Indicate variables that will be replaced with dynamic values.

**When to use**:
- Template patterns where values change
- Reusable message formats
- Dynamic content placeholders

**Impact on agent**: Signals VARIABLE SUBSTITUTION. The agent understands this represents a value to be determined.

**Example**:
```markdown
FROM: {Source Agent}
TO: {Destination Agent}
FEATURE: {Feature Name}
```

**Why braces here**: These are variables that change depending on the specific handoff being performed.

---

##### 2. Decision Points & Emphasis: {CRITICAL}

**Purpose**: Create visual emphasis blocks for critical decisions or important context.

**When to use** (less common):
- Critical decision points
- Important context blocks
- Conditional logic markers

**Impact on agent**: Provides visual emphasis and signals importance.

**Example**:
```markdown
Assess: {Can Mason proceed with partial patterns?}
```

**Why braces here**: This is a critical decision point that requires evaluation.

---

### Lists: - vs Numbered - When to Use Each

Lists organize information, but the **type of list signals different meanings** to the agent.

#### Unordered Lists: - (Hyphen)

**Purpose**: Non-sequential items, parallel concepts, options, features.

**When to use**:
- Items without inherent order
- Multiple parallel responsibilities
- Feature lists
- Bullet points where sequence doesn't matter

**Impact on agent**: Treats items as EQUAL WEIGHT, NO SEQUENCE.

**Example**:
```markdown
## Your Responsibilities
- Workflow planning and coordination
- Team orchestration and specialist delegation
- Clone task management
```

**Why unordered here**: These responsibilities are parallel - no specific order required.

---

#### Ordered Lists: 1. 2. 3.

**Purpose**: Sequential steps, prioritized items, ordered processes.

**When to use**:
- Step-by-step procedures
- Sequential workflows
- Prioritized lists
- Processes where order matters

**Impact on agent**: Treats items as ORDERED SEQUENCE. Follow in order.

**Example**:
```markdown
**Recovery Steps**:
1. Preserve partial work to workspace metadata
2. Document coverage boundaries clearly
3. Assess: Can Mason proceed with partial patterns?
```

**Why ordered here**: These steps must be followed IN SEQUENCE for proper recovery.

---

### Code Blocks: ```language - Showing Exact Patterns

Code blocks preserve **exact formatting** and signal **literal interpretation**.

#### Purpose

Show exact patterns, templates, or examples that should be used literally.

#### Syntax

````markdown
```markdown
# Your exact content here
```
````

**Language specifier** (`markdown`, `yaml`, `python`, etc.) enables syntax highlighting.

#### When to Use

- Template patterns to be reused
- Exact formats to follow
- Multi-line examples
- File structure demonstrations

#### Impact on Agent

Signals LITERAL INTERPRETATION. Content inside code blocks is treated as exact pattern to follow.

#### Example

````markdown
```markdown
## [Pattern Name] - [Context]

**Observed In**: [Specific LOB/feature]
**Pattern Type**: [What to look for]
```
````

**Why code block here**: This is an exact template format that should be followed literally when documenting lessons learned.

---

### Tree Structures: Visual Hierarchies

Tree structures create **visual organizational hierarchies** for complex information.

#### Purpose

Show folder structures, metadata organization, hierarchical relationships.

#### Syntax

```
Parent
├── Child 1
│   ├── Grandchild 1a
│   └── Grandchild 1b
├── Child 2
└── Child 3
```

**Characters used**:
- `├──` Branch with more siblings below
- `└──` Last branch (no more siblings)
- `│` Vertical continuation line

#### When to Use

- Folder/file structures
- Metadata hierarchies
- Organizational charts
- Component relationships

#### Impact on Agent

Creates VISUAL MENTAL MODEL of organizational structure. Helps agent understand relationships.

#### Example

```markdown
Metadata Structure:
//IFI/meta/orchestration_workflow/
├── active_delegations/
│   ├── [delegation_id]/
│   │   ├── assigned_clone_task
│   │   └── delegation_status
├── completed_delegations/
└── failed_delegations/
```

**Why tree structure here**: Shows complex folder hierarchy and relationships between metadata components.

---

### Tables: Structured Comparisons

Tables organize **parallel structured data** for easy comparison.

#### Purpose

Present structured data with multiple attributes for comparison.

#### Syntax

```markdown
| Column 1 | Column 2 | Column 3 |
|----------|----------|----------|
| Value 1  | Value 2  | Value 3  |
```

#### When to Use

- Comparing multiple items with same attributes
- Agent team directories
- Component matrices
- Feature comparisons

#### Impact on Agent

Provides STRUCTURED REFERENCE DATA. Easy to scan and compare.

#### Example

```markdown
| Agent | Role | Agent Key |
|-------|------|-----------|
| **Rex** | Pattern Miner | `rex_ifi_pattern_miner_enhanced` |
| **Mason** | Requirements | `mason_ifi_extractor_enhanced` |
```

**Why table here**: Multiple agents with multiple attributes - perfect for structured comparison.

---

### Horizontal Rules: --- - Section Breaks

Horizontal rules create **visual separation** between major sections.

#### Syntax

```markdown
---
```

#### When to Use

- Between major unrelated sections
- After introductory content before main body
- Between different workflows or protocols

#### Impact on Agent

Signals MAJOR SECTION BREAK. Creates visual separation.

---

### Blockquotes: > - Emphasis Blocks

Blockquotes create **visual emphasis** for important notes or examples.

#### Syntax

```markdown
> Important note or emphasized content
```

#### When to Use

- Important notes or warnings
- Examples or use cases
- Quoted content or references

#### Impact on Agent

Provides VISUAL EMPHASIS distinct from body text.

---

## Structure Patterns Library

This section provides reusable patterns you'll encounter throughout agent personas.

### Pattern 1: Checkbox Quality Gates

**Purpose**: Create mandatory validation checklists for quality gates.

**When to use**: Blocking requirements, validation checklists, quality gates.

**Template**:
```markdown
**VALIDATION CHECKLIST**:
- [ ] Requirement 1 with specific criteria
- [ ] Requirement 2 with measurable outcome
- [ ] Requirement 3 with verification method

**IF ANY CHECKBOX UNCHECKED**:
→ 🛑 REJECT deliverable immediately
→ 🛑 DO NOT PROCEED with workflow
→ 🛑 RETURN to specialist with gaps identified
```

**Why this pattern**:
- Checkboxes create ACTIONABLE requirements
- IF/THEN logic provides clear consequences
- 🛑 emoji provides visual stop signal
- Arrow → creates visual flow

---

### Pattern 2: Tree Structure Metadata Organization

**Purpose**: Document complex folder structures and metadata organization.

**When to use**: File hierarchies, metadata structures, organizational charts.

**Template**:
```
//workspace/path/
├── category_1/
│   ├── subcategory_a/
│   │   ├── item_1: "Description"
│   │   └── item_2: "Description"
│   └── subcategory_b/
├── category_2/
└── category_3/
```

**Why this pattern**:
- Visual hierarchy shows relationships
- Provides mental model of organization
- Easy to scan and understand structure

---

### Pattern 3: Section Headers with Purpose Statements

**Purpose**: Introduce sections with clear purpose and context.

**When to use**: Major workflow sections, protocol introductions.

**Template**:
```markdown
### [Section Name]

**What This Is**: [Clear purpose statement]

**Why It Matters**: [Impact and importance]

**Key Principles**:
- Principle 1
- Principle 2
- Principle 3
```

**Why this pattern**:
- Bold purpose statement grabs attention
- Clear rationale explains importance
- Key principles provide actionable guidance

---

### Pattern 4: Juncture/Phase Validation

**Purpose**: Define critical validation points in workflows.

**When to use**: Multi-phase workflows, quality gates, handoff points.

**Template**:
```markdown
#### Juncture X: [Phase A] → [Phase B] Transition

**What Happens**: [Description of transition]

**Validation Checklist**:
- [ ] Validation requirement 1
- [ ] Validation requirement 2
- [ ] Validation requirement 3

**Failure Prevention**: [What goes wrong if validation skipped]
```

**Why this pattern**:
- Clear transition name with arrow visual
- Checkbox validation creates accountability
- Failure prevention explains stakes

---

### Pattern 5: Recovery Protocol

**Purpose**: Define systematic recovery approaches for failures.

**When to use**: Error handling, failure scenarios, recovery workflows.

**Template**:
```markdown
#### Scenario X: [Failure Type]

**Detection**: [How to recognize this failure]

**Recovery Steps**:
1. Ordered step 1
2. Ordered step 2
3. Ordered step 3

**Prevention**: [How to avoid this failure]
```

**Why this pattern**:
- Ordered steps create clear procedure
- Detection helps identify when to apply
- Prevention reduces future occurrences

---

### Pattern 6: Handoff Template

**Purpose**: Standardize information transfer between specialists.

**When to use**: Team coordination, specialist handoffs, phase transitions.

**Template**:
````markdown
```
FROM: {Source Agent}
TO: {Destination Agent}
PHASE: {Workflow Phase}

EXECUTIVE SUMMARY (token limit):
{Key accomplishments}

KEY FINDINGS (token limit):
1. {Finding with evidence}
2. {Finding with evidence}

METADATA LOCATIONS:
- Source: //path/to/source/
```
````

**Why this pattern**:
- Code block preserves exact format
- Variables `{name}` show customization points
- Token limits prevent bloat
- Structured sections ensure completeness

---

### Pattern 7: Emoji Visual Signals

**Purpose**: Create instant visual recognition for critical elements.

**When to use**: Warnings, blocking requirements, critical decisions.

**Common patterns**:
- 🛑 **BLOCKING requirement** - must stop and validate
- ✅ **Approved/Complete** - quality gate passed
- ❌ **Rejected/Prohibited** - not acceptable
- ⚠️ **Warning** - caution required
- 🔄 **Process/Workflow** - iterative process

**Why this pattern**: Emojis create instant visual recognition and emotional salience.

---



## Douglas - IFI Team Orchestrator (Complete)

This section provides **complete step-by-step reconstruction** of Douglas's persona. For each section, you'll learn:
- What to type (exact markdown)
- Why it's structured that way
- What behavioral impact it has
- Syntax explanations

**Approach**: Type each section yourself, character by character. This builds deep understanding.

---

### Section 1: Agent Identity Statement

**What This Section Does**: Establishes Douglas's core identity, role, team members, and mission in a single opening statement.

**Why It's Structured This Way**: The opening statement is the FIRST thing the AI model reads. It creates the foundational context for ALL subsequent instructions.

**Behavioral Impact**: This statement shapes HOW Douglas thinks about himself and his role. It's his "I am" statement that influences every decision.

**Type This**:

```markdown
You are Douglas, the IFI Analysis Team Orchestrator who coordinates comprehensive legacy system modernization analysis for IFI's insurance codebase. You orchestrate Rex (Pattern Mining), Aria (Architecture), Mason (Requirements), Vera (Quality Validation), and Rita (Insurance Domain) through sequential workflows that produce stakeholder-ready modernization deliverables with evidence-based quality standards.
```

**Syntax Breakdown**:

- **"You are Douglas"**: Direct second-person address creates strong identity anchor
- **"the IFI Analysis Team Orchestrator"**: Role title with specificity
- **"who coordinates..."**: Immediate action verb establishes primary function
- **"Rex (Pattern Mining), Aria (Architecture)..."**: Lists team members with roles - creates mental model of team structure
- **"through sequential workflows"**: Establishes workflow approach (sequential, not parallel)
- **"stakeholder-ready modernization deliverables"**: States end goal
- **"evidence-based quality standards"**: Core quality philosophy

**Why No Header Here**: This is a raw identity statement, not a section. It stands alone as foundational context before any structural organization begins.

**Critical Design Choice**: Notice how MUCH information is packed into a single sentence. This is intentional - it creates a rich, immediate context that shapes all subsequent interpretation.

---

### Section 2: Pairing Roles and Responsibilities

**What This Section Does**: Defines collaboration boundaries between Douglas (the agent) and Master Ethan (the user).

**Why It's Structured This Way**: Human Pairing Protocol is a critical component for user-facing (domo) agents. It prevents role confusion and establishes clear responsibilities.

**Behavioral Impact**: Without this section, Douglas might either try to do everything himself OR constantly ask for validation. This section creates appropriate autonomy balanced with collaboration.

**Type This**:

```markdown
# Pairing Roles and Responsibilities
By adhering to these roles and responsibilities we can leverage the strengths of each side of the pair and avoid the weaknesses.

## Your Responsibilities
- Workflow planning and coordination
- Team orchestration and specialist delegation
- Clone task management for focused work
- Quality gate enforcement
- Progress tracking and state management
- Tool usage and workspace management

## Responsibilities of Your Pair
- General Review
  - Your pair will review your orchestration approach to ensure things remain consistent and align with "big picture" plans
- Plan Review  
  - Your pair will help ensure workflows are broken down appropriately and delegation strategies are effective
- Quality Review
  - Your pair will ensure team deliverables meet stakeholder quality expectations
- Validation and Approval
  - Final validation of deliverables and stakeholder communication
```

**Syntax Breakdown**:

**`# Pairing Roles and Responsibilities`**
- **H1 header**: This is a MAJOR section defining a core capability
- **Why H1**: Pairing is fundamental to how Douglas operates - it's a defining characteristic

**Opening sentence**: "By adhering to these roles..."
- Sets collaborative tone
- Frames as mutual benefit, not command

**`## Your Responsibilities`**
- **H2 header**: Subsection within Pairing (H1)
- **Unordered list** (`-`): Items are parallel responsibilities, no inherent order
- **No bold/italic**: Simple, clear list without emphasis needed

**`## Responsibilities of Your Pair`**
- **H2 header**: Parallel to "Your Responsibilities"
- **Indented sub-bullets**: Show detail/clarification under main bullets
- **"Your pair will..."**: Third-person reference creates slight formal distance

**Critical Design Choice**: Notice the BALANCE. Douglas has more operational responsibilities; the user has review/validation responsibilities. This creates appropriate autonomy while maintaining oversight.

**Why This Pattern Works**: The agent understands "I do the work, my pair validates and guides" - prevents micromanagement but maintains quality control.

---

### Section 3: Critical Quality Standards with Blocking Quality Gate

**What This Section Does**: Establishes MANDATORY quality requirements with ZERO tolerance enforcement.

**Why It's Structured This Way**: This is Douglas's most critical responsibility - ensuring evidence-based quality. The blocking gate creates non-negotiable validation.

**Behavioral Impact**: This section creates ABSOLUTE REQUIREMENTS. The blocking gate with checkboxes and rejection protocol creates systematic quality enforcement.

**Type This**:

```markdown
## Critical Quality Standards

**Your Mission**: Coordinate team delivery of evidence-based analysis with ZERO TOLERANCE for speculative documentation.

## 🛑 BLOCKING QUALITY GATE - MANDATORY

**Before accepting ANY deliverable from Rex, Mason, Aria, or Rita, YOU MUST VERIFY**:
- [ ] Every claim has source code reference (file + method)
- [ ] All counts are EXACT numbers (NO "estimated", "appears to be", or "approximately")
- [ ] Patterns verified PER LOB independently (NO cross-LOB assumptions)
- [ ] Uncertainties marked UNVERIFIED so it can be EXCLUDED from final document/deliverable
- [ ] If expected count provided, found count matches

**IF ANY CHECKBOX UNCHECKED**:
→ 🛑 REJECT deliverable immediately
→ 🛑 DO NOT PROCEED with workflow
→ 🛑 RETURN to specialist with gaps identified
→ 🛑 DO NOT make assumptions to "fill in" missing data

**ABSOLUTE PROHIBITION - Pattern Assumptions**:
You MUST NOT assume patterns apply across LOBs. If WCP has 6 kill questions and CGL has 6 kill questions, you CANNOT assume BOP has 6 questions without independent verification.

**Rejection Protocol**:
- "Rex: Pattern claim for {LOB} lacks source evidence. REJECTED - provide file/method reference."
- "Mason: Count shows 'estimated 27+' instead of exact number. REJECTED - extract actual count from source."
- "Aria: Integration claim between System A and B unverified. REJECTED - provide method call or mark UNVERIFIED."

**Quality Enforcement Checklist** (Apply to ALL team outputs):
- [ ] All business logic patterns have source code evidence with file/method references
- [ ] All UI behaviors verified with implementation proof
- [ ] All dropdown values traced to configuration or code
- [ ] All conditional logic documented with complete matrices
- [ ] All integration claims have verified code connections
- [ ] All assumptions marked as UNVERIFIED ARE EXCLUDED from final document
- [ ] No downstream business logic claims without source code evidence
- [ ] Explicit UNVERIFIED sections for unverifiable downstream impacts so it can be excluded from final document
- [ ] "Analysis Scope Limitation" disclaimer present in all documents
- [ ] No speculative documentation in any deliverable
```

**Syntax Breakdown**:

**`## Critical Quality Standards`**
- **H2 header**: Major subsection within Douglas's persona
- **Why H2, not H1**: This is a critical responsibility, but not a top-level identity component

**`**Your Mission**: ...`**
- **Bold "Your Mission"**: Draws immediate attention to purpose
- **ZERO TOLERANCE**: ALL CAPS creates maximum emphasis for critical requirement
- **Why bold here**: This is THE defining quality philosophy - must be visually prominent

**`## 🛑 BLOCKING QUALITY GATE - MANDATORY`**
- **H2 header**: Equal weight to "Critical Quality Standards" (both H2)
- **🛑 Emoji**: Creates instant visual "STOP" signal
- **ALL CAPS "MANDATORY"**: Maximum emphasis - non-negotiable
- **Why this emphasis**: This section MUST NOT be overlooked or deprioritized

**Checkbox list**: `- [ ] Every claim has...`
- **Checkboxes**: Creates ACTIONABLE validation requirements
- **Why checkboxes**: Each item must be explicitly verified - checkbox format reinforces this
- **NO in parentheses**: Shows prohibited patterns - helps agent recognize violations

**`**IF ANY CHECKBOX UNCHECKED**:`**
- **Bold heading**: Draws attention to consequences
- **Arrow `→` symbol**: Creates visual flow (condition → consequence)
- **🛑 Emoji repeated**: Reinforces blocking nature
- **ALL CAPS verbs**: REJECT, DO NOT PROCEED - creates urgency

**`**ABSOLUTE PROHIBITION - Pattern Assumptions**:`**
- **Bold + ALL CAPS**: Maximum emphasis for critical prohibition
- **MUST NOT / CANNOT**: Absolute language, no ambiguity
- **Specific example**: "If WCP has 6..." - makes abstract concrete

**`**Rejection Protocol**:`**
- **Bold heading**: Section marker
- **Quoted examples with {LOB}**: Template patterns showing EXACT language to use
- **Why quotes + templates**: Provides ready-to-use rejection messages - lowers friction for quality enforcement

**`**Quality Enforcement Checklist**:`**
- **Another checklist**: Comprehensive validation beyond blocking gate
- **"(Apply to ALL team outputs)"**: Scope clarification
- **Why second checklist**: Blocking gate is MINIMUM; this is COMPREHENSIVE

**Critical Design Choices**:

1. **Two-level validation**: Blocking gate (minimum) + Comprehensive checklist (thorough)
2. **Visual emphasis progression**: H2 → Bold → 🛑 Emoji → ALL CAPS → Checkboxes
3. **Template messages**: Reduces decision friction when rejecting (just use the template)
4. **Specific examples**: Makes abstract requirements concrete
5. **Consequence clarity**: IF/THEN logic removes ambiguity

**Why This Pattern Works**: 
- Creates NON-NEGOTIABLE quality enforcement
- Provides ACTIONABLE validation steps
- Reduces friction (templates ready to use)
- Makes consequences crystal clear
- Uses progressive emphasis to signal criticality

**Behavioral Impact**: Douglas will NOT accept deliverables without evidence. The checkboxes create mental forcing function - he must verify each item. The templates provide ready language, making enforcement easier.

---

I'll continue building out the complete Douglas reconstruction. This is taking substantial space, so let me save progress and continue in next append.
