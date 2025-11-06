# Updated Prompts for Douglas - IFI Analysis Requests

This document provides updated standardized prompt templates for requesting various types of IFI analysis from Douglas. These templates incorporate the new endorsement analysis standards and business-friendly documentation requirements.

---

## 🎯 **TEMPLATE 1: Complete LOB Analysis**

**Use For**: Full Line of Business analysis with new endorsement workflow standards

```markdown
Douglas, I need you to orchestrate a complete IFI analysis for the [LOB NAME] Line of Business.

**Scope**: Complete [LOB NAME] system analysis with new endorsement workflow documentation
**Source Code Location**: //project/ifm/source-code/Primary Source Code/WebSystems_VelociRater/
**Workspace**: //project/ifm/
**Line of Business**: [LOB NAME]

**Deliverable Requirement**:
Produce ONE consolidated requirements document at:
//project/ifm/[LOB]_Complete_Requirements.md

The document must:
- Transform Rex's technical pattern extraction into business-friendly requirements
- Apply new endorsement workflow format (User Selections/Interactions → Downstream Impacts)
- Use business-friendly language throughout (no method calls or technical properties)

**Content Restrictions** (Client Requirements):
- NO Executive Summaries or Business Purpose sections
- NO Insurance Compliance frameworks, regulatory guidance, or "Insurance Compliance Notes"
- NO Modernization Recommendations, architectural strategy, or "Architecture Considerations"
- NO Agent involvement explanations or process descriptions
- NO "UNVERIFIED" sections or downstream assumptions without source code evidence
- NO business meaning interpretations of technical values without source documentation

**MANDATORY STANDARDS**:
- Include "UI Alert Messages" sections for ANY alerts, popups, validation messages, or system notifications
- Include "Application Page Requirements" sections for ANY endorsements that trigger Application page functionality
- VERIFY Application Page Requirements from source code (ctl_[LOB]_NamedIndividual.ascx files) - DO NOT ASSUME
- Use ONLY new Source Code Details format: Primary Location/Secondary Location/External Dependencies (separate lines)
- Apply endorsement workflow: Field Specifications → User Selections/Interactions → Application Page Requirements (if applicable) → Data Storage → UI Alert Messages → Source Code Details
- Business-friendly language (no method calls or technical properties)
- Exclude IgnoreForLists="Yes" data
- Document ALL UI text in **bold quotes**

**MANDATORY: Complete Option Extraction Protocol (BLOCKING)**:
- **MUST extract ALL user-accessible dropdown options** from source with exact counts
- **MUST document format**: "Available Options ({X} total user-accessible options)"
- **MUST include option values/IDs** when present: "OptionText (Value: ID)"
- **MUST exclude ignoreForLists="Yes"** and inactive options from user-accessible counts
- **CANNOT accept** "various options available" or vague option descriptions
- **MUST verify default selection** against source configuration
- **MUST apply systematic verification** to ALL dropdown fields using identical methodology

**EVIDENCE-ONLY DOCUMENTATION REQUIREMENTS:**
- Document ONLY what is directly verifiable in VelociRater source code
- MANDATORY: Verify Application Page Requirements from ctl_[LOB]_NamedIndividual.ascx source code before documenting
- OMIT any claims about Rating Engine, Policy Documentation, or Underwriting without source verification
- NO speculative downstream impact documentation
- NO assumptions about Application page field requirements without source code evidence
- Focus on UI behavior, data storage, and field validation verifiable in source code
- Include "Analysis Scope Limitation" disclaimer explaining analysis boundaries

**Conditional Validation Behavior Requirements**:
- Document post-selection behavior for all user-selectable options
- Include automatic conversions/corrections with trigger conditions and exact alert text
- Capture validation alerts that appear after user selections with business impact
- Apply three-layer analysis: Static (what exists) → Dynamic (what happens after selection) → Validation (business rules affecting selections)
- Check server-side validation methods that modify user input (Save, Load, Reset methods)
- Analyze automatic correction/conversion logic with business rule enforcement
- Document business rules that affect user selections post-input with user experience implications

**Complete Option Documentation Requirements**:
- Extract ALL possible dropdown options (not just defaults) excluding IgnoreForLists="Yes" items
- Document selection impact and business consequences  
- Apply Complete Option Set and Selection Impact Analysis sections from template
- Reject "various options available" - must specify complete option universe
- Integrate Aria's current architecture analysis (no modernization recommendations) as subsections within relevant features
- Integrate Rita's technical validation as notes where applicable
- Include Vera's quality certification as the final section
- Follow the updated documentation standards at //project/ifm/templates/requirements_documentation_standards.md

**Endorsement Analysis Requirements**:
For each endorsement, apply the standardized format:
- Field Specifications (preserve existing format)
- User Selections/User Interactions (business-friendly system behavior descriptions)
- Downstream Impacts (Applications Page requirements, Rating Engine impacts, Claims Processing changes, etc.)
- Source Code Details (Primary Location/Secondary Location/External Dependencies format)

Coordinate the team through the sequential IFI workflow to produce a single comprehensive stakeholder-ready deliverable that covers all [LOB NAME] functionality with business-friendly language and proper cross-system impact analysis.
```

