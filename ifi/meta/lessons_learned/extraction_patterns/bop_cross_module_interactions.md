# Lesson Learned: BOP Cross-Module Interaction Pattern - Coverage Triggers Application Requirements

**Date Identified:** 2025-11-19  
**Identified By:** Rita (Extraction Coordinator) during BOP Phase 1  
**Documented By:** Doug (Main Orchestrator)  
**LOB Context:** BOP (Business Owners Policy)  
**Pattern Type:** Cross-Module Integration / Business Rules / Conditional Requirements

---

## Pattern Overview

BOP exhibits **cross-module interaction patterns** where selections on the Coverage page trigger required data collection on the Application page. This represents a complex dependency between Quote module (Coverage selections) and Application module (Detail collection).

**Key Pattern:** Coverage Selection → Application Page Requirements

**Example:** User selects **"Additional Insured"** endorsement on Coverage page → Application page MUST collect Additional Interest details (name, address, type, etc.)

**Key Learning:** Coverage and Application pages are not independent. Coverage selections create Application page requirements that must be documented as cross-module interactions.

---

## BOP Cross-Module Interaction Examples

### Additional Insured → Additional Interest Details

**Coverage Page (Quote Module):**
- User checks **"Additional Insured"** endorsement
- User selects Additional Insured sub-options:
  - **"Owners, Lessees, or Contractors"**
  - **"Managers or Lessors of Premises"**
  - **"Lessor of Leased Equipment"**
  - **"Mortgagee, Assignee, or Receiver"**
  - etc. (10+ sub-options)

**Application Page (Application Module):**
- **Additional Interest List** section becomes REQUIRED
- For EACH Additional Insured selection, user must provide:
  - Name (required)
  - Address (required)
  - Interest Type (required - must match Coverage selection)
  - Description (optional)

**Business Rule:**
```vb
' Code-behind validation
If CoverageSelected("AdditionalInsured") Then
    If SubQuote.AdditionalInterests.Count = 0 Then
        AddError("At least one Additional Interest is required when Additional Insured coverage is selected")
    End If
    
    ' Verify interest types match coverage selections
    For Each interest As AdditionalInterest In SubQuote.AdditionalInterests
        If Not AdditionalInsuredOptions.Contains(interest.InterestType) Then
            AddError($"Additional Interest type '{interest.InterestType}' does not match selected Additional Insured options")
        End If
    Next
End If
```

**Cross-Module Dependency:**
- Coverage selection TRIGGERS Application requirement
- Application data MUST MATCH Coverage selections (interest types)
- Validation spans both modules (Coverage checks for selection, Application checks for data)

---

### Named Insured → Policyholder Details

**Coverage Page (Quote Module):**
- BOP quote created (no explicit checkbox for Named Insured - always required)

**Application Page (Application Module):**
- **Policyholder** section becomes REQUIRED
- User must provide:
  - Legal Entity (required)
  - Name (required)
  - Address (required)
  - Tax ID Type (required for business entities)
  - Tax ID (SSN or FEIN - required for business entities)
  - Contact information (required)

**Business Rule:**
```vb
' Policyholder is ALWAYS required for BOP
If SubQuote.Policyholder Is Nothing Then
    AddError("Policyholder information is required")
End If
```

**Cross-Module Dependency:**
- Coverage page doesn't have explicit "Named Insured" selection
- Application page Policyholder is IMPLICITLY required by BOP LOB existence
- Not a conditional requirement (always required), but still a cross-module dependency

---

### Location Coverages → Location Details

**Coverage Page (Quote Module):**
- User selects location-level coverages:
  - **"Equipment Breakdown"** (per location)
  - **"Money/Securities ON Premises"** (per location)
  - **"Money/Securities OFF Premises"** (per location)
  - **"Outdoor Signs"** (per location)
  - **"Wind/Hail Deductible"** (per location)

**Application Page (Application Module):**
- **Location List** section becomes REQUIRED
- For EACH location, user must provide:
  - Location Number (auto-generated)
  - Address (required)
  - Class Code (required)
  - Building List (required - at least 1 building per location)
  - Location-level coverage selections (match Coverage page)

