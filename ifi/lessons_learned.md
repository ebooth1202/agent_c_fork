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