**Example LOB Names**: Workers' Compensation (WCP), Business Owners Policy (BOP), Commercial General Liability (CGL), Personal Auto, Homeowners

---

## 🎯 **TEMPLATE 2: Specific Feature Analysis**

**Use For**: Focused analysis on specific system features or modules

```markdown
Douglas, I need you to orchestrate a focused IFI analysis for [SPECIFIC FEATURE/MODULE] in the [LOB NAME if applicable] system.

**Scope**: [SPECIFIC FEATURE] analysis with new endorsement workflow standards
**Source Code Location**: //project/ifm/source-code/Primary Source Code/WebSystems_VelociRater/
**Workspace**: //project/ifm/
**Focus Area**: [SPECIFIC FEATURE/MODULE NAME]

**Deliverable Requirement**:
Produce ONE focused requirements document at:
//project/ifm/[FEATURE]_Requirements.md

The document must:
- Focus exclusively on [SPECIFIC FEATURE] functionality
- Apply new endorsement workflow format for any endorsements or complex components within this feature
- Transform technical patterns into business-friendly requirements
- Use business-friendly language throughout (no method calls or technical properties)

**Content Restrictions** (Client Requirements):
- NO Executive Summaries or Business Purpose sections
- NO Insurance Compliance frameworks, regulatory guidance, or "Insurance Compliance Notes"
- NO Modernization Recommendations, architectural strategy, or "Architecture Considerations"
- NO Agent involvement explanations or process descriptions
- NO "UNVERIFIED" sections or downstream assumptions without source code evidence
- NO business meaning interpretations of technical values without source documentation

**MANDATORY STANDARDS**:
- Include "UI Alert Messages" sections for ANY alerts, popups, validation messages, or system notifications
- Include "Application Page Requirements" sections for ANY endorsements that trigger Application page functionality
- VERIFY Application Page Requirements from source code (ctl_[LOB]_NamedIndividual.ascx files) - DO NOT ASSUME
- Use ONLY new Source Code Details format: Primary Location/Secondary Location/External Dependencies (separate lines)
- Apply endorsement workflow: Field Specifications → User Selections/Interactions → Application Page Requirements (if applicable) → Data Storage → UI Alert Messages → Source Code Details
- Business-friendly language (no method calls or technical properties)
- Exclude IgnoreForLists="Yes" data
- Document ALL UI text in **bold quotes**

**MANDATORY: Complete Option Extraction Protocol (BLOCKING)**:
- **MUST extract ALL user-accessible dropdown options** from source with exact counts
- **MUST document format**: "Available Options ({X} total user-accessible options)"
- **MUST include option values/IDs** when present: "OptionText (Value: ID)"
- **MUST exclude ignoreForLists="Yes"** and inactive options from user-accessible counts
- **CANNOT accept** "various options available" or vague option descriptions
- **MUST verify default selection** against source configuration
- **MUST apply systematic verification** to ALL dropdown fields using identical methodology

**EVIDENCE-ONLY DOCUMENTATION REQUIREMENTS:**
- Document ONLY what is directly verifiable in VelociRater source code
- MANDATORY: Verify Application Page Requirements from ctl_[LOB]_NamedIndividual.ascx source code before documenting
- OMIT any claims about Rating Engine, Policy Documentation, or Underwriting without source verification
- NO speculative downstream impact documentation
- NO assumptions about Application page field requirements without source code evidence
- Focus on UI behavior, data storage, and field validation verifiable in source code
- Include "Analysis Scope Limitation" disclaimer explaining analysis boundaries

**Conditional Validation Behavior Requirements**:
- Document post-selection behavior for all user-selectable options
- Include automatic conversions/corrections with trigger conditions and exact alert text
- Capture validation alerts that appear after user selections with business impact
- Apply three-layer analysis: Static (what exists) → Dynamic (what happens after selection) → Validation (business rules affecting selections)
- Check server-side validation methods that modify user input (Save, Load, Reset methods)
- Analyze automatic correction/conversion logic with business rule enforcement
- Document business rules that affect user selections post-input with user experience implications

**Complete Option Documentation Requirements**:
- Extract ALL possible dropdown options (not just defaults) excluding IgnoreForLists="Yes" items
- Document selection impact and business consequences
- Apply Complete Option Set and Selection Impact Analysis sections from template
- Reject "various options available" - must specify complete option universe

**SYSTEMATIC OPTION EXTRACTION PROTOCOL:**
- **Source Verification**: Locate and extract from DiamondStaticData.xml, enum definitions, or database
- **Complete Extraction**: Document ALL options excluding ignoreForLists="Yes" or inactive flags
- **Exact Count Documentation**: Format as "({X} total user-accessible options)"
- **Value Documentation**: Include source values/IDs when available
- **Default Verification**: Confirm default selection against source configuration
- **Cross-Reference Validation**: Apply identical methodology to ALL dropdown fields
- **Zero Tolerance**: Reject any dropdown lacking complete option extraction
- Include current architecture considerations and technical validation notes as subsections
- Follow updated documentation standards with new endorsement workflow format where applicable

**Data Storage and UI Behavior Requirements**:
- Document what is stored in VelociRater system when selections are made
- Document UI behavior verifiable in source code (alerts, confirmations, field enabling)
- Map field validation and data storage with exact field names and values
- Include conditional informational text that displays based on selections
- Document checkbox behaviors including deselection confirmations
- Focus on VelociRater system functionality that can be source-verified

Coordinate the team to produce comprehensive [SPECIFIC FEATURE] documentation with business-friendly language and proper downstream impact analysis.
```

