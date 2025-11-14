# IFI Requirements Reverse Engineering Team - Project Metadata

**Last Updated:** Initial Design - December 2024  
**Project Status:** Active - Sequential LOB Processing  
**Team Version:** 1.0

---

## 1. Project Overview

### Project Summary

The **IFI Requirements Reverse Engineering** project involves extracting and documenting comprehensive requirements from a VB.NET web application ecosystem for 10+ Lines of Business (LOBs). The source system is **WebSystems_VelociRater** with five supporting systems that provide integration context.

### Project Goals

1. **Primary Goal:** Generate complete, business-friendly requirements documentation for each LOB that can be handed off to stakeholders
2. **Secondary Goal:** Create reusable documentation artifacts that could support future modernization planning efforts
3. **Documentation Standard:** Achieve 100% compliance with the highly detailed LOB_PLC_doc_standard.md format (based on "WCP Gold Standard")

### Technology Stack

- **Primary Language:** VB.NET (web application)
- **UI Framework:** ASCX user controls (.ascx and .ascx.vb files)
- **Configuration:** XML-based static data files (DiamondStaticData.xml)
- **Architecture:** Multi-system web application with external integrations
- **Source Systems:**
  - WebSystems_VelociRater (primary)
  - WebSystems_DiamondQuickQuotePages
  - WebSystems_DiamondWebClass
  - WebSystems_IFI.IntegrationHelper
  - WebSystems_IFMDataServices
  - WebSystems_QuickQuote

### Delivery Approach

**Sequential, Reusable Pattern:**
- One LOB at a time using the same 10-agent team composition
- Each LOB cycles through the same workflow: Extraction → Coordination → Synthesis → Validation
- Team design optimized for repeatability across varying LOB sizes and complexity levels

### Timeline & Scope

- **Timeline:** Immediate/ongoing work
- **Scope:** 10+ LOBs with size variations between each LOB
- **Cadence:** Sequential processing (complete one LOB before starting next)

---

## 2. Team Design Rationale

### Why This 10-Agent Composition?

The team was designed based on three critical factors:

#### Factor 1: VB.NET Web Application Architecture Layers

The VB.NET web application has distinct architectural layers that require specialized extraction:

1. **UI Layer** (.ascx controls) - Requires dedicated specialist for form structure, field types, progressive disclosure patterns
2. **Code-Behind Layer** (.ascx.vb files) - Requires dedicated specialist for event handlers, validation methods, business logic
3. **Data Access Layer** - Requires dedicated specialist for database interactions, storage patterns, data binding
4. **Configuration Layer** (XML files) - Requires dedicated specialist for option lists, static data enumeration
5. **Integration Layer** - Requires dedicated specialist for external system connections, cross-module dependencies

**Design Decision:** 5 layer-based extraction specialists (UI/ASCX, Code-Behind, Data Access, Configuration, Integration)

#### Factor 2: Documentation Format Rigor

The LOB_PLC_doc_standard.md format is **extraordinarily detailed and non-negotiable**, requiring:

- Complete field specifications with UI labels, data types, validation rules
- **Complete option enumeration** for all dropdowns (no summaries allowed)
- Distinct sections for "User Selections" (paragraph format) vs "User Interactions" (narrative format)
- **All UI text in bold quotes:** **"Text"**
- **Source code evidence for EVERY claim** (file paths, line numbers)
- Specific numbering hierarchy (X.0, X.X, X.XX max depth)
- Business-friendly language (no method calls, technical jargon)
- Evidence Audit Trail section demonstrating analysis rigor

**Design Decision:** Add dedicated specialists for cross-cutting documentation requirements:
- **Validation Rules Specialist** - Extract business rules, conditional logic, field enablement patterns
- **Alert/Message Specialist** - Catalog ALL UI alerts, error messages, confirmation dialogs
- **Mason Consolidator** - Synthesis agent focused on format compliance and documentation structure
- **Quinn Format Validator** - Final quality gate to ensure 100% format compliance

#### Factor 3: Rita as .NET Specialist Orchestrator

Rita Requirements Engineer brings critical advantages to this project:

- **VB.NET Expertise:** Specialized in .NET/VB.NET requirements extraction patterns
- **Recon Oneshot Patterns:** Established workflows for coordinating extraction teams
- **Strategic Coordination:** Can review specialist outputs, identify gaps, coordinate follow-ups
- **Clone Delegation:** Can delegate heavy documentation synthesis to Mason via clones, preserving her context for coordination

