# Request Parameters: CGL Policy Level Coverages Analysis

## Request Type
**Policy Level Coverage for LOB**

## Core Parameters
- **LOB**: CGL (Commercial General Liability)
- **Feature**: Policy Level Coverages
- **Scope**: Policy-level functionality ONLY (NOT full LOB analysis, NOT cross-LOB)
- **User Stories**: No
- **Test Scenarios for Stakeholders**: No

## Source Code Location
- **Primary**: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/
- **Focus**: VelociRater CGL policy-level components

## Deliverable Requirements
- **Final Document**: //IFI/CGL_Policy_Level_Coverages_Requirements.md
- **Structure**: ONE consolidated requirements document
- **Template Standard**: //project/ifi/doc_output_standards/LOB_PLC_doc_standard.md

## Documentation Structure Requirements
- **Individual Component Structure**: Each field/endorsement/checkbox gets own complete numbered section
- **Major Sections**: 1.0 GENERAL INFORMATION FIELDS, 2.0 ENDORSEMENT COVERAGES, 3.0 INTEGRATED COMPONENTS, 4.0 EVIDENCE AUDIT TRAIL
- **Component Subsections**: Complete subsections per component (X.11, X.12, X.13, etc.)
- **Components Stay Together**: All information about one component in one complete section
- **Numbering**: X.0, X.X, X.XX max depth

## Content Restrictions (Client Requirements)
- ❌ NO Executive Summaries or Business Purpose sections
- ❌ NO Insurance Compliance frameworks, regulatory guidance, or "Insurance Compliance Notes"
- ❌ NO Modernization Recommendations, architectural strategy, or "Architecture Considerations"
- ❌ NO Agent involvement explanations or process descriptions
- ❌ NO "UNVERIFIED" sections or downstream assumptions without source code evidence
- ❌ NO business meaning interpretations of technical values without source documentation

## MANDATORY Standards
- ✅ Include "UI Alert Messages" sections for ANY alerts, popups, validation messages, or system notifications
- ✅ Use ONLY new Source Code Details format: Primary Location / Secondary Location / External Dependencies (separate lines)
- ✅ Business-friendly language (no method calls or technical properties)
- ✅ Exclude IgnoreForLists="Yes" data
- ✅ Document ALL UI text in bold quotes

## Evidence-Only Documentation Requirements
- Document ONLY what is directly verifiable in VelociRater source code
- MANDATORY: Verify Application Page Requirements from source code before documenting
- OMIT any claims about Rating Engine, Policy Documentation, or Underwriting without source verification
- NO speculative downstream impact documentation
- NO assumptions about Application page field requirements without source code evidence
- Focus on UI behavior, data storage, and field validation verifiable in source code
- Include "Analysis Scope Limitation" disclaimer explaining analysis boundaries

## Conditional Validation Behavior Requirements
- Document post-selection behavior for all user-selectable options
- Include automatic conversions/corrections with trigger conditions and exact alert text
- Capture validation alerts that appear after user selections with business impact
- Apply three-layer analysis: Static (what exists) → Dynamic (what happens after selection) → Validation (business rules affecting selections)
- Check server-side validation methods that modify user input (Save, Load, Reset methods)
- Analyze automatic correction/conversion logic with business rule enforcement
- Document business rules that affect user selections post-input with user experience implications

## Complete Option Documentation Requirements
- Extract ALL possible dropdown options (not just defaults) excluding IgnoreForLists="Yes" items
- Document selection impact and business consequences
- Apply Complete Option Set and Selection Impact Analysis sections from template
- Reject "various options available" - must specify complete option universe

## SYSTEMATIC OPTION EXTRACTION PROTOCOL
- Source Verification: Locate and extract from DiamondStaticData.xml, enum definitions, or database
- Complete Extraction: Document ALL options excluding ignoreForLists="Yes" or inactive flags
- Exact Count Documentation: Format as "({X} total user-accessible options)"
- Value Documentation: Include source values/IDs when available
- Default Verification: Confirm default selection against source configuration
- Cross-Reference Validation: Apply identical methodology to ALL dropdown fields
- Zero Tolerance: Reject any dropdown lacking complete option extraction

## MANDATORY: Application Page Requirements - ENHANCED CROSS-SYSTEM TRACING
- **MANDATORY SAVE LOGIC TRACING**: For every endorsement checkbox, trace Save() method to identify coverage flag assignments (HasWaiverOfSubrogation, HasExclusionOfAmishWorkers, etc.)
- **MANDATORY APPLICATION INTEGRATION VERIFICATION**: Examine ctl_AppSection_CGL.ascx.vb Populate() method to verify which coverage flags trigger Application page sections
- **MANDATORY ENUM MAPPING ANALYSIS**: Document NIType_Enum or similar mappings that determine specific Named Individual types for each endorsement
- **COMPLETE WORKFLOW TRACING**: Document complete user workflow: Checkbox Selection → Save Logic → Coverage Flag Assignment → Application Page Integration → Named Individual Requirements
- Include Application Page Requirements sections for ALL endorsements that set coverage flags triggering Application page functionality
- Document exact field requirements (NAME field, TYPE field, etc.) based on ctl_CGL_NamedIndividual.ascx source code verification
- Include specific validation error messages with exact text: "Missing [Field Name]"
- **CROSS-SYSTEM VERIFICATION PROTOCOL**: Never document endorsement as "checkbox only" without verifying complete save workflow and Application page integration
- **INTEGRATION EVIDENCE REQUIRED**: Provide source evidence for: (1) Coverage flag assignment, (2) Application page integration logic, (3) Named Individual control requirements
- DO NOT assume endorsements lack Application page effects - verify complete integration workflow for each endorsement through systematic source code tracing

## Data Storage and UI Behavior Requirements
- Document what is stored in VelociRater system when selections are made
- Document UI behavior verifiable in source code (alerts, confirmations, field enabling)
- Map field validation and data storage with exact field names and values
- Include conditional informational text that displays based on selections
- Document checkbox behaviors including deselection confirmations
- Focus on VelociRater system functionality that can be source-verified

## SYSTEMATIC FAILURE PREVENTION PROTOCOL
- Apply Pattern Recognition: If one endorsement triggers Application page functionality, systematically verify ALL endorsements using identical integration architecture
- Mandatory Integration Analysis: Check ctl_CGL_Coverages.ascx.vb Save() method for ALL coverage flag assignments, not just obvious ones
- Cross-System Evidence: Trace every Has* property assignment to Application page logic in ctl_AppSection_CGL.ascx.vb
- Complete Behavioral Analysis: Document post-selection system effects, not just immediate UI behavior
- Quality Gate Enhancement: Reject any endorsement documentation that lacks complete integration workflow verification

## Scope Boundaries
- **IN SCOPE**: Policy-level endorsements, general information fields, policy-specific limits, policy-level conditional logic
- **OUT OF SCOPE**: Full LOB features (claims, classification, rating), cross-LOB policy analysis, non-policy-level functionality

## Workflow Plan Reference
- **Plan Location**: //IFI/cgl_policy_level_coverages
- **Workflow Log**: //IFI/meta/CGL/douglas/policy_level_coverages/workflow_log.md

---
*Generated: 2025-11-06 22:32 EST*
*Request Type: Policy Level Coverage for LOB*
*Orchestrator: Douglas*