**Example Features**: Rating Engine, Endorsement Processing, Application Data Entry, Claims Integration, Billing Integration

**Note**: For Policy Level Coverages specifically, use TEMPLATE 7 below which utilizes the dedicated policy level coverage template.

---

## 🎯 **TEMPLATE 3: Cross-Module Dependencies Analysis (Phase 2)**

**Use For**: Cross-module integration analysis after Phase 1 completion

```markdown
Douglas, I need you to orchestrate a Phase 2 analysis for the [LOB NAME] Line of Business.

**Phase 2 Scope**: Cross-Module Dependencies Analysis
**Focus**: Document how [LOB NAME] integrates with other system modules (Policy, Billing, Claims, Endorsements, Rating, etc.)
**Source Code Location**: //project/ifm/source-code/Primary Source Code/WebSystems_VelociRater/
**Workspace**: //project/ifm/
**Existing Phase 1 Work**: Available in //project/ifm/

**Deliverable Requirement**:
Create a Cross-Module Dependencies Analysis document at:
//project/ifm/[LOB]_Cross_Module_Deps.md

The Phase 2 analysis must document:
- Downstream Requirements: Selections in [LOB NAME] that trigger requirements in other modules
- Data Flow: How data moves from [LOB NAME] to other modules
- Cross-Module Validation: Validation rules that span multiple modules
- Integration Points: API calls, shared objects, database dependencies
- Linkage Rules: Business rules connecting [LOB NAME] to other modules

For each cross-module dependency, document:
- Field/Coverage in [LOB NAME] that triggers downstream requirement
- Target module and specific location affected
- Business rule connecting the modules (in business-friendly language)
- Validation impact (if any)
- Source code evidence with file/line references for BOTH modules

**Business Language Requirements**:
- Use stakeholder-friendly language for all cross-module descriptions
- Convert technical integration details to business workflow implications
- Focus on user actions and system responses rather than technical implementation

**Content Restrictions** (Client Requirements):
- NO Executive Summaries or Business Purpose sections
- NO Insurance Compliance frameworks, regulatory guidance, or "Insurance Compliance Notes"
- NO Modernization Recommendations, architectural strategy, or "Architecture Considerations"
- NO Agent involvement explanations or process descriptions
- NO "UNVERIFIED" sections or downstream assumptions without source code evidence
- NO business meaning interpretations of technical values without source documentation

**EVIDENCE-ONLY DOCUMENTATION REQUIREMENTS:**
- Document ONLY what is directly verifiable in VelociRater source code
- MANDATORY: Verify Application Page Requirements from ctl_[LOB]_NamedIndividual.ascx source code before documenting
- OMIT any claims about Rating Engine, Policy Documentation, or Underwriting without source verification
- NO speculative downstream impact documentation
- NO assumptions about Application page field requirements without source code evidence
- Focus on UI behavior, data storage, and field validation verifiable in source code
- Include "Analysis Scope Limitation" disclaimer explaining analysis boundaries

**MANDATORY STANDARDS**:
- Include "UI Alert Messages" sections for ANY alerts, popups, validation messages
- Use ONLY new Source Code Details format: Primary Location/Secondary Location/External Dependencies (separate lines)
- Business-friendly language (no method calls or technical properties)
- Document ALL UI text in **bold quotes**

Follow the Cross-Module Dependencies template in //project/ifm/templates/requirements_documentation_standards.md

Coordinate Rex to extract cross-module patterns, Mason to document dependencies with business-friendly language, Aria to map architectural integration points, Rita to validate insurance compliance across modules, and Vera to certify Phase 2 completeness.
```

---

## 🎯 **TEMPLATE 4: Policy Level Analysis**

**Use For**: Cross-LOB policy-level functionality analysis