**Design Decision:** Rita as lead/orchestrator rather than just another extraction agent

### Team Size Justification: Medium Complexity (10 Agents)

This falls into the **medium project range (10-15 agents)** based on:

**Per-LOB Complexity Factors:**
- Moderate codebase per LOB (not full-system extraction)
- 5 distinct architectural layers requiring specialist focus
- 2 cross-cutting documentation concerns (validation rules, alerts/messages)
- Extremely high documentation rigor (format standard is non-negotiable)

**NOT Large Project Because:**
- Each LOB is processed independently (not 100k+ LOC at once)
- Extraction is bounded to LOB-specific code paths
- Workflow is sequential reuse, not parallel multi-stream processing

**Why 10 Agents Specifically:**
- 5 layer-based extraction specialists
- 2 cross-cutting concern specialists (validation, alerts)
- 1 orchestrator (Rita)
- 1 synthesis agent (Mason)
- 1 validation agent (Quinn)

---

## 3. Key Design Decisions

### Decision 1: Sequential Reusable Pattern (Not One-Off Team)

**Choice:** Design a team that can be applied to each LOB in sequence, rather than a custom team per LOB

**Rationale:**
- 10+ LOBs to process - efficiency through repeatability
- LOBs vary in size but share common architectural structure
- Learning improves with each cycle (team design can evolve based on real-world feedback)
- Reduces Mr. Ethan's coordination overhead (same team, same workflow, different LOB scope)

**Trade-off:** Initial design must accommodate LOB size variations without requiring redesign

### Decision 2: Rita as Orchestrator (Not Just Extraction Lead)

**Choice:** Rita coordinates the entire extraction phase and delegates synthesis to Mason

**Rationale:**
- Rita's .NET/VB.NET expertise aligns perfectly with project technology
- Rita's recon_oneshot patterns are ideal for coordinating multi-specialist extraction
- Rita can review specialist outputs for completeness and consistency before synthesis
- Rita uses clones to delegate heavy synthesis work (preserves her context for strategic coordination)

**Trade-off:** Rita's success depends on clear handoff protocols between extraction specialists

### Decision 3: Mason as Synthesis Specialist (Format Compliance Focus)

**Choice:** Dedicated synthesis agent (Mason) handles document compilation and format compliance

**Rationale:**
- LOB_PLC_doc_standard.md format is EXTREMELY detailed - requires focused attention
- Mason's role is explicitly mentioned in the format standard document ("Mason IFI Requirements Consolidator")
- Separating synthesis from extraction allows specialists to focus on content quality, not format
- Mason can iterate on format compliance without re-running extraction

**Trade-off:** Mason depends on complete, well-structured input from extraction specialists

### Decision 4: Quinn as Format Validator (Final Quality Gate)

**Choice:** Dedicated validation agent (Quinn) performs final format compliance check

**Rationale:**
- Format standard is non-negotiable - must achieve 100% compliance
- Quinn provides independent quality verification (not the same agent who wrote the document)
- Quinn's feedback loop allows Mason to refine output before final delivery
- Quinn catches issues like: missing bold quotes, incomplete source evidence, business language violations, numbering hierarchy errors

**Trade-off:** Adds a validation step to the workflow, but critical for format strictness requirements

### Decision 5: 2 Quality Gates (Not 3-5)

**Choice:** 2 quality gates - Post-Extraction Review (Rita) and Post-Synthesis Format Validation (Quinn)

**Rationale:**
- **Gate 1 (Rita):** Ensures extraction completeness before synthesis begins
- **Gate 2 (Quinn):** Ensures format compliance before final delivery
- Medium complexity per LOB doesn't warrant 3-5 gates (not a large multi-phase project)
- Gates are positioned at critical handoff points (extraction → synthesis, synthesis → delivery)

**Trade-off:** No mid-extraction gates (assumes specialists can work semi-independently)

### Decision 6: Specialized Extraction Agents (Not Generic Roles)

**Choice:** 7 extraction specialists with focused technical scope (UI, Code-Behind, Data Access, Configuration, Integration, Validation Rules, Alerts/Messages)

**Rationale:**
- Each specialist can develop deep expertise in their layer/concern
- Reduces coordination overhead (clear boundaries, minimal overlap)
- Aligns with VB.NET web application architecture (each layer has distinct patterns)
- Cross-cutting specialists (validation, alerts) ensure documentation completeness

