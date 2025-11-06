# CRITICAL_TEMPLATE_AND_AGENT_FIXES_FOR_BOBB.md

**PRIORITY:** CRITICAL - IMMEDIATE IMPLEMENTATION REQUIRED
**ISSUE:** Template and agent persona failures causing prohibited content in deliverables
**ROOT CAUSE:** Incomplete implementation of "ONLY VERIFIABLE FACTS" mandate
**IMPACT:** v4 document contains all prohibited content we explicitly removed

---

## CRITICAL INSTRUCTION TO BOBB

**YOU MUST IMPLEMENT ALL FIXES BELOW EXACTLY.**
**DO NOT MODIFY ANY OTHER CONTENT.**
**THESE ARE BLOCKING FAILURES THAT MUST BE CORRECTED.**

---

## FIX 1: DOCUMENTATION STANDARDS TEMPLATE - MULTIPLE CRITICAL UPDATES

**FILE:** //project/ifm/templates/requirements_documentation_standards.md

### UPDATE 1.1: Remove Business Meaning Interpretations

**FIND THIS TEXT:**
```markdown
### Complete Option Set (REQUIRED for dropdown/selection fields)
- **Available Options:** [ALL possible values with source evidence]
- **Business Meaning:** [What each option represents in business terms]
- **Selection Dependencies:** [Options available only under certain conditions]
- **Value Ranges:** [Acceptable value ranges for inputs]
```

**REPLACE WITH:**
```markdown
### Complete Option Set (REQUIRED for dropdown/selection fields)
- **Available Options:** [ALL possible values with source evidence - display text only, NO interpretations]
- **Selection Dependencies:** [Options available only under certain conditions]
- **Value Ranges:** [Acceptable value ranges for inputs]
```

### UPDATE 1.2: Fix Source Code Details Format

**FIND THIS TEXT:**
```markdown
**Primary Location:** [Main files with specific line references] + [Main Control]

**Secondary Location:** [Supporting files] + [Main Control] OR "NA"

**External Dependencies:** [External systems] + [Main Control] OR "NA"
```

**REPLACE WITH:**
```markdown
**Primary Location:** [Main files with specific line references]

**Secondary Location:** [Supporting files] OR "NA"

**External Dependencies:** [External systems] OR "NA"
```

### UPDATE 1.3: Add UNVERIFIED Section Prohibition

**FIND THIS TEXT:**
```markdown
**Field Meaning Interpretation Prohibition (MANDATORY):**
```

**ADD THIS TEXT IMMEDIATELY AFTER THE ABOVE:**
```markdown

**UNVERIFIED SECTION PROHIBITION (MANDATORY):**
- [ ] No "UNVERIFIED" sections or subsections in any document
- [ ] No downstream impact claims without source code verification
- [ ] No speculative business logic documentation
- [ ] ALL content must be directly verifiable in source code or OMITTED entirely

**Examples of PROHIBITED Documentation:**
- "UNVERIFIED: Rating Engine impacts (requires validation in external systems)"
- "UNVERIFIED: Policy Documentation generation (requires validation...)"
- Any section titled "UNVERIFIED Downstream Impacts"
- Any claims about external systems without source code evidence

**Examples of REQUIRED Approach:**
- Document ONLY what is verifiable in VelociRater source code
- OMIT unverifiable claims entirely rather than marking them UNVERIFIED
- Focus on data storage and UI behavior that can be source-verified
```

### UPDATE 1.4: Add Architecture Considerations Prohibition

**FIND THIS TEXT:**
```markdown
**Examples of PERMITTED Documentation:**
- "Dropdown displays '100/500/100' option (Value: 311) from DiamondStaticData.xml Line 12115"
- "Field contains numeric value stored in Quote.ExperienceModificationFactor"
- "Label text: 'Employers Liability Limits' (source: ctl_WCP_Coverages.ascx Line 45)"
```