**Business Rule:**
```vb
' At least 1 location required for BOP
If SubQuote.Locations.Count = 0 Then
    AddError("At least one location is required for BOP")
End If

' Validate location-level coverage selections match
For Each location As Location In SubQuote.Locations
    ' Verify location covers selections made on Coverage page
    If CoverageSelected("EquipmentBreakdown") Then
        ' User can opt-in per location, but must make selection
        ' (Validation depends on Coverage page selection)
    End If
Next
```

**Cross-Module Dependency:**
- Coverage page location-level selections create Application page location requirements
- Application page location details must support Coverage page selections
- Per-location granularity (Coverage selections can differ by location)

---

## Differences from Single-Module Requirements

### Single-Module Requirement (No Cross-Module Dependency)

**Example:** Waiver of Subrogation → Number of Waivers

**Coverage Page:**
- User checks **"Waiver of Subrogation"** endorsement
- Progressive disclosure: **"Number of Waivers"** field appears
- User enters number (required when checkbox checked)

**Application Page:**
- Named Individual List for Waivers (provides names for each waiver)

**Key Difference:**
- Requirement is CONTAINED within Coverage page (Number of Waivers field)
- Application page collects additional detail (names) but basic requirement is satisfied on Coverage page
- No validation spanning modules (Coverage page validates number, Application page validates names)

### Cross-Module Requirement (BOP Pattern)

**Example:** Additional Insured → Additional Interest Details

**Coverage Page:**
- User checks **"Additional Insured"** endorsement
- User selects sub-options (Owners/Lessees, Managers, etc.)
- NO detail collection on Coverage page (just selection)

**Application Page:**
- Additional Interest List (collects name, address, type)
- **REQUIRED** because of Coverage page selection

**Key Difference:**
- Requirement SPANS modules (Coverage page selection creates Application page requirement)
- Coverage page validation incomplete without Application page data
- Validation must coordinate across modules (Coverage checks for selection, Application checks for data)

---

## Extraction Implications

### For Cody (Code-Behind Specialist)

**Single-Module Progressive Disclosure:**
- Document: Checkbox reveals field on same page
- Example: "Checkbox **'Waiver of Subrogation'** reveals field **'Number of Waivers'** on Coverage page"

**Cross-Module Interaction:**
- Document: Coverage selection triggers Application page requirement
- Document: Validation coordination (Coverage + Application)
- Example: "Coverage selection **'Additional Insured'** REQUIRES Additional Interest details on Application page. Validation spans both modules: Coverage validates selection, Application validates data presence and type matching."

**Key Documentation Elements:**
- Trigger: Coverage page selection
- Consequence: Application page requirement
- Validation coordination: How both modules validate together
- Data matching: Application data must match Coverage selections (interest types, location selections)

### For Iris (Cross-Module Interaction Specialist)

**Primary Responsibility:**
- Identify and document ALL cross-module interactions
- Distinguish single-module progressive disclosure from cross-module requirements
- Document validation coordination between modules

**BOP Cross-Module Interactions to Document:**
1. Additional Insured (Coverage) → Additional Interest List (Application)
2. Location-level coverages (Coverage) → Location List (Application)
3. Named Insured (implicit - BOP existence) → Policyholder (Application)
4. Class Code selection (Coverage/Application shared) → NAICS lookup (Helper coordination)

**Documentation Template:**
```
CROSS-MODULE INTERACTION: Additional Insured → Additional Interest Details

TRIGGER: Coverage Page - Additional Insured endorsement selected
CONSEQUENCE: Application Page - Additional Interest List REQUIRED

VALIDATION COORDINATION:
- Coverage Page: Validates Additional Insured sub-options selected
- Application Page: Validates Additional Interest entries exist
- Cross-Module: Validates Additional Interest types match Additional Insured sub-options

DATA MATCHING:
- Interest Type (Application) MUST match Additional Insured sub-option (Coverage)
- Example: If "Owners, Lessees, or Contractors" selected, Interest Type must be "Owners_Lessees_Contractors"
```