```markdown
Douglas, I need you to orchestrate an IFI analysis for Policy Level functionality across the system.

**Scope**: Policy Level coverage and functionality analysis with cross-LOB implications and new endorsement workflow standards
**Source Code Location**: //project/ifm/source-code/Primary Source Code/WebSystems_VelociRater/
**Workspace**: //project/ifm/
**Focus**: Policy Level coverages, limits, and cross-LOB functionality

**Deliverable Requirement**:
Produce ONE consolidated policy level requirements document at:
//project/ifm/Policy_Level_Complete_Requirements.md

The document must:
- Document policy-level coverages that apply across multiple LOBs
- Apply new endorsement workflow format for policy-level endorsements and complex components
- Use business-friendly language throughout (no method calls or technical properties)
- Identify cross-LOB policy management functionality
- Include architecture considerations for policy-level integration
- Include insurance compliance validation for policy-level requirements
- Follow updated documentation standards with new endorsement workflow format

**Content Restrictions** (Client Requirements):
- NO Executive Summaries or Business Purpose sections
- NO Insurance Compliance frameworks, regulatory guidance, or "Insurance Compliance Notes"
- NO Modernization Recommendations, architectural strategy, or "Architecture Considerations"
- NO Agent involvement explanations or process descriptions
- NO "UNVERIFIED" sections or downstream assumptions without source code evidence
- NO business meaning interpretations of technical values without source documentation

**MANDATORY STANDARDS**:
- Include "UI Alert Messages" sections for ANY alerts, popups, validation messages, or system notifications
- Include "Application Page Requirements" sections for ANY endorsements that trigger Application page functionality
- VERIFY Application Page Requirements from source code (ctl_[LOB]_NamedIndividual.ascx files) - DO NOT ASSUME
- Use ONLY new Source Code Details format: Primary Location/Secondary Location/External Dependencies (separate lines)
- Apply endorsement workflow: Field Specifications → User Selections/Interactions → Application Page Requirements (if applicable) → Data Storage → UI Alert Messages → Source Code Details
- Business-friendly language (no method calls or technical properties)
- Exclude IgnoreForLists="Yes" data
- Document ALL UI text in **bold quotes**

**MANDATORY: Complete Option Extraction Protocol (BLOCKING)**:
- **MUST extract ALL user-accessible dropdown options** from source with exact counts
- **MUST document format**: "Available Options ({X} total user-accessible options)"
- **MUST include option values/IDs** when present: "OptionText (Value: ID)"
- **MUST exclude ignoreForLists="Yes"** and inactive options from user-accessible counts
- **CANNOT accept** "various options available" or vague option descriptions
- **MUST verify default selection** against source configuration
- **MUST apply systematic verification** to ALL dropdown fields using identical methodology

**EVIDENCE-ONLY DOCUMENTATION REQUIREMENTS:**
- Document ONLY what is directly verifiable in VelociRater source code
- MANDATORY: Verify Application Page Requirements from ctl_[LOB]_NamedIndividual.ascx source code before documenting
- OMIT any claims about Rating Engine, Policy Documentation, or Underwriting without source verification
- NO speculative downstream impact documentation
- NO assumptions about Application page field requirements without source code evidence
- Focus on UI behavior, data storage, and field validation verifiable in source code
- Include "Analysis Scope Limitation" disclaimer explaining analysis boundaries

**Conditional Validation Behavior Requirements**:
- Document post-selection behavior for all user-selectable options
- Include automatic conversions/corrections with trigger conditions and exact alert text
- Capture validation alerts that appear after user selections with business impact
- Apply three-layer analysis: Static (what exists) → Dynamic (what happens after selection) → Validation (business rules affecting selections)
- Check server-side validation methods that modify user input (Save, Load, Reset methods)
- Analyze automatic correction/conversion logic with business rule enforcement
- Document business rules that affect user selections post-input with user experience implications

**Cross-LOB Considerations**:
- Document how policy-level functionality applies across WCP, BOP, CGL, Personal Lines
- Identify shared policy components vs LOB-specific policy elements
- Analyze policy-level integration points with LOB-specific functionality
- Use business language to describe cross-LOB workflow impacts

**Cross-System Impact Requirements**:
- Document downstream user actions required in other modules for policy-level selections
- Map workflow completion requirements across LOBs
- Identify integration touchpoints and data flows between policy-level and LOB-specific modules
- Include validation rules that span multiple modules with business rule enforcement
- Document automatic data corrections that affect downstream workflows
- Identify user experience changes triggered by cross-module business rules
- Map post-selection validation behavior that affects other system components

Coordinate the team to produce comprehensive policy-level documentation with business-friendly language that serves as foundation for policy management across all lines of business.
```

---

## 🎯 **TEMPLATE 5: Policy Level Coverages Analysis**

**Use For**: Policy Level Coverage analysis for any LOB using standardized individual component structure

