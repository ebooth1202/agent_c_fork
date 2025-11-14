# IFI Requirements Reverse Engineering - Stakeholder Questions

## Document Purpose

This document contains questions for Mr. Ethan to ask IFI stakeholders before beginning requirements extraction for each Line of Business (LOB). The goal is to gather context that will enable the team to produce high-quality, accurate requirements documentation that meets IFI's standards and expectations.

---

## 1. LOB-Specific Context (Asked Per LOB Cycle)

These questions should be asked at the start of EACH LOB requirements extraction cycle:

### LOB Identification & Scope

- **What is the official name of this LOB?** (e.g., "Property - Landlord Coverage (PLC)")
  - What internal abbreviations or codes are used for this LOB?
  - Are there any naming variations in the source code vs business documentation?

- **What is the primary business purpose of this LOB?**
  - What types of insurance products or coverages does it provide?
  - Who are the typical end users (agents, underwriters, customers)?

- **Where does this LOB fit in the overall WebSystems_VelociRater application?**
  - Is it a main product line or a sub-coverage/endorsement?
  - What other LOBs does it interact with or depend on?

### LOB Complexity & Size

- **How complex is this LOB compared to others?**
  - Simple (few fields, minimal logic) / Medium (moderate fields and rules) / Complex (many fields, extensive business rules)?
  - Are there known "tricky" areas or particularly complex business rules?

- **Approximately how many UI screens or sections does this LOB contain?**
  - How many ASCX files/user controls are involved?
  - Are there multi-step workflows or progressive disclosure patterns?

- **How many field specifications do you estimate for this LOB?**
  - Rough count of input fields, dropdowns, checkboxes, calculated fields?
  - Are there sections with heavy configuration-driven options?

### Business Rules & Logic

- **What are the most important business rules for this LOB?**
  - Field validation rules (e.g., numeric ranges, required fields)?
  - Conditional visibility/enablement rules (e.g., "show Field B only if Field A = X")?
  - Calculation logic (e.g., premium calculations, coverage limits)?

- **Are there any regulatory or compliance requirements specific to this LOB?**
  - State-specific rules or variations?
  - Industry standard validations?

- **What are common user workflows or scenarios?**
  - How do agents typically navigate through this LOB?
  - Are there "fast path" vs "detailed entry" workflows?

### Data & Integration Points

- **What data sources does this LOB rely on?**
  - Static configuration data (XML files)?
  - Database tables (if known)?
  - External system integrations?

- **Does this LOB integrate with external systems or APIs?**
  - Third-party rating engines?
  - Data validation services?
  - Legacy system connections?

- **Are there known data quality or consistency issues?**
  - Incomplete option lists in configuration files?
  - Deprecated fields still in the code?
  - Data migrations or legacy remnants?

### Documentation & Resources

- **Is there any existing documentation for this LOB?**
  - User manuals or training guides?
  - Business requirement documents (even if outdated)?
  - Process flow diagrams or business logic documentation?

- **Who are the subject matter experts (SMEs) for this LOB?**
  - Business analysts who understand the product?
  - Developers who worked on the original implementation?
  - Users who interact with it regularly?

- **Are there any known gaps or ambiguities in the current system?**
  - Undocumented behaviors or "tribal knowledge"?
  - Areas where the code behavior is unclear?
  - Features that were partially implemented or deprecated?

---

## 2. Source Code & Access

### Source Code Structure

- **Is the source code for ALL LOBs located in `//ifi/source-code/`?**
  - Are there any additional repositories or locations we should know about?
  - Is the codebase currently complete and stable for analysis?

- **Which modules/projects are specific to each LOB?**
  - How can we identify LOB-specific files vs shared infrastructure?
  - Are LOBs organized by folder structure, naming convention, or other means?

- **What is the relationship between these modules:**
  - WebSystems_VelociRater (primary application)
  - WebSystems_DiamondQuickQuotePages
  - WebSystems_DiamondWebClass
  - WebSystems_IFI.IntegrationHelper
  - WebSystems_IFMDataServices
  - WebSystems_QuickQuote

### Configuration & Static Data

- **Where are configuration files stored?**
  - DiamondStaticData.xml location and structure?
  - Other XML configuration files?
  - Database-driven configuration vs file-based?

- **How are dropdown options and static lists defined?**
  - Are they in XML, code constants, database tables, or a mix?
  - How do we know if an option list is complete vs. sample data?

- **Are there environment-specific configurations?**
  - Development vs production differences?
  - State-specific or client-specific customizations?

### Code Access & Permissions

- **Do you have any restrictions on source code access or sharing?**
  - Proprietary or confidential code sections?
  - Licensing restrictions on third-party libraries?

- **Can we include source code file paths and line numbers in our documentation?**
  - Is this acceptable for the Evidence Audit Trail section?
  - Should we use absolute or relative paths?

- **Are there any deprecated or "do not document" sections of the codebase?**
  - Legacy code scheduled for removal?
  - Experimental features not in use?

---

## 3. Business Domain Knowledge

