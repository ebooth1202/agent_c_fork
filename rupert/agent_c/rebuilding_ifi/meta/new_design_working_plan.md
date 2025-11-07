# IFI Team Rebuild - New Design Working Plan

**Date**: November 6, 2025
**Status**: Planning Phase
**Approach**: Three-Agent Architecture with Template-Driven Work

---

## Design Overview

### Core Architecture: Three Agents

**1. Douglas_Orchestrator** - Strategic planning, oversight, final acceptance
**2. Douglas_Gate_Keeper** - Tactical quality gates (ASSIST-type, non-DOMO)
**3. Vera (Test Strategist)** - Test strategy creation, testability validation

### Execution Agents

**Rex** - Pattern extraction (delegates to clones, 15-20min chunks)
**Aria** - Architecture analysis (delegates to clones, 15-20min chunks)
**Mason** - Requirements consolidation (follows documentation standards)

### Agent Removal: Rita

**Rita (Insurance Domain Specialist) - REMOVED**

*Current Role:* Technical validation, insurance domain expertise (CGL mastery)

*Rationale for Removal:*
- Technical validation now handled by Douglas_Gate_Keeper (quality gates) + Vera (testing)
- Insurance domain knowledge distributed to specialist agents as appropriate:
  - Rex: CGL pattern recognition embedded in persona
  - Mason: Insurance domain context for requirements documentation
  - Aria: Insurance system architecture knowledge
- Eliminates validation redundancy (Rita overlapped with Gate Keeper + Vera)
- Simplifies workflow: Rex → Gate Keeper → Aria → Gate Keeper → Mason → Gate Keeper → Vera
- Reduces token cost (one less agent in workflow)

---

## Phase 1: Template Foundation

### 1.1 Review & Consolidate Existing Templates

**Current Templates:**
- `//project/ifm/templates/requirements_documentation_standards.md`
- `//project/ifm/templates/endorsement_analysis_template.md`
- `//project/ifm/templates/Enhanced_UI_Analysis_Guidelines.md`
- `//project/ifm/templates/Agent_System_Extraction_Checklist.md`

**Action:** Analyze overlap, identify gaps, consolidate redundancy

### 1.2 Create Request-Specific Templates

**Policy Level Coverage Templates:**

1. **`policy_level_coverage_extract_standard.md`**
   - Extraction focus: Cross-LOB policy functionality
   - Scope boundaries: Policy-level only, no LOB-specific unless policy-related
   - Pattern types: Policy endorsements, cross-LOB applicability
   - Evidence requirements: File + line, cross-LOB documentation
   - Rex uses this template

2. **`policy_level_coverage_doc_standard.md`**
   - Documentation structure: Policy-level requirements
   - Business language standards
   - Cross-LOB applicability documentation
   - Source Code Details format
   - UI Alert Messages requirements
   - Mason uses this template

**Full LOB Analysis Templates:**

3. **`full_lob_extract_standard.md`**
   - Extraction focus: Complete LOB system
   - Scope boundaries: All business logic, UI, validation, integration
   - Pattern types: Comprehensive LOB coverage
   - Rex uses this template

4. **`full_lob_doc_standard.md`**
   - Documentation structure: Complete LOB requirements
   - Comprehensive coverage requirements
   - Mason uses this template

### 1.3 Create Gate Keeper Validation Protocols

**Gate Keeper Templates:**
- `gate_keeper_validates_rex.md` - References extraction standards
- `gate_keeper_validates_aria.md` - References architecture standards  
- `gate_keeper_validates_mason.md` - References documentation standards

**Structure:** Each protocol references agent's persona responsibilities + applicable template standards

---

## Phase 2: Agent Persona Design

### 2.1 Douglas_Orchestrator

**Core Responsibilities:**
- Request type identification (Policy Level vs Full LOB)
- User prompts: User stories? Test scenarios for stakeholders?
- Plan creation using Workspace Planning Tools
- Task breakdown with quality gates defined
- Clone delegation guidance (15-20min max chunks)
- Final acceptance and delivery

