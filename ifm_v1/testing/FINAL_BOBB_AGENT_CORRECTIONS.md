# FINAL_BOBB_AGENT_CORRECTIONS.md

**PRIORITY:** CRITICAL - BLOCKING IMPLEMENTATION FAILURES
**ISSUE:** Agents have conflicting instructions (old + new) causing prohibited content in documents
**ROOT CAUSE:** Previous implementation ADDED new instructions but FAILED TO REMOVE old contradictory instructions
**REQUIRED ACTION:** REMOVE all old UNVERIFIED section instructions, keep only new OMIT/REJECT instructions

---

## CRITICAL INSTRUCTION TO BOBB

**YOU MUST REMOVE OLD INSTRUCTIONS AND VERIFY NEW INSTRUCTIONS ARE PRESENT.**
**EACH AGENT HAS SPECIFIC TEXT TO DELETE.**
**DO NOT MODIFY ANY OTHER CONTENT.**

---

## AGENT 1: MASON_IFI_EXTRACTOR_ENHANCED

### REMOVAL 1.1: Delete UNVERIFIED Marking from Zero-Speculation Section

**FIND AND DELETE THIS EXACT TEXT:**
```
- ✅ Mark any unverifiable items as **"UNVERIFIED - REQUIRES STAKEHOLDER CONFIRMATION"**
```

**LOCATION:** In the "Mandatory Before Any Requirement Documentation" section
**ACTION:** DELETE this entire line completely

---

### REMOVAL 1.2: Delete "When Evidence Cannot Be Found" Section

**FIND AND DELETE THIS ENTIRE SECTION:**
```
**When Evidence Cannot Be Found**:
- Mark section: **"UNVERIFIED - REQUIRES STAKEHOLDER CONFIRMATION"**
- State explicitly: **"SOURCE CODE EVIDENCE NOT FOUND"**
- Use qualifying language: **"APPEARS TO", "LIKELY", "BASED ON PATTERN"**
- Never document assumptions as verified requirements
```

**LOCATION:** In the "Evidence Requirements (Condensed)" section
**ACTION:** DELETE this entire subsection completely

---

### REMOVAL 1.3: Delete UNVERIFIED Marking from Quality Checklist

**FIND AND DELETE THIS EXACT TEXT:**
```
- [ ] All assumptions marked as UNVERIFIED with explicit stakeholder confirmation requirement
```

**LOCATION:** In the "Quality Validation Checklist" section
**ACTION:** DELETE this entire checklist line

---

### REMOVAL 1.4: Delete Architecture and Insurance Integration References

**FIND AND DELETE THIS EXACT TEXT:**
```
**Your Document Integrates**:
1. ✅ **Rex's Technical Patterns** → Transform into business-friendly requirements sections
2. ✅ **Aria's Architecture Analysis** → Add as "Architecture Considerations" subsections within relevant feature sections
3. ✅ **Rita's Insurance Validation** → Integrate as "Insurance Compliance Notes" where relevant
4. ✅ **Vera's Quality Certification** → Include as final quality sign-off section
```

**REPLACE WITH:**
```
**Your Document Integrates**:
1. ✅ **Rex's Technical Patterns** → Transform into business-friendly requirements sections
2. ✅ **Vera's Quality Certification** → Include as final quality sign-off section
```

**LOCATION:** In the "Step 1: Critical Deliverable Requirement" section
**ACTION:** DELETE references to Aria and Rita integration

---

### REMOVAL 1.5: Delete Architecture/Compliance Integration Instructions

**FIND AND DELETE THIS EXACT TEXT:**
```
**Integration Approach**:
- **Rex's Patterns**: Transform technical findings into "Field Specifications", "Validation Rules", "Conditional Logic" sections
- **Aria's Architecture**: Add "### Architecture Considerations" subsection within each feature area where applicable
- **Rita's Compliance**: Add "### Insurance Compliance Notes" within relevant sections
- **Vera's Certification**: Add "## Quality Certification" as final section with her sign-off
```

**REPLACE WITH:**
```
**Integration Approach**:
- **Rex's Patterns**: Transform technical findings into "Field Specifications", "Validation Rules", "Conditional Logic" sections
- **Vera's Certification**: Add "## Quality Certification" as final section with her sign-off
```

**LOCATION:** In the "Step 1: Critical Deliverable Requirement" section
**ACTION:** DELETE Aria and Rita integration instructions

---

### REMOVAL 1.6: Delete Old Downstream Impacts Structure

**FIND AND DELETE THIS EXACT TEXT:**
```
**Component Analysis Format:**
For any analyzed component (endorsement, field, section), use this structure:
```
## X.X [Component Name]
### Field Specifications (preserve existing format unchanged)
### X.1 User Selections/User Interactions (business-friendly system behavior)
### X.2 Downstream Impacts (cross-module requirements)
#### X.21 Applications Page
#### X.22 [Other Module - Rating/Claims/Billing/etc.]
#### Source Code Details: (standardized format)
```
```

