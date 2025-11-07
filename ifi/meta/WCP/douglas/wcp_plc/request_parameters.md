# Request Parameters: WCP Policy Level Coverages Analysis

## Request Type
**Policy Level Coverage for LOB** (NOT Full LOB, NOT Specific Feature)

## Scope Boundaries
- **LOB**: WCP (Workers Compensation Policy)
- **Focus**: Policy Level Coverages ONLY
- **Included**: Policy-level endorsements, limits, coverage options, checkboxes, dropdowns
- **Excluded**: Full LOB features, non-policy-level functionality

## User Responses
- **User Stories**: NO
- **Test Scenarios for Stakeholders**: NO

## Source Code Location
- **Primary Analysis**: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/
- **Reference**: //ifi/source-code/Reference Source Code/ (integration points only)

## Documentation Standard
**Primary Template**: //project/ifi/doc_output_standards/LOB_PLC_doc_standard.md

**Structure Requirements**:
- Individual Component Structure (each field/endorsement = own complete section)
- Major Sections: 1.0 GENERAL INFO, 2.0 ENDORSEMENTS, 3.0 INTEGRATED COMPONENTS, 4.0 EVIDENCE AUDIT
- Component Numbering: X.0 (major), X.X (component), X.XX (subsection) - max depth
- Complete Subsections Per Component: Field Specs → Complete Options → User Selections → Data Storage → UI Alerts → Source Code Details

## CRITICAL REQUIREMENTS

### Evidence-Only Documentation
- Document ONLY what is directly verifiable in VelociRater source code
- MANDATORY: Verify Application Page Requirements from source before documenting
- NO speculative downstream impact documentation
- NO assumptions without source code evidence
- Include "Analysis Scope Limitation" disclaimer

### Enhanced Cross-System Tracing (MANDATORY)
- **MANDATORY SAVE LOGIC TRACING**: Trace Save() method for every endorsement checkbox
- **MANDATORY APPLICATION INTEGRATION VERIFICATION**: Examine ctl_AppSection_WCP.ascx.vb Populate() to verify coverage flags
- **MANDATORY ENUM MAPPING ANALYSIS**: Document NIType_Enum mappings for Named Individual types
- **COMPLETE WORKFLOW TRACING**: Checkbox → Save Logic → Coverage Flag → Application Page → Named Individual Requirements
- **NEVER assume "checkbox only"**: Verify complete integration workflow for ALL endorsements

### Complete Option Extraction
- Extract ALL dropdown options (not just defaults)
- Exclude IgnoreForLists="Yes" items
- Document exact counts: "({X} total user-accessible options)"
- Include source values/IDs when available
- Zero tolerance for incomplete option extraction

### Business-Friendly Language
- NO method calls or technical properties in requirements
- Transform technical patterns to business requirements
- Document UI behavior in business terms

### Content Restrictions (Client Requirements)
- NO Executive Summaries or Business Purpose sections
- NO Insurance Compliance frameworks or regulatory guidance
- NO Modernization Recommendations or architectural strategy
- NO Agent involvement explanations
- NO "UNVERIFIED" sections or downstream assumptions

### MANDATORY Standards
- Include "UI Alert Messages" sections for ANY alerts/popups/validation messages
- Use ONLY new Source Code Details format: Primary Location / Secondary Location / External Dependencies (separate lines)
- Document ALL UI text in bold quotes
- Exclude IgnoreForLists="Yes" data

### Conditional Validation Behavior
- Document post-selection behavior for all user-selectable options
- Include automatic conversions/corrections with trigger conditions
- Capture validation alerts with business impact
- Three-layer analysis: Static → Dynamic → Validation

## Final Deliverable
**Location**: //IFI/WCP_Policy_Level_Coverages_Requirements.md
**Format**: ONE consolidated stakeholder-ready requirements document
**Structure**: Individual component structure per LOB_PLC_doc_standard.md

## Workflow Plan
**Plan ID**: wcp_plc_analysis
**Plan Path**: //IFI/wcp_plc_analysis

**Sequential Tasks**:
1. Rex Pattern Extraction (gate: rex_aria_gate)
2. Aria Architecture Analysis (gate: aria_mason_gate)
3. Mason Requirements Consolidation (gate: mason_vera_gate)
4. Vera Test Strategy
5. Douglas Final Acceptance & Delivery
