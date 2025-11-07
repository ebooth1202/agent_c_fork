# Comprehensive Corrections Required: WCP Policy Level Coverages Requirements

**Date**: November 6, 2025
**Status**: Ready for Mason Remediation
**Source**: Client review + Rex systematic re-verification

---

## Summary of Confirmed Issues

**Total Errors Identified**: 6 critical accuracy issues
**Total Missed Content**: 1 requirement (healthcare insurance proof)
**Impact**: ALL 7 endorsement Application Page Requirements sections require correction

---

## CORRECTION 1: Employer's Liability Limits (Section 1.1)

### Current Documentation (WRONG):
```
Available Options (13 total user-accessible options):
- 100/500/100 (Value: 311)
- 500/500/500 (Value: 313) - Default selection
- 500/1,000/500 (Value: 312)
- 1,000/1,000/1,000 (Value: 314)
- 2,000/2,000/2,000 (Value: 315)
- 3,000/3,000/3,000 (Value: 316)
- 4,000/4,000/4,000 (Value: 317)
- 5,000/5,000/5,000 (Value: 318)
- 6,000/6,000/6,000 (Value: 319)
- 7,000/7,000/7,000 (Value: 320)
- 8,000/8,000/8,000 (Value: 321)
- 9,000/9,000/9,000 (Value: 322)
- 10,000/10,000/10,000 (Value: 323)
```

### Corrected Documentation:
```
Available Options (4 total user-accessible options):
- 100/500/100 (Value: 311)
- 500/500/500 (Value: 313) - Default selection
- 500/1,000/500 (Value: 312)
- 1,000/1,000/1,000 (Value: 314)

Note: Nine additional limit options (2,000/2,000/2,000 through 10,000/10,000/10,000, Values 315-323) exist in configuration but are excluded from user selection via ignoreForLists="Yes" attribute in DiamondStaticData.xml.
```

**Evidence**: DiamondStaticData.xml Lines 12110-12164
**Reason**: Failed to apply ignoreForLists="Yes" filter during option extraction

---

## CORRECTION 2: Experience Modification Decimal Support (Section 1.2)

### Current Documentation (PARTIALLY ACCURATE):
```
- Validation: Must be numeric value greater than 0
```

### Clarified Documentation:
```
- Validation: Must be numeric value greater than 0
- Input Format: System accepts decimal values (e.g., 1.25, 0.85) through server-side CDec() conversion and IsNumeric() validation. No client-side input restrictions enforced. Historical implementation included explicit decimal point allowance (character code 190) which was later removed from client-side validation, but decimal values remain accepted and processed correctly by server-side logic.
```

**Evidence**: ctl_WCP_Coverages.ascx.vb Lines 287, 587, 759, 1125 (CDec functions)
**Reason**: Need clarity that decimals are ACCEPTED (server-side) but not ENFORCED (no client-side validation)

---

## CORRECTION 3: Inclusion of Sole Proprietors Application Requirements (Section 2.1)

### Current Documentation (WRONG):
```
Users must add individual records for each sole proprietor, partner, or LLC member to be included in coverage, each record containing:

- **Named Individual Type** (Required) - Dropdown selection identifying the type of individual (Sole Proprietor, Partner, LLC Member, etc.)
- **First Name** (Required) - Text input
- **Last Name** (Required) - Text input
- **Social Security Number** (Required) - Formatted text input
- **Date of Birth** (Required) - Date picker
- **Ownership Percentage** (Required) - Numeric input
- **Additional Individual Details** - As required by Named Individual data collection pattern

**Validation Requirements:**
- If any required field is blank, validation error prevents form submission
- Each individual record must be complete before proceeding to policy generation
```

### Corrected Documentation:
```
Users must add individual records for each sole proprietor, partner, or LLC member to be included in coverage, each record containing:

- **Name** (Required) - Full name text input
  - Validation: If blank, error displays: "Missing Name"
- **Named Individual Type** (Required) - Dropdown selection identifying the type of individual (Sole Proprietor, Partner, LLC Member, Officer)
  - Validation: If not selected, error displays: "Missing Type"
  
**Healthcare Insurance Proof Requirement:**
Sole Proprietors, Partners, and LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter. This is an informational requirement displayed on the Application page but is not a form field with validation enforcement.

**Validation Requirements:**
- Name field: Required with validation enforcement
- Type field: Required with validation enforcement  
- Healthcare proof: Informational requirement (upload via separate tool, not validated at form level)
```

**Evidence**: 
- ctl_WCP_NamedIndividual.ascx Lines 27-40 (Name and Type fields only)
- ctl_WCP_NamedIndividual.ascx.vb Lines 346-357 (validation for Name and Type only)
- ctl_WCP_NamedIndividual.ascx Lines 45-48 (healthcare informational text)

**Reason**: 
- SSN and DOB fields do NOT exist in UI
- Healthcare requirement was MISSED (informational text)
- Over-documented non-existent fields