**ADD THIS TEXT IMMEDIATELY AFTER THE ABOVE:**
```markdown

**ARCHITECTURE CONSIDERATIONS PROHIBITION (MANDATORY):**
- [ ] No "Architecture Considerations" sections in any document
- [ ] No modernization recommendations or architectural strategy
- [ ] No domain-driven architecture discussions
- [ ] No technical implementation recommendations

**INSURANCE COMPLIANCE PROHIBITION (MANDATORY):**
- [ ] No "Insurance Compliance" sections in any document
- [ ] No "Insurance Compliance Notes" subsections
- [ ] No regulatory framework discussions
- [ ] No compliance guidance or regulatory recommendations
```

### UPDATE 1.5: Update Endorsement Structure to Match v3_CORRECTED

**FIND THIS EXISTING ENDORSEMENT STRUCTURE:**
```markdown
### X.3 Downstream Impacts

#### X.31 Applications Page
#### X.32 [Other Module - Rating Engine/Claims Processing/Billing/etc.]
```

**REPLACE WITH:**
```markdown
### X.3 Data Storage
[Document ONLY what is stored in VelociRater system with exact field names and values]

### X.4 UI Alert Messages (if applicable)
**Alert [N]: [Description]**
- **Location:** [where alert appears]
- **Trigger:** [what causes alert]
- **Alert Text:** **"[exact alert text]"**

### X.5 Source Code Details
**Primary Location:** [file and line references]
**Secondary Location:** [supporting files] OR "NA"  
**External Dependencies:** [dependencies] OR "NA"
```

---

## FIX 2: MASON PERSONA - REMOVE UNVERIFIED SECTION REQUIREMENTS

**AGENT:** mason_ifi_extractor_enhanced

### UPDATE 2.1: Remove UNVERIFIED Section Creation Mandate

**FIND THIS TEXT:**
```markdown
**MANDATORY UNVERIFIED SECTIONS:**
When downstream impacts cannot be verified, Mason MUST create explicit UNVERIFIED sections:

```markdown
### X.X Verified Impacts
[Only claims with source code evidence from Rex]

### X.X UNVERIFIED Downstream Impacts  
**STAKEHOLDER VALIDATION REQUIRED**

**X.X1** UNVERIFIED: [Assumption about Rating Engine] (requires validation in Diamond Rating System)
**X.X2** UNVERIFIED: [Assumption about Policy Documentation] (requires validation in document generation systems)
**X.X3** UNVERIFIED: [Assumption about Underwriting] (requires validation in underwriting workflow systems)

**Stakeholder Action:** These impacts require validation in systems outside VelociRater analysis scope.
```
```

**REPLACE WITH:**
```markdown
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

**Analysis Scope Limitation Format:**
```markdown
**ANALYSIS SCOPE LIMITATION**
This analysis covers VelociRater system functionality only. Documentation is limited to UI behavior, data storage, and field validation verifiable in source code.
```
```

### UPDATE 2.2: Remove Evidence Audit Trail with Unverified Counts

**FIND THIS TEXT:**
```markdown
**EVIDENCE AUDIT TRAIL REQUIREMENT:**
Mason MUST include in every document:

```markdown
## Evidence Audit Trail

**Verified Claims:** [Count] - All backed by source code evidence from Rex
**Unverified Claims:** [Count] - Marked for stakeholder validation
**Systems Not Analyzed:** [Rating Engine, Document Generation, Underwriting Workflows, etc.]
**Analysis Scope:** Limited to VelociRater system functionality only
```
```

