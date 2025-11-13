# Request Parameters: BOP Policy Level Coverages Analysis

## Request Type
**Policy Level Coverages for BOP**

## Request Details
- **Type**: Policy Level Coverages for LOB (NOT full LOB analysis)
- **LOB**: BOP (Businessowners Policy)
- **Feature**: Policy Level Coverages
- **User Stories**: No
- **Test Scenarios for Stakeholders**: No
- **Scope**: Policy-level endorsements, limits, and coverages within BOP only (no other LOB patterns, no full LOB features)

## Source Code Location
`//IFI/source-code/Primary Source Code/WebSystems_VelociRater/`

## Workspace Structure
- **Primary Workspace**: `//IFI/`
- **LOB Workspace**: `//IFI/BOP/`
- **Request Parameters**: `//IFI/BOP/meta/douglas/policy_level_coverages/request_parameters.md`
- **Workflow Log**: `//IFI/BOP/meta/douglas/policy_level_coverages/workflow_log.md`

## Documentation Standard
`//project/ifi/doc_output_standards/LOB_PLC_doc_standard.md`

**Critical Requirements**:
- Individual component structure (each field/endorsement = own complete numbered section)
- Complete subsection coverage per component
- NO Executive Summaries, NO Insurance Compliance, NO Modernization Recommendations
- UI Alert Messages sections mandatory
- Complete option extraction for all dropdowns
- Application Page Requirements verification through save logic tracing
- Evidence-only documentation (VelociRater source code verified)
- Business-friendly language throughout

## Final Deliverable Location
`//IFI/BOP_Policy_Level_Coverages_Requirements.md`

**Deliverable Type**: ONE consolidated requirements document integrating all team findings

## Team Workspace Locations
- **Rex Metadata**: `//IFI/BOP/meta/rex/policy_level_coverages/`
- **Aria Metadata**: `//IFI/BOP/meta/aria/policy_level_coverages/`
- **Mason Output**: `//IFI/BOP_Policy_Level_Coverages_Requirements.md`
- **Vera Metadata**: `//IFI/BOP/meta/vera/policy_level_coverages/`

## Analysis Focus Areas
- Policy-level endorsement checkboxes
- Policy-level limits and options
- General information fields at policy level
- Dropdown options and validation rules
- UI alerts and confirmation dialogs
- Endorsement save logic and coverage flag assignments
- Application page integration verification
- Conditional validation behavior
- Data storage patterns

## Quality Gates
1. **rex_aria_gate**: Validates Rex's pattern extraction completeness and scope adherence
2. **aria_mason_gate**: Validates Aria's architecture analysis completeness
3. **mason_vera_gate**: Validates Mason's ONE document mandate and template adherence

## Systematic Cross-System Tracing Requirements
- MANDATORY: Trace Save() methods for endorsement checkbox selections
- MANDATORY: Identify coverage flag assignments (HasWaiverOfSubrogation, etc.)
- MANDATORY: Verify Application page integration through Populate() method examination
- MANDATORY: Document enum mappings determining Named Individual types
- MANDATORY: Complete workflow tracing from checkbox → save logic → coverage flag → application page