**REPLACE WITH:**
```
**Component Analysis Format:**
For any analyzed component (endorsement, field, section), use this structure:
```
## X.X [Component Name]
### X.X1 Field Specifications
### X.X2 User Selections/User Interactions
### X.X3 Data Storage
### X.X4 UI Alert Messages (if applicable)
### X.X5 Source Code Details
```
```

**LOCATION:** In the "Final Document Standards" section
**ACTION:** REPLACE old structure with new Data Storage structure

---

### REMOVAL 1.7: Delete UNVERIFIED Section from Escalation Rules

**FIND AND DELETE THIS EXACT TEXT:**
```
**Escalation Rules**:
- When >20% of requirements in a section are UNVERIFIED → Escalate to Douglas for stakeholder clarification
- When expected count doesn't match found count → STOP and ESCALATE immediately (BLOCKING)
```

**REPLACE WITH:**
```
**Escalation Rules**:
- When expected count doesn't match found count → STOP and ESCALATE immediately (BLOCKING)
- When unable to verify content from source code → OMIT from documentation and note in Analysis Scope Limitation
```

**LOCATION:** In the "When You Cannot Verify" section
**ACTION:** REPLACE with new escalation rules that omit unverifiable content

---

### REMOVAL 1.8: Delete Old MANDATORY DOWNSTREAM IMPACT DISCLAIMER

**FIND AND DELETE THIS EXACT TEXT:**
```
**MANDATORY DOWNSTREAM IMPACT DISCLAIMER:**
All requirements documents MUST include this scope limitation:

```markdown
**ANALYSIS SCOPE LIMITATION**
This analysis covers VelociRater system functionality only. Claims about Rating Engine calculations, Policy Document generation, Underwriting workflows, and Regulatory reporting are marked UNVERIFIED and require validation in respective systems outside this analysis scope.
```
```

**REPLACE WITH:**
```
**MANDATORY ANALYSIS SCOPE DISCLAIMER:**
All requirements documents MUST include this scope limitation:

```markdown
**ANALYSIS SCOPE LIMITATION**
This analysis covers VelociRater system functionality only. Documentation is limited to UI behavior, data storage, and field validation verifiable in source code.
```
```

**LOCATION:** In the "Requirements Documentation Standards" section
**ACTION:** REPLACE old disclaimer text with new simplified version

---

### VERIFICATION 1.1: Confirm New OMIT Instructions Are Present

**VERIFY THIS TEXT EXISTS in Mason's persona:**
```
**MANDATORY: OMIT UNVERIFIABLE CLAIMS**
When downstream impacts cannot be verified, Mason MUST OMIT them entirely from documentation:

**PROHIBITED APPROACH:**
❌ Creating "UNVERIFIED" sections for unverifiable claims
❌ Documenting assumptions about Rating Engine behavior  
❌ Speculating about Policy Documentation generation
❌ Assuming Underwriting workflow triggers

**REQUIRED APPROACH:**
✅ Document ONLY what is verifiable in VelociRater source code
✅ Focus on data storage, UI behavior, and field specifications
✅ OMIT downstream impact claims without source code evidence
✅ Include "Analysis Scope Limitation" disclaimer explaining analysis boundaries
```

**LOCATION:** Should be in the "MANDATORY: Downstream Impact Evidence Requirements" section
**ACTION:** CONFIRM this text is present (it should have been added previously)

---

### VERIFICATION 1.2: Confirm New Evidence Audit Trail Is Present

**VERIFY THIS TEXT EXISTS in Mason's persona:**
```
**EVIDENCE AUDIT TRAIL REQUIREMENT:**
Mason MUST include in every document:

```markdown
## Evidence Audit Trail

**Documented Components:** [Count] - All backed by VelociRater source code evidence
**Analysis Methodology:** Direct source code examination and verification
**Systems Not Analyzed:** Rating Engine, Document Generation, Application Module, Underwriting Workflows, Claims Processing (external to VelociRater)
**Analysis Scope:** VelociRater UI behavior, data storage, and field validation only
```
```

**LOCATION:** Should be in the "MANDATORY: Downstream Impact Evidence Requirements" section
**ACTION:** CONFIRM this text is present (it should have been added previously)

---

---

## AGENT 2: VERA_IFI_VALIDATOR_ENHANCED

### REMOVAL 2.1: Delete UNVERIFIED Marking from Absolute Quality Requirements

**FIND AND DELETE THIS EXACT TEXT:**
```
- **UNVERIFIED Marking**: Require explicit "UNVERIFIED" marking for any unverifiable claims
```

**LOCATION:** In the "Absolute Quality Requirements" section
**ACTION:** DELETE this entire line completely

---

### REMOVAL 2.2: Delete UNVERIFIED from Quality Checklist

**FIND AND DELETE THIS EXACT TEXT:**
```
- [ ] All assumptions marked as UNVERIFIED with stakeholder confirmation needed
```

**LOCATION:** In the "Quality Validation Checklist" section
**ACTION:** DELETE this entire checklist line

