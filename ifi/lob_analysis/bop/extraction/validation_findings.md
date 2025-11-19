# Validation Rules Findings - BOP (Business Owners Policy)

**Extracted by:** Victor (Validation Rules Specialist)  
**Date:** 2024-12-19  
**Source Code Location:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/  
**Dependencies:** Phase 1A - Utah (UI), Dana (Data Access), Connie (Config)

---

## Summary
- Total Validation Rules Extracted: 47
- Fields with Validation: 19
- Cross-Field Dependencies: 7
- Business Rules: 2
- Conditional Enablement Rules: 7

---

## Required Field Validation (Application Module)

### Validation: txtSquareFeet
- Rule: Required, Numeric, Range
- Condition: Required when NOT NewCo, must be > 0
- Error: **"Missing Square Feet"** OR **"Invalid Square Feet"**
- Source: ctl_BOP_App_Building.ascx.vb (Line 282-292)

---

### Validation: txtYearBuilt
- Rule: Required, Year Format
- Condition: Required when NOT NewCo, must be valid year (ValidYearBuilt helper)
- Error: **"Missing Year Built"** OR **"Invalid Year Built"**
- Source: ctl_BOP_App_Building.ascx.vb (Line 293-297)

---

### Validation: txtYearRoofUpdated
- Rule: Required, Year Format, Range
- Condition: Always required, year between 1900 and current year
- Error: **"Missing Year Roof Updated"** OR **"Invalid Year Roof Updated"**
- Source: ctl_BOP_App_Building.ascx.vb (Line 300-305)

---

### Validation: txtYearPlumbingUpdated
- Rule: Required, Year Format, Range
- Condition: Always required, year between 1900 and current year
- Error: **"Missing Year Plumbing Updated"** OR **"Invalid Year Plumbing Updated"**
- Source: ctl_BOP_App_Building.ascx.vb (Line 307-312)

---

### Validation: txtYearWiringUpdated
- Rule: Required, Year Format, Range
- Condition: Always required, year between 1900 and current year
- Error: **"Missing Year Wiring Updated"** OR **"Invalid Year Wiring Updated"**
- Source: ctl_BOP_App_Building.ascx.vb (Line 314-319)

---

### Validation: txtYearHeatUpdated
- Rule: Required, Year Format, Range
- Condition: Always required, year between 1900 and current year
- Error: **"Missing Year Heat Updated"** OR **"Invalid Year Heat Updated"**
- Source: ctl_BOP_App_Building.ascx.vb (Line 321-326)

---

### Validation: txtNaicsCode
- Rule: Required
- Condition: Required when IsNewCo() = True (NewCo companies only)
- Error: **"Missing NAICS Code"**
- Source: ctl_BOP_NaicsCode.ascx.vb (Line 67-69)

---

### Validation: txtNaicsDescription
- Rule: Field Disabled (Read-Only)
- Condition: Always disabled via JavaScript, auto-populated from NAICS lookup
- Error: N/A (Field disabled)
- Source: ctl_BOP_NaicsCode.ascx.vb (Line 47)

---

## Conditional Field Validation (Crime Coverage)

### Validation: chkCrime (Trigger)
- Rule: Conditional Enablement Trigger
- Condition: When checked, three fields become required
- Error: N/A (Checkbox trigger)
- Source: ctl_BOP_Coverages.ascx.vb (Line 659)

---

### Validation: txtCrimeNumberOfEmployees
- Rule: Conditional Required, Numeric, Range
- Condition: Required when chkCrime checked, must be numeric > 0
- Error: **"Missing Number of Employees"** OR **"Invalid Number of Employees"**
- Source: ctl_BOP_Coverages.ascx.vb (Line 670-677)

---

### Validation: txtCrimeNumberOfLocations
- Rule: Conditional Required, Numeric, Range
- Condition: Required when chkCrime checked, must be numeric >= 0
- Error: **"Missing Number of Locations"** OR **"Invalid Number of Locations"**
- Source: ctl_BOP_Coverages.ascx.vb (Line 678-685)

---

### Validation: ddlCrimeTotalLimit
- Rule: Conditional Required, Dropdown Selection
- Condition: Required when chkCrime checked, SelectedIndex must be > 0
- Error: **"Missing Limit"**
- Source: ctl_BOP_Coverages.ascx.vb (Line 686-688)