**Trade-off:** Requires clear scope boundaries to avoid gaps or duplication

### Decision 7: Paragraph vs Bullet Format Distinctions

**Choice:** Alert/Message Specialist and Validation Rules Specialist aware of format requirements (paragraph narrative vs bullet lists)

**Rationale:**
- Format standard has specific requirements:
  - "User Selections" = paragraph format describing visible state changes
  - "User Interactions" = narrative format describing user workflow
  - "Source Code Details" = bullet format for evidence
- Specialists provide raw extraction, Mason handles format transformation

**Trade-off:** Mason must understand format nuances to transform specialist outputs correctly

---

## 4. Assumptions Made

### Assumption 1: LOB Size Variations Manageable Within Team Design

**Assumption:** LOB size will vary, but variations won't require fundamental team restructure

**Basis:**
- All LOBs share common VB.NET web application architecture
- Extraction specialists can handle varying amounts of code within their layer
- If one LOB is drastically larger, team can adjust by having specialists focus on subsets or iterate

**Risk:** If one LOB is 10x larger than others, may need to split specialists (e.g., UI/ASCX split by functional area)

### Assumption 2: Format Standard is Static (Won't Change Mid-Project)

**Assumption:** LOB_PLC_doc_standard.md format will remain consistent across all LOBs

**Basis:**
- Format is based on "WCP Gold Standard" - appears to be established template
- Quinn's validation role depends on stable format standard

**Risk:** If format standard changes, Quinn's validation criteria and Mason's synthesis approach must adapt

### Assumption 3: Source Code Evidence is Consistently Available

**Assumption:** All claims can be backed by source code evidence (file paths, line numbers)

**Basis:**
- Source code is available in `//ifi/source-code/`
- Format standard requires evidence for EVERY claim

**Risk:** If some UI elements are dynamically generated or in compiled code, evidence may be harder to extract

### Assumption 4: Configuration Data is in XML Files

**Assumption:** Option lists and static data are primarily in DiamondStaticData.xml or similar XML configuration files

**Basis:**
- Configuration Specialist role assumes XML parsing
- Handoff mentions DiamondStaticData.xml specifically

**Risk:** If some option lists are in database tables or hardcoded, Configuration Specialist may need database access patterns

### Assumption 5: Integration Points are Identifiable

**Assumption:** External system integrations have clear code patterns (API calls, service references, module imports)

**Basis:**
- Supporting systems listed (WebSystems_IFI.IntegrationHelper, WebSystems_IFMDataServices)
- Integration Specialist can grep for common patterns

**Risk:** If integrations are indirect or abstracted, may require deeper architectural analysis

### Assumption 6: Business Language Transformation is Feasible

**Assumption:** Technical code patterns can be reliably translated to business-friendly language

**Basis:**
- Extraction specialists focus on "what" not "how"
- Mason handles language transformation during synthesis
- Format standard provides examples of business language style

**Risk:** Some technical concepts may not have clear business equivalents (requires judgment calls)

### Assumption 7: Validation Rules are Locatable in Code-Behind

**Assumption:** Business rules, conditional logic, and field enablement patterns are primarily in .ascx.vb code-behind files

**Basis:**
- VB.NET web application architecture typically puts validation in code-behind
- Validation Rules Specialist role assumes code-behind analysis

**Risk:** If validation is in stored procedures or client-side JavaScript, may need additional specialist focus

### Assumption 8: UI Alerts are String Literals or Resource Files

**Assumption:** Alert messages, error messages, and confirmation dialogs are accessible as string literals or in resource files

**Basis:**
- Alert/Message Specialist role assumes message extraction from code
- VB.NET typically uses string literals or .resx resource files

**Risk:** If messages are in database tables or external message services, extraction approach must adapt

### Assumption 9: Sequential Processing is Acceptable (Not Parallel LOBs)

**Assumption:** Processing one LOB at a time is acceptable to Mr. Ethan and stakeholders

**Basis:**
- Handoff mentions "sequential - one LOB at a time"
- Reusable team pattern optimized for sequential application

**Risk:** If timeline pressure increases, may need to parallelize (run multiple LOB teams simultaneously)

### Assumption 10: Mr. Ethan Can Scope Each LOB Boundary

**Assumption:** Mr. Ethan can clearly define LOB boundaries in the source code (which .ascx files, which modules belong to each LOB)