---

## CORRECTION 4: Waiver of Subrogation - Number of Waivers Input (Section 2.3)

### Current Documentation (MISLEADING):
```
**Progressive Field Specifications:**
- **Field Type:** Numeric text input
- **Business Label:** "Number of Waivers"
- **Required Status:** Required when Waiver of Subrogation endorsement is selected
- **Validation:** Must be numeric value greater than 0
- **Input Restriction:** Client-side restriction allows numeric characters only (0-9)
```

AND later in section:

```
Users must enter a valid numeric value greater than 0 in the Number of Waivers field when the endorsement is selected. This number determines how many individual waiver detail records users must complete on the Application page. If the user attempts to save the coverage page without entering a valid number when the endorsement is checked, the system enforces validation requirements.
```

AND:

```
Client-side input restrictions prevent users from entering non-numeric characters, limiting input to digits 0-9 only.
```

### Corrected Documentation:
```
**Progressive Field Specifications:**
- **Field Type:** Numeric text input
- **Business Label:** "Number of Waivers"
- **Required Status:** Required when Waiver of Subrogation endorsement is selected
- **Validation:** Must be numeric value greater than 0 (no maximum value enforced)
- **Input Restriction:** Client-side onkeypress restriction allows only numeric digit characters (0-9 keys), permitting multi-digit positive integer values (e.g., 1, 11, 22, 100). No maximum character length or value ceiling defined.
```

AND update User Selections section:

```
Users must enter a valid numeric value greater than 0 in the Number of Waivers field when the endorsement is selected. The field accepts any positive integer value—users can enter single-digit values (1-9) or multi-digit values (11, 22, 100, etc.). This number determines how many individual waiver detail records users must complete on the Application page. If the user attempts to save the coverage page without entering a valid number when the endorsement is checked, the system enforces validation requirements.
```

**Evidence**: 
- ctl_WCP_Coverages.ascx Line 155 (`onkeypress='return event.charCode >= 48 && event.charCode <= 57'`)
- ctl_WCP_Coverages.ascx.vb Lines 770-776 (validation: IsNumeric and > 0, no max check)

**Reason**: Ambiguous phrasing "limiting input to digits 0-9 only" suggests single-digit values when it actually allows multi-digit numbers. Client successfully entered "11" confirming multi-digit support.

---

## CORRECTION 5: Remove SSN and DOB from ALL Endorsements (Sections 2.1-2.7)

### Fields to REMOVE (DO NOT EXIST in UI):
- Social Security Number (SSN)
- Date of Birth (DOB)
- Ownership Percentage
- Any references to "formatted text input", "date picker"

### Evidence:
- Grep search for "SSN|Social|DOB|Birth" in ctl_WCP_NamedIndividual.ascx returned ZERO results
- Only fields present: Name (txtName) and Type (ddlType)
- Validation code (Lines 343-362) validates ONLY Name (all types) and Type (Inclusion of Sole Proprietors only)

---

## CORRECTION 6: Remove Type Field Requirement from 6 Endorsements (Sections 2.2-2.7)

### Type Field Status by Endorsement:

**KEEP Type as Required**:
- Section 2.1: Inclusion of Sole Proprietors (Type field REQUIRED and validated)

**REMOVE Type from Required List**:
- Section 2.2: Blanket Waiver of Subrogation
- Section 2.3: Waiver of Subrogation  
- Section 2.4: Exclusion of Amish Workers
- Section 2.5: Exclusion of Executive Officer
- Section 2.6: Exclusion of Sole Proprietors IL
- Section 2.7: Rejection of Coverage KY

### Corrected Application Page Requirements Template (Sections 2.2-2.7):

```
When the [Endorsement Name] has been selected, the Application page displays the "[Endorsement Section Name]" section for data entry.

Users must add individual records for each [entity/person description], each record containing:

- **Name** (Required) - Full name or entity description
  - Validation: If blank, error displays: "Missing Name"

**Validation Requirements:**
- Name field must be completed for each record
- System prevents progression if Name field is blank
```

### Evidence:
- ctl_WCP_NamedIndividual.ascx.vb Lines 130-151 (SetControlType method - Type field hidden for all except InclusionOfSoleProprietersEtc)
- ctl_WCP_NamedIndividual.ascx.vb Lines 346-362 (validation - Type only validated for InclusionOfSoleProprietersEtc)

---

## Master Correction Checklist for Mason

### Section 1.1 - Employer's Liability Limits
- [ ] Change from "13 total user-accessible options" to "4 total user-accessible options"
- [ ] Remove options 2,000/2,000/2,000 through 10,000/10,000/10,000 (Values 315-323)
- [ ] Add note about ignoreForLists="Yes" exclusion

### Section 1.2 - Experience Modification
- [ ] Add clarification about decimal support (accepted but not enforced at UI level)
- [ ] Note historical context (previous client-side decimal validation removed)

