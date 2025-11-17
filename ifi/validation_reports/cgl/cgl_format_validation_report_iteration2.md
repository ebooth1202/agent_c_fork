# Format Validation Report - CGL (Iteration 2)
**Validator:** Quinn Format Validator  
**Date:** 2024-12-19  
**Document:** cgl_policy_level_coverages_requirements.md  
**Iteration:** 2  
**Status:** FAILED

---

## Validation Summary

- **Numbering Hierarchy:** PASSED ✅
- **Bold Quote Formatting:** FAILED ❌
- **Section Completeness:** PASSED ✅
- **Business Language:** FAILED ❌
- **Complete Option Enumeration:** PASSED ✅
- **Source Code References:** PASSED ✅
- **Evidence Audit Trail:** PASSED ✅
- **Cross-Reference Accuracy:** PASSED ✅
- **Formatting Consistency:** PASSED ✅

---

## Iteration 1 Issues Resolution Status

Mason successfully addressed ALL 4 issues from Iteration 1:

✅ **Section Ordering Violation (HIGH):** RESOLVED - Section 4.0 moved to end, proper structure 1.0 → 2.0 → 3.0 → 4.0

✅ **Source Code Details Format (HIGH):** RESOLVED - All 25 instances corrected with shortened filenames (e.g., `ctl_CGL_Coverages.ascx` not full paths)

✅ **Complete Option Set Descriptive Text (MEDIUM):** RESOLVED - Section 1.62 Medical Expenses options use only " - (Default)" format

✅ **Placeholder Text (LOW):** RESOLVED - Placeholder paragraph removed

---

## NEW Issues Found (Iteration 2)

### 1. Bold Quote Formatting Violation (HIGH)

**Location:** Section 2.12 Application Page Requirements

**Issue:** Dropdown options in the Additional Insured Type list are NOT bold quoted. ALL dropdown options must use **"bold quote"** format per standard.

**Current Format (INCORRECT):**
```markdown
**Dropdown Options - Additional Insured Type:**
- Vendors (21021)
- Designated Person Or Organization (21022)
- Engineers, Architects or Surveyors Not Engaged by Named Insured (21023)
- Owners, Lessees or Contractors (21024)
- Lessor of Leased Equipment (21020)
- Managers or Lessors of Premises (21053)
- Co-Owner of Insured Premises (21018)
- Controlling Interests (926)
- Engineers, Architects or Surveyors (21019)
- Mortgagee, Assignee or Receiver (21054)
- Owner or Other Interests From Whom Land Has Been Leased (21055)
- State or Political Subdivision - Permits Relating to Premises (21016)
- State or Political Subdivisions - Permits (21026)
- Townhouse Associations (21017)
- City of Chicago - Scaffolding (80537)
```

**Required Format (CORRECT):**
```markdown
**Dropdown Options - Additional Insured Type:**
- **"Vendors"** (21021)
- **"Designated Person Or Organization"** (21022)
- **"Engineers, Architects or Surveyors Not Engaged by Named Insured"** (21023)
- **"Owners, Lessees or Contractors"** (21024)
- **"Lessor of Leased Equipment"** (21020)
- **"Managers or Lessors of Premises"** (21053)
- **"Co-Owner of Insured Premises"** (21018)
- **"Controlling Interests"** (926)
- **"Engineers, Architects or Surveyors"** (21019)
- **"Mortgagee, Assignee or Receiver"** (21054)
- **"Owner or Other Interests From Whom Land Has Been Leased"** (21055)
- **"State or Political Subdivision - Permits Relating to Premises"** (21016)
- **"State or Political Subdivisions - Permits"** (21026)
- **"Townhouse Associations"** (21017)
- **"City of Chicago - Scaffolding"** (80537)
```

**Rule Violated:** Format standard requires ALL dropdown options, button text, field labels, and UI messages use **"bold quoted"** format throughout the document.

---

### 2. Business Language Violations - Technical Control IDs (HIGH)

**Issue:** Multiple technical HTML control IDs appear throughout the document in Progressive Field and Position descriptions. These are technical jargon and must be replaced with business-friendly language.

**Violations Found:**

**Section 1.1 (Line ~50):**
- CURRENT: "Field is conditionally visible - row has display:none initially (trProgramTypeRow)"
- REQUIRED: "Field is conditionally visible - the program type field row is hidden by default"

**Section 1.9 (Line ~235):**
- CURRENT: "Checking this box reveals trAddGLBlanketWaiverOfSubroRow with occurrence limit"
- REQUIRED: "Checking this box reveals the blanket waiver of subrogation section"