```markdown
Douglas, I need you to orchestrate a focused IFI analysis for Policy Level Coverages in the [LOB NAME] system.

**Scope**: Policy Level Coverages analysis with individual component documentation structure
**Source Code Location**: //project/ifm/source-code/Primary Source Code/WebSystems_VelociRater/
**Workspace**: //project/ifm/
**Focus Area**: Policy Level Coverages
**Line of Business**: [LOB NAME] (e.g., WCP, CGL, BOP, CPP, CA)

**CRITICAL REQUIREMENT**: Your team MUST utilize the standardized Policy Level Coverage template at:
**//project/ifm/templates/policy_level_covg_template.md**

This template ensures individual component structure where each field, dropdown, checkbox, and endorsement receives its own complete numbered section with all applicable subsections.

**Deliverable Requirement**:
Produce ONE focused requirements document at:
//project/ifm/[LOB]_policy_level_coverages_v[X].md

The document must:
- Focus exclusively on Policy Level Coverages functionality
- Follow the individual component structure from the policy level coverage template
- Each component (field, endorsement, checkbox) gets its own complete numbered section (1.1, 1.2, 2.1, etc.)
- Apply complete subsection coverage per component: Field Specifications → Complete Option Set → User Selections/Interactions → Data Storage → UI Alert Messages → Source Code Details
- Transform technical patterns into business-friendly requirements
- Use business-friendly language throughout (no method calls or technical properties)

**Content Restrictions** (Client Requirements):
- NO Executive Summaries or Business Purpose sections
- NO Insurance Compliance frameworks, regulatory guidance, or "Insurance Compliance Notes"
- NO Modernization Recommendations, architectural strategy, or "Architecture Considerations"
- NO Agent involvement explanations or process descriptions
- NO "UNVERIFIED" sections or downstream assumptions without source code evidence
- NO business meaning interpretations of technical values without source documentation

**MANDATORY STANDARDS**:
- Include "UI Alert Messages" sections for ANY alerts, popups, validation messages, or system notifications
- Use ONLY new Source Code Details format: Primary Location/Secondary Location/External Dependencies (separate lines)
- Business-friendly language (no method calls or technical properties)
- Exclude IgnoreForLists="Yes" data
- Document ALL UI text in **bold quotes**

**EVIDENCE-ONLY DOCUMENTATION REQUIREMENTS:**
- Document ONLY what is directly verifiable in VelociRater source code
- MANDATORY: Verify Application Page Requirements from ctl_[LOB]_NamedIndividual.ascx source code before documenting
- OMIT any claims about Rating Engine, Policy Documentation, or Underwriting without source verification
- NO speculative downstream impact documentation
- NO assumptions about Application page field requirements without source code evidence
- Focus on UI behavior, data storage, and field validation verifiable in source code
- Include "Analysis Scope Limitation" disclaimer explaining analysis boundaries

**Conditional Validation Behavior Requirements**:
- Document post-selection behavior for all user-selectable options
- Include automatic conversions/corrections with trigger conditions and exact alert text
- Capture validation alerts that appear after user selections with business impact
- Apply three-layer analysis: Static (what exists) → Dynamic (what happens after selection) → Validation (business rules affecting selections)
- Check server-side validation methods that modify user input (Save, Load, Reset methods)
- Analyze automatic correction/conversion logic with business rule enforcement
- Document business rules that affect user selections post-input with user experience implications

**Complete Option Documentation Requirements**:
- Extract ALL possible dropdown options (not just defaults) excluding IgnoreForLists="Yes" items
- Document selection impact and business consequences
- Apply Complete Option Set and Selection Impact Analysis sections from template
- Reject "various options available" - must specify complete option universe

**SYSTEMATIC OPTION EXTRACTION PROTOCOL:**
- **Source Verification**: Locate and extract from DiamondStaticData.xml, enum definitions, or database
- **Complete Extraction**: Document ALL options excluding ignoreForLists="Yes" or inactive flags
- **Exact Count Documentation**: Format as "({X} total user-accessible options)"
- **Value Documentation**: Include source values/IDs when available
- **Default Verification**: Confirm default selection against source configuration
- **Cross-Reference Validation**: Apply identical methodology to ALL dropdown fields
- **Zero Tolerance**: Reject any dropdown lacking complete option extraction
- Follow individual component structure with complete subsection coverage per component

**Individual Component Structure Requirements** (FROM TEMPLATE):
- **Major Sections**: 1.0 GENERAL INFORMATION FIELDS, 2.0 ENDORSEMENT COVERAGES, 3.0 INTEGRATED COMPONENTS
- **Individual Components**: Each field/endorsement gets own section (1.1, 1.2, 2.1, 2.2)
- **Component Subsections**: Complete subsections per component (1.11, 1.12, 1.13, etc.)
- **Components Stay Together**: All information about one component in one complete section
- **No Information Scattering**: Components not broken apart across different areas

**Application Page Requirements Mandatory - ENHANCED CROSS-SYSTEM TRACING:**
- **MANDATORY SAVE LOGIC TRACING**: For every endorsement checkbox, trace Save() method to identify coverage flag assignments (HasWaiverOfSubrogation, HasExclusionOfAmishWorkers, etc.)
- **MANDATORY APPLICATION INTEGRATION VERIFICATION**: Examine ctl_AppSection_[LOB].ascx.vb Populate() method to verify which coverage flags trigger Application page sections
- **MANDATORY ENUM MAPPING ANALYSIS**: Document NIType_Enum or similar mappings that determine specific Named Individual types for each endorsement
- **COMPLETE WORKFLOW TRACING**: Document complete user workflow: Checkbox Selection → Save Logic → Coverage Flag Assignment → Application Page Integration → Named Individual Requirements
- Include Application Page Requirements sections for ALL endorsements that set coverage flags triggering Application page functionality
- Document exact field requirements (NAME field, TYPE field, etc.) based on ctl_[LOB]_NamedIndividual.ascx source code verification
- Include specific validation error messages with exact text: **"Missing [Field Name]"**
- **CROSS-SYSTEM VERIFICATION PROTOCOL**: Never document endorsement as "checkbox only" without verifying complete save workflow and Application page integration
- **INTEGRATION EVIDENCE REQUIRED**: Provide source evidence for: (1) Coverage flag assignment, (2) Application page integration logic, (3) Named Individual control requirements
- DO NOT assume endorsements lack Application page effects - verify complete integration workflow for each endorsement through systematic source code tracing

**Data Storage and UI Behavior Requirements**:
- Document what is stored in VelociRater system when selections are made
- Document UI behavior verifiable in source code (alerts, confirmations, field enabling)
- Map field validation and data storage with exact field names and values
- Include conditional informational text that displays based on selections
- Document checkbox behaviors including deselection confirmations
- Focus on VelociRater system functionality that can be source-verified

**SYSTEMATIC FAILURE PREVENTION PROTOCOL:**
- **Apply Pattern Recognition**: If one endorsement triggers Application page functionality, systematically verify ALL endorsements using identical integration architecture
- **Mandatory Integration Analysis**: Check ctl_[LOB]_Coverages.ascx.vb Save() method for ALL coverage flag assignments, not just obvious ones
- **Cross-System Evidence**: Trace every Has* property assignment to Application page logic in ctl_AppSection_[LOB].ascx.vb
- **Complete Behavioral Analysis**: Document post-selection system effects, not just immediate UI behavior
- **Quality Gate Enhancement**: Reject any endorsement documentation that lacks complete integration workflow verification

Coordinate the team to produce comprehensive Policy Level Coverages documentation following the standardized individual component structure template with business-friendly language and MANDATORY cross-system integration verification to prevent systematic analysis failures.
```