### Industry Context

- **What insurance industry terminology should we be aware of?**
  - Standard terms that must be used consistently (e.g., "endorsement" vs "rider")?
  - IFI-specific terminology or abbreviations?

- **Are there industry-standard patterns we should recognize?**
  - Common insurance workflows (quote → bind → issue)?
  - Standard coverage types or endorsement structures?

### Business Language Requirements

- **How should we describe technical concepts in business-friendly language?**
  - Examples: "validation method" → "ensures that..."?
  - Preferred phrasing for common patterns?

- **What level of business detail is expected?**
  - Should we explain WHY business rules exist (e.g., regulatory reason)?
  - Or just WHAT the rules are?

- **Are there specific acronyms or abbreviations to avoid or explain?**
  - Technical jargon that should be translated?
  - Business acronyms that are acceptable?

### User Experience Context

- **How do end users (agents) typically describe these workflows?**
  - What language do they use in training or support calls?
  - Common pain points or areas of confusion?

- **What UI patterns are standard across LOBs?**
  - Progressive disclosure (show/hide fields based on selections)?
  - Multi-step wizards or single-page forms?
  - Inline validation vs. submit-time validation?

---

## 4. Output Format & Delivery

### Documentation Standard Compliance

- **The `LOB_PLC_doc_standard.md` file defines the output format. Is this the ONLY acceptable format?**
  - Any flexibility in structure or formatting?
  - Are there required sections we can skip if not applicable (or must we mark as "N/A")?

- **The standard requires EVERY statement to have source code evidence. Is this absolute?**
  - What if evidence is in a compiled DLL or inaccessible code?
  - How should we handle inferred logic vs. explicitly documented logic?

- **Complete option enumeration is required for all dropdowns. What if option lists are incomplete in config files?**
  - Should we mark as "Unable to verify complete list"?
  - Should we attempt to infer from code or database?
  - Is it acceptable to note gaps and recommend SME validation?

### Format Specifics

- **UI text formatting: ALL UI text must be in bold quotes: `**"Text"**`. Is this strictly enforced?**
  - Field labels, button text, alert messages, help text, etc.?
  - What about placeholder text or default values?

- **Numbering hierarchy: Maximum depth is X.0, X.X, X.XX. Can we NEVER go deeper (X.X.X)?**
  - What if a section naturally requires more granularity?
  - Should we use bullets instead of deeper numbering?

- **Business language requirement: No "method calls, properties, technical jargon." How strict is this?**
  - Can we use terms like "database field" or "configuration setting"?
  - What about necessary technical context in the "Source Code Details" section?

### Evidence Audit Trail

- **The Evidence Audit Trail section is required. What should it contain?**
  - Summary of files analyzed?
  - Methodology notes (e.g., "Extracted from ASCX markup analysis")?
  - Known gaps or limitations in the analysis?

- **How detailed should source code references be?**
  - File path + line number sufficient?
  - Should we include code snippets or just references?
  - How should we handle dynamically generated content?

### Deliverable Format

- **What file format should the final deliverable be?**
  - Markdown (.md) as in the standard example?
  - Word document (.docx)?
  - PDF for formal handoff?
  - Interactive HTML viewer?

- **Should we include any supplementary materials?**
  - Screenshots of UI elements?
  - Data flow diagrams?
  - Field mapping tables?
  - Quality validation report from our review process?

---

## 5. Timeline & Prioritization

### LOB Sequencing

- **What is the priority order for documenting the 10+ LOBs?**
  - Which LOB should we start with?
  - Are there dependencies between LOBs that affect sequencing?

- **How long do you expect each LOB to take?**
  - What is an acceptable turnaround time?
  - Should we provide estimates after analyzing the first LOB?

- **Are there any LOBs that are more urgent than others?**
  - Business drivers (e.g., upcoming audit, modernization planning)?
  - Stakeholder priorities?

### Delivery Cadence

- **Would you prefer delivery of each LOB as completed, or batch deliveries?**
  - Real-time handoff as each LOB finishes?
  - Weekly or bi-weekly batch deliveries?

- **Should we provide progress updates during LOB extraction?**
  - Interim reports on findings or issues?
  - Weekly status summaries?

- **Are there specific milestones or checkpoints you'd like to establish?**
  - Review points after extraction phase?
  - Stakeholder reviews before finalizing each LOB?

### Effort Estimation

- **After we complete the first LOB, would you like us to estimate effort for remaining LOBs?**
  - Total time to completion?
  - Resource requirements?

- **Are there time constraints we should be aware of?**
  - Project deadlines?
  - Availability of SMEs for validation?
  - Seasonal business factors?

---

## 6. Success Criteria & Validation

### Quality Expectations

- **What does "high-quality" requirements documentation mean to you?**
  - Completeness (every field documented)?
  - Accuracy (matches actual system behavior)?
  - Clarity (understandable to non-technical stakeholders)?
  - Usability (easy to navigate and reference)?

