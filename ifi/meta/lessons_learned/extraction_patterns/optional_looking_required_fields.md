# Lesson Learned: Optional-Looking Required Fields Pattern

**Date Captured:** 2025-11-14  
**Source:** Mr. Ethan (cross-LOB patterns from previous analysis)  
**Applied To:** WCP (Workers Compensation)  
**Pattern Type:** Extraction Completeness / Hidden Validation Requirements

---

## Pattern Overview

### Pattern 1: Optional-Looking Required Fields

**Characteristics:**
- Field has NO asterisk (*) in UI label (appears optional)
- Field is in conditional visibility section (dropdown or checkbox reveals it)
- Field is related to tax/identification information (SSN, TIN, FEIN)
- Field is in Workers Compensation or Commercial LOBs
- Field **MAY** be required despite appearing optional

**Risk:** These fields can be missed during extraction because they don't have visual required indicators and may be hidden by default.

---

## WCP Example: SSN/TIN Fields (DISCOVERED)

### Discovery Context

During WCP extraction, the team focused on WCP-specific controls (ctl_WCP_Coverages, ctl_WCP_NamedIndividual) but did NOT fully analyze shared/common Application page controls like ctlInsured.ascx (Policyholder section).

### Fields Identified

**Location:** ctlInsured.ascx (Application page > Policyholder section)  
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/QuoteEdit/ctlInsured.ascx`

#### 1. txtSSN (Personal Policyholder)
- **Label:** "SSN:" (**NO ASTERISK**)
- **Visibility:** Always visible for Personal/Individual policyholders
- **Pattern Match:**
  - ❌ No asterisk in UI label
  - ✅ Related to tax/identification information
  - ✅ In WCP LOB
  - ❓ **Validation Status:** UNKNOWN - needs verification

#### 2. txtSSNBusiness (Business Policyholder)
- **Label:** "SSN:" (**NO ASTERISK**)
- **Initial State:** Hidden (`style="display: none;"`)
- **Progressive Disclosure:** Revealed when Tax ID Type dropdown = "SSN" (Value: 1)
- **Pattern Match:**
  - ❌ No asterisk in UI label
  - ✅ In conditional visibility section (Tax ID Type dropdown)
  - ✅ Related to tax/identification information
  - ✅ In WCP LOB
  - ❓ **Validation Status:** UNKNOWN - needs verification

#### 3. txtFEIN (Business Policyholder - TIN)
- **Label:** "TIN:" (**NO ASTERISK**)
- **Initial State:** Hidden (`style="display: none;"`)
- **Progressive Disclosure:** Revealed when Tax ID Type dropdown = "FEIN" (Value: 2)
- **Pattern Match:**
  - ❌ No asterisk in UI label
  - ✅ In conditional visibility section (Tax ID Type dropdown)
  - ✅ Related to tax/identification information
  - ✅ In WCP LOB
  - ❓ **Validation Status:** UNKNOWN - needs verification

---

## Pattern 2: Progressive Disclosure Fields

**Characteristics:**
- Checkbox selection reveals additional fields
- Dropdown selection reveals additional fields
- These revealed fields may have hidden validation requirements
- Fields may or may not show asterisks when revealed

### WCP Examples (Already Documented)

#### Example 1: Waiver of Subrogation → Number of Waivers
- **Trigger:** chkWaiverofSubro checkbox checked
- **Reveals:** txtNumberOfWaivers field
- **Status:** **HAS ASTERISK** (*Number of Waivers) - correctly indicates required
- **Validation:** Required, numeric, > 0

#### Example 2: Experience Modification → Experience Mod Effective Date
- **Trigger:** txtExpMod value > 1
- **Reveals:** bdpExpModEffDate field becomes enabled
- **Status:** **Asterisk appears dynamically** (label changes from "Experience Mod.Eff. Date" to "*Experience Mod.Eff. Date")
- **Validation:** Required when visible (ExpMod > 1)

#### Example 3: Tax ID Type → SSN/FEIN Fields (Newly Discovered)
- **Trigger:** ddTaxIDType selection ("SSN" or "FEIN")
- **Reveals:** txtSSNBusiness OR txtFEIN field
- **Status:** **NO ASTERISK** - appears optional but may be required
- **Validation:** UNKNOWN - needs verification

---

## Pattern 3: State-Dependent Validation

**Characteristics:**
- Fields that appear/disappear based on state selection
- Endorsement fields with state-specific requirements
- Named individual fields with state-specific validation

### WCP Examples (Already Documented)

#### Example 1: Exclusion of Amish Workers (IN only)
- **Visibility:** Row visible only when Indiana is on the quote
- **Trigger:** SubQuotesContainsState("IN") = True
- **Application Page:** Requires Name field for each excluded individual

#### Example 2: Exclusion of Sole Proprietors IL (IL only)
- **Visibility:** Row visible only when Illinois is on the quote AND multistate-capable effective date
- **Trigger:** IsMultistateCapableEffectiveDate(Quote.EffectiveDate) AND SubQuotesContainsState("IL") = True
- **Application Page:** Requires Name field for each excluded individual

#### Example 3: Rejection of Coverage Endorsement (KY only)
- **Visibility:** Row visible only when Kentucky is on the quote AND effective date >= Kentucky WCP effective date
- **Trigger:** (CDate(Quote.EffectiveDate).Date >= CDate(KentuckyWCPEffectiveDate).Date AND SubQuotesContainsState("KY")) OR Quote.QuickQuoteState = QuickQuoteState.Kentucky
- **Application Page:** Requires Name field for each individual

---

## Pattern 4: Business Entity Dependent Fields

**Characteristics:**
- Fields that change based on Legal Entity selection
- Tax ID fields that change based on business type
- Fields dependent on Individual vs. Commercial classification

### WCP Examples

#### Example 1: Tax ID Type Dropdown → SSN vs FEIN
- **Business Entity Context:** Only visible for Business policyholders (divCommName section)
- **Not Visible For:** Personal/Individual policyholders (they see txtSSN directly)
- **Conditional Fields:**
  - Legal Entity selection determines whether Tax ID Type dropdown appears
  - Tax ID Type selection determines which field appears (txtSSNBusiness vs txtFEIN)

#### Example 2: Type Dropdown (Named Individuals)
- **Visibility:** Only visible for "Inclusion of Sole Proprietors" endorsement
- **Hidden For:** All other endorsement types (Waiver of Subrogation, Exclusions, Rejection)
- **Business Context:** PositionTitleTypeId dropdown with default value "7" (Sole Proprietor)

---

## Root Cause: Why These Patterns Are Missed

1. **Shared Controls Not Analyzed:** Team focused on LOB-specific controls, skipped common/shared controls (ctlInsured, ctl_Producer, etc.)
2. **No Visual Indicator:** Fields without asterisks appear optional, analysts may skip validation verification
3. **Hidden by Default:** Progressive disclosure fields are hidden in initial page load, may be overlooked
4. **State-Dependent Logic:** Complex conditional visibility logic requires deep code-behind analysis
5. **Business Entity Complexity:** Legal Entity selection triggers cascading field visibility changes

---

## Prevention for Future LOBs

### 1. Expand Extraction Scope

**Rita Briefing Enhancement:**
- Direct specialists to analyze BOTH LOB-specific AND shared/common Application page controls
- Shared controls to analyze:
  - ctlInsured.ascx (Policyholder)
  - ctl_AddlPolicyholderList.ascx (Additional Policyholders)
  - ctl_Producer.ascx (Producer information)
  - ctl_App_Rate.ascx (Rating information)
  - ctl_Esignature.ascx (E-signature)

### 2. Validation Verification Protocol

**Victor's Checklist:**
- For EVERY field (even without asterisks):
  - Check code-behind ValidateControl method
  - Look for conditional validation logic
  - Document: "Required when [condition]" or "Optional - no validation"
- Never assume "no asterisk = optional"
- Document validation rules for progressive disclosure fields

### 3. Progressive Disclosure Deep Dive

**Utah + Cody Coordination:**
- Utah identifies all progressive disclosure triggers (checkboxes, dropdowns)
- Cody analyzes reveal logic (JavaScript + code-behind)
- Victor verifies validation requirements for revealed fields
- Document: Trigger → Reveals → Validation Status

### 4. State-Dependent Analysis

**Rita Coordination:**
- Create state availability matrix for all fields/endorsements
- Document conditional visibility triggers
- Verify validation requirements change based on state
- Test: "What if state X is added/removed?"

### 5. Business Entity Mapping

**Utah + Cody:**
- Document Legal Entity options
- Map field visibility to Legal Entity selection
- Track cascading effects (Legal Entity → Tax ID Type → SSN/FEIN fields)
- Verify: "Does validation change based on entity type?"

---

## Checklist for "Optional-Looking Required Fields"

When extracting ANY field, verify:

✅ **Visual Indicators:**
- [ ] Does label have asterisk (*)?
- [ ] If no asterisk, check validation anyway

✅ **Conditional Visibility:**
- [ ] Is field always visible or conditionally visible?
- [ ] What triggers visibility (checkbox, dropdown, state, entity type)?
- [ ] Does validation apply when field is visible?

✅ **Tax/ID Fields:**
- [ ] Is this SSN, TIN, FEIN, Tax ID, or similar?
- [ ] If yes, assume LIKELY REQUIRED until proven otherwise
- [ ] Verify with Victor (validation specialist)

✅ **Progressive Disclosure:**
- [ ] Does any action reveal additional fields?
- [ ] Do revealed fields have validation requirements?
- [ ] Are revealed fields documented with trigger conditions?

✅ **State Dependencies:**
- [ ] Does field visibility change based on state selection?
- [ ] Does validation change based on state?
- [ ] Are all state-specific rules documented?

✅ **Business Entity Dependencies:**
- [ ] Does field visibility change based on Legal Entity?
- [ ] Does field type change based on Individual vs Commercial?
- [ ] Are entity-dependent rules documented?

---

## Application to Future LOBs

### Before Starting Extraction

**Rita:** Brief team on these 4 patterns, provide checklist

### During Extraction

**All Specialists:** Apply checklist to every field  
**Utah:** Document all progressive disclosure triggers  
**Victor:** Verify validation for fields without asterisks  
**Cody:** Analyze conditional visibility logic  

### After Extraction (Quality Gate 1)

**Rita:** Verify patterns addressed:
- [ ] Shared Application page controls analyzed
- [ ] Progressive disclosure fields documented with validation status
- [ ] State-dependent fields mapped
- [ ] Business entity-dependent fields mapped
- [ ] No "UNKNOWN validation status" for tax/ID fields

---

## WCP Status: POTENTIAL GAP

**Status:** SSN/TIN fields discovered but validation status UNKNOWN  
**Next Steps:**
1. Victor analyzes ctlInsured.ascx.vb validation logic
2. Cody analyzes Tax ID Type progressive disclosure logic
3. Update WCP requirements document IF these are required fields
4. Add to WCP lessons learned: "Shared controls require analysis"

---

**Pattern Captured By:** Mr. Ethan (cross-LOB patterns) + Doug (WCP discovery)  
**Date:** 2025-11-14  
**Status:** Applied to WCP (partial - needs validation verification)  
**Ready for Future LOBs:** YES (with enhanced extraction protocol)