**Basis:**
- Team design assumes well-defined LOB scope as input
- Extraction specialists need clear file/module boundaries

**Risk:** If LOB boundaries are unclear, may need a discovery/scoping agent upfront for each LOB

---

## 5. Evolution Tracking

> **Purpose:** This section tracks how the team design evolves as real-world experience is gained across multiple LOB cycles. Document adjustments, lessons learned, and rationale for changes.

### Cycle Tracking Template

For each LOB cycle, capture:
- **LOB Name/ID:**
- **Date Completed:**
- **What Worked Well:**
- **What Didn't Work / Challenges:**
- **Adjustments Made:**
- **Lessons Learned:**
- **Impact on Team Design:**

---

### LOB Cycle 1: [LOB Name TBD]

**Status:** Not yet started

**Notes:** This section will be populated after the first LOB cycle is complete.

---

### LOB Cycle 2: [LOB Name TBD]

**Status:** Not yet started

---

### LOB Cycle 3: [LOB Name TBD]

**Status:** Not yet started

---

### Team Design Change Log

| Date | Change Description | Rationale | LOB Cycle |
|------|-------------------|-----------|-----------|
| Dec 2024 | Initial 10-agent team design | VB.NET architecture layers + format rigor requirements | Pre-Cycle 1 |
| | | | |
| | | | |

---

### Lessons Learned Across Cycles

> **Cumulative insights that inform future LOB processing or team design recommendations:**

- *To be populated as cycles complete*

---

## 6. Success Metrics

### Per-LOB Success Criteria

Each LOB cycle is considered successful when:

#### Documentation Completeness ✅
- [ ] Every field in the LOB has a complete specification (UI label, data type, validation rules, source code reference)
- [ ] All dropdown options are fully enumerated (or explicitly marked as unverifiable with rationale)
- [ ] User Selections and User Interactions sections are complete and in correct format (paragraph narrative)
- [ ] All UI text is in bold quotes: **"Text"**
- [ ] Source Code Details section includes file paths and line numbers for every claim

#### Format Compliance ✅
- [ ] Document matches LOB_PLC_doc_standard.md structure exactly
- [ ] Numbering hierarchy follows standard (X.0, X.X, X.XX max depth)
- [ ] Section headers match standard (1.0 General Information, 2.0 Endorsements, 3.0 Integrated Components, 4.0 Evidence Audit Trail)
- [ ] Evidence Audit Trail section demonstrates thorough analysis rigor
- [ ] Quinn Format Validator validates 100% compliance (no major deviations)

#### Business Language Quality ✅
- [ ] No technical jargon (no method calls like `.GetValue()`, no property references like `IsVisible`)
- [ ] Business-friendly descriptions (e.g., "When the user selects..." instead of "When SelectionChanged event fires...")
- [ ] Clear, stakeholder-readable language throughout

#### Evidence Rigor ✅
- [ ] Every claim is backed by source code evidence
- [ ] File paths and line numbers are accurate and verifiable
- [ ] Evidence Audit Trail section includes key analysis steps and findings

#### Team Effectiveness ✅
- [ ] Extraction specialists produced complete outputs within their scope
- [ ] Rita's coordination identified and resolved gaps before synthesis
- [ ] Mason's synthesis matched format standard on first or second iteration
- [ ] Quinn's validation provided clear, actionable feedback
- [ ] Handoffs between agents were clear and efficient

---

### Team Performance Metrics (Across LOB Cycles)

#### Efficiency Metrics
- **Cycle Time:** How long does each LOB take from start to final delivery?
- **Iteration Count:** How many Mason/Quinn iterations before format compliance achieved?
- **Rework Rate:** How often do extraction specialists need to redo analysis?

#### Quality Metrics
- **Format Compliance Rate:** Percentage of format standard requirements met on first synthesis attempt
- **Evidence Completeness:** Percentage of claims with verifiable source code evidence
- **Business Language Quality:** Stakeholder feedback on readability (if available)

#### Learning Curve Metrics
- **Time to Completion Trend:** Are cycles getting faster as team learns patterns?
- **Quality Trend:** Are fewer iterations needed as cycles progress?
- **Issue Recurrence:** Are the same issues appearing across cycles (indicates team design gap)?

---

### Red Flags (When to Adjust Team Design)

#### Warning Sign 1: Extraction Gaps
**Indicator:** Rita consistently finds missing information during post-extraction review  
**Possible Adjustment:** Specialist scope boundaries may be unclear; refine responsibilities or add checklist templates