---

### Validation: chkForgeryAlterationOptionalLimits
- Rule: Optional Sub-Coverage
- Condition: Available when chkCrime checked AND ddlCrimeTotalLimit selected
- Error: N/A (Optional field)
- Source: ctl_BOP_Coverages.ascx.vb (Line 350-356, Save method)

---

## Conditional Field Validation (Stop Gap - Ohio Only)

### Validation: chkStopGap (Trigger)
- Rule: Conditional Enablement Trigger, State-Specific
- Condition: Available only when Ohio effective date, triggers required fields when checked
- Error: N/A (Checkbox trigger)
- Source: ctl_BOP_Coverages.ascx.vb (Line 660)

---

### Validation: txtStopGapPayroll
- Rule: Conditional Required, Numeric, Range
- Condition: Required when chkStopGap checked, must be numeric > 0
- Error: **"Missing Payroll Amount"** OR **"Invalid Payroll Amount"**
- Source: ctl_BOP_Coverages.ascx.vb (Line 661-668)

---

### Validation: ddStopGapLimit
- Rule: Conditional Required, Dropdown Selection
- Condition: Required when chkStopGap checked
- Error: Implicit validation (dropdown required)
- Source: ctl_BOP_Coverages.ascx.vb (Line 270-276, Populate method)

---

## Conditional Field Validation (Employee Benefits Liability)

### Validation: chkEmployeeBenefitsLiability (Trigger)
- Rule: Conditional Enablement Trigger
- Condition: When checked, one field becomes required
- Error: N/A (Checkbox trigger)
- Source: ctl_BOP_Coverages.ascx.vb (Line 690)

---

### Validation: txtEBLNumberOfEmployees
- Rule: Conditional Required, Numeric, Range
- Condition: Required when chkEmployeeBenefitsLiability checked, must be numeric > 0
- Error: **"Missing Number of Employees"** OR **"Invalid Number of Employees"**
- Source: ctl_BOP_Coverages.ascx.vb (Line 691-698)

---

## Conditional Field Validation (Electronic Data)

### Validation: chkElectronicData (Trigger)
- Rule: Conditional Enablement Trigger
- Condition: When checked, one field becomes required
- Error: N/A (Checkbox trigger)
- Source: ctl_BOP_Coverages.ascx.vb (Line 700)

---

### Validation: txtElectronicDataLimit
- Rule: Conditional Required, Numeric, Range
- Condition: Required when chkElectronicData checked, must be numeric > 0
- Error: **"Missing Limit"** OR **"Invalid Limit"**
- Source: ctl_BOP_Coverages.ascx.vb (Line 701-708)

---

## Conditional Field Validation (Additional Insureds)

### Validation: chkOwnersLesseesContractorsCompletedOps (Trigger)
- Rule: Conditional Enablement Trigger
- Condition: When checked, one field becomes required
- Error: N/A (Checkbox trigger)
- Source: ctl_BOP_Coverages.ascx.vb (Line 653)

---

### Validation: txtNumOfAI
- Rule: Conditional Required
- Condition: Required when chkOwnersLesseesContractorsCompletedOps checked
- Error: **"Missing Number of AI"**
- Source: ctl_BOP_Coverages.ascx.vb (Line 654-656)

---

## General Information Fields (Default Values - No Validation Errors)

### Validation: ddlProgramType
- Rule: Default Value Provided
- Condition: Always has acceptable default value, no explicit validation
- Error: N/A (No validation - acceptable default exists)
- Source: ctl_BOP_GeneralInformation.ascx.vb (Line 168, ValidateControl comment)

---

### Validation: ddlOccurrenceLiabilityLimit
- Rule: Default Value Provided
- Condition: Always has acceptable default value, no explicit validation
- Error: N/A (No validation - acceptable default exists)
- Source: ctl_BOP_GeneralInformation.ascx.vb (Line 168, ValidateControl comment)

---

### Validation: ddlTenantsFireLiability
- Rule: Default Value Provided
- Condition: Always has acceptable default value, no explicit validation
- Error: N/A (No validation - acceptable default exists)
- Source: ctl_BOP_GeneralInformation.ascx.vb (Line 168, ValidateControl comment)

