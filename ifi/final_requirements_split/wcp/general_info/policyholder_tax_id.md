# Policyholder Tax Identification (Business)

## Field Specifications

- **Field Type:** Progressive disclosure field set - dropdown reveals one of two textboxes
- **Primary Control:** Tax ID Type dropdown (ddTaxIDType)
  - **Label:** "Tax ID Type:" (no asterisk)
  - **Options:** Blank, "FEIN" (Value: 2), "SSN" (Value: 1)
  - **Default Value:** Blank (no selection)
  - **Visibility:** Only visible for Business policyholders (divCommName section)
  
- **Secondary Control 1:** SSN textbox (txtSSNBusiness)
  - **Label:** "SSN:" (no asterisk despite being REQUIRED for WCP)
  - **Max Length:** 11 characters (including hyphens)
  - **Input Mask:** "000-00-0000" (XXX-XX-XXXX format)
  - **Initial State:** Hidden (`style="display: none;"`)
  - **Progressive Disclosure:** Revealed when ddTaxIDType = "SSN" (Value: 1)
  
- **Secondary Control 2:** TIN textbox (txtFEIN)
  - **Label:** "TIN:" (no asterisk despite being REQUIRED for WCP)
  - **Max Length:** 11 characters (including hyphens)
  - **Input Mask:** "00-0000000" (XX-XXXXXXX format)
  - **Initial State:** Hidden (`style="display: none;"`)
  - **Progressive Disclosure:** Revealed when ddTaxIDType = "FEIN" (Value: 2)

- **Page Context:** Application page > Policyholder section (ctlInsured.ascx control, divCommName section)
- **Policyholder Type:** Business policyholders only (not visible for Personal/Individual policyholders)
- **Control Location:** Between Legal Entity dropdown and Business Started Date field

## Complete Option Set

**Tax ID Type Dropdown (ddTaxIDType):**
- **""** (blank - no selection)
- **"FEIN"** (Value ID: 2) - Federal Employer Identification Number
- **"SSN"** (Value ID: 1) - Social Security Number

**Note:** Selection of FEIN or SSN reveals corresponding input field (txtFEIN or txtSSNBusiness).

## User Selections/User Interactions

**Progressive Disclosure Workflow:**

For business policyholders on the WCP Application page, users must provide Tax Identification information using a two-step progressive disclosure pattern:

**Step 1: Tax ID Type Selection**
Users select the type of Tax ID they will provide from the **"Tax ID Type"** dropdown. When users change the dropdown selection, the system immediately reveals the appropriate input field while hiding the other field.

**Step 2: Tax Number Entry**
Once the Tax ID Type is selected, the corresponding field appears:
- When **"FEIN"** is selected: The **"TIN:"** field appears. Users enter the Federal Employer Identification Number in XX-XXXXXXX format (9 digits with hyphen after 2nd digit). The system restricts input to numeric characters and automatically formats with hyphen.
- When **"SSN"** is selected: The **"SSN:"** field appears. Users enter the Social Security Number in XXX-XX-XXXX format (9 digits with hyphens after 3rd and 5th digits). The system restricts input to numeric characters and automatically formats with hyphens.

**For Workers Compensation (WCP) LOB:** Despite the fields having no asterisks in their labels, business policyholders **MUST provide either FEIN or SSN**. The system validates the selected Tax ID field when users attempt to save or proceed. If the field is empty or invalid, the system displays validation errors blocking progression until corrected.

**For Personal/Individual Policyholders:** The Tax ID Type dropdown and progressive disclosure pattern are NOT visible. Personal policyholders see a single **"SSN:"** field (txtSSN) which is OPTIONAL - validation only applies if the user enters a value.

## Data Storage

**Storage Location:** Application database, Policyholder.Name object

**Fields:**
- **TaxTypeId:** Stores Tax ID Type selection
  - "1" = SSN (from txtSSNBusiness)
  - "2" = FEIN (from txtFEIN)
  - NULL = No Tax ID Type selected
  
- **TaxNumber:** Stores the Tax Identification Number (SSN or FEIN)
  - Format: 9 digits (hyphens removed before storage)
  - Storage: String format (e.g., "123456789")
  - Source: txtSSNBusiness.Text OR txtFEIN.Text (depending on TaxTypeId selection)