#### Warning Sign 2: Format Compliance Struggles
**Indicator:** Quinn finds major format violations repeatedly across multiple cycles  
**Possible Adjustment:** Mason may need more detailed format guidance; consider format template or Mason-specific checklist

#### Warning Sign 3: Coordination Overhead
**Indicator:** Rita spends excessive time coordinating specialists or resolving overlaps  
**Possible Adjustment:** Too many specialists or unclear boundaries; consider merging roles or adding coordination artifacts

#### Warning Sign 4: Evidence Deficiencies
**Indicator:** Source code evidence is consistently incomplete or inaccurate  
**Possible Adjustment:** Extraction specialists may need better tooling or clearer evidence requirements

#### Warning Sign 5: LOB Size Extremes
**Indicator:** One LOB takes 3x longer than others due to size/complexity  
**Possible Adjustment:** May need to split large LOBs into sub-cycles or add parallel extraction workstreams

#### Warning Sign 6: Synthesis Bottleneck
**Indicator:** Mason struggles to transform specialist outputs into format-compliant document  
**Possible Adjustment:** Extraction specialists may need to provide more structured output (pre-formatted for Mason)

---

## 7. Historical Context & Design Philosophy

### Why This Documentation Was Created

This project metadata document exists to:

1. **Explain WHY the team was designed this way** - Not just "what" the team is, but the rationale behind composition, workflow, and quality gates
2. **Track evolution as real-world experience is gained** - The team design will likely evolve after the first few LOB cycles; capture those learnings here
3. **Provide reference for Mr. Ethan's learning journey** - Help Mr. Ethan understand the decision-making process and adapt future team designs
4. **Support future similar projects** - If another multi-cycle requirements extraction project comes up, this historical record informs initial design

### Design Philosophy Applied

This team design embodies several core Rupert principles:

**Zero Bias - No Cookie-Cutter:**
- VB.NET requirements extraction was evaluated independently
- Team size (10 agents) was based on actual complexity factors, not a generic template
- Sequential reuse pattern was chosen for this project's specific needs (10+ LOBs, shared architecture)

**Skill-Based Design (Not Role-Based):**
- Agents are organized by technical layer/concern (UI/ASCX, Code-Behind, Data Access, Configuration, Integration, Validation Rules, Alerts/Messages)
- NOT generic roles like "Frontend Agent" or "Backend Agent"
- Each specialist has clear boundaries and focused expertise

**Context-Appropriate Quality Gates:**
- 2 gates chosen based on medium complexity (not default 3-5 gates)
- Gates positioned at critical handoff points (extraction → synthesis, synthesis → delivery)
- Format validation gate is critical due to non-negotiable format standard

**Rita Integration (When Appropriate):**
- Rita recommended because project is VB.NET and requirements extraction is the primary focus
- Rita's recon_oneshot patterns align perfectly with project needs
- Rita as orchestrator (not just extraction lead) leverages her coordination expertise

**Adaptive by Design:**
- Team is designed to be reusable but not rigid
- Evolution Tracking section expects adjustments based on real-world feedback
- Success Metrics include red flags for when to adjust team design

---

## 8. Reference Materials

### Key Documents
- **Team Design Specifications:** `//rupert/ifi/team_recs/ifi_team_recs.md`
- **Format Standard:** `//ifi/reference_docs/LOB_PLC_doc_standard.md`
- **Source Code Location:** `//ifi/source-code/`
- **Design Handoff:** `//rupert/ifi/.scratch/team_design_handoff.md`

### Related Projects
- **MedPro1 Analysis:** `//rupert/medpro1_team/medpro1_analysis.md` (17-agent reverse engineering team - reference for complex extraction workflows)

### Agent Configuration
- **Rita Requirements Engineer:** `//project/agent_c_config/agents/rita_requirements_engineer.yaml`

---

## 9. Contact & Ownership

**Team Designer:** Rupert Team Designer  
**Primary Stakeholder:** Mr. Ethan  
**Project Orchestrator:** Rita Requirements Engineer (once team is instantiated)

**Questions or Adjustments:**
- Discuss with Rupert Team Designer for team composition changes
- Discuss with Rita Requirements Engineer for workflow refinements during execution

---

**Document Version:** 1.0  
**Next Review:** After completion of first LOB cycle (Cycle 1)