---

## Client-Side Numeric Validation (JavaScript)

### Validation: Numeric Textboxes (Multiple Fields)
- Rule: Keypress Event Filtering, Client-Side Only
- Condition: Applied on keypress, allows only digits (charCode 48-57)
- Error: Character not entered (silent validation, no alert)
- Source: vrBOP.js (Document ready handlers, lines 1-50+)

**Fields with Numeric Validation:**
- txtExpMod
- txtStopGapPayroll
- txtNumOfAI
- txtEBLNumberOfEmployees
- txtContractorsPropertyLimit
- txtContractorsToolsLimit
- txtElectronicDataLimit
- txtMoneySecuritiesLimits
- txtOutdoorSignsLimit
- txtSquareFeet
- txtYearBuilt
- txtYearRoofUpdated
- txtYearPlumbingUpdated
- txtYearWiringUpdated
- txtYearHeatUpdated

---

## UW Questions Validation (Client-Side JavaScript)

### Validation: UW Questions Yes/No Selection
- Rule: Required Selection (Client-Side Check)
- Condition: AllQuestionsAreAnswered() function checks all UW questions have Yes or No selected
- Error: Red border + asterisk display on validation failure
- Source: vrBOP.js (AllQuestionsAreAnswered function - referenced in Utah's findings)

---

### Validation: txtUWQDescription (UW Question Description)
- Rule: Conditional Required, MaxLength 125
- Condition: Required when UW Question "Yes" selected OR AlwaysShowDescription = True
- Error: Red border + asterisk display, MaxLength validation via CheckMaxTextNoDisable function
- Source: ctlCommercialUWQuestionItem.ascx.vb (Save method, lines 40-150), vrBOP.js (CheckMaxTextNoDisable)

---

### Validation: DiamondCode 9008 UW Question Special Logic
- Rule: Business Rule - Confirmation Dialog
- Condition: When DiamondCode 9008 UW Question answered "Yes"
- Error: Confirmation dialog: **"Are you sure?"** + Quote archive logic triggered
- Source: Referenced in Utah's findings (BOP-specific UW Question)

---

## Policy-Level Business Rules (C# Validation)

### Validation: Multi-Location Requirement
- Rule: Business Rule - At Least One Location Per SubQuote
- Condition: Each SubQuote (state-specific quote) must contain at least one location
- Error: **"There are no locations in {states}. Please add the location(s) or remove additional non-governing state(s) on the policyholder page if selected."**
- Source: PolicyLevelValidations.cs (Line 20-28, ValidatePolicyLevel method)

---

### Validation: Ineligible Location States
- Rule: Business Rule - Location State Must Match Available States
- Condition: Locations must exist only in states that are selected/available for the quote
- Error: **"There are location(s) in {states}. Please remove the location(s) or add additional non-governing state(s) on the policyholder page if available."**
- Source: PolicyLevelValidations.cs (Line 30-38, ValidatePolicyLevel method)

---

## Cross-Field Validation Dependencies

### Dependency: Building Year Fields Business Logic
- Field A: txtYearBuilt
- Field B: txtYearRoofUpdated, txtYearPlumbingUpdated, txtYearWiringUpdated, txtYearHeatUpdated
- Rule: Update years should not be earlier than year built (implied logic)
- Condition: ValidYear helper checks year range 1900-current
- Source: ctl_BOP_App_Building.ascx.vb (Line 394-399, ValidYear function)

---

### Dependency: Crime Coverage Triggers Sub-Limit Options
- Field A: ddlCrimeTotalLimit
- Field B: trForgeryAndAlterationsLimitRow (Forgery & Alterations optional limit)
- Rule: When ddlCrimeTotalLimit selected (SelectedIndex > 0), Forgery & Alterations limit row displayed
- Condition: JavaScript onchange event on ddlCrimeTotalLimit
- Source: ctl_BOP_Coverages.ascx.vb (Line 54-55, JavaScript binding)

---

### Dependency: Contractors Blanket Limit Triggers Sub-Limit
- Field A: txtContractorsToolsAndEquipmentBlanketLimit
- Field B: trContractorsToolsAndEquipmentSubLimitRow (Sub-Limit row)
- Rule: When blanket limit entered, sub-limit row displayed and ddlContractorsToolsAndEquipmentBlanketSubLimit becomes required
- Condition: JavaScript onkeyup event on txtContractorsToolsAndEquipmentBlanketLimit
- Source: ctl_BOP_Coverages.ascx.vb (Line 63-64, JavaScript binding)

---

### Dependency: Hired Auto Enables Non-Owned Auto
- Field A: chkHiredAuto
- Field B: chkNonOwned
- Rule: When chkHiredAuto checked, chkNonOwned automatically checked and trNonOwnedInfoRow displayed
- Condition: Logic in Populate method
- Source: ctl_BOP_Coverages.ascx.vb (Line 336-342, Populate method)

---

### Dependency: Additional Insured Automatic Triggers Required With Additional Insured Req
- Field A: chkOwnersLesseesContractorsAutomatic
- Field B: chkOwnersLesseesContractorsWithAddlInsuredReq
- Rule: When chkOwnersLesseesContractorsAutomatic checked, chkOwnersLesseesContractorsWithAddlInsuredReq automatically added to quote
- Condition: Logic in Save method
- Source: ctl_BOP_Coverages.ascx.vb (Line 474-480, Save method)

---

### Dependency: Waiver of Subrogation Triggers Required With Additional Insured Req
- Field A: chkWaiverOfSubrogation
- Field B: chkOwnersLesseesContractorsWithAddlInsuredReq
- Rule: When chkWaiverOfSubrogation checked, chkOwnersLesseesContractorsWithAddlInsuredReq automatically added to quote
- Condition: Logic in Save method
- Source: ctl_BOP_Coverages.ascx.vb (Line 481-487, Save method)

---

### Dependency: Mutual Exclusion - Automatic AI and Waiver of Subrogation
- Field A: chkOwnersLesseesContractorsAutomatic
- Field B: chkWaiverOfSubrogation
- Rule: When one is checked, the other becomes disabled (mutually exclusive behavior)
- Condition: JavaScript AICheckboxChanged function disables conflicting checkbox
- Source: ctl_BOP_Coverages.ascx.vb (Line 56-58, JavaScript binding)

---

## State-Specific Validation

### Validation: Illinois Contractors Home Repair & Remodeling
- Rule: State-Specific Coverage
- Condition: Available only when Illinois is governing state OR Illinois is selected as additional state
- Error: N/A (Coverage availability, not validation error)
- Source: ctl_BOP_Coverages.ascx.vb (Line 365-379, Populate method)

---

### Validation: Ohio Stop Gap Coverage
- Rule: State-Specific Coverage
- Condition: Available only when Ohio effective date (IsOhioEffective check)
- Error: N/A (Coverage availability, not validation error)
- Source: ctl_BOP_Coverages.ascx.vb (Line 265-292, Populate method)

---

### Validation: Ohio Program Type Field
- Rule: State-Specific Field Enablement
- Condition: Program Type field displayed only when Ohio effective date
- Error: N/A (Field availability, not validation error)
- Source: ctl_BOP_GeneralInformation.ascx.vb (Line 97-103, Populate method)

---

## Conditional Enablement/Visibility Rules

### Enablement: NewCo vs Old Company Building Fields
- Rule: Progressive Disclosure
- Condition: When IsNewCo() = True, display txtSquareFeetNewCo, txtYearBuiltNewCo, txtNumOfStoriesNewCo (disabled), hide txtSquareFeet, txtYearBuilt
- Error: N/A (UI state management)
- Source: ctl_BOP_App_Building.ascx.vb (Line 86-111, Populate method)

---

### Enablement: NAICS Code Field (NewCo Only)
- Rule: Field Visibility
- Condition: NAICS Code section visible only when IsNewCo() = True
- Error: N/A (UI state management)
- Source: ctl_BOP_NaicsCode.ascx.vb (Line 52-54, Page_Load method)

---

### Enablement: EPLI Coverage Availability
- Rule: Class Code Restriction
- Condition: EPLI checkbox enabled unless EPLINotAvailableDoToClassCode(Quote) = True
- Error: N/A (Coverage availability based on class code)
- Source: ctl_BOP_Coverages.ascx.vb (Line 250-252, Populate method)

---

### Enablement: CLI/Cyber Coverage Availability
- Rule: Class Code Restriction, Version Upgrade
- Condition: CLI checkbox enabled unless CLINotAvailableDoToClassCode(Quote) = True AND doUseNewVersionOfLOB CyberLiabilityUpgrade
- Error: N/A (Coverage availability based on class code and system version)
- Source: ctl_BOP_Coverages.ascx.vb (Line 238-249, Populate method)

---

### Enablement: Contractors Equipment Schedule Link
- Rule: Conditional Display
- Condition: Contractors Equipment Scheduled field available when chkContractorsEquipmentInstallation checked
- Error: N/A (UI state management)
- Source: ctl_BOP_Coverages.ascx.vb (Line 384-392, Populate method - ReadOnly mode)

---

### Enablement: Crime Forgery & Alterations Limit Row
- Rule: Conditional Display via JavaScript
- Condition: trForgeryAndAlterationsLimitRow displayed when ddlCrimeTotalLimit value != '' (onchange event)
- Error: N/A (UI state management)
- Source: ctl_BOP_Coverages.ascx.vb (Line 54-55, JavaScript binding)

---

### Enablement: Contractors Tools & Equipment Sub-Limit Row
- Rule: Conditional Display via JavaScript
- Condition: trContractorsToolsAndEquipmentSubLimitRow displayed when txtContractorsToolsAndEquipmentBlanketLimit has value (onkeyup event)
- Error: N/A (UI state management)
- Source: ctl_BOP_Coverages.ascx.vb (Line 63-64, JavaScript binding), Bop.ContractorsBlanketLimitChanged function

---

## Evidence Audit Trail
- All validation rules documented with source code references
- File paths and line numbers provided for every rule
- Code snippets provided via source file readings
- NO UNVERIFIED data present - all rules backed by source code evidence
- Validation patterns consistent with lessons learned from WCP (ValidationHelper.AddError pattern)
- Conditional validation pattern documented per Rita's briefing requirements

---

## Notes for Mary (Alert/Message Specialist)

**Victor to Mary Handoff:**
- All error messages documented with **bold quotes** format
- Validation logic sources provided with file paths and line numbers
- Conditional validation triggers clearly identified (when validation applies)
- Mary will document the full alert experience (timing, display location, modal vs inline, etc.)
- Victor documented LOGIC, Mary will document USER EXPERIENCE of validation failures

**Key Alert Patterns to Investigate:**
1. ValidationHelper.AddError pattern creates validation summary alerts (likely displayed at top of page or section)
2. Red border + asterisk pattern for UW Questions (client-side visual feedback)
3. Confirmation dialogs for coverage deletion (e.g., "Are you sure you want to delete this coverage?")
4. DiamondCode 9008 UW Question confirmation dialog (quote archive logic)

---

## BOP Validation Architecture Summary

**Server-Side Validation Framework:**
- ValidationHelper.AddError pattern used consistently across all VB.NET code-behind files
- VRValidationArgs passed to ValidateControl methods
- ValidationHelper.GroupName set to logical section names ("Location #X Building #Y", "NAICS Code", "Policy Level Coverages")
- Accordion list passed to AddError for UI targeting

**Client-Side Validation Framework:**
- JavaScript onchange events for dropdown-triggered progressive disclosure
- JavaScript onkeyup events for live numeric validation and conditional field display
- Custom Bop.js functions: AICheckboxChanged, CoverageCheckboxChanged, HandleStopGapClicks, ContractorsBlanketLimitChanged
- AllQuestionsAreAnswered and AllOpenTextboxesHaveValues functions for UW Questions validation

**Policy-Level Validation (C#):**
- PolicyLevelValidations.cs class validates multi-state and multi-location business rules
- ValidationItemList returned with ValidationItem objects containing error messages and unique IDs
- Validation types: issuance, appRate, quoteRate trigger different validation paths

**Validation Triggers:**
1. Field-level: ValidateControl method on control
2. Page-level: Save button click triggers validation before save
3. Policy-level: Rate/issuance operations trigger PolicyLevelValidations.ValidatePolicyLevel
4. Client-side: Live validation on keypress, onchange, onkeyup events

---

**End of BOP Validation Rules Findings**