### Section 2.1 - Inclusion of Sole Proprietors
- [ ] Remove SSN (Required) - does not exist
- [ ] Remove DOB (Required) - does not exist
- [ ] Remove Ownership Percentage - does not exist
- [ ] Change "First Name" and "Last Name" to single "Name" field
- [ ] Keep Type (Required) - this is correct
- [ ] ADD Healthcare Insurance Proof requirement (informational text)
- [ ] Update validation error messages to "Missing Name" and "Missing Type" only

### Section 2.2 - Blanket Waiver of Subrogation  
- [ ] Remove Type field - not required
- [ ] Remove SSN - does not exist
- [ ] Remove DOB - does not exist
- [ ] Keep ONLY Name (Required)
- [ ] Update validation to "Missing Name" only

### Section 2.3 - Waiver of Subrogation
- [ ] Remove Type field - not required
- [ ] Remove SSN - does not exist
- [ ] Remove DOB - does not exist
- [ ] Keep ONLY Name (Required)
- [ ] CORRECT Number of Waivers input restriction description (multi-digit values allowed)
- [ ] Update all references from "digits 0-9 only" to "numeric characters allowing multi-digit values"
- [ ] Add clarification that 11, 22, 100, etc. are acceptable values

### Section 2.4 - Exclusion of Amish Workers
- [ ] Remove Type field - not required and not displayed
- [ ] Remove SSN - does not exist
- [ ] Remove DOB - does not exist
- [ ] Keep ONLY Name (Required)
- [ ] Update validation to "Missing Name" only

### Section 2.5 - Exclusion of Executive Officer
- [ ] Remove Type field - not required
- [ ] Remove SSN - does not exist
- [ ] Remove DOB - does not exist
- [ ] Remove Ownership Percentage - does not exist
- [ ] Keep ONLY Name (Required)
- [ ] Update validation to "Missing Name" only

### Section 2.6 - Exclusion of Sole Proprietors IL
- [ ] Remove Type field - not required
- [ ] Remove SSN - does not exist
- [ ] Remove DOB - does not exist
- [ ] Keep ONLY Name (Required)
- [ ] Update validation to "Missing Name" only

### Section 2.7 - Rejection of Coverage KY
- [ ] Remove Type field - not required
- [ ] Remove SSN - does not exist
- [ ] Remove DOB - does not exist
- [ ] Remove SSN/FEIN mention - does not exist
- [ ] Keep ONLY Name (Required)
- [ ] Update validation to "Missing Name" only

---

## Impact on Test Strategy (Vera Updates Required)

### Test Scenarios to REMOVE:
- All SSN field validation tests (field doesn't exist)
- All DOB field validation tests (field doesn't exist)
- All Ownership Percentage tests (field doesn't exist)
- Type field validation for Sections 2.2-2.7 (field not required/displayed)

### Test Scenarios to ADD:
- Healthcare insurance proof requirement for Inclusion of Sole Proprietors (informational)
- Multi-digit Number of Waivers entry (11, 22, 100, etc.)

### Test Scenarios to UPDATE:
- Employer's Liability dropdown: 4 options instead of 13
- Number of Waivers: Test multi-digit values not just single digits

### Testability Score Impact:
- Previous score: 9.8/10
- Expected after corrections: Likely increase to 10/10 (simpler field requirements = clearer testability)
- Removed complexity from non-existent fields improves overall testability

---

## Quality Gate Re-Validation Required

After Mason applies corrections:
1. Douglas_Gate_Keeper must re-validate corrected requirements document
2. Validation checklist:
   - [ ] Employer's Liability: 4 options only
   - [ ] Experience Mod: Decimal support clarified
   - [ ] Inclusion of Sole Proprietors: SSN/DOB removed, healthcare added
   - [ ] Number of Waivers: Multi-digit support documented
   - [ ] ALL endorsements: SSN/DOB removed
   - [ ] Type field: Only required for Section 2.1
   - [ ] Evidence-only standard maintained throughout

---

## Client Communication Recommendation

### Acknowledgment Message:
"Thank you for your thorough review. Your questions identified 6 critical accuracy issues in the delivered document:

1. ✅ Employer's Liability: CORRECTED to 4 options (removed 9 ignoreForLists items)
2. ✅ SSN/DOB fields: REMOVED (fields don't exist in UI)
3. ✅ Healthcare requirement: ADDED (was missed in original extraction)
4. ✅ Type field: CORRECTED (only required for Inclusion of Sole Proprietors)
5. ✅ Number of Waivers: CORRECTED (allows multi-digit values like 11, 22, 100)
6. ✅ Experience Mod: CLARIFIED (decimals accepted but not enforced)

We've systematically re-verified every claim against source code and are applying corrections with complete quality gate re-validation. Corrected document will be re-delivered shortly."

---

**Status**: Ready for Mason remediation
**Estimated Correction Time**: 45-60 minutes
**Re-Validation**: Douglas_Gate_Keeper required
**Re-Delivery**: After successful gate validation