- **How will you measure the success of this documentation effort?**
  - Ability to hand off to a development vendor?
  - Support for modernization planning decisions?
  - Training and onboarding of new team members?
  - Regulatory or audit compliance?

### Review & Validation Process

- **Who will review and approve each LOB's requirements documentation?**
  - Technical reviewers?
  - Business stakeholders?
  - Compliance or audit teams?

- **What is your review process?**
  - Single approval gate or multi-stage review?
  - How long do you typically need for review?
  - What happens if issues or gaps are identified?

- **Should we include a validation checklist with each deliverable?**
  - Our internal quality checks (e.g., format compliance)?
  - Items requiring stakeholder validation?
  - Known limitations or gaps?

### Handling Gaps & Ambiguities

- **What should we do when we encounter gaps or ambiguities in the source code?**
  - Document as "Unable to determine from source code"?
  - Flag for SME review?
  - Make best-effort inferences with caveats?

- **What if we find inconsistencies between code behavior and apparent intent?**
  - Document both and note discrepancy?
  - Flag as potential defect?
  - Defer to SME clarification?

- **What if configuration data appears incomplete (e.g., dropdown options)?**
  - Document what exists and note incompleteness?
  - Attempt to infer from usage in code?
  - Mark for validation against production system?

### Continuous Improvement

- **After the first LOB is delivered, would you like a retrospective discussion?**
  - What worked well?
  - What should we adjust for subsequent LOBs?
  - Any changes to format or approach?

- **Should we capture "lessons learned" across LOBs?**
  - Common patterns discovered?
  - Recommended improvements to the codebase or documentation?
  - Insights for modernization planning?

- **How can we make each subsequent LOB extraction more efficient?**
  - Reusable templates or patterns?
  - Automated extraction for certain sections?
  - Streamlined review processes?

---

## 7. Additional Context & Considerations

### Scope Boundaries

- **What should we explicitly EXCLUDE from documentation?**
  - Infrastructure code (deployment, configuration management)?
  - Shared utility libraries?
  - Third-party libraries or frameworks?

- **Should we document deprecated features or legacy code paths?**
  - If still in the codebase but not actively used?
  - If scheduled for removal?

- **How should we handle "in-flight" or partially implemented features?**
  - Document as-is with caveats?
  - Exclude entirely?
  - Flag as incomplete?

### Communication & Coordination

- **Who is the primary point of contact for questions during extraction?**
  - Technical questions about code?
  - Business logic questions?
  - Process/format questions?

- **What is your preferred communication channel?**
  - Email with specific subject line format?
  - Project management tool?
  - Regular check-in meetings?

- **How quickly do you typically need to respond to questions?**
  - Same day for blocking issues?
  - Weekly for non-urgent clarifications?

### Long-Term Use

- **How will this documentation be used after completion?**
  - Handoff to modernization vendor?
  - Internal reference for maintenance?
  - Training and onboarding?
  - Audit or compliance purposes?

- **Should we structure the documentation with future use cases in mind?**
  - Cross-references between LOBs?
  - Indexing or searchability requirements?
  - Version control or change tracking?

- **Will this documentation need to be maintained or updated?**
  - As the system evolves?
  - After modernization begins?
  - Who will own updates?

---

## Notes for Mr. Ethan

**How to Use This Document:**

1. **Pre-Project Kickoff:** Use the full question set to establish baseline understanding with IFI stakeholders.

2. **Per-LOB Cycle:** Focus on **Section 1 (LOB-Specific Context)** at the start of each new LOB extraction. Reference other sections as needed for clarification.

3. **Prioritize Questions:** Not every question may apply to every LOB. Use judgment to focus on the most relevant questions for each context.

4. **Document Answers:** Capture stakeholder responses in a structured format (e.g., `//rupert/ifi/.scratch/lob_[name]_stakeholder_responses.md`) so the team can reference them during extraction.

5. **Iterative Clarification:** Some questions may only arise after initial analysis. Be prepared for follow-up questions after the team begins extraction.

6. **Continuous Learning:** After the first LOB is completed, refine your question set based on what was most valuable and what gaps emerged.

**Key Areas to Emphasize with Stakeholders:**

- ✅ **Format compliance is non-negotiable** - The LOB_PLC_doc_standard.md format must be followed exactly
- ✅ **Source code evidence is required** - Every statement needs file/line references
- ✅ **Business language is critical** - No technical jargon in user-facing sections
- ✅ **Completeness matters** - All fields, all options, all rules must be documented (or marked as unable to verify)
- ✅ **SME availability** - Subject matter experts may be needed for clarifications or validation

**Success Indicators:**

You've gathered sufficient context when you can confidently answer:
- What is this LOB and what does it do?
- Where is the source code and how is it structured?
- What are the most complex business rules to extract?
- What does a "complete" requirements document look like for this LOB?
- Who validates the output and what are they looking for?
- When is this LOB documentation due?

---

**Document Version:** 1.0  
**Created:** For IFI Requirements Reverse Engineering Project  
**Purpose:** Pre-extraction stakeholder discovery to ensure high-quality requirements documentation