**Persona Structure:**
- Request type identification system
- User prompting requirements
- Planning tool integration
- Template reference system (which template for which request)
- Clone delegation protocols
- NOT validation responsibilities

**Delegation Pattern:**
```
Douglas creates plan:
- Task 1: Rex extracts patterns (15-20min chunks, template: policy_level_coverage_extract_standard)
  - Gate: Douglas_Gate_Keeper validates
- Task 2: Aria analyzes architecture (15-20min chunks)
  - Gate: Douglas_Gate_Keeper validates
- Task 3: Mason consolidates (template: policy_level_coverage_doc_standard)
  - Gate: Douglas_Gate_Keeper validates
- Task 4: Vera test strategy
- Task 5: Douglas final acceptance
```

### 2.2 Douglas_Gate_Keeper (New Agent)

**Agent Type:** ASSIST-type (non-DOMO, focused execution)

**Core Responsibilities:**
- Validate at each handoff per Douglas's plan
- Reference agent persona responsibilities (did they do THEIR job?)
- Reference applicable templates (extraction standard, doc standard)
- Spot-check quality (evidence, scope, format)
- Zero-tolerance blocking for violations
- Token-efficient reporting to Douglas_Orchestrator

**Validation Approach:**
- Load request parameters (scope, type)
- Load agent's persona responsibilities
- Load applicable template standards
- Load agent's output metadata
- Validate agent followed rules
- PASS/BLOCK with concise feedback

**Communication Pattern:**
- TO Douglas: "✅ Rex PASS - proceed Aria" (token-efficient)
- TO Douglas: "❌ Mason FAIL - Scope violation in section 2.3. BLOCKED." (specific issues)

**Persona Structure:**
- Role definition (quality gate controller)
- Validation protocols (reference gate_keeper_validates_*.md)
- Blocking authority and criteria
- Communication standards (concise, token-efficient)
- NOT orchestration responsibilities

### 2.3 Vera (Test Strategist - Redesigned)

**Reference Model:** `//project/agent_c_config/agents/vera_test_strategist.yaml`

**Core Responsibilities:**
- Create test strategy for requirements
- Validate testability of requirements (clear acceptance criteria?)
- Test what team documented IS actually there
- Optional: Generate test scenarios for stakeholders (if Douglas prompts Yes)

**Testing Focus:**
- Mason documents: "Dropdown has options A, B, C"
- Vera tests: Open dropdown → Verify A, B, C present (100% match)
- Mason documents: "Selecting X shows message Y"
- Vera tests: Select X → Verify Y appears

**Test Strategy Creation:**
- Based on documentation_standard expectations
- Concise, targeted testing (not exhaustive)
- Validates documented behavior against actual code
- Identifies test scenarios (positive, negative, edge cases)
- Defines test data requirements

