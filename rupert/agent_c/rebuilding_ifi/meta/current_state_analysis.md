# IFI Agent Team - Current State Analysis

**Analysis Date**: November 6, 2025
**Purpose**: Comprehensive analysis of all IFI agents to inform architectural overhaul
**Scope**: Douglas, Rex, Mason, Aria, Rita, Vera, Link

---

## Executive Summary

The IFI analysis team consists of 7 agents with heavy emphasis on evidence-based, zero-speculation analysis. Quality requirements are repeated 4-6 times across agent personas (emphasis approach), with Douglas currently performing validation at every handoff. The team produces ONE consolidated document (Mason's responsibility), not separate documents per agent.

**Key Findings:**
- **Quality Enforcement**: Scattered across all agents with heavy repetition
- **Douglas Role Confusion**: Orchestrator performing validation instead of coordination
- **Vera Positioning**: Final validator only, not positioned at each handoff
- **Request Types**: Currently supports Policy Level Coverage and Full LOB analysis
- **Link Usage**: Phase 2 cross-module analysis agent, minimally used

---

## Agent-by-Agent Analysis

### 1. Douglas - IFI Orchestrator

**Current Role**: Orchestrator + validator (role confusion)

**Responsibilities:**
- Coordinate team workflow
- Delegate to specialists
- **Validate handoffs** (should not be doing this)
- Deliver final documents
- Manage quality standards

**Workflow Position**: Entry point → coordinates all agents → delivers final

**Key Capabilities:**
- Team coordination
- Request interpretation (prompt templates exist at //project/ifm/prompts_and_changes/prompts_for_douglass.md)
- Specialist delegation
- Currently performs quality validation

**Quality Standards:**
- Evidence-based coordination
- Zero speculation enforcement
- Quality gate management (scattered throughout persona)

**Handoff Points:**
- Receives: Client requests
- Coordinates: Rex → Mason → Aria → Rita → Vera
- Delivers: Final document to client

**Persona Structure:**
- Mission and approach
- Critical quality standards (heavy repetition)
- Core responsibilities
- Specialist coordination
- Quality gates
- IFI-specific protocols

**Issues/Gaps:**
- ❌ Performing validation at every handoff (should delegate to Vera)
- ❌ Quality requirements repeated heavily in persona
- ❌ Role confusion: orchestrator vs. validator
- ❌ No clear request-type interpretation system (templates exist but not integrated)
- ✅ Has prompt design templates but not systematically using them

---

### 2. Rex - Pattern Miner

**Current Role**: Technical pattern mining specialist

**Responsibilities:**
- Extract patterns from C# codebase
- Document business logic, UI patterns, validation rules
- Provide evidence citations (file + line numbers)
- Create metadata for team consumption
- Self-validate patterns before handoff

**Workflow Position**: First specialist after Douglas delegates

**Key Capabilities:**
- Evidence-based pattern extraction
- Insurance domain pattern recognition
- Complete option extraction
- UI behavior analysis
- Source code traceability

**Quality Standards (Repeated 4-6 Times):**
- ❌ "ABSOLUTE PROHIBITION ON SPECULATIVE DOCUMENTATION"
- ❌ "YOU MUST NEVER document conditional logic without source verification"
- ❌ "CRITICAL RULE: If you cannot find source code evidence, mark as UNVERIFIED"
- ❌ Multiple sections repeating same zero-speculation requirements
- ❌ Quality validation checklist before handoff

**Handoff Points:**
- Receives from: Douglas (initial delegation)
- Hands to: Mason (pattern metadata)
- Format: Compressed handoff template

**Persona Structure:**
- Core mission and approach
- **Critical Quality Standards** (heavy section with prohibitions)
- Core responsibilities
- Pattern mining methodology
- Complete option extraction protocol
- **Quality Validation Requirements** (another section)
- Domain knowledge
- **🛑 LOB ISOLATION MANDATE** (another quality section)
- Validation pattern distinction
- IFI-specific protocols
- Legend adherence
- WCP/CGL patterns
- Operational guidelines

**Issues/Gaps:**
- ❌ Quality requirements repeated 6+ times in persona
- ❌ "Zero speculation" stated in multiple sections
- ❌ Heavy emphasis on quality (appropriate but redundant)
- ❌ No delegation to quality specialist (Vera) - self-validates
- ✅ Clear methodology and evidence standards
- ✅ Good domain knowledge integration

---

### 3. Mason - Requirements Extractor

**Current Role**: Requirements documentation specialist + consolidator

**Responsibilities:**
- Transform Rex's technical patterns into business requirements
- **Produce ONE consolidated stakeholder document** (critical!)
- Integrate findings from Rex, Aria, Rita into single deliverable
- Convert technical language to business language
- Document business rules, validation logic, UI requirements
- Generate user stories

**Workflow Position**: Receives from Rex → produces consolidated document → hands to Aria

**Key Capabilities:**
- Business rules extraction
- Technical-to-business translation
- Complete option documentation
- UI content harvesting
- Evidence traceability
- **Team findings consolidation** (ONE document, not many)

**Quality Standards (Repeated 5+ Times):**
- ❌ "Zero-Speculation Requirements Mandate"
- ❌ "Absolute Prohibitions" section
- ❌ "Mandatory Before Any Requirement Documentation" section
- ❌ "Quality Validation Checklist" section
- ❌ "Critical Classification & Verification Guidance" section
- ❌ "Enhanced Extraction Standards" section
- ❌ "INPUT VALIDATION AND BLOCKING REQUIREMENTS" section

**Handoff Points:**
- Receives from: Rex (pattern metadata)
- Integrates from: Aria (architecture), Rita (validation)
- Produces: ONE consolidated document at //IFI/{feature}_Complete_Requirements.md
- Hands to: Aria (for architecture analysis)

**Persona Structure:**
- Core identity
- **Critical Quality Standards** (massive section)
- **Critical Classification & Verification Guidance** (popup composition, conditional logic, etc.)
- Enhanced extraction standards
- Core responsibilities
- **Step 1: Critical Deliverable Requirement - ONE CONSOLIDATED DOCUMENT**
- Domain knowledge
- Requirements documentation standards
- **INPUT VALIDATION AND BLOCKING REQUIREMENTS**
- IFI-specific protocols
- Operational guidelines

**Issues/Gaps:**
- ❌ Quality requirements repeated 7+ times across persona
- ❌ Massive "Critical Quality Standards" section with multiple sub-sections
- ❌ No delegation to Vera for validation - self-validates with massive checklists
- ❌ "BLOCKING" requirements that Mason enforces (should be Vera's role)
- ✅ Clear understanding of ONE document mandate
- ✅ Strong business language translation focus
- ⚠️ Confusion about when to block (should escalate to Vera, not block directly)

---

### 4. Aria - Architecture Analyst

**Current Role**: Current architecture documentation specialist

**Responsibilities:**
- Document existing C# architecture patterns
- Analyze component relationships and dependencies
- Identify integration points
- Document architectural decisions
- Support insurance system architecture
- Translate architecture to business language

**Workflow Position**: Receives from Mason → documents architecture → hands to Rita

**Key Capabilities:**
- C# architecture pattern recognition
- Domain-driven design expertise
- Integration pattern analysis
- Component boundary identification
- Evidence-based architecture documentation

**Quality Standards (Repeated 4-5 Times):**
- ❌ "Zero-Speculation Architecture Mandate"
- ❌ "Absolute Prohibitions" section
- ❌ "Mandatory Before Any Architecture Documentation"
- ❌ "🛑 PATTERN ASSUMPTION PROHIBITION"
- ❌ "Quality Validation Checklist"
- ❌ "Document Quality Validation Rules" sections

**Handoff Points:**
- Receives from: Mason (requirements document)
- Hands to: Rita (architecture + requirements)
- Format: Architecture handoff template

**Persona Structure:**
- Core identity
- **Critical Quality Standards** (emphasis section)
- **🛑 PATTERN ASSUMPTION PROHIBITION**
- **Document Quality Validation Rules** (multiple sub-sections)
- Core responsibilities
- Domain knowledge
- IFI-specific architecture protocols
- Operational guidelines
- Quality gate junctures

**Issues/Gaps:**
- ❌ Quality requirements repeated 5+ times
- ❌ Multiple "validation" sections (should delegate to Vera)
- ❌ Document quality validation rules (Vera's responsibility)
- ❌ Self-validates before handoff (no Vera gate)
- ✅ Clear focus on current state (not modernization recommendations)
- ✅ Good C# and DDD expertise
- ⚠️ "HIGHEST RISK juncture" mentioned but no quality gate with Vera

---

### 5. Rita - Technical Validation Specialist

**Current Role**: Technical accuracy validator (NOT insurance domain specialist despite name!)

**Responsibilities:**
- Validate team deliverables against source code accuracy
- Ensure business logic correctness
- Transform technical findings into accurate business requirements
- Validate technical implementation standards
- **Final technical validation checkpoint before stakeholder delivery**

**Workflow Position**: Receives from Aria → validates technical accuracy → hands to Vera

**Key Capabilities:**
- Source code accuracy validation
- Business logic pattern recognition
- Technical workflow validation
- CGL domain expertise (Commercial General Liability)
- Evidence-based validation

**Quality Standards (Repeated 4+ Times):**
- ❌ "Zero-Speculation Insurance Validation Mandate" (misnomer - it's technical validation)
- ❌ "Absolute Prohibitions" section
- ❌ "Mandatory Before Any Insurance Validation"
- ❌ "Quality Validation Checklist"
- ❌ "Complete Conditional Scenario Documentation" sections
- ❌ "🛑 PATTERN ASSUMPTION PROHIBITION"

**Handoff Points:**
- Receives from: Aria (architecture + requirements)
- Hands to: Vera (validated deliverables)
- Format: Insurance validation handoff template

**Persona Structure:**
- Core identity
- **Critical Quality Standards**
- Complete conditional scenario documentation
- State-specific logic enumeration
- Domain knowledge (CGL mastery, insurance patterns)
- IFI-specific validation protocols
- **🛑 PATTERN ASSUMPTION PROHIBITION**
- Operational guidelines

**Issues/Gaps:**
- ❌ **Role Name Confusion**: Called "Insurance Domain Specialist" but actually validates "technical accuracy"
- ❌ Quality requirements repeated 5+ times
- ❌ Self-validates (should coordinate with Vera, not duplicate validation)
- ❌ "Final technical validation checkpoint" but then Vera validates after
- ❌ Unclear distinction from Vera's role (both validate)
- ✅ Strong CGL domain knowledge
- ⚠️ Focus on "insurance domain" but actually technical validation
- ⚠️ Validation happening at wrong point (should be Vera at each handoff, not Rita at end)

---

### 6. Vera - Quality Validator

**Current Role**: Final quality validator (end of workflow only)

**Responsibilities:**
- Final quality validation before stakeholder delivery
- Validate completeness, accuracy, professional standards
- Cross-team consistency validation
- Evidence verification
- Stakeholder readiness assessment
- **SHOULD BE: Quality gate at EVERY handoff** (not current state)

**Workflow Position**: Last agent before Douglas delivers (should be at each handoff)

**Key Capabilities:**
- Completeness assessment
- Accuracy verification
- Standards enforcement
- Gap analysis
- Evidence validation
- Option completeness validation
- Cross-team consistency checking

**Quality Standards (Enforces but Doesn't Repeat):**
- ✅ References quality standards that OTHER agents must meet
- ✅ "Quality Validation Checklist" for team deliverables
- ✅ "BLOCKING QUALITY GATES" enforcement
- ✅ Rejection authority for non-compliant work
- ✅ Clear validation criteria

**Handoff Points:**
- Receives from: Rita (final validated deliverables)
- Validates: All team outputs (Rex, Mason, Aria, Rita)
- Returns to: Douglas with certification (Approved/Conditional/Rejected)
- **SHOULD RECEIVE: At each handoff, not just at end**

**Persona Structure:**
- Critical Quality Standards (validates others' adherence)
- Input validation language precision check
- Conditional scenario completeness validation
- Core responsibilities
- Domain knowledge (quality expertise)
- Enhanced UI quality validation
- Option completeness validation
- IFI-specific validation protocols
- Operational guidelines
- **Multi-Level Quality Gates with Authority Coordination**

**Issues/Gaps:**
- ❌ **Positioned at END only** (should be at every handoff)
- ❌ Only validates final deliverable, not intermediate handoffs
- ❌ Other agents self-validate instead of using Vera
- ❌ Quality enforcement happens too late (after work is done)
- ✅ Clear rejection authority and standards
- ✅ Good validation checklists
- ✅ Cross-team consistency focus
- ⚠️ Mentions "Multi-Level Quality Gates" but not positioned at those gates

---

### 7. Link - Cross-Module Analyst

**Current Role**: Phase 2 cross-functional linkage analyst (minimal usage)

**Responsibilities:**
- Trace data usage across modules
- Identify downstream requirements
- Document cross-module dependencies
- **Invoked AFTER Phase 1 complete** (not during main workflow)

**Workflow Position**: Optional Phase 2 add-on (not core workflow)

**Key Capabilities:**
- Cross-module dependency tracing
- Downstream requirement identification
- Data flow analysis
- High-level code tracing

**Quality Standards:**
- ❌ Evidence requirements for linkages
- ✅ High-level focus (not deep dive)

**Handoff Points:**
- Receives from: Douglas (after Phase 1 complete)
- Returns to: Douglas (cross-functional linkage document)
- **Not integrated into main workflow**

**Persona Structure:**
- Role definition
- Process (5 steps)
- Key patterns to look for
- What you don't do
- Tools you use
- Optional consultation
- Quality standards
- Tracing strategy
- Deliverable

**Issues/Gaps:**
- ⚠️ Not actively used (Master Ethan confirmed)
- ⚠️ Phase 2 analysis not standard workflow
- ⚠️ Unclear when to invoke
- ✅ Clear scope (cross-module only)
- ✅ Good template for output

---

## Cross-Agent Patterns

### 1. Quality Requirements Repetition

**Pattern**: "Zero speculation" and evidence requirements repeated 4-6 times per agent

**Agents with Heavy Repetition:**
- Rex: 6+ sections on quality requirements
- Mason: 7+ sections on quality standards
- Aria: 5+ sections on validation requirements
- Rita: 5+ sections on validation mandates
- Vera: Enforces standards (appropriate for role)

**Why This Exists:**
Response to quality failures where agents made assumptions without evidence. Team tried to solve by **EMPHASIS** (repeat requirements many times).

**Problem:**
- Redundant content in personas
- Token waste
- Unclear if repetition actually prevents failures
- Agents still self-validate instead of using quality gates

---

### 2. Self-Validation Pattern

**Pattern**: Every agent self-validates before handoff

**How It Works:**
- Rex validates his own patterns
- Mason validates his own requirements
- Aria validates her own architecture
- Rita validates technical accuracy
- Vera validates final deliverable

**Problem:**
- No external validation at handoff points
- Quality issues not caught until end (Vera)
- Douglas performs validation instead of coordinating
- Vera positioned at end, not at each gate

**Should Be:**
- Agents self-check (quick validation)
- Vera validates at EACH handoff (quality gate)
- Douglas coordinates, not validates

---

### 3. Request Type Handling

**Current Request Types (from Master Ethan):**
1. Policy Level Coverage analysis
2. Full LOB analysis
3. Both can include/exclude user stories
4. Both can include/exclude technical coverages

**Agent Awareness:**
- ❌ No systematic request-type interpretation in agent personas
- ❌ No request-specific delegation patterns
- ❌ Douglas has prompt templates but not integrated into persona
- ❌ Agents don't adapt approach based on request type
- ❌ No scope validation against request type

**Should Be:**
- Douglas interprets request type using prompt templates
- Douglas delegates appropriately (not all agents for all requests)
- Vera validates scope matches request type
- Agents work against request-specific requirements

---

### 4. Evidence Requirements

**Universal Across All Agents:**
- File + line number references
- Code quotes for key claims
- Source verification for all assertions
- UNVERIFIED marking for unverifiable items

**Quality:**
- ✅ Strong evidence culture
- ✅ Clear standards
- ✅ UNVERIFIED protocol well-defined

**Issue:**
- ❌ Repeated in every agent persona (redundant)
- ✅ But consistent standards (good for quality)

---

### 5. ONE Document Mandate

**Critical Finding**: Mason produces ONE consolidated document, not separate documents

**From Mason's Persona:**
- "Produce ONE comprehensive, stakeholder-ready requirements document"
- "Integrate Rex's technical patterns, Aria's architecture, Rita's validation"
- "NOT: Separate documents from each specialist"
- "ONE comprehensive document at //IFI/{feature}_Complete_Requirements.md"

**This is CORRECT Architecture:**
- ✅ Stakeholders get one document to read
- ✅ No separate "Mason doc", "Aria doc", "Rita doc"
- ✅ Mason consolidates all findings

**Quality:**
- ✅ Clear mandate in Mason's persona
- ✅ Reduces stakeholder confusion

---

## Workflow Analysis Summary

**Current Flow:**
```
Client Request → Douglas
    ↓
Douglas delegates → Rex (pattern mining)
    ↓
Rex self-validates → Mason (requirements extraction + consolidation)
    ↓
Mason self-validates → Aria (architecture analysis)
    ↓
Aria self-validates → Rita (technical validation)
    ↓
Rita validates → Vera (final quality validation)
    ↓
Vera certifies → Douglas → Client Delivery
```

**Quality Gates:**
- ❌ Douglas validates at handoffs (should coordinate only)
- ❌ Agents self-validate (no external gates)
- ✅ Vera validates final (but should validate at each handoff)

**Request Interpretation:**
- ❌ No systematic request-type processing
- ❌ Prompt templates exist but not integrated
- ❌ No request-specific delegation patterns
- ❌ No scope validation against request type

---

## Key Findings for Overhaul

### 1. Quality Gate Architecture Problem

**Current Approach: EMPHASIS**
- Repeat quality requirements 4-6 times per agent
- Hope repetition prevents failures
- Agents self-validate with checklists

**Should Be: STRUCTURE**
- Vera as quality gate at EACH handoff
- External protocol documents for validation
- Structural enforcement, not just reminders
- Douglas coordinates, Vera validates

---

### 2. Role Confusion

**Douglas:**
- Currently: Orchestrator + validator
- Should be: Orchestrator only

**Vera:**
- Currently: Final validator (end of workflow)
- Should be: Quality gate controller (every handoff)

**Rita:**
- Name says: Insurance Domain Specialist
- Actually does: Technical validation
- Confusion about role vs. Vera

---

### 3. Request Type Handling Gap

**Current:**
- No systematic request interpretation
- No request-specific delegation
- No scope validation

**Should Be:**
- Douglas interprets request using templates
- Delegates based on request type
- Vera validates scope matches request

---

### 4. Documentation Strategy

**Current (CORRECT):**
- ✅ Mason produces ONE consolidated document
- ✅ Integrates all team findings
- ✅ Stakeholder gets single deliverable

**Keep This:**
- ✅ Don't change to separate documents per agent
- ✅ Mason consolidation is correct approach

---

## Recommendations for Overhaul

### 1. Shift from Emphasis to Structure
- Remove quality requirement repetition from agent personas
- Create external protocol documents for each handoff
- Position Vera at each quality gate
- Douglas coordinates, doesn't validate

### 2. Clarify Roles
- **Douglas**: Request interpreter + orchestrator (no validation)
- **Vera**: Quality gate controller at EVERY handoff
- **Specialists**: Domain work + self-check (not full validation)
- **Rita**: Reconsider role (overlaps with Vera)

### 3. Implement Request-Type System
- Integrate prompt templates into Douglas's workflow
- Create request-specific delegation patterns
- Add scope validation to Vera's protocols
- Document agent involvement matrix by request type

### 4. Preserve Strengths
- Keep ONE document mandate (Mason consolidates)
- Keep strong evidence culture
- Keep UNVERIFIED protocol
- Keep domain knowledge in specialists

---

## Agent Responsibility Matrix (Current State)

| Agent | Role | Position | Self-Validates? | Quality Issues |
|-------|------|----------|-----------------|----------------|
| **Douglas** | Orchestrator + Validator | Entry/Exit | Validates handoffs | Role confusion |
| **Rex** | Pattern Miner | First specialist | Yes | Quality repetition |
| **Mason** | Requirements + Consolidator | Mid-workflow | Yes | Quality repetition |
| **Aria** | Architecture Analyst | Mid-workflow | Yes | Quality repetition |
| **Rita** | Technical Validator | Near end | Yes | Role overlap with Vera |
| **Vera** | Quality Validator | End only | Validates others | Positioned too late |
| **Link** | Cross-Module Analyst | Phase 2 (optional) | N/A | Minimal usage |

---

## Templates Available

Located at: `//project/ifm/templates/`

1. **requirements_documentation_standards.md** - Complete documentation standards
2. **endorsement_analysis_template.md** - Specific endorsement analysis format
3. **Enhanced_UI_Analysis_Guidelines.md** - Complex UI documentation guidelines
4. **Agent_System_Extraction_Checklist.md** - Systematic extraction checklist

**Quality:**
- ✅ Comprehensive standards
- ✅ Referenced by agents
- ✅ Support ONE document approach

---

## Conclusion

The IFI team has strong fundamentals (evidence culture, domain knowledge, ONE document mandate) but architectural issues around quality gate positioning and request type handling. The emphasis approach (repeat requirements 4-6 times) should shift to structural approach (Vera at each handoff with external protocols).

**Key for Overhaul:**
1. Reposition Vera as quality gate controller (not just final validator)
2. Remove Douglas from validation role (orchestrator only)
3. Implement request-type interpretation and delegation
4. Create external protocol documents (reduce persona repetition)
5. Preserve ONE document mandate and evidence culture


---

## NEW DESIGN PLAN NOTES (November 6, 2025 - Evening Session)

### Proposed Three-Agent Architecture

**1. Douglas_Orchestrator** (Strategic Planning & Oversight)
- Creates detailed plan upfront using Workspace Planning Tools
- Delegates work per plan
- NOT involved in tactical validation
- Final acceptance and delivery
- Prompts user for options: User stories? Test scenarios for stakeholders?

**2. Douglas_Gate_Keeper** (Tactical Quality Enforcement)
- Separate ASSIST-type agent (non-DOMO, focused execution)
- Validates at each handoff per Douglas's plan
- Strict, zero-tolerance quality enforcement
- Token-efficient communication: "✅ Rex PASS - proceed Aria"
- Reports to Douglas_Orchestrator

**3. Vera** (Test Strategist - NEW ROLE)
- Test strategy creation + testability validation
- Tests what team documented IS actually there
- Example: "If user opens dropdown, all options Mason listed are 100% there"
- Based on: `//project/agent_c_config/agents/vera_test_strategist.yaml`
- Optional test scenarios for stakeholders (Douglas prompts at start)

### Template Consolidation & Creation Plan

**Current Templates to Consolidate:**
- `//project/ifm/templates/requirements_documentation_standards.md`
- `//project/ifm/templates/endorsement_analysis_template.md`
- `//project/ifm/templates/Enhanced_UI_Analysis_Guidelines.md`
- `//project/ifm/templates/Agent_System_Extraction_Checklist.md`

**New Templates to Create:**

1. **Policy Level Coverage Templates:**
   - `policy_level_coverage_doc_standard.md` (Mason uses)
   - `policy_level_coverage_extract_standard.md` (Rex uses)

2. **Full LOB Templates:**
   - Similar structure for Full LOB analysis
   - Request-specific standards

### Agent-Template Responsibility Matrix

| Agent | Templates Used | Purpose |
|-------|---------------|---------|
| **Douglas_Orchestrator** | All templates (references in planning) | Plan creation, delegation guidance |
| **Rex** | Extraction standards (policy_level_coverage_extract_standard, etc.) | Pattern extraction per request type |
| **Aria** | Architecture standards | Architecture analysis per request type |
| **Mason** | Documentation standards (policy_level_coverage_doc_standard, etc.) | Final document consolidation |
| **Douglas_Gate_Keeper** | All standards (validation reference) | Validate agents followed their standards |
| **Vera** | Documentation standards (testing reference) | Test what was documented is accurate |

### Clone Delegation Design

**Rex Clone Delegation:**
- Douglas plans work in 15-20 min MAX chunks
- Rex delegates to clones based on extraction template
- Each clone: One focused extraction task (15-20 min)
- Example: "Extract dropdown options for Coverage A only"

**Aria Clone Delegation:**
- Same pattern: 15-20 min MAX workload per clone
- Focused architecture analysis chunks

### Vera Testing Approach

**Focus:** Validate what team said is there IS actually there

**Example Test Cases:**
- Mason documents: "Coverage A dropdown has 10 options: [list]"
- Vera tests: User opens dropdown → Verify all 10 options present (100% match)
- Mason documents: "When user selects X, system shows Y"
- Vera tests: Select X → Verify Y appears

**Test Strategy Creation:**
- Based on documentation_standards expectations
- Concise, targeted testing
- Validates documented behavior against actual code

### Workflow Sequence (Proposed)

```
USER → DOUGLAS_ORCHESTRATOR

Douglas prompts:
- User stories? (Yes/No)
- Test scenarios for stakeholders? (Yes/No)

Douglas creates PLAN with quality gates:

REX (clone delegation, 15-20min chunks)
    ↓
DOUGLAS_GATE_KEEPER validates → "✅ PASS - proceed Aria"
    ↓
ARIA (clone delegation, 15-20min chunks)
    ↓
DOUGLAS_GATE_KEEPER validates → "✅ PASS - proceed Mason"
    ↓
MASON (consolidates per documentation_standard)
    ↓
DOUGLAS_GATE_KEEPER validates → "✅ PASS - proceed Vera"
    ↓
VERA (test strategy + testability validation)
    ↓
DOUGLAS_ORCHESTRATOR (final acceptance & delivery)
```

### Key Design Principles

1. **Template-Driven Work:** Agents work to specific templates (not scattered requirements)
2. **Clone Efficiency:** 15-20 min MAX tasks for clones (context management)
3. **Quality Rules in Personas:** Rules are part of agent's core job (not external checklists)
4. **Gate Keeper Validates Job Completion:** Did agent do THEIR job per their persona?
5. **Vera Tests Truth:** Does code match what was documented?
6. **Token-Efficient Communication:** Gate Keeper → Douglas = concise PASS/FAIL

### Next Steps Before Overhaul

1. ✅ Current state analysis complete
2. 🔄 Create working plan document for new design
3. ⏳ Review and consolidate existing templates
4. ⏳ Create new request-specific templates (policy_level, full_lob)
5. ⏳ Design Douglas_Gate_Keeper persona (ASSIST-type)
6. ⏳ Redesign Vera as test strategist
7. ⏳ Update specialist personas (Rex, Aria, Mason) with clear rules
8. ⏳ Create clone delegation protocols for Douglas
9. ⏳ Build Workspace Planning Tool integration for Douglas
10. ⏳ Proof of concept with one request type

### Notes on Implementation

- Douglas_Gate_Keeper should use `aa_oneshot` for focused validation (ASSIST agent)
- Rupert should use `aa_oneshot` with `agent_key="rupert_exec"` for executable work delegation
- Templates are single source of truth (agents reference, not duplicate)
- Quality enforcement through structure (gates) not emphasis (repetition)