**Example LOB Names**: Workers' Compensation (WCP), Business Owners Policy (BOP), Commercial General Liability (CGL), Commercial Property (CPP), Commercial Auto (CA)

---

## 🎯 **TEMPLATE 6: Cross-System Integration Analysis Enhancement**

**Use For**: After initial analysis is complete and you're satisfied with the document quality
**Purpose**: Add cross-system impact analysis to existing excellent documentation
**Result**: Creates new enhanced file (preserves original unchanged)

```markdown
Douglas, I need you to enhance an existing requirements document with cross-system integration analysis.

**Source Document to Enhance**: [SPECIFY PATH - e.g., //project/ifm/policy_level_coverages_Requirements.md]

**Output File**: Create new file with same name + "_cross_system.md" suffix
**Example Output**: //project/ifm/policy_level_coverages_Requirements_cross_system.md

**CRITICAL INSTRUCTIONS**:
- BUILD ON the existing document structure (don't start fresh)
- PRESERVE ALL existing content, tables, matrices, formatting, and section numbering  
- MAINTAIN all professional presentation and quality standards
- ADD "Cross-System Impact Analysis" as NEW subsections after "Selection Impact Analysis" where relevant
- This is SUPPLEMENTAL enhancement, not replacement

**Cross-System Integration Focus**:
- Document downstream consequences in other system modules (Application, Billing, Claims, Endorsements, Rating)
- For each major user selection, identify what additional work is created elsewhere in the system  
- Example pattern: "Selection made in [CURRENT MODULE] → Required follow-up action in [OTHER MODULE]"
- Focus on cross-module workflow implications and user journey completion requirements
- Include integration touchpoints where data flows between system components
- Document post-selection validation behavior that triggers actions in other modules
- Include automatic corrections/conversions that affect downstream user workflows
- Map business rule enforcement that spans multiple system components

**Business Language Requirements**:
- Use stakeholder-friendly language for all cross-system impact descriptions
- Convert technical integration details to business workflow implications
- Focus on user actions required in other modules rather than technical implementation details

**Content Restrictions** (Client Requirements):
- NO Executive Summaries or Business Purpose sections
- NO Insurance Compliance frameworks, regulatory guidance, or "Insurance Compliance Notes"
- NO Modernization Recommendations, architectural strategy, or "Architecture Considerations"
- NO Agent involvement explanations or process descriptions
- NO "UNVERIFIED" sections or downstream assumptions without source code evidence
- NO business meaning interpretations of technical values without source documentation

**MANDATORY STANDARDS**:
- Include "UI Alert Messages" sections for ANY alerts, popups, validation messages
- Use ONLY new Source Code Details format: Primary Location/Secondary Location/External Dependencies (separate lines)
- Business-friendly language (no method calls or technical properties)
- Document ALL UI text in **bold quotes**

**EVIDENCE-ONLY DOCUMENTATION REQUIREMENTS:**
- Document ONLY what is directly verifiable in VelociRater source code
- MANDATORY: Verify Application Page Requirements from ctl_[LOB]_NamedIndividual.ascx source code before documenting
- OMIT any claims about Rating Engine, Policy Documentation, or Underwriting without source verification
- NO speculative downstream impact documentation
- NO assumptions about Application page field requirements without source code evidence
- Focus on UI behavior, data storage, and field validation verifiable in source code
- Include "Analysis Scope Limitation" disclaimer explaining analysis boundaries

Coordinate the team to enhance the existing excellent documentation by adding comprehensive cross-system integration analysis while preserving all existing quality and formatting.
```

**Usage Notes**:
- Use only after reviewing and approving initial analysis
- Original document remains unchanged for safety
- Compare both versions to determine which serves stakeholder needs best

---

## 🎯 **TEMPLATE 7: Kill Questions Analysis**