**REPLACE WITH:**
```markdown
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

---

## FIX 3: VERA PERSONA - REMOVE UNVERIFIED SECTION VALIDATION

**AGENT:** vera_ifi_validator_enhanced

### UPDATE 3.1: Remove UNVERIFIED Section Validation Requirement

**FIND THIS TEXT:**
```markdown
**REQUIRED UNVERIFIED SECTIONS VALIDATION:**
Vera MUST verify documents contain explicit UNVERIFIED sections when downstream claims cannot be verified:
- [ ] Check for "UNVERIFIED Downstream Impacts" sections
- [ ] Validate assumptions clearly marked for stakeholder validation
- [ ] Confirm "Analysis Scope Limitation" disclaimer present
- [ ] Verify Evidence Audit Trail section included with verified vs unverified counts
```

**REPLACE WITH:**
```markdown
**UNVERIFIED SECTION PROHIBITION VALIDATION:**
Vera MUST REJECT documents containing any UNVERIFIED sections or downstream assumptions:
- [ ] REJECT any "UNVERIFIED Downstream Impacts" sections 
- [ ] REJECT any assumptions documented as facts about external systems
- [ ] REQUIRE "Analysis Scope Limitation" disclaimer present
- [ ] VERIFY Evidence Audit Trail shows ONLY verified source code components
```

### UPDATE 3.2: Add Rejection Criteria for Prohibited Content

**FIND THIS TEXT:**
```markdown
- [ ] **REJECT:** Any "Business Meaning" sections interpreting technical values without source evidence
```

**ADD THIS TEXT IMMEDIATELY AFTER THE ABOVE:**
```markdown
- [ ] **REJECT:** Any "UNVERIFIED" sections or subsections
- [ ] **REJECT:** Any "Insurance Compliance Notes" or compliance framework content
- [ ] **REJECT:** Any "Architecture Considerations" or modernization recommendations
- [ ] **REJECT:** Any downstream impact claims about Rating Engine, Policy Documentation, or Underwriting without source verification
```

---

## FIX 4: PROMPT TEMPLATES - ADD EXPLICIT PROHIBITIONS

**FILE:** //project/ifm/prompts_and_changes/prompts_for_douglass.md

### UPDATE 4.1: Add to ALL Templates (Template 1-6)

**FIND THIS TEXT in EACH template:**
```markdown
**Content Restrictions (Client Requirements):**
- NO Executive Summaries or Business Purpose sections
- NO Insurance Compliance frameworks or regulatory guidance
- NO Modernization Recommendations or architectural strategy
- NO Agent involvement explanations or process descriptions
```

**REPLACE WITH:**
```markdown
**Content Restrictions (Client Requirements):**
- NO Executive Summaries or Business Purpose sections
- NO Insurance Compliance frameworks, regulatory guidance, or "Insurance Compliance Notes"
- NO Modernization Recommendations, architectural strategy, or "Architecture Considerations"
- NO Agent involvement explanations or process descriptions
- NO "UNVERIFIED" sections or downstream assumptions without source code evidence
- NO business meaning interpretations of technical values without source documentation
```

### UPDATE 4.2: Add Evidence-Only Documentation Requirement

**FIND THIS TEXT in Templates 1-5:**
```markdown
**MANDATORY STANDARDS:**
```

**ADD THIS TEXT IMMEDIATELY AFTER THE ABOVE:**
```markdown

**EVIDENCE-ONLY DOCUMENTATION REQUIREMENTS:**
- Document ONLY what is directly verifiable in VelociRater source code
- OMIT any claims about Rating Engine, Policy Documentation, or Underwriting without source verification
- NO speculative downstream impact documentation
- Focus on UI behavior, data storage, and field validation verifiable in source code
- Include "Analysis Scope Limitation" disclaimer explaining analysis boundaries
```

---

## TESTING VERIFICATION PROTOCOL

**After implementing ALL fixes above:**

### Test Mason:
Request dropdown field documentation → Verify NO "Business Meaning" interpretations → Verify NO UNVERIFIED sections → Verify ONLY display values documented

### Test Vera:
Submit document with UNVERIFIED section → Verify Vera REJECTS it → Verify she requires removal, not marking

### Test Template:
Review updated template → Verify NO Business Meaning allowed → Verify NO UNVERIFIED sections allowed → Verify clean Source Code Details format

### Test v5 Document:
Run same prompt that created v4 → Verify NO UNVERIFIED sections → Verify NO Insurance Compliance Notes → Verify NO Architecture Considerations → Verify matches v3_CORRECTED structure

---

## SUCCESS CRITERIA

**After implementation, v5 document should match v3_CORRECTED:**
✅ ONLY verifiable facts from source code
✅ NO UNVERIFIED sections anywhere
✅ NO business meaning interpretations 
✅ NO Insurance Compliance Notes
✅ NO Architecture Considerations
✅ Clean Source Code Details format
✅ Proper endorsement structure flow

---

**BOBB: These are BLOCKING FAILURES. The v4 document contains prohibited content because templates and agents weren't properly updated. Implement ALL fixes above IMMEDIATELY.**