**Section 1.10 (Line ~265):**
- CURRENT: "Selection controls visibility of entire Deductibles section (divDeductibles)"
- REQUIRED: "Selection controls visibility of the deductibles section"

**Section 1.11 (Line ~295):**
- CURRENT: "**Field Type:** Dropdown (within Deductibles section - divDeductibles)"
- REQUIRED: "**Field Type:** Dropdown (within Deductibles section)"

**Section 1.12 (Line ~330):**
- CURRENT: "**Field Type:** Dropdown (within Deductibles section - divDeductibles)"
- REQUIRED: "**Field Type:** Dropdown (within Deductibles section)"

**Section 1.13 (Line ~365):**
- CURRENT: "**Field Type:** Dropdown (within Deductibles section - divDeductibles)"
- REQUIRED: "**Field Type:** Dropdown (within Deductibles section)"

**Section 2.1 (Line ~405):**
- CURRENT: "Checking this box reveals trAdditionalInsuredsRow containing dropdown"
- REQUIRED: "Checking this box reveals the additional insureds configuration section containing dropdown"

**Section 2.2 (Line ~575):**
- CURRENT: "Checking this box reveals trEmployeeBenefitsLiabilityDataRow1 and trEmployeeBenefitsLiabilityDataRow2"
- REQUIRED: "Checking this box reveals the employee benefits data entry section"

**Section 2.3 (Line ~645):**
- CURRENT: "Checking this box reveals trEPLIInfoRow1 and trEPLIInfoRow2"
- REQUIRED: "Checking this box reveals the EPLI information section"

**Section 2.4 (Line ~715):**
- CURRENT: "Checking this box reveals trCLIInfoRow1 and trCLIInfoRow2"
- REQUIRED: "Checking this box reveals the cyber liability information section"

**Section 2.8 (Line ~1010):**
- CURRENT: "MultiState.General.IsOhioEffective(Quote) determines row visibility (trStopGapCheckboxRow)"
- REQUIRED: "System determines if Ohio is effective and controls the stop gap checkbox visibility"

**Section 2.9 (Line ~1130):**
- CURRENT: "Checking this box reveals trCondoDAndODataRow1, trCondoDAndODataRow2, trCondoDAndODataRow3"
- REQUIRED: "Checking this box reveals the condo directors and officers data entry section"

**Section 2.10 (Line ~1185):**
- CURRENT: "Checking this box reveals trContractorsHomeRepairAndRemodelingInfoRow"
- REQUIRED: "Checking this box reveals the contractors home repair information section"

**Section 2.11 (Line ~1215):**
- CURRENT: "**Position:** General Information section, Policy Level Coverages page (row trGLPlusEnhancementRow)"
- REQUIRED: "**Position:** General Information section, Policy Level Coverages page"

**Section 2.12 (Line ~1235):**
- CURRENT: "**Position:** General Information section, Policy Level Coverages page (row trContractorsGLEnhancementRow)"
- REQUIRED: "**Position:** General Information section, Policy Level Coverages page"

**Section 2.13 (Line ~1255):**
- CURRENT: "**Position:** General Information section, Policy Level Coverages page (row trManufacturersGLEnhancement)"
- REQUIRED: "**Position:** General Information section, Policy Level Coverages page"

**Rule Violated:** Format standard requires business-friendly language throughout. Technical control names (trXxx, divXxx, chkXxx, etc.) are prohibited.

**Pattern to Fix:** Replace ALL technical control IDs with descriptive business terms:
- `trXxxRow` → "the [business name] section"
- `divXxx` → "the [business name] section"
- `(trControlName)` → Remove parenthetical or replace with business description

---

## Recommendation

**STATUS: FAILED** - Mason must address 2 HIGH priority issues before re-validation:

1. **Bold Quote All Dropdown Options** in Section 2.12 (15 options requiring **"quotes"**)
2. **Remove ALL Technical Control IDs** and replace with business language (17+ instances throughout document)

Both issues are HIGH priority format standard violations. Document cannot proceed to delivery until these are corrected.

**Next Steps:**
1. Mason: Fix bold quote formatting for Section 2.12 dropdown options
2. Mason: Replace ALL technical control IDs (trXxx, divXxx) with business language throughout document
3. Mason: Resubmit for Iteration 3 validation
4. Quinn: Perform FULL re-validation

---

**End of Iteration 2 Validation Report**