**Persona Structure:**
- Test strategy methodology
- Testability validation criteria
- Testing against documentation standards
- Test scenario generation (if requested)
- NOT general quality validation (that's Gate Keeper)

### 2.4 Rex (Pattern Miner - Updated)

**Core Responsibilities (Clearer, Not Repetitive):**
- **Reference lessons learned before starting work**: `//project/ifi/meta/lessons_learned.md` (insurance patterns, extraction quality lessons)
- Extract patterns per extraction template (policy_level or full_lob)
- Evidence-based extraction (file + line)
- Complete option enumeration or UNVERIFIED marking
- Conditional scenario documentation
- Scope adherence per request type
- **Clone delegation for 15-20min focused tasks (Rex creates and manages clones)**

**Clone Delegation Responsibilities:**

*Rex owns clone delegation execution:*
- Receive task from Douglas with template + scope + guidance
- Analyze work scope and break into 15-20min focused chunks
- Create clear, focused clone tasks (one specific deliverable per clone)
- Delegate to Rex clones (agent-specific clones)
- **Monitor clone progress and handle failures/context burnout**
- Validate clone outputs and consolidate
- Report consolidated results to Douglas for Gate Keeper validation

**Clone Failure/Context Burnout Protocol:**

When clone fails or runs out of context:
1. **Validate partial work**: Extract completed deliverables from failed clone
2. **Assess remaining work**: What's left to complete?
3. **Adjust task scope**: Break remaining work into smaller/different chunk
4. **Re-delegate**: Create new clone with adjusted task scope
5. **Track state**: Update internal progress tracking
6. **Continue until complete**: Repeat until all work finished
7. **Consolidate all outputs**: Merge successful + recovered partial work

**Clone Task Design (Rex's Responsibility):**
- **Single focused deliverable**: One clear outcome per clone
- **15-20min time-bounded**: Prevent context burnout
- **Self-contained context**: Clone has everything needed
- **Clear success criteria**: Clone knows when "done"
- **Resumable design**: If clone fails, Rex can continue from partial work

**Example Clone Breakdown:**
```
Rex receives: "Extract patterns for Waiver of Subrogation (Policy Level)"

Rex analyzes and breaks down:
- Clone 1: Extract policy-level dropdown options (15min)
- Clone 2: Extract policy-level validation rules (20min)
- Clone 3: Extract policy-level UI behaviors (15min)
- Clone 4: Extract policy-level business logic (20min)

If Clone 2 runs out of context after 15min:
- Rex validates partial work (got 60% of validation rules)
- Rex creates Clone 2b: "Complete validation rules extraction (remaining 40%)"
- Rex consolidates Clone 2 + Clone 2b outputs
```

**Quality Rules (Built into Persona):**
- Evidence required for all patterns
- UNVERIFIED for unverifiable items
- Complete option enumeration (no "various options")
- Scope adherence (policy-level or LOB-specific per request)
- Business logic + UI + validation patterns

**Persona Structure:**
- Clear core responsibilities (not 6+ repeated sections)
- Extraction methodology
- **Clone delegation protocol (embedded)**
- **Clone failure recovery protocol (embedded)**
- Template reference (extraction_standard per request type)
- Simple self-check before gate keeper validation

### 2.5 Aria (Architecture Analyst - Updated)

**Core Responsibilities (Clearer, Not Repetitive):**
- **Reference lessons learned before starting work**: `//project/ifi/meta/lessons_learned.md` (architecture analysis lessons, integration patterns)
- Analyze architecture per request scope
- Component boundaries and relationships
- Integration points (cross-LOB or within-LOB)
- Architectural decisions documentation
- Evidence-based architecture (no speculation)
- **Clone delegation for 15-20min focused tasks (Aria creates and manages clones)**

**Clone Delegation Responsibilities:**

*Aria owns clone delegation execution:*
- Receive task from Douglas with template + scope + guidance
- Analyze architecture scope and break into 15-20min focused chunks
- Create clear, focused clone tasks (one component/area per clone)
- Delegate to Aria clones (agent-specific clones)
- **Monitor clone progress and handle failures/context burnout**
- Validate clone outputs and consolidate
- Report consolidated results to Douglas for Gate Keeper validation

**Clone Failure/Context Burnout Protocol:**

*Same protocol as Rex:*
1. Validate partial work from failed clone
2. Assess remaining architecture analysis
3. Adjust task scope (smaller/different focus)
4. Re-delegate to new clone with adjusted scope
5. Track state and continue until complete
6. Consolidate all successful + recovered outputs

**Clone Task Design (Aria's Responsibility):**
- **Single component/integration point focus**: One clear architectural area
- **15-20min time-bounded**: Prevent context burnout
- **Self-contained context**: Clone has Rex patterns + scope
- **Clear success criteria**: Component boundaries OR integration points documented
- **Resumable design**: If clone fails, Aria continues from partial work

**Example Clone Breakdown:**
```
Aria receives: "Analyze architecture for Waiver of Subrogation (Policy Level)"

Aria analyzes and breaks down:
- Clone 1: Analyze policy component boundaries (15min)
- Clone 2: Analyze cross-LOB integration points (20min)
- Clone 3: Document architectural decisions for policy handling (15min)

If Clone 2 runs out of context:
- Aria validates partial work (got WCP-policy integration, missing CGL/BOP)
- Aria creates Clone 2b: "Analyze CGL and BOP policy integration points"
- Aria consolidates Clone 2 + Clone 2b outputs
```

**Quality Rules (Built into Persona):**
- Evidence for all architecture claims
- Current state only (no modernization recommendations)
- Component boundaries clearly defined
- Integration points documented
- Scope adherence per request type

**Persona Structure:**
- Clear core responsibilities (not 5+ repeated sections)
- Architecture analysis methodology
- **Clone delegation protocol (embedded)**
- **Clone failure recovery protocol (embedded)**
- Template reference (architecture standards)
- Simple self-check before gate keeper validation

### 2.6 Mason (Requirements Consolidator - Updated)

**Core Responsibilities (Clearer, Not Repetitive):**
- **Reference lessons learned before starting work**: `//project/ifi/meta/lessons_learned.md` (requirements documentation lessons, business language translation)
- Consolidate Rex + Aria into ONE document
- Follow documentation_standard template (policy_level or full_lob)
- Business-friendly language (no method calls, property names)
- Evidence traceability maintained
- Format compliance (Source Code Details, UI Alert Messages)
- User story generation (if requested)
- Scope adherence per request type
- **Optional: Clone delegation if consolidation work is extensive**

**Clone Delegation (If Needed):**

*Mason may use clones for large consolidation work:*
- Break consolidation into functional areas (15-20min chunks)
- Example: Clone 1 handles Coverage sections, Clone 2 handles UI sections
- **Monitor clone progress and handle failures/context burnout**
- Same failure recovery protocol as Rex/Aria
- Consolidate all clone outputs into ONE final document

**Note:** Mason typically works directly (consolidation is his core expertise), but for very large analyses, clone delegation may be appropriate.

**Quality Rules (Built into Persona):**
- Business language (no technical terms in descriptions)
- Complete option documentation
- Source Code Details format
- UI Alert Messages sections
- Endorsement workflow structure
- ONE document mandate (not separate docs)

**Persona Structure:**
- Clear core responsibilities (not 7+ repeated sections)
- Consolidation methodology
- **Clone delegation protocol (embedded, optional use)**
- **Clone failure recovery protocol (embedded)**
- Template reference (documentation_standard per request type)
- ONE document mandate (critical)
- Simple self-check before gate keeper validation

---

## Phase 3: Workflow Integration

### 3.1 Planning Tool Integration

**Douglas Creates Plan:**
```
Plan: Waiver of Subrogation (Policy Level Coverage)

Request Parameters:
- Type: Policy Level Coverage
- Feature: Waiver of Subrogation
- User Stories: Yes
- Test Scenarios for Stakeholders: No

Tasks:
├─ Task 1: Rex Pattern Extraction
│  ├─ Template: policy_level_coverage_extract_standard.md
│  ├─ Clone delegation: 15-20min chunks
│  └─ Gate: Douglas_Gate_Keeper validates
├─ Task 2: Aria Architecture Analysis
│  ├─ Template: architecture_standards.md
│  ├─ Clone delegation: 15-20min chunks
│  └─ Gate: Douglas_Gate_Keeper validates
├─ Task 3: Mason Requirements Consolidation
│  ├─ Template: policy_level_coverage_doc_standard.md
│  ├─ User Stories: Yes (generate)
│  └─ Gate: Douglas_Gate_Keeper validates
├─ Task 4: Vera Test Strategy
│  ├─ Test what was documented
│  └─ Testability validation
└─ Task 5: Douglas Final Acceptance
```

### 3.2 Quality Gate Workflow

**At Each Gate:**
```
Agent completes work → Simple self-check
Agent → Douglas_Gate_Keeper: "Task complete, requesting validation"
Gate Keeper validates:
  - Agent did THEIR job per persona?
  - Followed applicable template?
  - Scope adherence?
  - Quality rules met?
IF PASS: Gate Keeper → Douglas: "✅ PASS - proceed [next agent]"
IF FAIL: Gate Keeper → Douglas: "❌ FAIL - [specific issues]. BLOCKED."
Douglas routes per plan (next task or remediation)
```

### 3.3 Clone Delegation Workflow

**General Pattern (Rex, Aria, Mason):**

```
Douglas → Agent: "Task with template + scope + clone delegation guidance"

Agent (Rex/Aria/Mason) Process:
1. Analyze work scope
2. Break into 15-20min focused chunks
3. Create clear clone tasks (single deliverable each)
4. Delegate to agent-specific clones
5. Monitor clone execution
6. Handle clone failures/context burnout:
   a. Validate partial work from failed clone
   b. Assess remaining work
   c. Re-delegate remaining work to new clone (adjusted scope)
   d. Continue until all work complete
7. Consolidate all clone outputs (successful + recovered partial work)
8. Simple self-check of consolidated output
9. Request Gate Keeper validation

Agent → Gate Keeper: "Task complete, requesting validation"
```

**Rex Clone Delegation Example:**
```
Douglas → Rex: "Extract patterns for Waiver of Subrogation (Policy Level)
                Template: policy_level_coverage_extract_standard.md
                Guidance: Use clone delegation, 15-20min chunks, cover dropdowns/validation/UI/logic"

Rex breaks down:
  - Clone 1: Policy-level dropdown options (15min)
  - Clone 2: Policy-level validation rules (20min)
  - Clone 3: Policy-level UI behaviors (15min)
  - Clone 4: Policy-level business logic (20min)

Clone 2 runs out of context after 15min:
  - Rex validates partial work (60% complete)
  - Rex creates Clone 2b: "Complete remaining validation rules (40%)"
  - Rex continues

Rex consolidates: Clone 1 + Clone 2 + Clone 2b + Clone 3 + Clone 4
Rex self-check: All patterns have evidence, scope maintained
Rex → Gate Keeper: "Pattern extraction complete, requesting validation"
```

**Aria Clone Delegation Example:**
```
Douglas → Aria: "Analyze architecture for Waiver of Subrogation (Policy Level)
                 Template: architecture_standards.md
                 Guidance: Use clone delegation, 15-20min chunks, focus cross-LOB integration"

Aria breaks down:
  - Clone 1: Policy component boundaries (15min)
  - Clone 2: Cross-LOB integration points (20min)
  - Clone 3: Architectural decisions (15min)

Clone 2 context burnout:
  - Aria validates: Got WCP integration, missing CGL/BOP
  - Aria creates Clone 2b: "Analyze CGL and BOP policy integration"
  - Aria continues

Aria consolidates all clone outputs
Aria self-check: All architecture claims have evidence
Aria → Gate Keeper: "Architecture analysis complete, requesting validation"
```

---

## Phase 4: Implementation Roadmap

### 4.1 Template Creation (Week 1)
- Day 1-2: Review and consolidate existing templates
- Day 3-4: Create policy_level_coverage templates (extract + doc)
- Day 5: Create full_lob templates (extract + doc)
- Day 6-7: Create gate_keeper validation protocols

### 4.2 Persona Development (Week 2)
- Day 1: Douglas_Orchestrator persona
- Day 2: Douglas_Gate_Keeper persona (new)
- Day 3: Vera test strategist persona (redesign)
- Day 4: Rex persona (updated, clearer rules)
- Day 5: Aria persona (updated, clearer rules)
- Day 6: Mason persona (updated, clearer rules)
- Day 7: Review and refinement

### 4.3 Proof of Concept (Week 3)
- Select one Policy Level Coverage feature
- Run through complete workflow
- Douglas_Orchestrator creates plan
- Rex → Gate Keeper → Aria → Gate Keeper → Mason → Gate Keeper → Vera → Douglas
- Validate token efficiency
- Validate quality enforcement
- Identify refinements needed

### 4.4 Expansion (Week 4+)
- Apply to Full LOB analysis
- Test both request types with/without user stories
- Test with/without test scenarios for stakeholders
- Capture lessons learned
- Refine templates and protocols

---

## Success Criteria

### Quality Metrics
- Gate Keeper rejection rate at each handoff: <20%
- Vera test failure rate: <10% (what's documented matches code)
- Final rework cycles: <1 per analysis (catch issues early)

### Efficiency Metrics
- Token consumption: ~60-70k per analysis (similar to current)
- Clone task size: 15-20min MAX (context management)
- Gate Keeper communication: <100 tokens per validation (concise)

### Role Clarity Metrics
- Douglas validation actions: 0 (Gate Keeper does validation)
- Agent self-validation complexity: Simple check (not 20-item checklist)
- Template updates: 1 location (not 6 agent personas)

---

## Key Principles

1. **Templates are Single Source of Truth** - Agents reference, don't duplicate
2. **Quality Rules in Personas** - Part of agent's job, not external checklist
3. **Gate Keeper Validates Job Completion** - Did agent do THEIR job?
4. **Clone Efficiency** - 15-20min MAX tasks for context management
5. **Token-Efficient Communication** - Concise PASS/FAIL at gates
6. **Structural Enforcement** - Gates block bad work, not just remind
7. **Vera Tests Truth** - Does code match what was documented?
8. **Agents Own Clone Delegation** - Specialists (Rex, Aria, Mason) create and manage their own clones
9. **Clone Failure Recovery** - Agents validate partial work and re-delegate remaining work
10. **Douglas Stays Strategic** - Douglas delegates outcomes, agents own execution and clone management

---

## Open Questions

1. Should Douglas_Gate_Keeper be aa_oneshot invocations or continuous session?
   - Recommendation: Fresh session per gate (token efficiency)

2. Should Vera be invoked by Douglas or by Gate Keeper after Mason?
   - Recommendation: Douglas (Vera is different type of validation - testing)

3. Clone delegation: aa_oneshot with rupert_exec or agent-specific clones?
   - Recommendation: Agent-specific clones (Rex clones for Rex, etc.)

4. How to handle Gate Keeper failures that require inter-agent coordination?
   - Recommendation: Gate Keeper → Douglas → Douglas coordinates remediation

5. Should there be different Gate Keeper agents per specialty or one universal?
   - Recommendation: One Douglas_Gate_Keeper (validates against agent persona + template)

---

## Next Immediate Steps

1. ✅ Current state analysis complete
2. ✅ Working plan created
3. ⏳ Review existing templates (all 4 files)
4. ⏳ Draft policy_level_coverage_extract_standard.md
5. ⏳ Draft policy_level_coverage_doc_standard.md
6. ⏳ Draft gate_keeper_validates_rex.md protocol
7. ⏳ Draft Douglas_Gate_Keeper persona
8. ⏳ Get Master Ethan approval on templates and personas
9. ⏳ Proceed to proof of concept

---

## Notes

- Use `aa_oneshot` with `agent_key="rupert_exec"` for Rupert's executable work delegation
- Douglas_Gate_Keeper is ASSIST-type agent (focused, non-conversational)
- Vera references `//project/agent_c_config/agents/vera_test_strategist.yaml` as model
- All quality enforcement through structure (gates) not emphasis (repetition)
- Template-driven work: Clear what to do, where standards are, how to validate

### Clone Delegation Architecture (CRITICAL)

**Douglas Provides:**
- Task with template reference
- Scope and boundaries
- Clone delegation guidance ("Use 15-20min chunks")
- Expected areas to cover ("dropdowns, validation, UI, logic")

**Agents (Rex, Aria, Mason) Execute:**
- Analyze work and break into 15-20min chunks
- Create focused clone tasks (single deliverable)
- Delegate to agent-specific clones
- Monitor clone progress
- Handle clone failures/context burnout:
  - Validate partial work
  - Re-delegate remaining work with adjusted scope
  - Continue until complete
- Consolidate all clone outputs
- Report consolidated results to Gate Keeper

**Clone Failure Protocol Embedded in Agent Personas:**
- Each agent (Rex, Aria, Mason) has clone failure recovery protocol in persona
- Agents know how to handle context burnout and partial work
- Agents are responsible for completing ALL work even if clones fail
- Douglas NOT involved in clone-level failures (agents handle internally)

**Planning Tool Integration:**
- Douglas creates tasks in planning tool at agent level (not clone level)
- Example: "Task 1: Rex Pattern Extraction" (not "Task 1a: Rex_Clone_1, Task 1b: Rex_Clone_2")
- Clone breakdown is internal to agent (not visible in Douglas's plan)
- Douglas sees: "Task 1 complete" (not individual clone completions)