### For Victor (Validation Specialist)

**Single-Module Validation:**
```
FIELD: Number of Waivers
VALIDATION: Required when Waiver of Subrogation checkbox is checked
ERROR MESSAGE: "Number of Waivers is required when Waiver of Subrogation is selected"
```

**Cross-Module Validation:**
```
FIELD: Additional Interest List (Application Page)
VALIDATION: Required when Additional Insured endorsement is selected on Coverage page
ERROR MESSAGE: "At least one Additional Interest is required when Additional Insured coverage is selected"

CROSS-MODULE VALIDATION: Interest Type Matching
VALIDATION: Additional Interest types (Application) must match Additional Insured sub-options (Coverage)
ERROR MESSAGE: "Additional Interest type '[Type]' does not match selected Additional Insured options"
```

**Key Difference:**
- Single-module validation references fields on same page
- Cross-module validation references fields across different pages/modules
- Cross-module validation requires coordination (Coverage selection state must be accessible from Application validation)

---

## Code Implementation Pattern

### Coverage Page - Store Selection

```vb
' ctl_BOP_Coverages.ascx.vb
Public Function Save() As Boolean
    ' Save Additional Insured selection
    SubQuote.AdditionalInsuredSelected = chkAdditionalInsured.Checked
    
    ' Save Additional Insured sub-options
    SubQuote.AdditionalInsuredOptions = GetSelectedSubOptions()
    
    Return True
End Function
```

### Application Page - Validate Based on Coverage Selection

```vb
' ctl_BOP_Application.ascx.vb
Public Function ValidateControl() As Boolean
    Dim isValid As Boolean = True
    
    ' Check if Additional Insured was selected on Coverage page
    If SubQuote.AdditionalInsuredSelected Then
        ' Require Additional Interest List
        If SubQuote.AdditionalInterests.Count = 0 Then
            ValidationHelper.AddError(
                "Application Section",
                "At least one Additional Interest is required when Additional Insured coverage is selected",
                "AdditionalInterestAccordion"
            )
            isValid = False
        End If
        
        ' Validate interest types match coverage sub-options
        For Each interest As AdditionalInterest In SubQuote.AdditionalInterests
            If Not SubQuote.AdditionalInsuredOptions.Contains(interest.InterestType) Then
                ValidationHelper.AddError(
                    "Application Section",
                    $"Additional Interest type '{interest.InterestType}' does not match selected Additional Insured options",
                    "AdditionalInterestAccordion"
                )
                isValid = False
            End If
        Next
    End If
    
    Return isValid
End Function
```

**Key Pattern:**
- Coverage page STORES selection state in SubQuote object
- Application page READS selection state from SubQuote object
- Application page validation is CONDITIONAL based on Coverage page selections

---

## Similar Patterns in Other LOBs

### WCP Cross-Module Interactions

**Waiver of Subrogation (Coverage) → Named Individuals (Application):**
- Coverage page: User selects Waiver of Subrogation, enters number
- Application page: User provides name/title for each waiver

**Exclusions (Coverage) → Named Individuals (Application):**
- Coverage page: User selects Exclusion type (Amish, Sole Proprietors, etc.)
- Application page: User provides name for each excluded individual

### CAP Cross-Module Interactions

**Vehicle Selection (Coverage) → Vehicle Details (Application):**
- Coverage page: User selects number of vehicles, coverage types
- Application page: User provides vehicle details (VIN, year, make, model) for each vehicle

**Driver Assignment (Coverage/Application Hybrid):**
- Coverage page: Driver coverage selections
- Application page: Driver details, vehicle assignments

### Expected in Other LOBs

**CPP (Commercial Package Policy):**
- Location-level coverages (Coverage) → Location/Building details (Application)
- Additional Insured (Coverage) → Additional Interest details (Application)
- Similar to BOP

