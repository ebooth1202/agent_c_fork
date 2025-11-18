# Validation Rules (RUL-XXX)

## Overview

Validation rules define the technical enforcement of business requirements. These rules describe HOW the system validates user input, enforces business policies, and prevents invalid data from being saved.

Each validation rule references the business rule (BR-XXX) it enforces, providing complete traceability from business requirement to technical implementation.

---

## RUL-001: Required Field Validation (Liability/UM/UIM)

**Rule Type:** Validation

**Business Rule:** BR-001: Combined Limit Application

**Trigger:** User attempts to save Coverage Page with blank Liability/UM/UIM dropdown selection

**Validation Logic:** System checks if Liability/UM/UIM dropdown (COV-001) has a selected value. If dropdown is blank (no limit selected), validation error displays and save operation is blocked. User cannot proceed to next page until limit is selected.

**Error Condition:** Dropdown value is blank/null

**User Action Required:** Select a limit from the dropdown ($100K to $1M)

**Alert Message:** *"Missing Liability / UM / UIM Limit"*

**Applied To:**
- COV-001: Liability / UM / UIM Limit (Combined Mode)

**Source Code Reference:** ctl_CAP_Coverages.ascx.vb Lines 712-722 (save validation logic)

---

## RUL-002: UM Cross-Field Validation

**Rule Type:** Cross-Field Validation

**Business Rule:** BR-004: UM Limit Cannot Exceed Liability

**Trigger:** User attempts to save Coverage Page with UM limit greater than Liability limit (separate mode only)

**Validation Logic:** System compares selected UM limit (COV-003) against selected Liability limit (COV-002). If UM limit value is greater than Liability limit value, validation error displays, UM dropdown is highlighted in red, and save operation is blocked.

**Error Condition:** UM limit > Liability limit

**User Action Required:** Reduce UM limit to be equal to or less than Liability limit

**Alert Message:** *"UM limit selected is higher than the Liability limit, it must be equal or less."*

**Applied To:**
- COV-003: UM Limit (Separate Mode)
- COV-002: Liability Limit (Separate Mode)

**Source Code Reference:** ctl_CAP_Coverages.ascx.vb Lines 515-523 (cross-field validation)

---

## RUL-003: UMPD Deductible Required

**Rule Type:** Conditional Required Field Validation

**Business Rule:** BR-011: UMPD Deductible Required When Coverage Selected

**Trigger:** User checks UMPD checkbox (COV-006) but does not select deductible option (COV-007), then attempts to save

**Validation Logic:** System checks if UMPD checkbox (COV-006) is checked. If checked, system validates that UMPD Deductible dropdown (COV-007) has a selected value. If checkbox is checked but dropdown is blank, validation error displays and save is blocked.

**Error Condition:** UMPD checkbox checked AND UMPD Deductible dropdown blank

**User Action Required:** Select deductible option from dropdown ($0 or $300)

**Alert Message:** *"UMPD Deductible selection required when UMPD coverage is selected"*

**Applied To:**
- COV-006: UMPD Coverage (Indiana)
- COV-007: UMPD Deductible Options (Indiana)

**Source Code Reference:** ctl_CAP_Coverages.ascx.vb Lines 580-595 (conditional required field validation)

---

## RUL-007: VIN Number Required

**Rule Type:** Required Field Validation

**Business Rule:** BR-020: VIN Required for All Vehicles

**Trigger:** User attempts to save vehicle on Vehicles Page without entering VIN

**Validation Logic:** System checks if VIN text field (VEH-001) is blank or has value with length not equal to 17 characters. If blank, validation error displays and vehicle save is blocked. If length is incorrect, format validation error displays.

**Error Conditions:**
- VIN field is blank/null
- VIN length ≠ 17 characters

**User Action Required:** Enter valid 17-character alphanumeric VIN

**Alert Messages:**
- *"VIN Number is required"* (when blank)
- *"VIN must be exactly 17 characters"* (when incorrect length)

**Applied To:**
- VEH-001: VIN Number Entry

**Source Code Reference:** ctl_CAP_Vehicle.ascx.vb Lines [TBD] (VIN field validation)

---

## RUL-008: Class Code Validation

**Rule Type:** Integration Validation

**Business Rule:** BR-022: Class Code Essential for Rating

**Trigger:** VIN lookup completes on Application Page but fails to retrieve complete data, resulting in empty class code field

**Validation Logic:** After VIN lookup integration (APP-003) executes, system checks if Class Code field (APP-009) is populated. If Class Code is empty/null, validation error displays. Quote cannot proceed to rating without valid class code.

**Error Condition:** Class Code field (APP-009) is empty after VIN lookup execution

**User Action Required:** Verify VIN accuracy or manually enter vehicle details including class code components

**Alert Message:** *"Invalid class code due to VIN Lookup"*

**Applied To:**
- APP-009: Class Code (Auto-Populated)
- VEH-001: VIN Number Entry (source of VIN for lookup)

**Source Code Reference:** ctl_CAP_App_Vehicle.ascx.vb Lines 390-416 (class code validation logic)

---

## Validation Rule Summary

| Rule ID | Rule Name | Type | Business Rule | Applied To |
|---------|-----------|------|---------------|------------|
| RUL-001 | Required Field Validation (Liability/UM/UIM) | Required Field | BR-001 | COV-001 |
| RUL-002 | UM Cross-Field Validation | Cross-Field | BR-004 | COV-002, COV-003 |
| RUL-003 | UMPD Deductible Required | Conditional Required | BR-011 | COV-006, COV-007 |
| RUL-007 | VIN Number Required | Required Field | BR-020 | VEH-001 |
| RUL-008 | Class Code Validation | Integration Validation | BR-022 | APP-009, VEH-001 |
