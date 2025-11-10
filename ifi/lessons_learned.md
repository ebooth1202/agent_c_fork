# IFI Analysis Team - Lessons Learned

**Purpose**: Shared knowledge repository for IFI analysis team specialists
**Reference**: All specialists (Rex, Aria, Mason) should review relevant sections before starting work

---

## ⚠️ CRITICAL: ZERO INFERENCE / ZERO ASSUMPTION TOLERANCE

**Lesson Learned**: WCP PLC Analysis - Documented "Limit Format Explanation" stating three slash-separated values (100/500/100) represent "Bodily Injury by Disease - Policy Limit / Bodily Injury by Disease - Each Employee / Bodily Injury by Accident - Each Accident." Client correctly identified this as INFERENCE with ZERO source code evidence.

**Root Cause**: Assumed industry-standard Workers' Compensation terminology could be documented without explicit source code verification

**MANDATORY RULE FOR ALL AGENTS AND ALL LOBs**:

### IF IT'S NOT EXPLICITLY IN THE SOURCE CODE, DO NOT DOCUMENT IT. ZERO EXCEPTIONS.

**What This Means**:
- ❌ DO NOT infer meaning from industry standards
- ❌ DO NOT assume standard terminology applies
- ❌ DO NOT document "common knowledge" interpretations
- ❌ DO NOT reference external industry practices without source evidence
- ❌ DO NOT explain technical formats based on "typical" patterns
- ❌ DO NOT use subject matter expertise to fill in gaps
- ❌ DO NOT document interpretations based on policy forms or carrier documentation

**Evidence-Only Standard**:
- ✅ ONLY document what source code explicitly defines, labels, comments, or describes
- ✅ If explanation is missing from source code, DO NOT ADD IT from external knowledge
- ✅ If format/structure is unclear, document ONLY the format itself: "Format: X/Y/Z (meaning not defined in source code)"
- ✅ If stakeholder needs interpretation, they must provide source (policy forms, carrier docs, SME confirmation)
- ✅ When in doubt, LEAVE IT OUT

**Verification Protocol**:
1. Identify claim in requirements/documentation
2. Search source code for EXPLICIT definition/label/comment/description
3. If NOT found in source code → DO NOT DOCUMENT
4. If industry knowledge suggests interpretation → IGNORE unless source code verifies
5. If uncertain whether evidence is explicit enough → DO NOT DOCUMENT

**Example from WCP PLC (What Went Wrong)**:
- ✅ Source code shows: "100/500/100", "500/500/500" (dropdown options exist)
- ❌ Source code does NOT show: What the three values mean
- ❌ INCORRECT documentation: Explained based on insurance industry standards
- ✅ CORRECT documentation: List the options WITHOUT explaining what the three values represent

**Why This Matters**:
- Stakeholder trust depends on 100% accuracy
- Inference creates risk of documenting incorrect interpretations as fact
- Client review process WILL catch assumptions and question deliverable trustworthiness
- ZERO TOLERANCE for assumptions maintains credibility
- One unverified claim destroys confidence in entire deliverable

**Quality Standard**: 

**EVIDENCE-ONLY DOCUMENTATION MEANS EXACTLY WHAT IT SAYS:**
- **EVIDENCE ONLY**
- **NO INFERENCE**
- **NO ASSUMPTIONS**
- **NO EXTERNAL KNOWLEDGE WITHOUT SOURCE VERIFICATION**
- **WHEN IN DOUBT, LEAVE IT OUT**

**This is non-negotiable. No exceptions. No rationalizations. If it's not in the source code, it doesn't go in the document.**

---

## Insurance Domain Pattern Recognition

### Commercial General Liability (CGL) Patterns

**Coverage Pattern Recognition**:
- Bodily injury and property damage coverage structures
- Personal and advertising injury patterns
- Medical payments coverage configurations
- Products and completed operations aggregate logic
- Per occurrence vs aggregate limit structures

**Rating and Classification Patterns**:
- Industry classification systems (ISO, NCCI) in code
- Rating territory logic and geographic variations
- Class code hierarchies and rating factor applications
- Experience modification patterns
- Exposure basis patterns (sales, payroll, square footage)

**Premium Calculation Patterns**:
- Base premium calculation algorithms
- Experience modification applications
- Schedule credits and debits logic
- Premium audit rules and adjustments
- Multi-coverage premium coordination patterns

**Underwriting Rule Patterns**:
- Eligibility criteria by industry classification
- Risk assessment factors and scoring algorithms
- Approval workflow logic and authority limits
- Kill question patterns and hard stops
- Conditional approval requirements

### General Insurance Business Logic Patterns

**Rating Logic Recognition**:
- Premium calculation hierarchies (base + territory + class + mods)
- Rating factor application sequences
- Multi-tier rating structures in code
- Conditional rating adjustments
- Rate table lookup patterns

**Eligibility Rules Recognition**:
- Coverage availability by state/class/risk factors
- Hard stop vs soft restriction patterns
- Multi-factor eligibility determination
- Conditional coverage offering logic

**Validation Hierarchy Patterns**:
- Hard stops vs warnings vs informational messages
- Validation sequence and dependencies
- Override authority patterns
- User guidance for validation resolution

**Workflow State Patterns**:
- Quote → Rate → Bind → Issue → Endorse lifecycle
- State transition validation and prerequisites
- Conditional workflow paths
- State-dependent data availability

**Feature Flag Patterns**:
- LOB-specific behavior switches
- Effective date logic for rollout
- State-specific feature availability
- Conditional feature enablement

### LOB-Specific Pattern Detection

**Commercial LOB Patterns** (WCP, BOP, CGL):
- Business entity-based logic (FEIN, business classification)
- Payroll/sales exposure patterns
- Commercial section field patterns
- Business organization type logic

**Personal LOB Patterns** (Home, Auto):
- Individual-based logic (driver records, property characteristics)
- Personal section field patterns
- Household member patterns
- Individual risk assessment logic

**Critical**: Never mix Commercial and Personal LOB patterns in same analysis

### State-Specific Variations

**Pattern Recognition**:
- State-specific coverage requirements in code
- Regulatory-mandated endorsements by state
- State-specific validation rules
- Rate regulation variations by state