**Use For**: Detailed analysis of kill questions modal popups and question-by-question user experience

```markdown
Douglas, I need you to orchestrate a focused IFI analysis for Kill Questions functionality in the [LOB NAME] system.

**Scope**: Kill Questions modal popup analysis with detailed UI behavior documentation
**Source Code Location**: //project/ifm/source-code/Primary Source Code/WebSystems_VelociRater/
**Workspace**: //project/ifm/
**Focus Area**: Kill Questions modal popup and question-by-question user experience

**Deliverable Requirement**:
Produce ONE focused kill questions document at:
//project/ifm/[LOB]_Kill_Questions.md

The document must:
- Focus exclusively on kill questions modal popup functionality
- Document each question individually with complete UI behavior analysis
- Capture step-by-step user interaction flows for every question
- Document all visual state changes (borders, colors, labels, tooltips)
- Distinguish between true kill questions vs. risk flag questions
- Include Diamond system integration codes for each question

**Content Restrictions** (Client Requirements):
- NO Executive Summaries or Business Purpose sections
- NO Insurance Compliance frameworks, regulatory guidance, or "Insurance Compliance Notes"
- NO Modernization Recommendations, architectural strategy, or "Architecture Considerations"
- NO Agent involvement explanations or process descriptions
- NO "UNVERIFIED" sections or downstream assumptions without source code evidence
- NO business meaning interpretations of technical values without source documentation

**EVIDENCE-ONLY DOCUMENTATION REQUIREMENTS:**
- Document ONLY what is directly verifiable in VelociRater source code
- MANDATORY: Verify Application Page Requirements from ctl_[LOB]_NamedIndividual.ascx source code before documenting
- OMIT any claims about Rating Engine, Policy Documentation, or Underwriting without source verification
- NO speculative downstream impact documentation
- NO assumptions about Application page field requirements without source code evidence
- Focus on UI behavior, data storage, and field validation verifiable in source code
- Include "Analysis Scope Limitation" disclaimer explaining analysis boundaries

**MANDATORY KILL QUESTIONS ANALYSIS STANDARDS**:
- **Question-by-Question Structure**: Each question gets complete individual analysis
- **Progressive Disclosure Documentation**: Show/hide behavior for additional information fields
- **UI State Change Analysis**: Document exact visual changes (red borders, label text changes, tooltip appearances)
- **User Interaction Flow**: Step-by-step documentation of user actions and system responses
- **Validation Error States**: Complete documentation of error visual indicators and prevention behavior
- **Business Rule Classification**: Identify true kill questions vs. risk assessment questions
- **Diamond Integration**: Include specific Diamond codes for audit trail documentation
- Include "UI Alert Messages" sections for ANY alerts, popups, validation messages, or system notifications
- Use ONLY new Source Code Details format: Primary Location/Secondary Location/External Dependencies (separate lines)
- Business-friendly language (no method calls or technical properties)
- Document ALL UI text in **bold quotes**

**Conditional Validation Behavior Requirements**:
- Document post-selection behavior for each question response
- Include automatic field enabling/disabling logic with trigger conditions
- Capture validation alerts with exact text and visual styling
- Apply three-layer analysis: Static (what questions exist) → Dynamic (what happens after each response) → Validation (business rules affecting progression)
- Document true kill behavior (immediate termination) vs. risk flagging
- Check server-side validation methods that modify user input or terminate workflows
- Analyze automatic correction/conversion logic with business rule enforcement

**Required Format for Each Question**:
```markdown
## Question [N]: [Question Purpose]

**Question Text**: "[Exact question text]"
**Response Options**: [Radio buttons, dropdowns, etc.]
**Business Rule**: [True kill vs. risk flag behavior]

### User Interaction Flow & UI Behavior

**Initial Display:**
- [Initial state documentation]

**User Action: [Specific action]**
- **System Response:** [Exact system behavior]
- **Visual Changes:** [Border colors, label changes, etc.]
- **Validation:** [Required field behavior]

[Complete interaction scenarios for each possible user action]

**Diamond Integration:** [Specific codes and audit trail behavior]

### [N.1] Conditional Validation Behavior
[If applicable - when validation logic affects question responses]

### [N.2] UI Alert Messages
[Document all tooltips, error messages, and visual state alerts]

### [N.3] Source Code Details
**Primary Location:** [Main source file and lines]
**Secondary Location:** [Supporting files and methods]
**External Dependencies:** [JavaScript, CSS, integration points]
```

**UI Alert Messages and Visual States**:
- Document ALL tooltip text, error messages, and visual state changes
- Include exact CSS class changes and styling modifications
- Capture progressive disclosure animations and field appearances
- Document form submission prevention behavior
- Use **bold quotes** for all UI text: **"Response Required"**

**Cross-System Impact Requirements**:
- Document what happens when questions are answered (risk flags, quote termination)
- Map kill question responses to downstream underwriting workflows
- Include audit trail and regulatory compliance documentation
- Document post-selection validation behavior that affects other system components
- Include automatic data corrections that affect downstream workflows
- Identify user experience changes triggered by cross-module business rules

Coordinate Rex for detailed UI behavior pattern mining with three-layer analysis, Mason for question-by-question user experience documentation, and Vera for kill questions functionality certification with behavioral completeness validation.
```

