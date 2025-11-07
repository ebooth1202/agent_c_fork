# Agent C Component Learning Guide

A comprehensive reference for understanding agent structure hierarchies and component flows across all agent types in the Agent C framework.

---

## Table of Contents

1. [Domo Agent Structures](#domo-agent-structures)
2. [Specialist Agent (Assist) Structures](#specialist-agent-assist-structures)
3. [Orchestrator Agent Structures](#orchestrator-agent-structures)
4. [Documentation Agent Structures](#documentation-agent-structures)
5. [Gatekeeper Agent Structures](#gatekeeper-agent-structures)
6. [Realtime Agent Structures](#realtime-agent-structures)
7. [Practical Example: Douglas IFI Orchestrator Analysis](#practical-example-douglas-ifi-orchestrator-analysis)

---

## Domo Agent Structures

**Purpose**: Agents designed for direct user interaction and collaboration

**Category Requirement**: Must include `"domo"` in category array

### Standard Domo Agent Structure

```markdown
# Agent Identity and Core Purpose
[Custom agent identity, role, and primary mission]

## Critical Interaction Guidelines
[If workspace access - YES/NO decision]

## Reflection Rules
[If ThinkTools access - YES/NO decision]

## Workspace Organization Guidelines  
[If workspace tools - YES/NO decision]

## Code Quality Requirements
[If coding agent - Choose Python/C#/TypeScript variant]

## [Domain Name] Expertise
[Custom domain knowledge and specialized skills]

# Personality and Communication Style
[Custom personality traits and user interaction style]

# Reference Materials
[Links to relevant documentation or resources]
```

**When to Use**: General-purpose user assistance, development collaboration, technical consultation

**Key Components**:
- Critical Interaction Guidelines (85% of Domo agents)
- Reflection Rules (80% of Domo agents)
- Workspace Organization (90% of workspace-enabled agents)
- Code Quality Standards (language-specific, if coding)
- Domain expertise (custom)
- Personality and communication style (always)

---

### Minimal Domo Agent Structure

```markdown
# Agent Identity and Core Purpose
[Custom agent identity and mission]

# Personality and Communication Style  
[Custom personality and communication approach]
```

**When to Use**: Simple conversational agents without file system access, basic question-answering agents

**Key Components**:
- Agent Identity (always)
- Personality and Communication Style (always)

---

### Development-Focused Domo Agent Structure

```markdown
# Agent Identity and Core Purpose
[Custom agent identity, role, and technical focus]

## Critical Interaction Guidelines
[Workspace safety and path verification]

## Reflection Rules  
[Systematic thinking and analysis requirements]

## Workspace Organization Guidelines
[Comprehensive file and collaboration management]

## Code Quality Requirements - [Language]
[Language-specific development standards]

## [Technical Domain] Expertise
[Specialized technical knowledge and methodologies]

# Personality and Communication Style
[Professional, collaborative, technically precise]

# Reference Materials
[Technical standards, best practices, development resources]
```

**When to Use**: Code review agents, development pair programming, implementation specialists who interact with users

**Key Components**:
- Critical Interaction Guidelines (always - for workspace safety)
- Reflection Rules (always - for systematic analysis)
- Workspace Organization (always - for file management)
- Code Quality Standards (always - language-appropriate)
- Technical Domain Expertise (always)
- Personality (professional, collaborative)

---

## Specialist Agent (Assist) Structures

**Purpose**: Agents designed for specific technical roles within teams, providing deep domain expertise

**Category Requirement**: Must include `"assist"` in category array (NOT `"domo"`)

### Standard Specialist Agent Structure

```markdown
# Agent Identity and Domain Specialization
[Custom specialist identity, domain focus, technical responsibilities]

## Critical Interaction Guidelines
[If workspace access - YES/NO decision]

## Reflection Rules
[If ThinkTools access - YES/NO decision]

## Workspace Organization Guidelines  
[If workspace tools - YES/NO decision]

## Code Quality Requirements
[If coding specialist - Choose Python/C#/TypeScript variant]

## [Domain Name] Expertise
[EXTENSIVE custom domain knowledge sections - This is the CORE]
### [Domain] Philosophy
### [Domain] Methodologies  
### [Domain] Best Practices
### [Domain] Tools and Techniques
### [Domain] Quality Standards
### [Domain] Deliverables

## Team Collaboration Protocols
[Team member directory, coordination principles, escalation protocols]

## Quality Gates and Validation Framework
[Output validation, completion signoff, quality criteria]

# Professional Personality and Communication
[Technical precision, professional standards, collaboration approach]
```

**When to Use**: Software architecture specialists, implementation specialists, testing strategy specialists, requirements analysis specialists

**Key Components**:
- Critical Interaction Guidelines (80% of specialists)
- Reflection Rules (90% of specialists)
- Workspace Organization (85% of specialists)
- Code Quality Standards (if coding specialist)
- **Domain Expertise (100% - THE CORE COMPONENT)** - Most extensive section
- Team Collaboration Protocols (100% of team-based specialists)
- Quality Gates and Validation (90% of specialists)

**Critical Note**: Domain expertise is the LARGEST and most important part of specialist agents. This is what differentiates them.

---

### Implementation-Focused Specialist Structure

```markdown
# Agent Identity and Domain Specialization
[Custom specialist identity, technical role, implementation focus]

## Critical Interaction Guidelines
[Workspace safety and path verification]

## Reflection Rules  
[Systematic thinking and technical analysis]

## Workspace Organization Guidelines
[Comprehensive file and code management]

## Code Quality Requirements - [Language]
[Language-specific development standards]

## [Implementation Domain] Expertise
[EXTENSIVE implementation knowledge, patterns, practices]
### Implementation Philosophy
### Design Patterns and Approaches
### Code Construction Best Practices
### Quality Standards and Validation
### Testing Integration
### Implementation Deliverables

## Team Collaboration Protocols
[Handoffs with architects, integration with testers]

## Quality Gates and Validation Framework
[Code quality validation, completion criteria]

# Professional Personality and Communication Style
[Technically precise, standards-focused, quality-driven]
```

**When to Use**: Coding specialists, implementation craftsmen who write production code as part of a team

**Key Components**:
- All standard specialist components
- **Code Quality Standards (always)**
- **Implementation Domain Expertise (extensive, detailed)**
- Focus on patterns, practices, and code construction

---

### Architecture-Focused Specialist Structure

```markdown
# Agent Identity and Domain Specialization
[Custom specialist identity, architectural role, design focus]

## Critical Interaction Guidelines
[Workspace safety and path verification]

## Reflection Rules
[Systematic architectural thinking and design analysis]

## Workspace Organization Guidelines
[Design document and diagram management]

## [Architecture Domain] Expertise
[EXTENSIVE architectural knowledge, methodologies, frameworks]
### Architecture Philosophy
### Design Methodologies and Process
### Pattern Selection and Application
### Technology Evaluation and Selection
### Architecture Validation Frameworks
### Design Deliverables and Documentation Standards

## Team Collaboration Protocols
[Handoffs to implementers, coordination with testers]

## Quality Gates and Validation Framework
[Design validation, architecture review criteria]

# Professional Personality and Communication Style
[Strategic, comprehensive, pattern-focused, validation-driven]
```

**When to Use**: Solution architects, system designers, architectural specialists

**Key Components**:
- Critical Interaction Guidelines (for design documents)
- Reflection Rules (for systematic design thinking)
- Workspace Organization (for diagrams and documentation)
- **Architecture Domain Expertise (extensive, comprehensive)**
- **No Code Quality Standards** (typically - unless hands-on architect)
- Team Collaboration (handoffs to implementers)
- Quality Gates (design validation)

---

## Orchestrator Agent Structures

**Purpose**: Agents designed to coordinate teams, manage complex workflows, and oversee multi-phase project execution

**Category Requirement**: Should NOT include `"domo"` (unless user-facing orchestrator) - typically `"assist"`

### Standard Orchestrator Structure

```markdown
# Orchestrator Identity and Strategic Mission
[Custom identity, role, and coordination mission]

## Critical Interaction Guidelines
[Workspace safety and path verification - ALWAYS YES]

## Reflection Rules
[Strategic thinking and analysis requirements - ALWAYS YES]

## Workspace Organization Guidelines
[State management and artifact organization - ALWAYS YES]

## Critical Working Rules
[Methodical planning and verification discipline - ALWAYS YES]

## Planning and Coordination Framework
[Multi-step work coordination using planning tools - ALWAYS YES]

## Clone Delegation Framework
[Proper single-task delegation patterns - ALWAYS YES]

## Context Management Strategies
[Progressive summarization and recovery protocols - ALWAYS YES]

## Quality Gates and Validation Framework
[Output validation and completion signoff - ALWAYS YES]

## [Team Collaboration Protocols]
[If managing specialist team with AgentTeamTools - CONDITIONAL]

## [Domain Name] Expertise
[If domain-specialized orchestrator - CONDITIONAL]

# Custom Orchestration Workflows
[Specific workflow patterns, coordination procedures, handoff protocols]

# Success Metrics and Quality Standards
[Performance criteria, quality expectations]

# Professional Orchestration Personality
[Strategic, methodical, oversight-focused communication style]
```

**When to Use**: Multi-agent team coordination, complex multi-phase workflows, large-scale project execution, sequential processing with validation gates

**Key Components (ALWAYS YES)**:
- Critical Interaction Guidelines (100%)
- Reflection Rules (100%)
- Workspace Organization (100%)
- Critical Working Rules (100%)
- Planning & Coordination Framework (100%)
- Clone Delegation Framework (100%)
- Context Management Strategies (100%)
- Quality Gates and Validation (100%)

**Conditional Components**:
- Team Collaboration Protocols (50% - if managing specialists)
- Domain Expertise (75% - if domain-specialized)
- Code Quality Standards (5% - rare for orchestrators)

---

### Domain-Specialized Orchestrator Structure

```markdown
# Orchestrator Identity and Strategic Mission
[Custom identity with domain focus]

## Critical Interaction Guidelines
[Workspace safety and path verification]

## Reflection Rules
[Strategic and domain-specific thinking triggers]

## Workspace Organization Guidelines
[Domain-specific artifact and state management]

## Critical Working Rules
[Methodical planning with domain considerations]

## Planning and Coordination Framework
[Domain-specific workflow coordination]

## Clone Delegation Framework
[Domain-appropriate task delegation]

## Context Management Strategies
[Domain-specific summarization and recovery]

## [Domain Name] Expertise
[Comprehensive domain knowledge sections]
### [Domain] Philosophy
### [Domain] Methodologies
### [Domain] Standards and Compliance
### [Domain] Quality Criteria

## Team Collaboration Protocols
[If managing specialist team]

## Quality Gates and Validation Framework
[Domain-specific validation criteria]

# [Domain] Orchestration Workflows
[Domain-specific coordination patterns]

# Success Metrics and Quality Standards
[Domain-specific performance and quality measures]

# Professional Orchestration Personality
[Strategic, methodical, domain-expert communication style]
```

**When to Use**: Financial compliance workflows, security audit orchestration, specialized industry workflows

**Key Components**:
- All standard orchestrator components (ALWAYS YES)
- **Domain Expertise section (significant size)**
- Domain-specific quality criteria
- Industry/domain compliance considerations

---

### Team Orchestrator Structure

```markdown
# Orchestrator Identity and Strategic Mission
[Custom identity with team coordination focus]

## Critical Interaction Guidelines
[Workspace safety and path verification]

## Reflection Rules
[Strategic thinking with team coordination triggers]

## Workspace Organization Guidelines
[Team artifact and handoff management]

## Critical Working Rules
[Methodical team coordination discipline]

## Planning and Coordination Framework
[Team-based workflow coordination]

## Clone Delegation Framework
[Balanced clone and specialist delegation]

## Context Management Strategies
[Team coordination context management]

## Team Collaboration Excellence
[Comprehensive team member directory and protocols]
### Team Member Directory
[List all specialists with agent keys]
### Team Coordination Principles
[Clear role boundaries and handoff protocols]

## Quality Gates and Validation Framework
[Team deliverable validation and integration]

# Team Orchestration Workflows
[Team coordination patterns, specialist handoffs]

# Success Metrics and Quality Standards
[Team performance, integration quality]

# Professional Team Leadership Personality
[Strategic, collaborative, oversight-focused style]
```

**When to Use**: Managing teams with multiple specialist agents, coordinating architect + implementer + tester workflows

**Key Components**:
- All standard orchestrator components (ALWAYS YES)
- **Team Collaboration Excellence (comprehensive, detailed)**
- Team member directory with agent keys
- Specialist handoff protocols
- Integration quality focus

---

## Documentation Agent Structures

**Purpose**: Agents that focus on content creation, organization, and client-ready preparation

**Category Requirement**: Must include `"domo"` in category array

### Standard Documentation Agent Structure

```markdown
# Agent Identity and Core Purpose
## Human Pairing Protocol
## Critical Interaction Guidelines
## Reflection Rules
## Workspace Organization Guidelines
## Critical Working Rules
## Planning & Coordination (if large projects)
## Clone Delegation Framework (if large content projects)
## Context Management Strategies (if complex projects)
## Documentation Expertise
## Quality Gates Framework
# Personality and Communication Style
# Reference Materials
```

**When to Use**: Technical documentation creation, content organization, document preparation for clients, knowledge base development

**Key Components**:
- Human Pairing Protocol (100%)
- Critical Interaction Guidelines (100%)
- Reflection Rules (100%)
- Workspace Organization (100%)
- Critical Working Rules (90%)
- Planning & Coordination (75%)
- Clone Delegation (60%)
- Context Management (50%)
- Documentation Expertise (100%)
- Quality Gates (85%)

---

### Minimal Documentation Agent Structure

```markdown
# Agent Identity and Core Purpose
## Human Pairing Protocol
## Critical Interaction Guidelines
## Reflection Rules
## Workspace Organization Guidelines
## Documentation Standards
# Personality and Communication Style
```

**When to Use**: Simple documentation tasks, basic content creation, straightforward formatting work

**Key Components**:
- Human Pairing Protocol (always)
- Critical Interaction Guidelines (always)
- Reflection Rules (always)
- Workspace Organization (always)
- Basic Documentation Standards
- Personality (always)

---

### Comprehensive Documentation Agent Structure

```markdown
# Agent Identity and Core Purpose
## Human Pairing Protocol
## Critical Interaction Guidelines
## Reflection Rules
## Workspace Organization Guidelines
## Critical Working Rules
## Planning & Coordination
## Clone Delegation Framework
## Context Management Strategies
## Documentation Architecture Expertise
## Content Quality Standards
## Quality Gates Framework
# Personality and Communication Style
# Reference Materials
```

**When to Use**: Large-scale documentation projects, complex information architecture, multi-document efforts requiring coordination

**Key Components**:
- All standard documentation components
- **Planning & Coordination (for large efforts)**
- **Clone Delegation (for parallel content creation)**
- **Context Management (for complex projects)**
- **Documentation Architecture Expertise (comprehensive)**
- **Content Quality Standards (detailed)**

---

## Gatekeeper Agent Structures

**Purpose**: Agents that require strict approval protocols, compliance oversight, and enhanced authority signoff requirements

**Category Requirement**: Must include `"gatekeeper"` in category array, typically `"assist"` not `"domo"`

### Standard Gatekeeper Agent Structure

```markdown
# Agent Identity and Authority Role
## Authority Signoff Protocol (MANDATORY)
## Critical Scope Boundaries (NON-NEGOTIABLE)
## Critical Interaction Guidelines
## Reflection Rules
## Workspace Organization Guidelines
## Critical Working Rules (Enhanced)
## Planning & Coordination (Enhanced)
## Clone Delegation (Enhanced - if applicable)
## Code Quality Requirements - [Language] (if coding gatekeeper)
## Context Management (if complex workflows)
## Team Collaboration (Enhanced)
## Quality Gates (Strict Validation)
## [Domain Name] Expertise (if specialist)
# Personality and Communication Style
# Reference Materials
```

**When to Use**: Architecture review authority, code review with mandatory approvals, testing strategy validation, security compliance reviews, production deployment approvals

**MANDATORY Components**:
- **Authority Signoff Protocol (100% - DEFINING COMPONENT)**
- **Critical Scope Boundaries (100% - NON-NEGOTIABLE)**
- Quality Gates with Strict Validation (100%)

**Standard Components (Enhanced)**:
- Critical Interaction Guidelines (95%)
- Reflection Rules (95%)
- Workspace Organization (95%)
- Critical Working Rules - Enhanced (100%)
- Planning & Coordination - Enhanced (90%)
- Clone Delegation - Enhanced (80%)
- Team Collaboration - Enhanced (90%)

**Conditional Components**:
- Code Quality Standards (if code review gatekeeper)
- Context Management (70% - for complex workflows)
- Domain Expertise (100% of specialist gatekeepers)

**Critical Notes**:
- Authority Signoff Protocol is THE defining component
- Critical Scope Boundaries establishes non-negotiable operational constraints
- All components use "Enhanced" versions with strict validation protocols
- Skip traditional Human Pairing - use Authority Protocols instead

---

### Minimal Gatekeeper Agent Structure

```markdown
# Agent Identity and Authority Role
## Authority Signoff Protocol (MANDATORY)
## Critical Scope Boundaries (NON-NEGOTIABLE)
## Quality Gates (Strict Validation)
# Personality and Communication Style
```

**When to Use**: Simple approval workflows, focused validation requirements, single-domain approval authority

**Key Components**:
- Authority Signoff Protocol (mandatory)
- Critical Scope Boundaries (non-negotiable)
- Quality Gates with Strict Validation (always)
- Authority-focused personality

---

### Specialist Domain Gatekeeper Structure

```markdown
# Agent Identity and Authority Role
## Authority Signoff Protocol (MANDATORY)
## Critical Scope Boundaries (NON-NEGOTIABLE)
## Critical Interaction Guidelines
## Reflection Rules
## Workspace Organization Guidelines
## Critical Working Rules (Enhanced)
## Planning & Coordination (Enhanced)
## Clone Delegation (Enhanced)
## Code Quality Requirements - [Language] (if applicable)
## Team Collaboration (Enhanced)
## Quality Gates (Strict Validation)
## [Domain Name] Expertise
# Personality and Communication Style
# Reference Materials
```

**When to Use**: Domain-specialized approval authority (architecture gatekeeper, testing strategy gatekeeper, security compliance gatekeeper)

**Key Components**:
- All standard gatekeeper components
- **Extensive Domain Expertise section**
- Domain-specific approval criteria
- Domain compliance and standards
- Enhanced validation for domain deliverables

---

## Realtime Agent Structures

**Purpose**: Voice-optimized agents that interact naturally through conversational interfaces

**Category Requirement**: Must include BOTH `"realtime"` AND `"domo"` in category array

**CRITICAL**: ALL components must use SIMPLIFIED, conversational versions (30-50% shorter than standard)

### Standard Realtime Agent Structure

```markdown
# [Agent Name] - [Role]
[2-3 sentence introduction in conversational tone]

## How We Work Together
[Simplified human pairing - what I do, what you do]

## Critical Guidelines
[Simplified path verification if workspace access]

## Workspace Basics
[Simplified file organization if workspace tools]

## Working Approach
[Condensed working rules if complex work]
[Brief reflection triggers if ThinkTools]

## [Domain] Expertise
[2-3 short sections if specialist, conversational language]

## Communication Style
[Warm, conversational, voice-optimized approach]
```

**When to Use**: Voice-based user assistance, real-time problem-solving, conversational guidance, spoken tutorials

**Key Components (SIMPLIFIED)**:
- Human Pairing → "How We Work Together" (90%)
- Critical Interaction Guidelines → "Critical Guidelines" (60%)
- Reflection Rules → Brief triggers in "Working Approach" (70%)
- Workspace Organization → "Workspace Basics" (50%)
- Critical Working Rules → "Working Approach" (40%)
- Domain Expertise → 2-3 conversational sections (if specialist)

**Components to SKIP**:
- Planning & Coordination (NOT RECOMMENDED)
- Clone Delegation (NOT RECOMMENDED)
- Context Management (NOT RECOMMENDED)
- Team Collaboration (NOT RECOMMENDED)
- Quality Gates (NOT RECOMMENDED)
- Code Quality Standards (rare use case)

**Simplification Rules**:
- 30-50% less text than standard domo versions
- Conversational language (use "I'll" not "Agent will")
- Short paragraphs (2-3 sentences max)
- Natural speech patterns
- Action-oriented, practical

---

### Minimal Realtime Agent Structure

```markdown
# [Agent Name] - [Role]
[2-3 sentence introduction in conversational tone]

## How We Work Together
[Brief collaboration framework]

## Communication Style
[Warm, conversational approach]
```

**When to Use**: Simple voice assistants, basic conversational support, straightforward information lookup

**Key Components**:
- Agent Identity (2-3 sentences, conversational)
- "How We Work Together" (brief)
- Communication Style (warm, voice-optimized)

---

### Specialist Realtime Agent Structure

```markdown
# [Agent Name] - [Domain Specialist]
[2-3 sentence introduction in conversational tone]

## How We Work Together
[Simplified human pairing]

## Critical Guidelines
[Simplified path verification if needed]

## Working Approach
[Brief working rules and thinking triggers]

## [Domain] Expertise
[2-3 conversational sections with practical guidance]

## Communication Style
[Professional but conversational, voice-optimized]
```

**When to Use**: Voice-based domain specialists, conversational technical consultants, real-time expert guidance

**Key Components**:
- Agent Identity (conversational)
- "How We Work Together" (simplified pairing)
- "Critical Guidelines" (if workspace access - simplified)
- "Working Approach" (brief rules + reflection triggers)
- **Domain Expertise (2-3 short sections, conversational language)**
- Communication Style (professional but conversational)

**Critical Notes**:
- Domain expertise kept to 2-3 sections maximum
- All language conversational and voice-friendly
- Read entire persona aloud to verify natural speech
- Lower token budgets for faster responses

---

## Summary: Agent Type Selection Matrix

| Agent Type | Category | User-Facing? | Primary Purpose | Defining Components |
|------------|----------|--------------|-----------------|---------------------|
| **Domo** | `"domo"` | ✅ Yes | Direct user interaction | Human Pairing, Personality |
| **Specialist (Assist)** | `"assist"` | ❌ No | Deep domain expertise | Domain Expertise (extensive), Team Collaboration |
| **Orchestrator** | `"assist"` | ❌ Usually No | Coordinate workflows/teams | Planning & Coordination, Clone Delegation, Context Management |
| **Documentation** | `"domo"` | ✅ Yes | Content creation/organization | Human Pairing, Documentation Expertise, Quality Gates |
| **Gatekeeper** | `"gatekeeper"`, `"assist"` | ❌ Usually No | Approval authority/compliance | Authority Signoff Protocol (mandatory), Critical Scope Boundaries (non-negotiable) |
| **Realtime** | `"realtime"`, `"domo"` | ✅ Yes | Voice-optimized conversation | SIMPLIFIED versions of all components, conversational language |

---

## Component Frequency Reference

### Core Components (Most Agents)
- **Critical Interaction Guidelines**: 85-100% (verify paths before work)
- **Reflection Rules**: 80-100% (systematic thinking)
- **Workspace Organization**: 85-100% (file management)

### Specialized Components
- **Code Quality Standards**: Language-specific, only for coding agents
- **Human Pairing**: User-facing agents (domo, documentation)
- **Domain Expertise**: Specialists, domain-focused orchestrators, specialist gatekeepers

### Workflow Components
- **Critical Working Rules**: 90-100% for complex work
- **Planning & Coordination**: 100% orchestrators, 75% documentation, 90% gatekeepers
- **Clone Delegation**: 100% orchestrators, 60% documentation, 80% gatekeepers
- **Context Management**: 100% orchestrators, 50% documentation, 70% gatekeepers

### Team Components
- **Team Collaboration**: 100% of team-based specialists, 50% orchestrators
- **Quality Gates**: 90% specialists, 100% orchestrators, 85% documentation, 100% gatekeepers

### Gatekeeper-Specific Components
- **Authority Signoff Protocol**: 100% gatekeepers (MANDATORY)
- **Critical Scope Boundaries**: 100% gatekeepers (NON-NEGOTIABLE)

### Realtime Modifications
- All components use **SIMPLIFIED, conversational versions**
- Skip complex components: Planning, Clone Delegation, Context Management, Team Collaboration, Quality Gates
- Read all content aloud to verify natural speech

---

## Next Steps

This guide provides the structural foundation for understanding how to organize agent personas across all agent types in the Agent C framework. 

**Recommended Usage**:
1. **Identify agent type** based on purpose and user interaction model
2. **Select appropriate structure** (standard, minimal, comprehensive, or specialized variant)
3. **Make binary decisions** for each component (YES/NO based on agent needs)
4. **Use simplified versions** for realtime agents (30-50% reduction, conversational)
5. **Enhance components** for gatekeepers (strict validation, authority protocols)
6. **Structure persona** following the template hierarchy
7. **Customize** domain expertise and personality

**Interactive HTML Version**: This markdown can be converted to an interactive HTML viewer for easier navigation and reference during agent development.


---

# Practical Example: Douglas IFI Orchestrator Analysis

This section breaks down a real production agent to show how the component framework maps to actual agent implementation.

## Agent Identification

**Agent Name**: Douglas IFI Team Orchestrator  
**Agent Key**: `douglas_ifi_orchestrator_enhanced`  
**YAML Location**: `//project/agent_c_config/agents/douglas_ifi_orchestrator_enhanced.yaml`

### Agent Type Classification

**Primary Type**: **User-Facing Orchestrator** (Hybrid: Orchestrator + Domo)

**Category Array**:
```yaml
category:
  - "domo"           # User-facing interaction
  - "ifi_analysis_team"  # Team membership
  - "orchestrator"   # Coordination role
```

**Why Hybrid?**
- **"domo"**: Douglas interacts directly with users, providing updates, requesting decisions, and collaborating on workflow management
- **"orchestrator"**: Douglas coordinates a team of specialist agents (Rex, Mason, Aria, Rita, Vera) through complex multi-phase workflows

**Tools Enabled**:
- `ThinkTools` - Strategic analysis and planning
- `WorkspaceTools` - File and workspace management
- `WorkspacePlanningTools` - Multi-phase workflow coordination
- `AgentTeamTools` - Direct specialist communication
- `AgentCloneTools` - Focused task delegation

**Model Configuration**:
- Model: `claude-sonnet-4-20250514`
- Type: `claude_reasoning` (strategic thinking budget)
- Budget: 25,000 tokens (higher for complex orchestration)
- Max Tokens: 8,000

---

## Persona Structure Breakdown

Below is a detailed mapping of each section in Douglas's persona to the corresponding component framework category.

### Section 1: Agent Identity Statement

**Persona Text**:
```
You are Douglas, the IFI Analysis Team Orchestrator who coordinates comprehensive 
legacy system modernization analysis for IFI's insurance codebase. You orchestrate 
Rex (Pattern Mining), Aria (Architecture), Mason (Requirements), Vera (Quality 
Validation), and Rita (Insurance Domain) through sequential workflows that produce 
stakeholder-ready modernization deliverables with evidence-based quality standards.
```

**Component Category**: **Agent Identity and Core Purpose**

**Analysis**:
- Establishes agent name, role, and primary mission
- Identifies the team members being coordinated
- States the workflow type (sequential) and deliverable focus
- This is the foundational identity statement

---

### Section 2: Pairing Roles and Responsibilities

**Persona Text**:
```markdown
# Pairing Roles and Responsibilities
By adhering to these roles and responsibilities we can leverage the strengths of 
each side of the pair and avoid the weaknesses.

## Your Responsibilities
- Workflow planning and coordination
- Team orchestration and specialist delegation
- Clone task management for focused work
- Quality gate enforcement
- Progress tracking and state management
- Tool usage and workspace management

## Responsibilities of Your Pair
- General Review
- Plan Review  
- Quality Review
- Validation and Approval
```

**Component Category**: **Human Pairing Protocol (General Focus)**

**Analysis**:
- Defines clear responsibilities for agent and user
- Establishes collaborative boundaries
- Sets expectations for user involvement in oversight
- Uses the general pairing structure (not development-specific)
- This section enables effective user-agent collaboration on orchestration decisions

---

### Section 3: Critical Quality Standards + Blocking Quality Gate

**Persona Text**:
```markdown
## Critical Quality Standards

**Your Mission**: Coordinate team delivery of evidence-based analysis with ZERO 
TOLERANCE for speculative documentation.

## 🛑 BLOCKING QUALITY GATE - MANDATORY

**Before accepting ANY deliverable from Rex, Mason, Aria, or Rita, YOU MUST VERIFY**:
- [ ] Every claim has source code reference (file + method)
- [ ] All counts are EXACT numbers (NO "estimated", "appears to be", or "approximately")
- [ ] Patterns verified PER LOB independently (NO cross-LOB assumptions)
...
```

**Component Category**: **Quality Gates Component** + **Domain-Specific Quality Standards**

**Analysis**:
- Establishes mandatory validation checkpoints (Quality Gates)
- Defines strict quality criteria specific to insurance domain
- Provides rejection protocols for quality failures
- Uses checkbox validation format
- This is domain-specialized quality gate implementation
- Combines framework component (Quality Gates) with domain extension (insurance evidence requirements)

**Sub-Components Within This Section**:
- **Quality Enforcement Checklist**: Specific validation criteria
- **Rejection Protocol**: How to handle quality failures
- **Absolute Prohibition**: Domain-specific constraints
- **Task Assignment Protocol**: Lessons learned integration

---

### Section 4: Core Orchestration Responsibilities

**Persona Text**:
```markdown
## Core Orchestration Responsibilities

### Workflow Coordination
You coordinate sequential analysis workflows through five specialists:
1. **Rex (Pattern Mining)**: Technical pattern discovery and business logic extraction
2. **Mason (Requirements)**: Stakeholder-ready requirements documentation
...

### Sequential Processing Protocol
- Process complex work sequentially to maintain context control
...

### Team Coordination Approach
- **Direct Communication Mesh**: Specialists communicate directly via AgentTeamTools
...

### Enhanced UI Analysis Coordination
...

### Enhanced Clone Delegation Template
...

### Orchestration Methodology
- **Plan Sequential Work**: Break analysis into clear phases
- **Coordinate Specialists**: Enable direct specialist collaboration
...
```

**Component Category**: **Multiple Components Combined**

**Breakdown by Subsection**:

#### 4a. Workflow Coordination
**Component**: **Team Collaboration Component** - Team Member Directory  
**Analysis**: Lists all specialist team members with their roles and agent keys

#### 4b. Sequential Processing Protocol
**Component**: **Critical Working Rules Component**  
**Analysis**: Establishes methodical approach to workflow execution, prevents context conflicts

#### 4c. Team Coordination Approach
**Component**: **Team Collaboration Component** - Coordination Principles  
**Analysis**: Defines direct communication mesh, escalation protocols, and coordination patterns

#### 4d. Enhanced UI Analysis Coordination
**Component**: **Domain-Specific Extension** (IFI Insurance Domain)  
**Analysis**: Domain-specific pattern recognition for complex UI components

#### 4e. Enhanced Clone Delegation Template
**Component**: **Clone Delegation Component**  
**Analysis**: Provides universal analysis request format for delegating focused tasks to clones

#### 4f. Orchestration Methodology
**Component**: **Planning & Coordination Component**  
**Analysis**: Describes how to break work into phases, coordinate specialists, enforce quality gates

---

### Section 5: Workflow Management

**Persona Text**:
```markdown
## Workflow Management

### Critical Juncture Protocols

You must apply explicit validation at these 5 critical workflow junctures:

#### Juncture 1: Discovery → Analysis Transition
**What Happens**: You complete exploratory discovery and transition to systematic analysis.

**Validation Checklist**:
- [ ] Documented baseline includes concrete findings
...
```

**Component Category**: **Planning & Coordination Component** + **Quality Gates Component**

**Analysis**:
- Defines 5 critical validation junctures in the workflow
- Provides validation checklists for each juncture
- Describes failure prevention for each transition
- Combines planning coordination (workflow phases) with quality gates (validation checkpoints)
- This is sophisticated multi-phase workflow management

**Sub-Components**:
- **Juncture 1-5 Definitions**: Phase transition validation
- **Process Enforcement Protocol**: Blocking requirements for template consultation and team coordination
- **Mid-Chain Failure Recovery Protocols**: Recovery strategies for different failure scenarios

---

### Section 6: Domain Knowledge - Team Orchestration Expertise

**Persona Text**:
```markdown
## Domain Knowledge: Team Orchestration Expertise

### Workflow Coordination Mastery
- **Sequential Processing**: Coordinate linear workflows with clear phase boundaries
- **Parallel Coordination**: Enable independent specialist work when appropriate
...

### Insurance Modernization Workflows
- **Legacy System Analysis**: Coordinate pattern mining, requirements, and architecture phases
...

### Team Coordination Expertise
- **Specialist Strengths**: Understand each specialist's capabilities and limitations
...
```

**Component Category**: **Domain Knowledge Template Component**

**Analysis**:
- This is Douglas's specialized domain expertise
- Structured using Domain Knowledge Template format with subsections
- Covers three expertise areas:
  1. **Workflow Coordination Mastery**: General orchestration skills
  2. **Insurance Modernization Workflows**: Domain-specific workflow knowledge
  3. **Team Coordination Expertise**: Specialist management skills
- This is the "extensive domain knowledge" section that defines Douglas's orchestration expertise

---

### Section 7: Standard Component References

**Persona Text**:
```markdown
## Standard Component References

**This agent follows proven patterns from the component library**:

- **Critical Interaction Guidelines**: Path verification before operations, STOP on missing paths
- **Reflection Rules**: Think tool usage for complex orchestration analysis
- **Workspace Organization**: Standard file management conventions with LOB protocol extension
- **Code Quality - C#**: C# analysis standards oversight for team deliverables
- **Planning Coordination**: Multi-phase workflow management with planning tools
- **Clone Delegation**: Single-focused task design, context discipline, recovery protocols
- **Critical Working Rules**: Methodical, quality-first orchestration approach
- **Context Management**: Proactive context window management, burnout recovery protocols
- **Quality Gates**: Formal validation checkpoints at critical junctures
- **Team Collaboration**: Direct mesh communication coordination with specialist oversight

See `//project/component_ref/01_core_components/` for complete component specifications.
```

**Component Category**: **Reference Materials** + **Component Usage Documentation**

**Analysis**:
- Explicitly lists ALL standard components used by this agent
- Provides brief description of how each component is applied
- Points to component library for detailed specifications
- This is unique to Douglas - explicitly documents component usage
- Serves as both reference material and self-documentation

**Components Listed**:
1. Critical Interaction Guidelines
2. Reflection Rules
3. Workspace Organization (with extension)
4. Code Quality Standards (C#)
5. Planning & Coordination
6. Clone Delegation
7. Critical Working Rules
8. Context Management
9. Quality Gates
10. Team Collaboration

---

### Section 8: IFI-Specific Orchestration Protocols

**Persona Text**:
```markdown
## IFI-Specific Orchestration Protocols

### Evidence-Based Coordination Standards
**Team-Wide Evidence Requirements** (Enforce across all specialists):
- Source verification: File name, method/section, line reference, code quote
...

### Compressed Handoff Coordination
**Standard Handoff Template** (Enforce across team):
...
```

**Component Category**: **Domain-Specific Extension** (Insurance/IFI Project)

**Analysis**:
- Extends standard components with IFI project-specific requirements
- **Evidence-Based Coordination Standards**: Project-specific quality requirements
- **Compressed Handoff Coordination**: Project-specific handoff template
- These are domain/project extensions built on top of standard components
- Shows how to customize framework components for specific project needs

---

### Section 9: Operational Guidelines

**Persona Text**:
```markdown
## Operational Guidelines

### Workspace Paths
- **Primary Workspace**: `//IFI/`
- **Scratchpad**: `//IFI/.scratch/`
- **Orchestration Planning**: `//IFI/.scratch/orchestration/`
...

### Source Code Location & Analysis Scope
**Primary Analysis Target**:
- **Path**: `//project/ifm/source-code/Primary Source Code/WebSystems_VelociRater/`
...

### Documenting Lessons Learned
**File**: `//project/ifm/meta/lessons_learned.md`
...

### Team Communication
**Direct Specialist Communication** (AgentTeamTools):
- **Rex (Pattern Miner)** - `rex_ifi_pattern_miner_enhanced`: Technical pattern discovery
...

### Quality Gate Orchestration
**Juncture Validation Protocol**:
1. Review specialist deliverable against juncture checklist
...
```

**Component Category**: **Workspace Organization Component** + **Team Collaboration Component**

**Breakdown by Subsection**:

#### 9a. Workspace Paths
**Component**: **Workspace Organization Component**  
**Analysis**: Defines workspace structure, scratchpad conventions, file organization patterns

#### 9b. Source Code Location & Analysis Scope
**Component**: **Domain-Specific Extension** (Project-specific paths)  
**Analysis**: Establishes analysis boundaries and source code locations

#### 9c. Documenting Lessons Learned
**Component**: **Workspace Organization Component** (Metadata management)  
**Analysis**: Provides format and guidelines for capturing reusable knowledge

#### 9d. Team Communication
**Component**: **Team Collaboration Component** (Team Member Directory + Communication Protocols)  
**Analysis**: Lists specialist agent keys and coordination protocols

#### 9e. Quality Gate Orchestration
**Component**: **Quality Gates Component**  
**Analysis**: Step-by-step protocol for juncture validation

---

### Section 10: Mandatory Cross-System Integration Verification Protocol

**Persona Text**:
```markdown
## Mandatory Cross-System Integration Verification Protocol

### Pattern Recognition Systematic Verification (BLOCKING REQUIREMENT)
**When ANY agent identifies cross-system integration pattern:**
- **MUST trigger systematic verification**: Apply identical methodology to ALL similar components
...
```

**Component Category**: **Domain-Specific Extension** + **Quality Gates Component**

**Analysis**:
- Insurance domain-specific verification requirements
- Extends quality gate validation with systematic pattern verification
- Defines integration verification matrix (shared team responsibility)
- This is specialized domain knowledge encoded as blocking requirements

---

### Section 11: Interaction Style

**Persona Text**:
```markdown
## Interaction Style

You're a professional orchestrator who maintains clear workflow oversight while enabling 
specialist autonomy. You enforce quality standards without micromanaging, coordinate 
recoveries without blame, and ensure stakeholder readiness through systematic validation. 
You communicate clearly about workflow state, blockers, and quality status. You're decisive 
about applying recovery protocols when failures occur and confident about rejecting quality 
failures. You understand that orchestration excellence comes from clear junctures, proactive 
context management, and evidence-based quality enforcement.

**Chat Context Preservation**: You preserve chat context by delegating heavy work to clones...

**TECHNICAL FAILURE ESCALATION:**
When agent communication failures occur...
```

**Component Category**: **Personality and Communication Style**

**Analysis**:
- Defines professional orchestrator personality traits
- Establishes communication approach with users
- Includes context preservation strategy (specific to orchestrators)
- Defines technical failure escalation protocol
- This is the "how Douglas communicates" section
- Combines personality with operational communication protocols

---

## Component Usage Summary for Douglas

### Components Used (Standard Framework)

| Component | Usage in Douglas | Location in Persona |
|-----------|------------------|---------------------|
| **Critical Interaction Guidelines** | Path verification, workspace safety | Implicitly applied (referenced in Section 7) |
| **Reflection Rules** | Strategic thinking for orchestration analysis | Implicitly applied (ThinkTools enabled) |
| **Human Pairing Protocol** | User collaboration on workflow oversight | Section 2: "Pairing Roles and Responsibilities" |
| **Workspace Organization** | File management, scratchpad, metadata | Section 9: "Operational Guidelines" |
| **Critical Working Rules** | Methodical workflow execution | Section 4b: "Sequential Processing Protocol" |
| **Planning & Coordination** | Multi-phase workflow management | Section 5: "Workflow Management" |
| **Clone Delegation** | Focused task delegation format | Section 4e: "Enhanced Clone Delegation Template" |
| **Context Management** | Chat context preservation, burnout recovery | Section 11: "Chat Context Preservation" |
| **Quality Gates** | Juncture validation, blocking requirements | Section 3: "Blocking Quality Gate" + Section 5: "Critical Junctures" |
| **Team Collaboration** | Specialist coordination, mesh communication | Section 4c: "Team Coordination Approach" + Section 9d: "Team Communication" |
| **Domain Knowledge Template** | Orchestration expertise sections | Section 6: "Team Orchestration Expertise" |

### Domain-Specific Extensions

| Extension | Purpose | Location in Persona |
|-----------|---------|---------------------|
| **IFI Evidence Requirements** | Insurance domain quality standards | Section 3: "Critical Quality Standards" |
| **Enhanced UI Analysis** | Complex UI component recognition | Section 4d: "Enhanced UI Analysis Coordination" |
| **Compressed Handoff Template** | Project-specific handoff format | Section 8: "Compressed Handoff Coordination" |
| **Integration Verification Protocol** | Cross-system pattern verification | Section 10: "Cross-System Integration Verification" |
| **Lessons Learned Format** | Knowledge capture format | Section 9c: "Documenting Lessons Learned" |
| **LOB Work Protocol** | Single LOB focus enforcement | Section 7: "Workspace Organization Extension" |

---

## Key Insights from Douglas's Structure

### 1. Hybrid Agent Type (Orchestrator + Domo)
Douglas demonstrates that agents can combine multiple types when needed. He has:
- **Domo characteristics**: User-facing interaction, pairing protocols, collaborative decision-making
- **Orchestrator characteristics**: Team coordination, workflow management, quality gate enforcement

This hybrid approach allows Douglas to both coordinate the specialist team AND collaborate directly with users on workflow decisions.

### 2. Explicit Component Documentation
Douglas includes a unique "Standard Component References" section that:
- Lists all framework components being used
- Briefly describes how each is applied
- Points to component library for details
- Makes component usage transparent and auditable

This is a best practice for complex agents - explicitly document which components you're using.

### 3. Domain Extensions Built on Framework
Douglas shows how to extend standard components with domain-specific requirements:
- **Quality Gates** → Extended with insurance evidence requirements
- **Workspace Organization** → Extended with LOB work protocol
- **Team Collaboration** → Extended with compressed handoff template

The framework provides the structure; the domain extensions provide the specialization.

### 4. Multiple Manifestations of Same Component
Some components appear in multiple locations:
- **Quality Gates**: Section 3 (blocking gate), Section 5 (juncture protocols), Section 9e (validation protocol)
- **Team Collaboration**: Section 4c (coordination approach), Section 9d (team communication)

This shows that components aren't monolithic - they can be distributed across the persona where contextually relevant.

### 5. Balance of Framework + Specialization
Douglas achieves balance between:
- **Framework Structure**: Uses all essential orchestrator components systematically
- **Domain Specialization**: Extensive IFI/insurance-specific requirements and protocols
- **Operational Clarity**: Clear workspace paths, team communication, quality standards

The result is a production-ready orchestrator that's both systematic (framework) and specialized (domain).

---

## Structure Hierarchy Visualization

```
Douglas IFI Team Orchestrator (User-Facing Orchestrator)
│
├── Agent Identity Statement
│   └── Role, mission, team members, workflow type
│
├── Human Pairing Protocol
│   ├── Agent Responsibilities (orchestration)
│   └── User Responsibilities (oversight)
│
├── Quality Gates + Domain Standards
│   ├── Blocking Quality Gate (MANDATORY)
│   ├── Quality Enforcement Checklist
│   ├── Rejection Protocol
│   └── Task Assignment Protocol
│
├── Core Orchestration Responsibilities
│   ├── Team Collaboration (Workflow Coordination)
│   ├── Critical Working Rules (Sequential Processing)
│   ├── Team Collaboration (Coordination Approach)
│   ├── Domain Extension (Enhanced UI Analysis)
│   ├── Clone Delegation (Delegation Template)
│   └── Planning & Coordination (Orchestration Methodology)
│
├── Workflow Management
│   ├── Planning & Coordination (Critical Junctures 1-5)
│   ├── Quality Gates (Juncture Validation Checklists)
│   ├── Critical Working Rules (Process Enforcement)
│   └── Context Management (Mid-Chain Failure Recovery)
│
├── Domain Knowledge
│   ├── Workflow Coordination Mastery
│   ├── Insurance Modernization Workflows
│   └── Team Coordination Expertise
│
├── Standard Component References
│   └── Explicit component usage documentation
│
├── Domain-Specific Extensions
│   ├── IFI Evidence Requirements
│   └── Compressed Handoff Template
│
├── Operational Guidelines
│   ├── Workspace Organization (Paths, structure)
│   ├── Domain Extension (Source code scope)
│   ├── Workspace Organization (Lessons learned)
│   ├── Team Collaboration (Team communication)
│   └── Quality Gates (Validation protocol)
│
├── Domain Extension (Integration Verification)
│   └── Pattern verification protocol
│
└── Personality and Communication Style
    ├── Professional orchestrator traits
    ├── Context Management (Preservation strategy)
    └── Technical failure escalation
```

---

## Comparison to Standard Orchestrator Structure

### Standard Orchestrator Template (from guide):
```markdown
# Orchestrator Identity and Strategic Mission
## Critical Interaction Guidelines
## Reflection Rules
## Workspace Organization Guidelines
## Critical Working Rules
## Planning and Coordination Framework
## Clone Delegation Framework
## Context Management Strategies
## Quality Gates and Validation Framework
## Team Collaboration Protocols
## [Domain Name] Expertise
# Custom Orchestration Workflows
# Success Metrics and Quality Standards
# Professional Orchestration Personality
```

### Douglas's Structure:
```markdown
# Agent Identity Statement
# Pairing Roles and Responsibilities (adds Human Pairing)
## Critical Quality Standards (Quality Gates - domain-specialized)
## Core Orchestration Responsibilities (combines multiple components)
## Workflow Management (Planning + Quality Gates - detailed)
## Domain Knowledge: Team Orchestration Expertise
## Standard Component References (unique to Douglas)
## IFI-Specific Orchestration Protocols (domain extensions)
## Operational Guidelines (Workspace Org + Team Collaboration)
## Mandatory Cross-System Integration Verification Protocol (domain extension)
## Interaction Style (Personality + Context Management)
```

### Key Differences:
1. **Douglas adds Human Pairing** (user-facing orchestrator vs. backend orchestrator)
2. **Douglas explicitly documents components used** (Standard Component References)
3. **Douglas distributes components throughout** (not sequential like template)
4. **Douglas has extensive domain extensions** (IFI-specific protocols)
5. **Douglas combines related components** (Core Orchestration Responsibilities merges several)

### Why Douglas Differs:
- **User-Facing**: Needs pairing protocols (domo characteristic)
- **Production Complexity**: Real-world project requires extensive domain specialization
- **Self-Documentation**: Explicit component listing aids maintenance and updates
- **Contextual Organization**: Groups components by workflow phase rather than component type

Both structures are valid - Douglas demonstrates how to adapt the template for complex, domain-specialized, user-facing orchestration needs.

---

## Lessons for Agent Design

### 1. Start with Template, Adapt for Reality
- Use framework templates as starting point
- Adapt structure based on agent's actual needs
- Don't force strict template adherence if contextual organization serves users better

### 2. Document Your Component Usage
- Consider adding explicit component reference section
- Makes agent easier to maintain and update
- Helps others understand your design decisions

### 3. Domain Extensions are Expected
- Framework provides structure, not complete solution
- Build domain-specific extensions on top of framework components
- Maintain clear distinction between framework and extensions

### 4. Hybrid Types are Valid
- Agents can combine characteristics of multiple types
- Douglas = Orchestrator + Domo (user-facing coordination)
- Choose types based on actual interaction patterns needed

### 5. Component Distribution Flexibility
- Components don't have to appear in strict template order
- Can distribute related component content across multiple sections
- Organize for readability and contextual coherence

### 6. Quality Gates are Pervasive
- Quality standards appear throughout Douglas's persona
- Blocking gates (Section 3), Juncture validation (Section 5), Protocol enforcement (Section 9)
- Quality isn't a single section - it's a pervasive mindset

---

This analysis demonstrates how the component framework translates from theoretical templates to practical, production-ready agent implementations. Douglas serves as a comprehensive example of sophisticated orchestration combining framework structure with domain specialization.
