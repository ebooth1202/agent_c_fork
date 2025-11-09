# Douglas Orchestrator Prompts - IFI Analysis Requests

**Purpose**: Standardized prompt templates for requesting IFI analysis from Douglas_Orchestrator  
**Version**: 2.0 (Updated for new architecture)  
**Last Updated**: November 6, 2025

---

## 🎯 **TEMPLATE 1: Policy Level Coverages for Specific LOB**

**Use For**: LOB-specific policy-level coverage analysis (e.g., WCP Policy Level Coverages, CGL Policy Level Coverages)

```markdown
Douglas, I need you to orchestrate a focused IFI analysis for Policy Level Coverages in the [LOB NAME] system.

**Scope**: Policy Level Coverages analysis with individual component documentation structure
**Source Code Location**: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/
**Workspace**: //IFI/
**Focus Area**: Policy Level Coverages
**Line of Business**: [LOB NAME] (e.g., WCP, CGL, BOP, CPP, CA)

**CRITICAL REQUIREMENT**: Your team MUST utilize the standardized Policy Level Coverage documentation standard at:
//project/ifi/doc_output_standards/LOB_PLC_doc_standard.md

This standard ensures individual component structure where each field, dropdown, checkbox, and endorsement receives its own complete numbered section with all applicable subsections. The standard defines EXACT structure, formatting, numbering (X.0, X.X, X.XX max depth), and content requirements that match the client-preferred WCP format.

**Deliverable Requirement**:
Produce ONE focused requirements document at:
//IFI/[LOB]_Policy_Level_Coverages_Requirements.md

The document must:
- Focus exclusively on Policy Level Coverages functionality
- Follow the individual component structure from LOB_PLC_doc_standard.md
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

**MANDATORY: Application Page Requirements - ENHANCED CROSS-SYSTEM TRACING:**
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

**Individual Component Structure Requirements** (FROM STANDARD):
- **Major Sections**: 1.0 GENERAL INFORMATION FIELDS, 2.0 ENDORSEMENT COVERAGES, 3.0 INTEGRATED COMPONENTS, 4.0 EVIDENCE AUDIT TRAIL
- **Individual Components**: Each field/endorsement gets own section (1.1, 1.2, 2.1, 2.2)
- **Component Subsections**: Complete subsections per component (1.11, 1.12, 1.13, etc.)
- **Components Stay Together**: All information about one component in one complete section
- **No Information Scattering**: Components not broken apart across different areas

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

Coordinate the team through sequential workflow:
1. Rex extracts policy-level coverage patterns for [LOB NAME] (ONLY policy-level, NO full LOB features)
2. Aria analyzes policy-level component architecture  
3. Mason consolidates into ONE document following LOB_PLC_doc_standard.md EXACTLY
4. Vera validates testability and creates test strategy
5. You deliver final document

**Remember**: This is Policy Level Coverage ONLY - not full LOB analysis. Focus on policy-level endorsements, limits, and coverages within [LOB NAME].
```

**Example LOB Names**: 
- Workers Compensation (WCP)
- Commercial General Liability (CGL)
- Business Owners Policy (BOP)
- Commercial Property (CPP)
- Commercial Auto (CA)

---

**End of Template 1**