**Storage Method:** ctlInsured.ascx.vb Save method sets Policyholder.Name.TaxTypeId and Policyholder.Name.TaxNumber properties based on dropdown selection and corresponding textbox value.

**Data Retrieval:** ctlInsured.ascx.vb Populate method loads TaxTypeId and TaxNumber from database, sets ddTaxIDType selection, reveals appropriate field (txtSSNBusiness or txtFEIN), and populates with saved TaxNumber value.

## Conditional Validation

**Validation Status: CONDITIONALLY REQUIRED based on LOB**

**For Workers Compensation (WCP) LOB - Business Policyholders:**

**REQUIRED:** When Quote.LobType = WorkersCompensation AND Policyholder Type = Business (divCommName), validation is ALWAYS bound to the selected Tax ID field (txtSSNBusiness OR txtFEIN), making it **REQUIRED** despite no asterisk in UI label.

**Validation Rules:**
- **Tax Number Required:** When Tax ID Type is selected (FEIN or SSN), the corresponding field MUST contain a valid value
- **Format Validation:** Tax number must be exactly 9 digits (after removing hyphens)
- **Invalid Value Check:** Tax number cannot be "000000000"
- **Pattern Match:** Tax number must match regex `\d{9}$` (9 consecutive digits)

**Validation Binding Logic:**
- **txtSSNBusiness:** Validation bound when `(field is not empty) OR (LOB = WorkersCompensation)`
- **txtFEIN:** Validation bound when `(LOB = WorkersCompensation) OR (field is not empty AND commercial data prefill did not leave TaxNumber empty)`

**For Other LOBs - Business Policyholders:**

**OPTIONAL:** Validation is only bound if user enters a value in the field. If field is left empty, no validation error occurs.

**For Personal/Individual Policyholders (All LOBs):**

**OPTIONAL:** txtSSN field validation is only bound if user enters a value. Field can remain empty without validation error.

**Cross-Field Dependency:**

**Tax ID Type Selection → Field Requirement:**
- When ddTaxIDType is blank: No Tax ID field visible, no validation
- When ddTaxIDType = "FEIN": txtFEIN field revealed and REQUIRED for WCP
- When ddTaxIDType = "SSN": txtSSNBusiness field revealed and REQUIRED for WCP

**Conditional Logic:** The requirement exists at the SERVER-SIDE validation level, not at the UI label level. This creates a "hidden required field" pattern where users may not realize the field is required until validation fails.

## UI Alert Messages

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 1: Invalid SSN

- **Trigger:** txtSSNBusiness contains value that fails format validation
- **Conditions:** SSN is not 9 digits, contains non-numeric characters, or is "000000000"
- **User Action Required:** Correct SSN format to XXX-XX-XXXX with valid 9 digits
- **Type:** Validation error (blocks save/progression)

</div>

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 2: Invalid FEIN

- **Trigger:** txtFEIN contains value that fails format validation
- **Conditions:** FEIN is not 9 digits, contains non-numeric characters, or is "000000000"
- **User Action Required:** Correct FEIN format to XX-XXXXXXX with valid 9 digits
- **Type:** Validation error (blocks save/progression)

</div>

**Note:** For WCP LOB business policyholders, if user attempts to save without providing Tax ID (leaving Tax ID Type blank or selected Tax ID field empty), the system displays the appropriate validation error message.

## Source Code Details

**Primary Location:** ctlInsured.ascx Lines 79-88 (ddTaxIDType dropdown, txtFEIN textbox, txtSSNBusiness textbox definitions within divCommName section)

**Secondary Location:** ctlInsured.ascx.vb Lines 515-538 (conditional validation binding based on LOB type), Lines 586-594 (PolicyholderTaxNumEmptyAfterCommercialDataPrefillFirmographics helper function), Line 610 (txtSSN input mask), Line 611 (txtSSNBusiness input mask), Line 612 (txtFEIN input mask), Line 624 (ddTaxIDType onChange progressive disclosure logic), InsuredValidator.cs Lines 132-138 (routes validation to NameValidator), NameValidator.cs Lines 198-212 (Personal vs Commercial validation logic), VRGeneralValidations.cs Lines 38-40 (Val_IsValidSSN method), Lines 307-312 (isValidSSN test case), Lines 561 and 581 (error message generation), CommonValidations.cs Lines 358-366 (IsValidSSN format validation method)

**External Dependencies:** NA