**Extraction Guidance**:
- Always enumerate states explicitly (never "various states")
- Document state-specific conditional logic separately
- Verify state-specific patterns independently (don't assume consistency)

---

## Pattern Extraction Quality Lessons

### Complete Option Enumeration

**Lesson**: "Various options" or "several choices" is insufficient
**Practice**: Extract ALL dropdown options or mark as UNVERIFIED
**Why**: Stakeholders need complete option lists for requirements

### XML Configuration Attribute Filtering (CRITICAL)

**Lesson Learned**: WCP PLC Analysis - Documented 13 Employer's Liability options when only 4 were user-accessible. Failed to apply ignoreForLists="Yes" filter in DiamondStaticData.xml.
**Root Cause**: Extracted all XML options without checking exclusion attributes
**Practice**: 
- Check EVERY option for filtering attributes (ignoreForLists, inactive, disabled, hidden)
- Apply exclusion logic BEFORE counting "user-accessible options"
- Document filtered vs total counts if helpful: "4 user-accessible (9 filtered via ignoreForLists)"
- Grep for common exclusion patterns: ignoreForLists, IsActive="false", Disabled="true"
**Why**: Configuration files often contain inactive/historical options not available to users
**Evidence Standard**: "(X total user-accessible options)" means AFTER applying all filters
**Example**: DiamondStaticData.xml Lines 12110-12164 showed 13 options, but 9 had ignoreForLists="Yes"

### Dynamic Option Loading Configuration File Analysis (CRITICAL)

**Lesson Learned**: WCP PLC Analysis - Initially documented only 2 of 4 Employer's Liability options because code loads options dynamically from QuickQuoteXML/DiamondStaticData.xml. Code only explicitly referenced values 311 and 313, missing 312 and 314.
**Root Cause**: 
- Over-reliance on VB.NET code files without pursuing configuration data sources
- Saw QuickQuoteHelperClass.LoadStaticDataOptionsDropDown() but didn't trace to XML
- Documented "additional options exist but not enumerated" instead of finding them
- Didn't search XML files for "EmployersLiability" or "Employer" patterns
- Didn't ask user if previous analysis had complete option data
**Practice**:
- When code shows dynamic loading (LoadStaticDataOptionsDropDown, LoadFromXML, GetConfigOptions, etc.), this is a RED FLAG
- IMMEDIATELY search for configuration files: workspace_grep for field name across *.xml, *.json, *.config files
- NEVER document "additional options exist" - FIND THEM or mark UNVERIFIED
- Check if previous analysis documents contain the complete data set
- Ask user: "Do you have the complete option set for [field] from configuration?"
- Don't settle for partial enumeration from code comments
**Why**: 
- Incomplete option sets create incorrect testing requirements
- Development teams need EXACT option lists for dropdown implementation
- "Additional options exist" is not actionable for developers
**Verification Protocol**:
  1. See dynamic loading code → Search for config file immediately
  2. workspace_grep patterns: "[FieldName]", "[DropdownName]", "[BusinessConcept]"
  3. Search file types: *.xml, *.json, *.config, *.settings
  4. If config file found: Extract COMPLETE option set with values/IDs
  5. If config file not found: Ask user if they have config data or previous analysis
  6. If still not found: Mark as UNVERIFIED and note limitation explicitly
**Example**: 
- ❌ WRONG: "Additional Employer's Liability options exist in configuration (not enumerated)"
- ✅ RIGHT: "4 user-accessible options: 100/500/100 (311), 500/1,000/500 (312), 500/500/500 (313), 1,000/1,000/1,000 (314)"
**Red Flag Code Patterns**:
- LoadStaticDataOptionsDropDown()
- BindDropDown(GetConfigOptions())
- PopulateFromXML()
- GetLookupValues()
- LoadFromDatabase()
**Immediate Action**: Search for the configuration/data source and extract complete option set

### Conditional Scenario Completeness

**Lesson**: Document ALL conditional combinations, not just happy path
**Practice**: Identify all factors → List states → Create scenario for each combination
**Example**: 
- Factor 1: Experience Mod (= 1.0 or ≠ 1.0)
- Factor 2: Date presence (has date or no date)
- Required scenarios: 3 combinations documented

### UI Field Existence Verification (CRITICAL)

**Lesson Learned**: WCP PLC Analysis - Documented SSN and DOB fields as "(Required)" for all 7 endorsements when these fields DO NOT EXIST in ctl_WCP_NamedIndividual.ascx UI control.
**Root Cause**: Assumed fields existed based on data model or typical patterns without verifying UI source code
**Practice**:
- BEFORE documenting any field as "Required", verify field EXISTS in UI control (.ascx markup)
- Grep search for field name in UI controls: "SSN|Social|DateOfBirth|DOB"
- If grep returns zero results, field does NOT exist - do not document
- Check validation code (.ascx.vb ValidateControl method) for field validation
- Distinguish: Data model properties ≠ UI form fields
**Why**: Documenting non-existent fields as "Required" destroys stakeholder trust
**Verification Protocol**:
  1. Identify field in requirements
  2. Grep for field in UI control files
  3. If found: Document with validation evidence
  4. If not found: DO NOT DOCUMENT or mark as UNVERIFIED
**Example**: WCP Named Individual control has ONLY Name (txtName) and Type (ddlType) fields - no SSN, DOB, Ownership %, etc.

### State Logic Enumeration

**Lesson**: Never use cross-references for state logic
**Practice**: Always enumerate specific states in each section
**Why**: Stakeholders read sections independently
**Example**: "Indiana (IN), Illinois (IL), Kentucky (KY)" not "See Section X"

### Informational Text Requirements Capture (CRITICAL)

**Lesson Learned**: WCP PLC Analysis - Completely missed Healthcare Insurance Proof requirement for Inclusion of Sole Proprietors. Client correctly recalled "some sort of healthcare assessment."
**Root Cause**: Focused only on form fields (textboxes, dropdowns), ignored informational text that IS a requirement
**Practice**:
- Search for informational text sections in UI markup: trInfoRow, informationalText CSS class, static text blocks
- Check conditional display logic: When is informational text shown? (by endorsement type, state, etc.)
- Document informational requirements even if no form field/validation exists
- Grep patterns: "informationalText", "<td colspan", static requirement text
**Why**: Informational requirements (upload documents, provide proof, contact underwriter) are BUSINESS REQUIREMENTS even without validation
**Structure for Documentation**:
  - **[Requirement Name]**: (Informational Requirement)
  - Description of what user must do
  - Trigger conditions for when requirement applies
  - Note: "This is an informational requirement (no form field validation)"
**Example**: ctl_WCP_NamedIndividual.ascx Lines 45-48 - Healthcare proof upload requirement shown for Inclusion of Sole Proprietors

---

## Architecture Analysis Lessons

### Integration Point Identification

**Lesson**: External service integrations critical for insurance systems
**Practice**: Document rating engines, policy admin systems, compliance services
**Why**: Integration points affect modernization decisions

### Workflow State Management

**Lesson**: Policy lifecycle workflows have complex state dependencies
**Practice**: Document state transitions, prerequisites, conditional paths
**Why**: Workflow accuracy critical for policy processing

---

## Requirements Documentation Lessons

### Business Language Translation

**Lesson**: Stakeholders don't understand technical terms
**Practice**: Remove method calls, property names, technical jargon
**Examples**:
- ❌ "CalculatePremium() method invoked"
- ✅ "System calculates premium based on coverage selections"

### Evidence Traceability

**Lesson**: Every requirement must trace back to source
**Practice**: Maintain file + line references through consolidation
**Why**: Stakeholders need to verify requirements against code

### ONE Document Mandate

**Lesson**: Stakeholders can't navigate multiple documents
**Practice**: Consolidate all findings into ONE comprehensive document
**Why**: Single stakeholder-ready deliverable

---

## Scope Management Lessons

### LOB Isolation

**Lesson**: Cross-LOB contamination creates confusion
**Practice**: Focus exclusively on assigned LOB, no other LOB patterns
**Why**: Each LOB has distinct business rules and requirements

### Feature Boundary Clarity

**Lesson**: Scope creep produces unwanted content
**Practice**: Define feature boundaries clearly, extract within boundaries only
**Why**: Stakeholders request specific scope, not comprehensive analysis

### Policy Level vs Full LOB Distinction

**Lesson**: Policy-level analysis is NOT full LOB analysis
**Practice**: 
- Policy Level: Policy-level functionality within LOB (endorsements, policy options)
- Full LOB: Complete system analysis (all business logic, UI, validation)
**Why**: Different request types require different scope boundaries

---

## Quality Gate Lessons

### Evidence Requirements Non-Negotiable

**Lesson**: Assumptions create quality failures
**Practice**: Every pattern/requirement must have source evidence or UNVERIFIED marking
**Why**: Stakeholder deliverables must be accurate

### Validation Code Completeness Check (CRITICAL)

**Lesson Learned**: WCP PLC Analysis - Documented Type field as required for Exclusion of Amish Workers and 5 other endorsements. Reality: Type field only REQUIRED for Inclusion of Sole Proprietors (validated lines 346-349). For other endorsements, field is HIDDEN (lines 130-151 SetControlType).
**Root Cause**: Did not check ValidateControl method for ALL endorsement types (NIType_Enum cases)
**Practice**:
- Locate ValidateControl method in .ascx.vb code-behind
- Check validation logic for EVERY endorsement type (Select Case on enum)
- Note which cases have validation vs which have "Exit Select" (no validation)
- Check SetControlType or similar display logic - hidden fields cannot be required
- Document ONLY validated fields as "Required"
**Validation Evidence Format**: "If [field].Text.Trim = \"\" Then ValidationHelper.AddError([field], \"Missing [Field]\")"
**Why**: Validation code is source of truth for "Required" status, not assumptions
**Example**: Only Inclusion of Sole Proprietors validates Type field (lines 346-349). All other cases (lines 350-359) have no Type validation.

### Self-Check Before Gate Keeper

**Lesson**: Gate Keeper rejections are expensive (rework time)
**Practice**: Thorough self-check before requesting Gate Keeper validation
**Why**: Catch issues early before formal validation

### Clone Context Management

**Lesson**: Clones running out of context waste tokens
**Practice**: 15-20min MAX focused tasks, validate partial work if clone fails
**Why**: Context management prevents failures and enables recovery

---

## Communication Efficiency Lessons

### Compressed Handoffs

**Lesson**: Passing full documents in conversation burns tokens
**Practice**: Pass metadata locations, not full content
**Example**: "Patterns at //IFI/meta/rex/feature/" not quoting all patterns

### Token-Efficient Status Updates

**Lesson**: Verbose status updates waste tokens
**Practice**: Concise completion reports with workspace references
**Example**: "Pattern extraction complete - 47 patterns, metadata at [location]"

---

## Usage Guidelines for Specialists

**Before Starting Work**:
1. Review lessons relevant to your role (Rex: pattern extraction, Aria: architecture, Mason: documentation)
2. Review lessons relevant to request type (Policy Level, Full LOB, specific LOB)
3. Apply lessons during work execution
4. Add new lessons as discovered

**After Completing Work**:
- If you discover new patterns or quality issues, document as lessons learned
- Share critical lessons with Douglas for team knowledge

---

**This is a living document - lessons accumulate as team gains experience**


---

## Insurance Architecture Patterns

### CGL (Commercial General Liability) Architecture

**Coverage Architecture Patterns**:
- Multi-layer coverage structures (occurrence limits, aggregate limits, deductibles)
- Coverage type segregation (bodily injury, property damage, medical payments, etc.)
- Per occurrence vs aggregate limit architectural separation
- Products and completed operations aggregate calculation architecture

**Rating Engine Integration Architecture**:
- Industry classification architectural integration (ISO, NCCI systems)
- Rating territory architecture and geographic service boundaries
- Class code hierarchy architectural implementation
- Experience modification architectural application patterns
- Multi-factor rating calculation component architecture

**Premium Calculation Component Architecture**:
- Base premium calculation service architecture
- Experience modification application component design
- Schedule credits/debits architectural implementation
- Premium audit workflow architecture
- Multi-coverage premium coordination architectural patterns

**Underwriting Workflow Architecture**:
- Eligibility criteria architectural enforcement (by class/industry)
- Risk assessment scoring architectural integration
- Approval workflow and authority limit architecture
- Kill question architectural implementation (hard stops)
- Conditional approval requirement architecture

### Policy Lifecycle Workflow Architecture

**State Management Architecture**:
- Quote → Rate → Bind → Issue → Endorse lifecycle state architecture
- State transition validation architectural patterns
- Conditional workflow path architecture based on state
- State-dependent data availability architectural controls

**Workflow Component Boundaries**:
- Clear separation between lifecycle stages architecturally
- Prerequisites and validation gates at state transitions
- Rollback and cancellation architectural patterns

### State-Specific Architectural Variations

**Regulatory Compliance Architecture**:
- State-specific coverage requirement architectural implementation
- Regulatory-mandated endorsement architectural integration
- State-specific validation rule architectural patterns
- Rate regulation architectural variations by state

**Architectural Isolation Patterns**:
- State-specific logic segregation (avoid tight coupling)
- Configuration-driven state variations (externalized rules)
- State-specific component variations vs shared components

### Regulatory Compliance Architectural Patterns

**Audit Trail Architecture**:
- Transaction logging architectural patterns
- Change tracking architectural implementation
- Compliance reporting architectural integration
- Data retention architectural requirements

**Validation Framework Architecture**:
- Hard stop vs soft warning architectural separation
- Override authority architectural enforcement
- Compliance checkpoint architectural positioning
- Regulatory rule engine architectural integration

### Insurance System Integration Architecture

**External System Integration Patterns**:
- Rating service architectural integration (API boundaries, data contracts)
- Policy administration system architectural connections
- Document generation service architectural integration
- Payment processing architectural boundaries
- Compliance service architectural integration

**Integration Quality Patterns**:
- Error handling at integration boundaries
- Retry logic architectural patterns
- Circuit breaker architectural implementations
- Integration monitoring and logging architecture

---

## Architecture Analysis Lessons (Aria-Specific)

### Component Boundary Identification

**Lesson**: Insurance component boundaries should align with business domain boundaries
**Practice**: Map architectural components to insurance business domains (policy management, rating, underwriting)
**Why**: Domain-aligned architecture supports business logic clarity

### Integration Point Critical Analysis

**Lesson**: Insurance systems heavily integrate with external services (rating engines, compliance, payment)
**Practice**: Document ALL integration points with architectural evidence (interfaces, protocols, data contracts)
**Why**: Integration architecture affects modernization strategy and regulatory compliance

### State-Dependent Architecture Detection

**Lesson**: Insurance systems have state-specific architectural variations for regulatory compliance
**Practice**: Identify architectural patterns that vary by state, document separately
**Why**: State-specific architecture must be preserved in modernization

### Technical Debt Architectural Impact

**Lesson**: Architectural technical debt (God objects, tight coupling) impacts modernization
**Practice**: Identify architectural debt, assess modernization impact, prioritize refactoring
**Why**: Architectural quality affects long-term maintainability and regulatory compliance

### Current State Architecture Focus

**Lesson**: Architecture analysis documents CURRENT STATE, not ideal future state
**Practice**: Document existing architecture accurately, note modernization opportunities separately
**Why**: Stakeholders need to understand current system before modernizing


---

## Requirements Documentation - Insurance Business Language

### CGL Business Terminology Translation

**Coverage Documentation Patterns**:
- **Bodily Injury**: "Coverage for third-party bodily injury claims" (not "BI limit calculation")
- **Property Damage**: "Coverage for third-party property damage" (not "PD aggregate logic")
- **Occurrence Limits**: "Maximum coverage per single incident" (not "per occurrence limit variable")
- **Aggregate Limits**: "Total coverage limit for policy period" (not "aggregate calculation method")

**Premium Calculation Documentation**:
- ❌ Technical: "CalculateBasePremium() applies mod factor and territory adjustment"
- ✅ Business: "Base premium is calculated using classification rate, adjusted for experience modification and geographic territory"

**Classification Documentation**:
- ❌ Technical: "ClassCode lookup returns rating factor from table"
- ✅ Business: "Business classification determines applicable rating factors"

### State-Specific Requirement Documentation

**State Variation Documentation Patterns**:
- Document state-specific requirements separately within functional sections
- Enumerate specific states (never "various states" or "some states")
- Structure: "In [State1, State2, State3]: [requirement]"
- Clearly distinguish state-mandated vs optional requirements

**Regulatory Requirement Documentation**:
- Identify regulatory vs business requirements clearly
- Note regulatory authority (state law, ISO requirement, NCCI mandate)
- Document compliance constraints separately from business preferences
- Structure: "Regulatory Requirement ([Authority]): [requirement]"

**Example State-Specific Documentation**:
```
**State-Specific Coverage Requirements**:
- California (CA): Sexual harassment coverage mandatory
- New York (NY): Disability benefits coverage required
- Texas (TX): Waiver of subrogation available but not mandatory
```

### Insurance Business Logic Translation

**Experience Modification Documentation**:
- ❌ Technical: "If expMod != 1.0, enable expModEffectiveDate field"
- ✅ Business: "When experience modification differs from 1.0, effective date must be provided"

**Rating Factor Documentation**:
- ❌ Technical: "Apply territoryFactor * classFactor * modFactor to basePremium"
- ✅ Business: "Premium calculation incorporates geographic territory, business classification, and experience modification factors"

**Eligibility Rule Documentation**:
- ❌ Technical: "If riskScore > threshold, block submission"
- ✅ Business: "Applications exceeding risk threshold require underwriter review before proceeding"

### Regulatory Compliance Documentation

**Audit Trail Requirements**:
- Document what changes must be logged (not how logging works technically)
- Structure: "System must record: [user action, timestamp, previous value, new value]"
- Focus on business compliance need, not technical implementation

**Compliance Workflow Requirements**:
- Document regulatory checkpoints in business process terms
- Identify mandatory vs optional compliance steps
- Structure: "Before [business action], system must verify [compliance requirement]"

**Data Retention Requirements**:
- Document what must be retained and for how long (not how retention works)
- Structure: "Policy documents must be retained for [X years] per [regulatory authority]"

### Multi-Factor Conditional Logic Documentation

**Complex Insurance Logic Translation**:

When documenting complex insurance business logic with multiple factors:

**Pattern**: State + Coverage + Classification + Experience Mod → Premium Adjustment

**Documentation Structure**:
```
**Premium Adjustment Logic**:

System adjusts premium based on:
1. Geographic territory (state-specific rating factors)
2. Coverage selections (per-coverage base rates)
3. Business classification (industry risk factors)
4. Experience modification (claims history impact)

Calculation Sequence:
- Base premium determined by coverage and classification
- Territory factor applied based on business location state
- Experience modification factor applied if not 1.0
- Schedule credits/debits applied for eligible risk characteristics
```

**NOT**: "System calls CalculatePremium(state, coverage, class, mod) and returns adjusted amount"

### Business Impact Documentation

**Documenting Consequences of Selections**:
- Focus on WHAT HAPPENS for business users, not HOW it's coded
- Structure: "When [user action], system [business consequence]"
- Avoid technical implementation details in business impact sections

**Examples**:
- ✅ "When Waiver of Subrogation endorsement is added, premium increases based on coverage limits"
- ❌ "When WaiverOfSubrogation property set to true, AddEndorsementPremium() method calculates increase"

---

## Requirements Documentation - Mason Specific Lessons

### Business Language Translation Critical Points

**Remove Technical Implementation**:
- Never include method names in requirement descriptions
- Never reference property names in business workflows
- Focus on user actions and system responses
- Translate database field names to business concepts

### Ambiguous Technical Phrasing Prevention (CRITICAL)

**Lesson Learned**: WCP PLC Analysis - Documented Number of Waivers as "limiting input to digits 0-9 only". Client successfully entered "11". Phrase was AMBIGUOUS.
**Root Cause**: "Digits 0-9" can mean:
  - Character input restriction (0-9 keys allowed) → permits 1, 11, 100, 999
  - Value restriction (0-9 maximum value) → permits only single-digit values
**Practice**:
- When documenting input restrictions, be EXPLICIT about character vs value restrictions
- If onkeypress restricts to numeric characters, say: "Input restricted to numeric characters (0-9 keys), permitting multi-digit values"
- If validation enforces max value, say: "Value must be between 0 and 9 (single digit only)"
- Test ambiguous phrases: Could a user misinterpret this?
- Add examples: "(e.g., 1, 11, 100)" for multi-digit or "(0-9 only, single digit)" for value restriction
**Why**: Ambiguous phrasing creates incorrect stakeholder expectations
**Evidence Source**: Check onkeypress JavaScript (character restriction) AND validation code (value range restriction)
**Example**: `onkeypress='return event.charCode >= 48 && event.charCode <= 57'` restricts CHARACTERS not VALUES - allows 11, 22, 100, etc.

**Example Translations**:
```
Technical → Business:
- txtExpMod_TextChanged → "When experience modification value changes"
- INQuote.HasExclusionOfAmishWorkers → "When Exclusion of Amish Workers endorsement is selected"
- ClassCode.GetRatingFactor() → "System determines rating factor based on business classification"
```

### Consolidation Without Losing Evidence

**Lesson**: When consolidating Rex + Aria findings, maintain source traceability
**Practice**: 
- Transform technical patterns to business language
- Keep Source Code Details sections with file + line references
- Don't lose evidence during business language translation

**Why**: Stakeholders need business-friendly requirements WITH ability to verify against source

### ONE Document Structural Integrity

**Lesson**: Integrating multiple specialist findings requires clear section strategy
**Practice**:
- Business requirements (from Rex) as main sections
- Architecture context (from Aria) as subsections within relevant features
- Maintain flow (stakeholders read top-to-bottom)
- No separate standalone sections per specialist

**Why**: ONE cohesive document, not assembled collection of specialist outputs


---

## Complex UI Documentation Patterns

### When to Use Enhanced UI Documentation

**Use Enhanced Format For**:
- Modal popups with multi-step workflows
- Complex validation-heavy interfaces
- Dynamic form interactions with progressive disclosure
- Multi-state visual feedback patterns

**Use Standard Format For**:
- Simple text inputs
- Basic dropdowns
- Standard checkboxes
- Single-state fields

### Enhanced UI Documentation Elements

**User Interaction Flows**:
- Document initial display state → user action → system response → visual feedback
- Capture progressive disclosure sequences (what triggers additional fields)
- Map error state transitions (normal → error → recovery)

**Visual Feedback Patterns**:
- Color changes (label color shifts, border changes)
- Dynamic indicators (asterisks, icons, tooltips appearing)
- Validation feedback timing (real-time vs on-blur vs on-submit)

**Error Recovery Workflows**:
- How users identify errors (visual indicators)
- Steps to fix validation issues
- Success confirmation feedback
- Form submission prevention/enablement logic

**Client-Side Evidence**:
- JavaScript functions for UI behavior
- CSS classes for visual states
- Event handlers for user actions
- Real-time validation implementation

### Over-Documentation Prevention

**Lesson**: Not every field needs enhanced UI documentation
**Practice**: Use enhanced format ONLY when complexity warrants it
**Why**: Simple fields with standard format don't need multi-paragraph interaction flows


---

## Streamlined Extraction Process Lessons (CGL/BOP/CAP)

### Streamlined Process Efficiency

**Lesson Learned**: CGL/BOP/CAP Policy Level Coverages - Successfully executed streamlined 3-phase process delivering ONLY standard format document, achieving 75% time reduction vs full 8-phase process.

**Context**: Client requested requirements-only deliverable without modernization strategy, executive summaries, or supporting documents.

**Practice**:
- **Streamlined 3-Phase Process**:
  1. Phase 1: Targeted Reconnaissance (identify files, configuration sources)
  2. Phase 2: Extract Complete Requirements (apply all lessons, extract from config)
  3. Phase 3: Create Standard Format Document ONLY (no extras)
  
- **When to Use Streamlined**:
  - Client requests requirements document only
  - No modernization strategy needed
  - No executive summary needed
  - Single deliverable focus
  
- **When to Use Full Process**:
  - Client needs strategic analysis
  - Modernization planning required
  - ROI analysis needed
  - Multiple stakeholder documents

**Efficiency Gains**:
- Time: 6 hours vs 2 days (75% faster)
- Documents: 1 vs 12 (92% reduction)
- Phases: 3 vs 8 (63% reduction)
- Focus: Targeted requirements extraction

**Quality Maintained**:
- Same format compliance (LOB_PLC_doc_standard.md)
- Same verification rigor (100% source-verified)
- Same lesson application (complete options, Application integration)
- Same traceability (file + line numbers)

**Trigger Phrase**: "Run streamlined for [LOB]" or "Proceed with streamlined [LOB] Policy Level Coverages extraction - standard format document ONLY"

**Why**: Not all clients need full strategic analysis - many just need accurate requirements documentation

**Success Metrics**: Delivered CGL, BOP, and CAP in same time as one full WCP analysis

---

## Version Management and Feature Flag Patterns

### Version Crossing Documentation Pattern

**Lesson Learned**: CAP Policy Level Coverages - System has major version crossing on 8/1/2025 (Tasks 52972/52979) changing field structure (combined Liability/UM/UIM → separated fields + UMPD addition).

**Root Cause**: Feature flags with effective date create two different system versions that must be documented separately.

**Practice**:
- **Detect Version Crossings**: Look for IsMultistateCapableEffectiveDate(), date-based feature flags, version attributes in XML
- **Document Both Versions**: Create separate sections for before/after with comparison
- **Prominent Placement**: Put version crossing in Section 1.1 or 1.0 with clear date
- **Comparison Table**: Show side-by-side what changes
- **Value ID Changes**: Medical Payments used different IDs (11/12/15 vs 170/171/173)
- **Field Structure Changes**: Combined dropdown vs separated fields
- **Coverage Additions**: UMPD added in new version

**Documentation Structure**:
```markdown
### 1.1 Version Crossing - [Date]

**Effective Date Function**: IsMultistateCapableEffectiveDate(Quote.EffectiveDate)

**BEFORE [Date]**:
- [Field structure]
- [Options with Value IDs]

**ON/AFTER [Date]**:
- [New field structure]
- [New options with Value IDs]

**Comparison Table**: [Side-by-side]
```

**Why**: 
- Two versions exist in production simultaneously based on effective date
- Developers need to implement BOTH versions
- Testing must cover BOTH scenarios
- Business users need to understand date-based behavior changes

**Example**: CAP Section 1.1 documents combined vs separated Liability/UM/UIM with 8/1/2025 crossing

**Red Flag Patterns**:
- IsMultistateCapableEffectiveDate()
- Before20250801="Yes" or After20250801="Yes" in XML
- EffectiveDate >= CDate() comparisons
- Feature flag constants for dates

### Helper Method Option Removal Logic

**Lesson Learned**: CGL/CAP Analysis - CompCollDeductibleHelper.RemoveCompCollOptions() removes deductible options <500 from multiple dropdowns. Must document BOTH config options AND runtime removal.

**Context**: DiamondStaticData.xml contains complete option set, but helper methods remove options at runtime based on feature flags.

**Practice**:
- **Extract from Config**: Get ALL options from DiamondStaticData.xml
- **Identify Removal Methods**: Search for Remove*, Filter*, Exclude* helper methods
- **Document Both**: "X total options in config, Y removed by [Helper method], Z user-accessible"
- **Specify Removed Options**: List which specific options/values are removed
- **Document Trigger**: When does removal happen (feature flag, date, state, etc.)

**Documentation Pattern**:
```markdown
#### Complete Option Set

**Configuration**: DiamondStaticData.xml contains 7 deductible options

**Runtime Removal**: CompCollDeductibleHelper.RemoveCompCollOptions() removes:
- 100 (Value: 1)
- 250 (Value: 2)

**User-Accessible**: 5 options after removal:
- 500 (Value: 3)
- 1,000 (Value: 4)
- [etc.]

**Trigger**: CompCollDeductibleAvailable feature flag = True
```

**Why**: Complete picture requires BOTH configuration AND runtime logic

**Examples from CGL/CAP**:
- GK Comprehensive: 4 options after removing 100/500, 250/1000
- GK Collision: 4 options after removing 100, 250
- Hired Car Collision: 5 options after removing 100, 250
- UM for Indiana: 7 options after removing 750,000 (Bug 59603, old version)
- Liability for Ohio: 8 options after removing blank (new version)

**Red Flag Code Patterns**:
- CompCollDeductibleHelper.RemoveCompCollOptions()
- RemoveItem() calls in LoadStaticData methods
- Items.Remove() on dropdowns
- Filter logic in For Each loops

---

## Multi-State Pattern Variations

### State-Specific Control Suffix Pattern

**Lesson Learned**: CGL/CAP Analysis - Illinois has separate controls with "_IL" suffix (e.g., txtManufacturerLiquorSales_IL) while Indiana/Ohio share base controls. Must document BOTH control sets.

**Context**: Multi-state systems sometimes duplicate controls with state suffixes rather than reusing shared controls.

**Practice**:
- **Identify Suffix Patterns**: Search for _IN, _IL, _OH, _KY in control IDs
- **Document Separately**: Each state variation gets its own section
- **Explain Duplication**: "Illinois uses separate IL-suffixed controls" vs "Indiana and Ohio share controls"
- **Map Both to Properties**: Same property, different UI controls
- **Visibility Logic**: Document when each control set visible

**Documentation Pattern**:
```markdown
### [Coverage] - Indiana/Ohio
[Control IDs without suffix]

### [Coverage] - Illinois
[Control IDs with _IL suffix]

**Note**: Illinois uses separate controls (_IL suffix) while Indiana and Ohio share base controls.
```

**Why**: Developers need to know there are duplicate controls for same logical field

**Examples**:
- CGL Liquor Liability: txtManufacturerLiquorSales (IN/OH) vs txtManufacturerLiquorSales_IL
- CAP UMPD: chkUMPD + ddlUMPDDeductible (IN) vs ddlUMPDLimit_IL (IL)

### Governing State Storage Pattern (Task Reference)

**Lesson Learned**: WCP/CAP/BOP Analysis - Some coverages saved ONLY to GoverningStateQuote to prevent overcharging each state (Task 76291 Stop Gap).

**Context**: Multi-state quotes can have multiple SubQuotes. Some coverages charge once per quote, not per state.

**Practice**:
- **Identify Governing State Storage**: Look for SaveToGoverningStateQuoteOnly comments or SubQuoteForState(Quote.QuickQuoteState)
- **Document Business Reason**: "Prevents overcharging when multiple states on policy"
- **Document Task Reference**: Task 76291 or similar
- **Contrast with All-SubQuote Pattern**: Other coverages save to ALL SubQuotes

**Documentation Pattern**:
```markdown
#### Data Storage

**Storage Level**: Governing State Quote ONLY

**Business Rule ([Task Reference])**: [Coverage] is saved only to the Governing State quote to prevent overcharging when multiple states are present on the policy. This ensures the premium for [coverage] is applied once at the quote level rather than duplicated across each state.

**Implementation**: Lines [X-Y] save to SubQuoteForState(Quote.QuickQuoteState) only
```

**Why**: Critical for accurate premium calculation in multi-state scenarios

**Examples**:
- WCP Stop Gap: Task 76291 - governing state only (prevents OH overcharge)
- CAP Stop Gap: Same pattern
- Contrast: WCP Employers Liability saved to ALL SubQuotes

---

## Complex Conditional Logic Patterns

### Mutual Exclusivity with Auto-Add Complexity

**Lesson Learned**: BOP/CGL Analysis - Additional Insured types have both mutual exclusivity (Automatic vs Waiver) AND auto-add logic (With Addl Insured Req always added with either).

**Context**: Checkbox groups with complex multi-rule logic beyond simple mutual exclusivity.

**Practice**:
- **Document Mutual Exclusivity**: Which checkboxes cannot both be checked
- **Document Auto-Add Logic**: Which selection automatically adds another coverage
- **Document Sequence**: User checks A → System adds B automatically → User cannot check C
- **Validation Rules**: Document validation preventing invalid combinations
- **JavaScript Logic**: Reference JavaScript functions implementing client-side enforcement

**Documentation Pattern**:
```markdown
**Mutual Exclusivity Rule**: 
- [Coverage A] and [Coverage B] are mutually exclusive - only ONE can be selected
- When one is checked, the other is disabled

**Auto-Add Rule**:
- When [Coverage A] OR [Coverage B] is selected, system automatically adds [Coverage C]
- [Coverage C] cannot be independently deselected while A or B is active

**Combined Effect**:
1. User checks [Coverage A]
2. System automatically adds [Coverage C]
3. System disables [Coverage B] (mutual exclusivity)
```

**Why**: Complex checkbox logic requires explicit documentation of ALL rules

**Examples**:
- BOP Additional Insured: Automatic vs Waiver (exclusive) + auto-adds With Addl Insured Req
- CGL Enhancement vs Blanket Waiver: Cannot both be checked
- Various LOBs: Coverage triggers require related coverage selection

### Progressive Disclosure Hierarchy Levels

**Lesson Learned**: BOP/CAP Hired/Borrowed/Non-Owned - Complex 3-level progressive disclosure where checkbox reveals checkboxes that reveal dropdowns/textboxes.

**Context**: Some coverages have deep progressive disclosure hierarchies beyond simple checkbox → textbox.

**Practice**:
- **Map Complete Hierarchy**: Document all levels with indentation
- **Number Levels**: Level 1, Level 2, Level 3
- **Document Triggers**: What triggers each level to appear
- **Visibility Dependencies**: Level 3 requires Level 2 which requires Level 1

**Documentation Pattern**:
```markdown
#### Progressive Disclosure Hierarchy

**Level 1 (Main Checkbox)**: [Main coverage checkbox]
- When checked, displays Level 2 fields

**Level 2 (Sub-Coverages)**: 
- [Sub-coverage 1 checkbox]
- [Sub-coverage 2 checkbox]
- When either checked, displays Level 3 fields

**Level 3 (Detail Fields)**:
- [Dropdown/textbox triggered by Level 2]
- [Additional fields]

**Workflow**: User must check Level 1 → Then can select Level 2 → Then Level 3 appears
```

**Why**: Complex hierarchies need clear level documentation for UI implementation

**Examples**:
- BOP Hired/Borrowed/Non-Owned: Main → (Non-Ownership, Hired/Borrowed, Hired Car PD) → (Employees, ENO, Comp ded, Coll ded)
- CAP Hired/Borrowed/Non-Owned: Similar 3-level structure
- BOP Contractors Equipment: Checkbox → Property Limit → Blanket triggers Sub-Limit dropdown

### Basis Type Conditional Deductible Requirement

**Lesson Learned**: CAP/CGL Garage Keepers - Basis Type selection (Direct Primary, Direct Excess, Legal Liability) determines whether deductible dropdowns are required or optional.

**Context**: Some field requirements are conditional on dropdown selections, not just checkboxes.

**Practice**:
- **Document Basis Type Impact**: When Basis Type = X, deductibles required
- **Map Each Option**: Direct Primary behavior, Direct Excess behavior, Legal Liability behavior
- **Validation Conditional**: ValidateControl checks Basis Type before validating deductibles
- **Source Evidence**: Validation code showing conditional logic

**Documentation Pattern**:
```markdown
#### Conditional Requirement - Basis Type Dependent

**When Basis Type = "Direct Primary"**:
- Comprehensive Deductible: Required
- Collision Deductible: Required

**When Basis Type = "Direct Excess"**:
- Comprehensive Deductible: Required
- Collision Deductible: Required

**When Basis Type = "Legal Liability"**:
- Comprehensive Deductible: Optional
- Collision Deductible: Optional
```

**Why**: Dropdown-dependent requirements need explicit documentation

**Examples**:
- CAP Garage Keepers: Basis Type determines deductible requirements
- CGL Garage Keepers: Same pattern

---

## Configuration and Option Management Patterns

### Hard-Coded vs Configuration-Based Options

**Lesson Learned**: BOP/CAP Analysis - Some dropdowns hard-coded in ASCX markup (Number of AI, Extended Non-Owned), others loaded from DiamondStaticData.xml.

**Context**: Not all dropdowns use LoadStaticDataOptionsDropDown() - some have hard-coded ListItem elements.

**Practice**:
- **Check ASCX Markup**: Search for <asp:ListItem> elements in dropdown
- **If Hard-Coded**: Extract options from ASCX, note "hard-coded in markup"
- **If Config-Loaded**: Extract from DiamondStaticData.xml
- **Document Source**: Specify where options come from (ASCX lines vs XML lines)

**Documentation Pattern**:
```markdown
#### Complete Option Set

**Source**: Hard-coded in ctl_[LOB]_Coverages.ascx Lines [X-Y]

**Options** (4 total):
- **Option Text** (Value: X)
- [List all from ASCX markup]

**Note**: This dropdown does not use DiamondStaticData.xml configuration - options are hard-coded in UI markup.
```

**Why**: Different extraction method required (ASCX vs XML)

**Examples**:
- BOP Number of AI: 0, 1, 2, 3, 4 (hard-coded in ASCX)
- BOP Blanket Sub-Limit: Percentages (hard-coded in ASCX)
- CAP Extended Non-Owned: 0/1 (hard-coded in code)
- CAP Ohio Question: N/A, NO, YES (hard-coded in ASCX)

**Verification**: If LoadStaticDataOptionsDropDown() not called for dropdown, check ASCX markup

### IL Manual Limit Hard-Coding Pattern

**Lesson Learned**: BOP/CGL Analysis - Illinois Contractors Home Repair & Remodeling has hard-coded $10,000 manual limit (not user-selectable).

**Context**: Some state-specific coverages have fixed limits set programmatically rather than user selection.

**Practice**:
- **Identify Hard-Coded Limits**: Look for property assignment with literal string value
- **Document as Fixed**: "Hard-coded manual limit of $X"
- **Explain Non-Selectability**: "This limit is not user-configurable"
- **Source Evidence**: Property assignment line number

**Documentation Pattern**:
```markdown
#### Field Specifications

- **Limit**: Fixed at $10,000 (hard-coded, not user-selectable)
- **Manual Limit Assignment**: IllinoisContractorsHomeRepairAndRemodelingManualLimitAmount = "10000"

**Note**: When this coverage is selected for Illinois policies, the system automatically applies a $10,000 manual limit. This limit is not configurable by users through the Policy Level Coverages interface.
```

**Why**: Users need to know limits are fixed vs selectable

**Examples**:
- BOP IL Contractors: $10,000 hard-coded
- CGL IL Contractors: $10,000 hard-coded
- Various state-specific minimum limits

**Source Evidence**: Look for PropertyName = "[numeric value]" in Save() method

---

## Progressive Disclosure and UI Complexity Patterns

### Progressive Disclosure Hierarchy Levels

**Lesson Learned**: BOP/CAP Hired/Borrowed/Non-Owned - Complex 3-level progressive disclosure where checkbox reveals checkboxes that reveal dropdowns/textboxes.

**Context**: Some coverages have deep progressive disclosure hierarchies beyond simple checkbox → textbox.

**Practice**:
- **Map Complete Hierarchy**: Document all levels with indentation
- **Number Levels**: Level 1, Level 2, Level 3
- **Document Triggers**: What triggers each level to appear
- **Visibility Dependencies**: Level 3 requires Level 2 which requires Level 1

**Documentation Pattern**:
```markdown
#### Progressive Disclosure Hierarchy

**Level 1 (Main Checkbox)**: [Main coverage checkbox]
- When checked, displays Level 2 fields

**Level 2 (Sub-Coverages)**: 
- [Sub-coverage 1 checkbox]
- [Sub-coverage 2 checkbox]
- When either checked, displays Level 3 fields

**Level 3 (Detail Fields)**:
- [Dropdown/textbox triggered by Level 2]
- [Additional fields]

**Workflow**: User must check Level 1 → Then can select Level 2 → Then Level 3 appears
```

**Why**: Complex hierarchies need clear level documentation for UI implementation

**Examples**:
- BOP Hired/Borrowed/Non-Owned: Main → (Non-Ownership, Hired/Borrowed, Hired Car PD) → (Employees, ENO, Comp ded, Coll ded)
- CAP Hired/Borrowed/Non-Owned: Similar 3-level structure
- BOP Contractors Equipment: Checkbox → Property Limit → Blanket triggers Sub-Limit dropdown

### Checkbox-Triggered Textbox Collections

**Lesson Learned**: CGL Liquor Liability - Single checkbox triggers multiple textboxes (4 classification types each with sales amount entry).

**Context**: Progressive disclosure where one checkbox reveals multiple related textboxes, each capturing different data.

**Practice**:
- **Document Master Checkbox**: Main coverage checkbox
- **List All Triggered Fields**: All textboxes that appear
- **Group Logically**: Classification types or categories
- **Document Relationships**: How textbox values relate (sales categories for same coverage)

**Documentation Pattern**:
```markdown
#### Progressive Disclosure Fields

When checkbox is checked, system displays:

**[Category 1]**: [Textbox 1 description]
**[Category 2]**: [Textbox 2 description]
**[Category 3]**: [Textbox 3 description]
**[Category 4]**: [Textbox 4 description]

Each textbox captures [data type] for [specific category].
```

**Why**: Users need to know multiple related fields appear together

**Examples**:
- CGL Liquor Liability: 4 classification types (Manufacturer, Restaurant, Package Store, Club) each with sales textbox
- CAP similar patterns

---

## Validation Edge Cases and Special Rules

### Validation Allowing Zero vs Requiring Greater Than Zero

**Lesson Learned**: BOP Crime Analysis - Number of Locations validates as >= 0 (allowing zero) while Number of Employees validates as > 0. Edge case distinction is critical.

**Context**: Numeric validations typically require > 0, but some business rules allow zero as valid value.

**Practice**:
- **Check Validation Operator**: >= 0 vs > 0 in validation code
- **Document Explicitly**: "Required, numeric, **allows zero**" or "Required, numeric, **must be greater than zero**"
- **Business Justification**: Why zero is allowed (single location business with crime coverage)
- **Source Evidence**: Exact validation code line

**Documentation Pattern**:
```markdown
#### Validation Rules

**When [Coverage] is checked**:
- [Field]: Required, numeric, **>= 0 (allows zero)**
  - **Business Reason**: [Explanation why zero is valid]
  - Error Message: **"Missing [Field]"** or **"Invalid [Field]"**
```

**Why**: >= 0 vs > 0 distinction affects valid data ranges and test scenarios

**Examples**:
- BOP Crime Locations: >= 0 (allows zero for single-location businesses)
- BOP Crime Employees: > 0 (must have at least one employee)
- Most numeric fields: > 0 (cannot be zero)

**Testing Impact**: Must test zero value for >= 0 fields (valid scenario)

---

**Document Updated**: November 8, 2025  
**New Lessons Added**: 10 from CGL/BOP/CAP streamlined extractions  
**Total Lessons**: 20+ across all categories