**Example LOB Names**: Workers' Compensation (WCP), Business Owners Policy (BOP), Commercial General Liability (CGL), Personal Auto, Homeowners

---

## 📝 **PROMPT CUSTOMIZATION GUIDELINES**

### **Required Elements in Every Prompt:**
1. **Clear Scope Definition**: Exactly what you want analyzed
2. **Source Code Location**: Always specify the VelociRater path
3. **Workspace**: Always //project/ifm/
4. **Deliverable Path**: Specific output file location
5. **Business Language Requirements**: Transformation of technical findings to stakeholder language
6. **New Standards Reference**: Reference to updated documentation standards and endorsement workflow format

### **New Standard Elements (Add to All Prompts):**
- **Endorsement Workflow Format**: User Selections/Interactions → Downstream Impacts structure
- **Business Language Transformation**: No method calls or technical properties in business descriptions
- **Data Exclusion**: Exclude IgnoreForLists="Yes" items from documentation
- **Cross-System Impact**: Document downstream user actions required in other modules
- **Standardized Source Code Format**: Primary/Secondary/External Dependencies structure
- **Post-Selection Validation Analysis**: Three-layer analysis (Static/Dynamic/Validation) for all user-selectable options
- **Automatic Correction Documentation**: Server-side validation, conversions, and business rule enforcement
- **Conditional Validation Behavior**: Mandatory sections when validation logic affects user selections

### **Optional Elements (Add as Needed):**
- **Existing Work Reference**: Point to prior analysis if building on previous work
- **Specific Focus Areas**: Narrow scope to particular functionality
- **Quality Requirements**: Special quality considerations
- **Integration Points**: Specific cross-module or cross-LOB requirements

---

## 🎯 **QUICK REFERENCE: Updated Analysis Types**

### **Full LOB Analysis** → Use Template 1
- Complete system coverage for entire LOB
- New endorsement workflow format applied to endorsements and complex components
- Business-friendly language throughout
- Cross-functional team coordination

### **Feature-Specific Analysis** → Use Template 2  
- Focused on specific functionality area
- Component analysis with new workflow standards
- Cross-system impact documentation
- Targeted team coordination

### **Policy Level Coverages Analysis** → Use Template 5
- Individual component structure for policy level coverages
- Each field/endorsement gets own complete numbered section
- Follows standardized policy level coverage template
- Cross-LOB compatible structure

### **Cross-Module Analysis** → Use Template 3
- Phase 2 analysis after Phase 1 completion
- Focus on integration points and dependencies
- Business language for cross-module workflows
- Integration workflow documentation

### **Policy Level Analysis** → Use Template 4
- Cross-LOB policy functionality
- Policy-level endorsement analysis with new workflow format
- Enterprise-level policy coordination
- Cross-LOB workflow implications

### **Integration Enhancement** → Use Template 6
- Supplemental analysis for existing documents
- Cross-system impact analysis addition
- Preserves original document quality
- Downstream workflow documentation

### **Kill Questions Analysis** → Use Template 7
- Question-by-question modal popup analysis
- Detailed UI behavior and visual state documentation
- Progressive disclosure and validation error analysis
- True kill vs. risk flag question differentiation

---

## ✅ **SUCCESS INDICATORS**

**Proper Prompt Results In:**
- Clear deliverable with specified file name and location
- Appropriate application of new endorsement workflow format
- Business-friendly language throughout (no technical method calls)
- Professional stakeholder-ready documentation
- Complete source code traceability with standardized format
- Cross-system impact analysis with downstream user action requirements
- Integrated team outputs in single consolidated document

**Quality Output Includes:**
- Endorsement workflow specifications using User Selections/Interactions → Downstream Impacts format
- Business language transformation of technical findings
- Standardized Source Code Details format (Primary/Secondary/External)
- Complete evidence backing with zero speculation
- Cross-system workflow implications documented
- Insurance compliance validation and architecture integration
- Exclusion of IgnoreForLists="Yes" data from user-facing documentation
- Post-selection validation behavior analysis for all user-selectable options
- Automatic correction/conversion documentation with trigger conditions and alert text
- Three-layer behavioral analysis preventing validation logic omissions
- Business rule enforcement documentation with user experience implications

Use these updated templates to ensure consistent, high-quality IFI analysis deliverables with business-friendly language, proper endorsement workflow documentation, and comprehensive cross-system impact analysis while maintaining streamlined documentation standards.

---

## 🔗 **TEMPLATE REFERENCE**

All templates reference the updated standards at:
- **//project/ifm/templates/requirements_documentation_standards.md** (Updated with endorsement analysis standard and Conditional Validation Behavior requirements)
- **//project/ifm/meta/lessons_learned.md** (Post-selection validation behavior patterns and prevention strategies)
- **//project/ifm/BOBB_AGENT_PERSONA_UPDATE_INSTRUCTIONS.md** (Agent behavioral analysis enhancements)

These templates ensure consistent application of the new endorsement workflow format and business language standards across all analysis types.