**GL (General Liability):**
- Additional Insured (Coverage) → Additional Interest details (Application)
- Location-level coverages (Coverage) → Location details (Application)

---

## Application to Future LOBs

### Identifying Cross-Module Interactions

**Code Clues:**
```vb
' Application page checks Coverage page selections
If SubQuote.[CoverageSelection] Then
    ' Require Application data
End If
```

**Validation Clues:**
- Error message references coverage from different page
- Example: "required when [Coverage] is selected" (error displayed on Application page)

**Data Structure Clues:**
- SubQuote object stores both Coverage selections AND Application details
- Coverage selections stored as boolean/list properties
- Application page validation reads Coverage selection properties

### Documentation Requirements

**Iris Must Document:**
- [ ] ALL cross-module interactions identified
- [ ] Trigger (Coverage page selection)
- [ ] Consequence (Application page requirement)
- [ ] Validation coordination (how modules validate together)
- [ ] Data matching rules (if applicable)

**Cody Must Document:**
- [ ] Coverage page selection storage (SubQuote properties)
- [ ] Application page selection reading (validation logic)
- [ ] Cross-module validation methods

**Victor Must Document:**
- [ ] Cross-module validation rules
- [ ] Conditional Application requirements based on Coverage selections
- [ ] Data matching validation (if applicable)

---

## Success Criteria

**For future LOB extractions with cross-module interactions:**

✅ **Interactions Identified:**
- [ ] All Coverage → Application triggers documented
- [ ] Validation coordination documented

✅ **Cody Documentation:**
- [ ] Coverage selection storage documented
- [ ] Application validation reading Coverage selections documented

✅ **Iris Documentation:**
- [ ] Cross-module interaction summary created
- [ ] All interactions listed with trigger/consequence

✅ **Victor Documentation:**
- [ ] Cross-module validation rules documented
- [ ] Conditional Application requirements documented

✅ **Mason Consolidation:**
- [ ] Cross-module interactions integrated into requirements document
- [ ] Coverage fields reference Application requirements
- [ ] Application fields reference Coverage triggers

---

## Red Flags: Cross-Module Interaction Missed

**Symptoms:**
- Cody documents progressive disclosure on same page but misses cross-module triggers
- Victor documents Application validation as "always required" without noting Coverage trigger
- Iris doesn't identify any cross-module interactions (unlikely for commercial LOBs)
- Requirements document shows Application requirements without linking to Coverage triggers

**Prevention:**
- When Application validation checks SubQuote properties set on Coverage page, document as cross-module
- When error message says "required when [Coverage] is selected," document cross-module trigger
- Iris explicitly searches for SubQuote property reads in Application validation
- Cross-reference Coverage selections with Application requirements

---

## BOP Cross-Module Interactions Summary

**Pattern:** Coverage Page Selections → Application Page Requirements

**Key Interactions:**
1. **Additional Insured → Additional Interest List** (interest types must match sub-options)
2. **Location-level Coverages → Location List** (per-location selections)
3. **BOP Quote Existence → Policyholder Details** (implicit requirement)

**Validation Coordination:**
- Coverage page: Validates selections made
- Application page: Validates data provided for Coverage selections
- Cross-module: Validates data matching (interest types, location selections)

**Code Pattern:**
- Coverage page stores selections in SubQuote properties
- Application page reads SubQuote properties for conditional validation
- Validation methods check both Coverage state and Application data

---

**Pattern Status:** DOCUMENTED - Ready for application to future LOB cycles  
**Priority:** HIGH - Cross-module interactions common in commercial LOBs  
**Complexity:** ADVANCED - Requires understanding of module coordination and validation spanning pages  
**Estimated Impact:** Prevents incomplete documentation of Coverage-Application dependencies

---

**Identified By:** Rita (Extraction Coordinator)  
**Documented By:** Doug (Main Orchestrator)  
**Date:** 2025-11-19  
**Source LOB:** BOP (Business Owners Policy)  
**Applied To:** Future LOB cycles with Coverage-Application dependencies (CPP expected, GL expected, other commercial LOBs)