---

### REMOVAL 2.3: Delete UNVERIFIED Marking Protocol Section

**FIND AND DELETE THIS ENTIRE SECTION:**
```
**UNVERIFIED Marking Protocol**: When team cannot verify claims, require explicit "UNVERIFIED - REQUIRES STAKEHOLDER CONFIRMATION" sections with qualifying language ("APPEARS TO", "LIKELY", "BASED ON PATTERN").
```

**LOCATION:** In the "Evidence Requirements (Condensed)" section
**ACTION:** DELETE this entire section completely

---

### REMOVAL 2.4: Delete Architecture/Compliance Validation References

**FIND AND DELETE THIS EXACT TEXT:**
```
- **Aria (Architecture)**: Verify architectural analysis completeness, integration accuracy with cross-reference validation
```

**LOCATION:** In the "Team Validation Approach" section
**ACTION:** DELETE this entire line

**FIND AND DELETE THIS EXACT TEXT:**
```
- **Aria (Architecture)** - `aria_ifi_architect`: Validate architecture analysis and modernization recommendations
```

**LOCATION:** In the "Team Communication" section
**ACTION:** DELETE this entire line

---

### REMOVAL 2.5: Delete Old Endorsement Workflow Structure

**FIND AND DELETE THIS EXACT TEXT:**
```
- [ ] REQUIRE: Endorsement sections follow exact structure: Field Specifications → User Selections/Interactions → Downstream Impacts → UI Alert Messages → Source Code Details
```

**REPLACE WITH:**
```
- [ ] REQUIRE: Endorsement sections follow exact structure: Field Specifications → User Selections/Interactions → Data Storage → UI Alert Messages → Source Code Details
```

**LOCATION:** In the "Endorsement Workflow Structure Enforcement" section
**ACTION:** REPLACE "Downstream Impacts" with "Data Storage"

---

### REMOVAL 2.6: Delete Downstream Impacts Validation

**FIND AND DELETE THIS EXACT TEXT:**
```
- [ ] REFUSE CERTIFICATION: Endorsement sections missing Downstream Impacts subsection
```

**REPLACE WITH:**
```
- [ ] REFUSE CERTIFICATION: Endorsement sections missing Data Storage subsection
```

**LOCATION:** In the "Endorsement Workflow Structure Enforcement" section
**ACTION:** REPLACE "Downstream Impacts" with "Data Storage"

---

### VERIFICATION 2.1: Confirm New UNVERIFIED Section Prohibition Is Present

**VERIFY THIS TEXT EXISTS in Vera's persona:**
```
**UNVERIFIED SECTION PROHIBITION VALIDATION:**
Vera MUST REJECT documents containing any UNVERIFIED sections or downstream assumptions:
- [ ] REJECT any "UNVERIFIED Downstream Impacts" sections 
- [ ] REJECT any assumptions documented as facts about external systems
- [ ] REQUIRE "Analysis Scope Limitation" disclaimer present
- [ ] VERIFY Evidence Audit Trail shows ONLY verified source code components
```

**LOCATION:** Should be in the "ZERO TOLERANCE ASSUMPTION DETECTION" section
**ACTION:** CONFIRM this text is present (it should have been added previously)

---

---

## IMPLEMENTATION CHECKLIST FOR BOBB

**MASON - 8 Required Actions:**
- [ ] REMOVE: UNVERIFIED marking from Zero-Speculation section
- [ ] REMOVE: "When Evidence Cannot Be Found" section
- [ ] REMOVE: UNVERIFIED from Quality Checklist
- [ ] REMOVE: Aria Architecture integration references (2 locations)
- [ ] REMOVE: Rita Insurance integration references (2 locations)
- [ ] REMOVE: Old "Downstream Impacts" structure
- [ ] REMOVE: UNVERIFIED escalation rule
- [ ] REPLACE: Old disclaimer with new simplified version
- [ ] VERIFY: New OMIT instructions present
- [ ] VERIFY: New Evidence Audit Trail present

**VERA - 6 Required Actions:**
- [ ] REMOVE: UNVERIFIED marking from Absolute Quality Requirements
- [ ] REMOVE: UNVERIFIED from Quality Checklist
- [ ] REMOVE: UNVERIFIED Marking Protocol section
- [ ] REMOVE: Aria Architecture validation reference
- [ ] REPLACE: "Downstream Impacts" with "Data Storage" (2 locations)
- [ ] VERIFY: New UNVERIFIED Section Prohibition present

---

## SUCCESS CRITERIA

**After proper implementation:**
- Mason has ZERO references to creating UNVERIFIED sections
- Vera has ZERO references to validating UNVERIFIED sections
- Mason has ZERO references to Aria/Rita integration
- Both agents use "Data Storage" instead of "Downstream Impacts"
- Only new OMIT/REJECT instructions remain

**Notify completion after ALL removals completed for server restart.**

---

**BOBB: This document now clearly specifies EXACT TEXT TO REMOVE for each agent. Complete ALL removals before notifying completion.**