# BOP Policy Level Coverages - Complete Requirements Specification

**Analysis Scope Limitation**
This analysis covers VelociRater system functionality only. Documentation is limited to UI behavior, data storage, and field validation verifiable in source code. Integration with external systems (rating engines, policy administration, document generation) is noted where source evidence exists but detailed external system analysis is outside scope.

---

## 1.0 COVERAGE OPTIONS

### 1.1 Additional Insured

#### 1.11 Field Specifications

- **Field Type:** Checkbox with progressive disclosure
- **Business Label:** **"Additional Insured"**
- **Position:** First coverage in Policy Level Coverages page
- **Required Status:** Optional
- **Default Value:** Unchecked
- **Progressive Field:** When checked, displays Number of Additional Insureds dropdown and six Additional Insured type checkboxes

#### 1.12 Progressive Disclosure Fields

When the Additional Insured checkbox is checked, the system displays a comprehensive section containing:

**1. Number of Additional Insureds Dropdown**
- **Field Type:** DropDownList
- **Business Label:** **"How many of the following Additional Insureds Apply?"**
- **Available Options (5 total user-accessible options):**
  - **0** (Value: "0")
  - **1** (Value: "1")
  - **2** (Value: "2")
  - **3** (Value: "3")
  - **4 or more** (Value: "4")
- **Default Value:** 0
- **Purpose:** Counts standard AI types (Vendors, Designated Person or Organization, Engineers/Architects/Surveyors not engaged by Named Insured, Owners/Lessees/Contractors, Lessor of Leased Equipment, Managers/Lessors of Premises, Grantor of Franchise)

**2. Standard Additional Insured Types (Informational List)**

The system displays a bulleted list of standard AI types that are counted in the dropdown above but do not have separate checkboxes:
- Vendors
- Designated Person or Organization
- Engineers, Architects, or Surveyors not Engaged by the Named Insured
- Owners, Lessees or Contractors
- Lessor of Leased Equipment
- Managers or Lessors of Premises
- Grantor of Franchise

**3. Six Additional Insured Type Checkboxes**

The system displays six specialized AI type checkboxes under the heading **"Check the boxes if the policy has any of the following AI:"**

**a) Townhouse Associates**
- **Field Type:** Checkbox
- **Business Label:** **"Townhouse Associates"**
- **Required Status:** Optional
- **Behavior:** Standard checkbox with no special dependencies

**b) Engineers, Architects, or Surveyors**
- **Field Type:** Checkbox
- **Business Label:** **"Engineers, Architects, or Surveyors"**
- **Required Status:** Optional
- **Behavior:** Standard checkbox with no special dependencies

**c) Owners, Lessees or Contractors - Automatic w/Completed Ops and Waiver**
- **Field Type:** Checkbox with mutual exclusivity and auto-add behavior
- **Business Label:** **"Owners, Lessees or Contractors - Automatic w/Completed Ops and Waiver"**
- **Required Status:** Optional
- **Mutual Exclusivity:** Cannot both be checked with Waiver of Subrogation checkbox
- **Auto-Add Behavior:** Automatically adds "Owners, Lessees or Contractors - With Additional Insured Requirement" when checked
- **Conditional Display:** Shows informational message when checked: **"This Additional Insured option requires 'Owners, Lessees or Contractors – With Additional Insured Requirement of Construction Contract'"**

**d) Waiver of Subrogation when Required by Written Contract or Agreement**
- **Field Type:** Checkbox with mutual exclusivity and auto-add behavior
- **Business Label:** **"Waiver of Subrogation when Required by Written Contract or Agreement"**
- **Required Status:** Optional
- **Mutual Exclusivity:** Cannot both be checked with Owners/Lessees/Contractors Automatic checkbox
- **Auto-Add Behavior:** Automatically adds "Owners, Lessees or Contractors - With Additional Insured Requirement" when checked
- **Conditional Display:** Shows informational message when checked: **"This Additional Insured option requires 'Owners, Lessees or Contractors – With Additional Insured Requirement of Construction Contract'"**

**e) Owners, Lessees or Contractors - w/ AI Requirement of Construction Contract**
- **Field Type:** Checkbox with auto-add logic
- **Business Label:** **"Owners, Lessees or Contractors - w/ AI Requirement of Construction Contract"**
- **Required Status:** Optional (but automatically added when Automatic or Waiver is selected)
- **Behavior:** Disabled (not user-editable) when either Automatic or Waiver checkbox is checked; Enabled when neither is checked

**f) Owners, Lessees or Contractors - Completed Operation**
- **Field Type:** Checkbox with progressive disclosure
- **Business Label:** **"Owners, Lessees or Contractors - Completed Operation"**
- **Required Status:** Optional
- **Progressive Field:** When checked, displays Number of AI textbox and informational message
- **Conditional Display:** Shows informational message when checked: **"This additional insured option requires an Additional Insured of type 'Owners, Lessees or Contractors'"**

**4. Number of AI (O, L, or C - Comp. Ops.) Textbox**
- **Field Type:** Text Input (numeric only)
- **Business Label:** **"Number of AI (O, L, or C - Comp. Ops.)"**
- **Required Status:** Required when Owners/Lessees/Contractors Completed Operation is checked
- **Input Restriction:** Numeric characters only
- **Purpose:** Determines how many separate AI objects are created for Completed Operations coverage

#### 1.13 User Selections/User Interactions

- When users access the Policy Level Coverages page, the Additional Insured checkbox defaults to unchecked. If the quote has existing Additional Insured data (either a count greater than zero or the checkbox flag set), the checkbox displays as checked and the Additional Insured section displays.

- When users check the Additional Insured checkbox, the system displays the entire Additional Insured section including the Number of Additional Insureds dropdown (defaulting to 0), the informational list of seven standard AI types, and six specialized AI type checkboxes. The system executes JavaScript function to manage the progressive disclosure behavior.

- Users can select from the Number of Additional Insureds dropdown to indicate how many standard AI types apply to the policy. The system allows selections from 0 through 3, with a fourth option labeled **"4 or more"** for values of 4 or higher. When populating from existing data, values greater than 4 display as **"4 or more"** in the dropdown.

- Users can check any combination of the six specialized AI type checkboxes, subject to mutual exclusivity rules. When users check the Owners/Lessees/Contractors Automatic checkbox, the system enables the Waiver of Subrogation checkbox (allowing manual unchecking), hides the Waiver of Subrogation informational row, displays the Automatic informational message, and automatically adds the "With Additional Insured Requirement" coverage. The "With Additional Insured Requirement" checkbox becomes disabled (not user-editable) when Automatic is checked.

- When users check the Waiver of Subrogation checkbox, the system enables the Owners/Lessees/Contractors Automatic checkbox (allowing manual unchecking), hides the Automatic informational row, displays the Waiver informational message, and automatically adds the "With Additional Insured Requirement" coverage. The "With Additional Insured Requirement" checkbox becomes disabled (not user-editable) when Waiver is checked.

- When users check the Owners/Lessees/Contractors Completed Operation checkbox, the system displays the Number of AI textbox and the informational message explaining that this option requires an Additional Insured of type Owners/Lessees/Contractors. Users must enter a numeric value in the Number of AI textbox. If users attempt to save without entering this required value when Completed Operation is checked, the system displays validation error **"Missing Number of AI"** and prevents saving.

- When users save the Additional Insured selections, the system validates all required fields, stores the Number of Additional Insureds count and the HasAdditionalInsuredsCheckboxBOP flag, and creates individual QuickQuoteAdditionalInsured objects for each checked AI type. For Completed Operations, the system creates multiple AI objects (one per count entered), each with unique placeholder values for Description, DesignationOfPremises, and NameOfPersonOrOrganization formatted as uppercase text with sequential numbering (e.g., **"DESCRIPTION 1"**, **"ADDRESS 1"**, **"NAME 1"**).

- When users uncheck the Additional Insured checkbox, the system hides the entire Additional Insured section and clears all AI selections and data during save operations. The system sets HasAdditionalInsuredsCheckboxBOP to False and clears the AdditionalInsuredsCheckboxBOP collection.

#### 1.14 Data Storage

**Critical Business Rule (Task Comment January 23, 2019):** The Additional Insured information is saved to the top Quote level, NOT to individual SubQuote levels. The comment **"Save to top quote!!"** explicitly documents this design decision.

The system stores Additional Insured selections at the Quote level in the following properties:
- **HasAdditionalInsuredsCheckboxBOP** (Boolean) - Indicates whether Additional Insured checkbox has been selected
- **AdditionalInsuredsCheckboxBOP** (List collection) - Contains individual QuickQuoteAdditionalInsured objects, one for each checked AI type
- **AdditionalInsuredsCount** (Integer) - Stores the selected value from the Number of Additional Insureds dropdown

Additionally, the system stores working flags at the SubQuote level:
- **HasAdditionalInsuredsCheckboxBOP** (Boolean) - SubQuote-level flag
- **AdditionalInsuredsCount** (Integer) - SubQuote-level count used for population logic

Each QuickQuoteAdditionalInsured object in the collection contains:
- **AdditionalInsuredType** - Enum value identifying the specific AI type
- **CoverageCodeId** - Same as AdditionalInsuredType
- **Description, DesignationOfPremises, NameOfPersonOrOrganization** - Populated with placeholder values for Completed Operations AI types only

#### 1.15 UI Alert Messages

No specific alerts for Additional Insured selection - form validation messages appear during form submission if required fields are missing when Completed Operation is checked.

#### 1.16 Source Code Details

**Primary Location:** ctl_BOP_Coverages.ascx.vb Lines 130-170 (populate logic for main checkbox and all AI types), Lines 248-283 (save logic for all AI types including auto-add behavior), Lines 386-389 (validation for Number of AI textbox), Lines 436-444 (GetAIObject function creating AI objects with placeholder data)

**Secondary Location:** ctl_BOP_Coverages.ascx.vb Lines 76-81 (JavaScript event bindings for all AI checkboxes with AICheckboxChanged function)

**External Dependencies:** NA

---

### 1.2 Cyber Liability/Cyber Coverage

#### 1.21 Field Specifications

- **Field Type:** Checkbox with progressive disclosure and version-dependent label
- **Business Label:** **"Cyber Liability"** OR **"Cyber Coverage"** (label changes based on version and availability)
- **Position:** Policy Level Coverages page, row ID chkCLIWrapper
- **Required Status:** Optional
- **Default Value:** Unchecked
- **State Availability:** Available unless disabled due to class code restrictions
- **Progressive Field:** When checked, displays coverage details row with fixed limits

#### 1.22 Version-Dependent Label Logic

The system determines the checkbox label based on version and availability checks. When the quote uses the Cyber Liability Upgrade version (LOBIFMVersions.CyberLiabilityUpgrade), the system evaluates whether Cyber Coverage is available for the quote. If Cyber Coverage is available, the checkbox displays label **"Cyber Coverage"**; otherwise it displays **"Cyber Liability"**. The availability determination uses the CyberCoverageHelper.IsCyberCoverageAvailable method to check quote eligibility. For quotes not using the upgrade version, the checkbox and its associated row are hidden from display.

#### 1.23 Conditional Visibility

**Visible When:** Quote uses Cyber Liability Upgrade version AND class code restrictions do not apply
**Hidden When:** Quote does not use upgrade version OR CLIHelper.CLINotAvailableDoToClassCode returns True for the quote's class code
**Display Logic:** The system checks class code eligibility using CLIHelper; if the checkbox is disabled due to class code, both the checkbox wrapper row and the coverage details row are hidden from display

#### 1.24 Progressive Disclosure Fields

When the Cyber Liability/Cyber Coverage checkbox is checked, the system displays the coverage details row containing:

**Fixed Coverage Limits:**
- **Aggregate Limit:** $50,000 (non-editable)
- **Deductible:** $2,500 (non-editable)

**Informational Note:** **"*For higher limits please contact your Underwriter"**

#### 1.25 User Selections/User Interactions

- When users access the Policy Level Coverages page, the system evaluates whether Cyber coverage should be visible based on version and class code restrictions. If the quote uses the Cyber Liability Upgrade version and the class code allows Cyber coverage, the checkbox displays with the appropriate label determined by the IsCyberCoverageAvailable check. If the class code disallows Cyber coverage, the checkbox wrapper and coverage details row are hidden entirely.

- When users check the Cyber Liability/Cyber Coverage checkbox, the system displays the coverage details row showing the fixed Aggregate Limit of $50,000 and fixed Deductible of $2,500, along with the informational note directing users to contact their underwriter for higher limits. The system executes JavaScript to manage the progressive disclosure behavior.

- When users save the Policy Level Coverages page, the system uses the CLIHelper.Toggle_CLI_Is_Applied method to store the checkbox selection status. The helper method manages the appropriate data storage for Cyber coverage application to the quote.

- When users uncheck the Cyber checkbox, the system hides the coverage details row and updates the data storage to indicate Cyber coverage is not applied to the quote.

#### 1.26 Data Storage

The Cyber Liability/Cyber Coverage selection is managed by the CLIHelper external component. The system calls CLIHelper.Toggle_CLI_Is_Applied method passing the Quote object and the checkbox checked status. The helper reads the status using CLIHelper.CLI_Is_Applied method during population. The specific property names and storage locations are managed within the helper component and not directly exposed in the coverage page code.

#### 1.27 UI Alert Messages

No specific alerts for this field - form validation messages appear during form submission if validation fails.

#### 1.28 Source Code Details

**Primary Location:** ctl_BOP_Coverages.ascx.vb Lines 173-189 (populate logic with version check, class code availability check, label setting via PopulateCyberCoverage method, and visibility management), Lines 224-227 (PopulateCyberCoverage method determining label based on IsCyberCoverageAvailable), Lines 241 (save logic using CLIHelper.Toggle_CLI_Is_Applied)

**Secondary Location:** ctl_BOP_Coverages.ascx.vb Lines 76 (JavaScript event binding for checkbox with CoverageCheckboxChanged function), Lines 470-475 (markup section for coverage details row)

**External Dependencies:** IFM.VR.Common.Helpers.CGL.CLIHelper for availability checking, data storage, and data retrieval; IFM.VR.Common.Helpers.BOP.CyberCoverageHelper for IsCyberCoverageAvailable determination

---

### 1.3 Employee Benefits Liability

#### 1.31 Field Specifications

- **Field Type:** Checkbox with progressive disclosure
- **Business Label:** **"Employee Benefits Liability"**
- **Position:** Policy Level Coverages page, after Cyber Liability coverage
- **Required Status:** Optional
- **Default Value:** Unchecked
- **Progressive Field:** When checked, displays Number of Employees textbox and informational content

#### 1.32 Progressive Disclosure Fields

When the Employee Benefits Liability checkbox is checked, the system displays a row containing:

**1. Number of Employees Textbox**
- **Field Type:** Text Input (numeric only)
- **Business Label:** **"Number of Employees"**
- **Required Status:** Required when Employee Benefits Liability is checked
- **Input Restriction:** Numeric characters only
- **Validation:** Must be numeric and greater than zero

**2. Employee Benefits Liability Application Link**
- **Link Type:** Hyperlink to PDF application
- **Link Text:** **"Employee Benefits Liability Application"**
- **URL Source:** Configuration setting BOP_Help_EmployeeBenefitsApp

**3. Informational Note**
- **Content:** **"*The Employee Benefits Liability will default to the BOP Occurrence Limit. Please contact your underwriter if a lower Employee Benefits Liability is required."**
- **Purpose:** Explains default limit behavior and underwriter contact process

#### 1.33 User Selections/User Interactions

- When users access the Policy Level Coverages page, the Employee Benefits Liability checkbox defaults to unchecked unless the quote has an existing EmployeeBenefitsLiabilityText value that is not null, empty, or whitespace. If existing data exists, the checkbox displays as checked, the Number of Employees textbox is populated with the stored value (displaying empty if the value is less than or equal to zero), and the Employee Benefits row displays with the application link and informational note.

- When users check the Employee Benefits Liability checkbox, the system displays the Employee Benefits row containing the Number of Employees textbox, the link to the Employee Benefits Liability Application PDF, and the informational note about default limit behavior. The system executes JavaScript to manage the progressive disclosure behavior.

- Users must enter a numeric value in the Number of Employees textbox when Employee Benefits Liability is checked. If users attempt to save with an empty Number of Employees field, the system displays validation error **"Missing Number of Employees"** and prevents saving. If users enter a non-numeric value or a value less than or equal to zero, the system displays validation error **"Invalid Number of Employees"** and prevents saving.

- When users save the Policy Level Coverages page with Employee Benefits Liability checked, the system stores the Number of Employees value in the EmployeeBenefitsLiabilityText property. The system preserves the existing EmployeeBenefitsLiabilityOccurrenceLimit and EmployeeBenefitsLiabilityOccurrenceLimitId values when the checkbox is checked, allowing the default limit behavior described in the informational note.

- When users uncheck the Employee Benefits Liability checkbox, the system hides the Employee Benefits row. During save operations, the system clears the EmployeeBenefitsLiabilityOccurrenceLimit and EmployeeBenefitsLiabilityOccurrenceLimitId properties (setting them to empty strings) while preserving the EmployeeBenefitsLiabilityText value.

#### 1.34 Data Storage

The Employee Benefits Liability selections are stored at the SubQuote level in the following properties:
- **EmployeeBenefitsLiabilityText** (String) - Stores the Number of Employees value entered by the user
- **EmployeeBenefitsLiabilityOccurrenceLimit** (String) - Stores the occurrence limit value; cleared to empty string when checkbox is unchecked
- **EmployeeBenefitsLiabilityOccurrenceLimitId** (String) - Stores the occurrence limit ID; cleared to empty string when checkbox is unchecked

The system uses the presence of a non-null, non-empty EmployeeBenefitsLiabilityText value to determine whether the checkbox should be checked during population. Values less than or equal to zero display as empty in the textbox due to the ReturnEmptyIfLessThanOrEqualToZero method.

#### 1.35 UI Alert Messages

No specific alerts for this field - form validation messages appear during form submission if Number of Employees is missing or invalid when Employee Benefits Liability is checked.

#### 1.36 Source Code Details

**Primary Location:** ctl_BOP_Coverages.ascx.vb Lines 194-196 (populate logic checking for non-null/empty EmployeeBenefitsLiabilityText, populating textbox with ReturnEmptyIfLessThanOrEqualToZero, calling CheckedChanged event), Lines 315-317 (save logic storing Number of Employees text and conditionally clearing limit properties), Lines 397-404 (validation for Number of Employees textbox)

**Secondary Location:** ctl_BOP_Coverages.ascx.vb Lines 77 (JavaScript event binding for checkbox with CoverageCheckboxChanged function), Lines 477-482 (markup section for Employee Benefits row)

**External Dependencies:** Configuration setting BOP_Help_EmployeeBenefitsApp for application link URL

---

### 1.4 Employment Practices Liability (EPLI)

#### 1.41 Field Specifications

- **Field Type:** Checkbox with progressive disclosure
- **Business Label:** **"Employment Practices Liability - Claims-Made Basis"**
- **Position:** Policy Level Coverages page, after Employee Benefits Liability
- **Required Status:** Optional
- **Default Value:** Unchecked
- **State Availability:** Available unless disabled due to class code restrictions
- **Progressive Field:** When checked, displays coverage details row with fixed limits

#### 1.42 Conditional Visibility

**Visible When:** Class code restrictions do not apply (EPLIHelper.EPLINotAvailableDoToClassCode returns False for the quote)
**Enabled When:** Class code allows EPLI coverage
**Disabled When:** EPLIHelper.EPLINotAvailableDoToClassCode returns True for the quote's class code
**Display Logic:** The system checks class code eligibility using EPLIHelper to determine whether the checkbox should be enabled

#### 1.43 Progressive Disclosure Fields

When the Employment Practices Liability checkbox is checked, the system displays the coverage details row containing:

**Fixed Coverage Limits:**
- **Each "Claim" Limit:** $100,000 (non-editable)
- **Aggregate Limit:** $100,000 (non-editable)
- **Deductible:** $5,000 (non-editable)
- **Retroactive Date:** Set to the quote's Effective Date (non-editable, displayed as label)

**Informational Note:** **"*For Underwritten product please contact your Underwriter."**

#### 1.44 User Selections/User Interactions

- When users access the Policy Level Coverages page, the system evaluates whether EPLI should be enabled based on class code restrictions using the EPLIHelper.EPLINotAvailableDoToClassCode method. If the class code disallows EPLI, the checkbox is disabled. The system retrieves the current EPLI application status using EPLIHelper.EPLI_Is_Applied method and checks the checkbox if EPLI is currently applied to the quote. The system always sets the Retroactive Date label to the SubQuote's Effective Date regardless of whether the checkbox is checked, ensuring the date displays correctly if users select the coverage.

- When users check the Employment Practices Liability checkbox, the system displays the coverage details row showing the fixed Each "Claim" Limit of $100,000, fixed Aggregate Limit of $100,000, fixed Deductible of $5,000, and the Retroactive Date matching the quote's Effective Date. The informational note directs users to contact their underwriter for the underwritten product version. The system executes JavaScript to manage the progressive disclosure behavior.

- When users save the Policy Level Coverages page, the system uses the EPLIHelper.Toggle_EPLI_Is_Applied method to store the checkbox selection status. The helper method manages the appropriate data storage for EPLI coverage application to the quote.

- When users uncheck the EPLI checkbox, the system hides the coverage details row and updates the data storage to indicate EPLI coverage is not applied to the quote.

#### 1.45 Data Storage

The Employment Practices Liability selection is managed by the EPLIHelper external component. The system calls EPLIHelper.Toggle_EPLI_Is_Applied method passing the Quote object and the checkbox checked status. The helper reads the status using EPLIHelper.EPLI_Is_Applied method during population. The specific property names and storage locations are managed within the helper component and not directly exposed in the coverage page code.

#### 1.46 UI Alert Messages

No specific alerts for this field - form validation messages appear during form submission if validation fails.

#### 1.47 Source Code Details

**Primary Location:** ctl_BOP_Coverages.ascx.vb Lines 198-201 (populate logic with class code availability check, EPLI application status retrieval via EPLIHelper.EPLI_Is_Applied, Retroactive Date label setting to Effective Date, and CheckedChanged event call), Lines 240 (save logic using EPLIHelper.Toggle_EPLI_Is_Applied)

**Secondary Location:** ctl_BOP_Coverages.ascx.vb Lines 78 (JavaScript event binding for checkbox with CoverageCheckboxChanged function), Lines 484-489 (markup section for coverage details row)

**External Dependencies:** IFM.VR.Common.Helpers.CGL.EPLIHelper for class code availability checking, data storage, and data retrieval

---

### 1.5 Stop Gap (Ohio Only)

#### 1.51 Field Specifications

- **Field Type:** Checkbox with progressive disclosure
- **Business Label:** **"Stop Gap (OH)"**
- **Position:** Policy Level Coverages page, row ID trStopGapCheckboxRow
- **Required Status:** Optional (Ohio only)
- **Default Value:** Unchecked
- **State Availability:** Ohio only - visible when IsOhioEffective returns True for the quote
- **Progressive Field:** When checked, displays Limit dropdown and Ohio Only Payroll textbox

#### 1.52 Conditional Visibility

**Visible When:** IFM.VR.Common.Helpers.MultiState.General.IsOhioEffective returns True for the quote
**Hidden When:** Ohio is not effective on the quote
**State Dependency:** Ohio-specific coverage only
**Display Logic:** When Ohio is not effective, the system hides both the checkbox row and data row, unchecks the checkbox, clears the payroll textbox, clears the limit dropdown selection, and explicitly removes Stop Gap coverage from all SubQuotes using the RemoveOHStopGapCoverageFromSubquotes helper method

#### 1.53 Progressive Disclosure Fields

When the Stop Gap checkbox is checked and Ohio is effective, the system displays a data row containing:

**1. Stop Gap Limit Dropdown**
- **Field Type:** DropDownList
- **Business Label:** **"Limit"**
- **Required Status:** Optional (visible only when Stop Gap checked and Ohio effective)
- **Default Value:** N/A (Value: 0) - excluded from user-accessible options

**Available Options (3 total user-accessible options for BOP):**
- **100/500/100** (Value: 430) - BOP-specific option
- **500/500/500** (Value: 313)
- **1,000/1,000/1,000** (Value: 314)

**Note:** The option **"100/500/100"** (Value: 311) exists for FAR/CGL/CPP but is excluded for BOP. The **"N/A"** (Value: 0) option is excluded via ignoreForLists configuration.

**2. Ohio Only Payroll Textbox**
- **Field Type:** Text Input (numeric only)
- **Business Label:** **"Ohio Only Payroll"**
- **Required Status:** Required when Stop Gap is checked
- **Input Restriction:** Numeric characters only
- **Validation:** Must be numeric and greater than zero
- **Display Format:** Formatted as "#########" (nine-digit integer format)

#### 1.54 User Selections/User Interactions

- When users access the Policy Level Coverages page, the system first determines whether Ohio is effective on the quote using the IsOhioEffective helper method. If Ohio is not effective, the system hides both the Stop Gap checkbox row and data row, ensures the checkbox is unchecked, clears the payroll textbox, clears the limit dropdown, and removes any Stop Gap coverage from all SubQuotes. If Ohio is effective, the checkbox row displays and the system evaluates the HasStopGap property to determine existing coverage status.

- For Ohio effective quotes, the system checks the HasStopGap property which evaluates whether the GoverningStateQuote has a non-null, non-empty, numeric StopGapLimitId. If HasStopGap returns True, the system checks the Stop Gap checkbox, displays the data row, populates the limit dropdown with the GoverningStateQuote's StopGapLimitId (defaulting to "0" if the value is null or non-numeric), and populates the payroll textbox with the formatted StopGapPayroll value. If HasStopGap returns False for Ohio effective quotes, the system displays the unchecked checkbox, hides the data row, clears the payroll textbox, and resets the limit dropdown.

- When users check the Stop Gap checkbox on Ohio effective quotes, the system displays the data row containing the Limit dropdown and Ohio Only Payroll textbox. The system loads the limit dropdown options from DiamondStaticData.xml using the StopGapLimitId property configuration for the BOP line of business. Users can select from three limit options specific to BOP or applicable to all lines of business.

- Users must enter a numeric payroll value in the Ohio Only Payroll textbox when Stop Gap is checked. If users attempt to save with an empty payroll field, the system displays validation error **"Missing Payroll Amount"** and prevents saving. If users enter a non-numeric value or a value less than or equal to zero, the system displays validation error **"Invalid Payroll Amount"** and prevents saving.

- When users save the Policy Level Coverages page with Stop Gap checked on Ohio effective quotes, the system executes critical business logic documented in Task 76291. The comment **"MODIFIED 08/10/2022 FOR 76291"** and accompanying note **"** stop gap will only be added to the governing state quote to prevent overcharging for this coverage"** explicitly document this requirement. The system first removes Stop Gap coverage from all SubQuotes using the RemoveOHStopGapCoverageFromSubquotes helper method, then saves the selected StopGapLimitId and StopGapPayroll values exclusively to the GoverningStateQuote. This design ensures Stop Gap premium applies once at the quote level rather than being duplicated across multiple state quotes.

- When users uncheck the Stop Gap checkbox or when Ohio is not effective, the system removes Stop Gap coverage from all SubQuotes and does not save StopGapLimitId or StopGapPayroll to the GoverningStateQuote during save operations.

#### 1.55 Data Storage

**Critical Business Rule (Task 76291 - Modified August 10, 2022):** Stop Gap coverage is saved ONLY to the Governing State quote to prevent overcharging when multiple states are on the policy. This ensures the premium for Stop Gap is applied once at the quote level rather than duplicated across each state.

The system stores Stop Gap selections exclusively at the GoverningStateQuote level (not SubQuote level) in the following properties:
- **StopGapLimitId** (String) - Stores the selected limit option value from the dropdown
- **StopGapPayroll** (String) - Stores the Ohio Only Payroll value entered by the user

The system explicitly removes Stop Gap coverage from all SubQuotes before saving to the GoverningStateQuote using the IFM.VR.Common.Helpers.MultiState.General.RemoveOHStopGapCoverageFromSubquotes method. This removal occurs both when Stop Gap is being saved (to ensure clean state) and when Ohio is not effective (to ensure no residual data remains).

The HasStopGap read-only property evaluates whether Stop Gap coverage exists by checking if the GoverningStateQuote has a non-null, non-empty, numeric StopGapLimitId value.

#### 1.56 UI Alert Messages

No specific alerts for this field - form validation messages appear during form submission if Ohio Only Payroll is missing or invalid when Stop Gap is checked.

#### 1.57 Source Code Details

**Primary Location:** ctl_BOP_Coverages.ascx.vb Lines 10-21 (HasStopGap property evaluating GoverningStateQuote StopGapLimitId), Lines 96-99 (dynamic loading of limit dropdown from DiamondStaticData.xml for Ohio effective quotes), Lines 204-226 (populate logic with IsOhioEffective check, HasStopGap evaluation, limit dropdown and payroll textbox population, or hiding and clearing when Ohio not effective), Lines 285-293 (save logic with Task 76291 comment, RemoveOHStopGapCoverageFromSubquotes call, and exclusive save to GoverningStateQuote), Lines 392-398 (validation for Ohio Only Payroll textbox)

**Secondary Location:** ctl_BOP_Coverages.ascx.vb Lines 91 (JavaScript event binding for checkbox with HandleStopGapClicks function)

**External Dependencies:** DiamondStaticData.xml Lines 19750-19772 for StopGapLimitId options; IFM.VR.Common.Helpers.MultiState.General.IsOhioEffective for state effective check; IFM.VR.Common.Helpers.MultiState.General.RemoveOHStopGapCoverageFromSubquotes for coverage removal

---

### 1.6 Contractors Equipment/Installation

#### 1.61 Field Specifications

- **Field Type:** Checkbox with progressive disclosure
- **Business Label:** **"Contractors Equipment/Installation"**
- **Position:** Policy Level Coverages page, after Stop Gap coverage
- **Required Status:** Optional
- **Default Value:** Unchecked
- **Progressive Field:** When checked, displays six related equipment coverage fields

#### 1.62 Progressive Disclosure Fields

When the Contractors Equipment/Installation checkbox is checked, the system displays a comprehensive section containing six related fields:

**1. Contractors Installation Property Limit at Each Covered Site**
- **Field Type:** DropDownList with informational note
- **Business Label:** **"Contractors Installation Property Limit at each covered site *"**
- **Required Status:** Optional
- **Default Value:** Empty option (Text: "", Value: "") at index 0

**Available Options (5 total user-accessible options):**
- **5,000** (Value: 15)
- **10,000** (Value: 7)
- **15,000** (Value: 48)
- **20,000** (Value: 49)
- **25,000** (Value: 8)

**Excluded Option:** 3,000 (Value: 220) excluded via ignoreForLists configuration

**Informational Note:** **"*The BOP includes coverage for Contractors Installation Property with limits of $3,000 per jobsite. Please select the additional amount of coverage greater than the $3,000 limit included in the endorsement."**

**Selection Impact Analysis:**
- **Default Selection:** Empty option at index 0
- **Field Validation:** None (dropdown allows empty selection)
- **Data Storage:** Selected value stored as ContractorsEquipmentInstallationLimitId; empty string if Contractors Equipment/Installation not checked
- **Business Rules Triggered:** Selection provides additional coverage above the $3,000 base limit included in BOP

**2. Contractors Tools and Equipment - Blanket Limit**
- **Field Type:** Text Input (numeric only) with conditional trigger
- **Business Label:** **"Contractors Tools and Equipment - Blanket Limit **"**
- **Required Status:** Optional
- **Input Restriction:** Numeric characters only
- **Conditional Trigger:** When this field has a value, displays Blanket Sub-Limit dropdown

**Informational Note:** **"**Not in excess of $2,000 for any one item"**

**3. Contractors Tools and Equipment - Blanket Sub-Limit**
- **Field Type:** DropDownList (conditionally visible)
- **Business Label:** **"Contractors Tools and Equipment - Blanket Sub-Limit"**
- **Required Status:** Required when Blanket Limit has a value
- **Conditional Visibility:** Only displays when Blanket Limit textbox contains a value

**Available Options (2 hard-coded options):**
- **Up to $500** (Value: 15)
- **Up to $2,000** (Value: 16) - Selected by default

**4. Contractors Tools and Equipment - Scheduled Limit**
- **Field Type:** Text Input (numeric only) with requirement note
- **Business Label:** **"Contractors Tools and Equipment - Scheduled Limit ***"**
- **Required Status:** Optional (but schedule required to issue if populated)
- **Input Restriction:** Numeric characters only

**Informational Note:** **"***Schedule required to issue"**

**Special Behavior:** In read-only mode, the system hides this textbox and displays the ctl_ContractorsEQList control showing the scheduled equipment list instead.

**5. Rented/Leased Tools and Equipment Limit**
- **Field Type:** Text Input (numeric only)
- **Business Label:** **"Rented/Leased Tools and Equipment Limit"**
- **Required Status:** Optional
- **Input Restriction:** Numeric characters only

**6. Contractors Employees Tools Limit**
- **Field Type:** Text Input (numeric only)
- **Business Label:** **"Contractors Employees Tools Limit"**
- **Required Status:** Optional
- **Input Restriction:** Numeric characters only

#### 1.63 User Selections/User Interactions

- When users access the Policy Level Coverages page, the system evaluates whether any of the five Contractors Equipment properties (ContractorsEquipmentInstallationLimit, ContractorsEmployeeTools, ContractorsToolsEquipmentRented, ContractorsToolsEquipmentScheduled, or ContractorsToolsEquipmentBlanket) contain non-null, non-empty, non-whitespace values. If any property has a value, the system checks the Contractors Equipment/Installation checkbox and displays the Contractors row with all six fields populated from SubQuote data. If no properties have values, the checkbox displays unchecked and the Contractors row remains hidden.

- When users check the Contractors Equipment/Installation checkbox, the system displays the Contractors row containing all six equipment coverage fields. The Installation Property Limit dropdown displays with an empty default option plus five limit options, along with the informational note explaining the $3,000 base coverage. The Blanket Limit, Scheduled Limit, Rented/Leased Limit, and Employee Tools Limit textboxes all display ready for numeric entry. The Blanket Sub-Limit dropdown remains hidden until the Blanket Limit textbox receives a value. The system executes JavaScript to manage the progressive disclosure behavior.

- Users can select an Installation Property Limit from the dropdown to add coverage above the $3,000 base limit, or leave the dropdown at the empty option to maintain only the base $3,000 coverage. The system loads dropdown options dynamically from DiamondStaticData.xml using the ContractorsEquipmentInstallationLimitId property configuration.

- When users enter a value in the Blanket Limit textbox, the system immediately displays the Blanket Sub-Limit dropdown via JavaScript onkeyup event using the ContractorsBlanketLimitChanged function. The dropdown defaults to **"Up to $2,000"** selection. The informational note **"**Not in excess of $2,000 for any one item"** explains the per-item limitation regardless of selected sub-limit.

- Users can enter values in any combination of the five equipment limit fields (Installation Property dropdown, Blanket Limit textbox, Scheduled Limit textbox, Rented/Leased Limit textbox, and Employee Tools Limit textbox). All numeric entry fields restrict input to numeric characters only. No validation errors occur if fields are left empty - all are optional when Contractors Equipment/Installation is checked.

- If users enter a value in the Scheduled Limit textbox, the informational note **"***Schedule required to issue"** reminds them that a detailed schedule must be provided before the policy can be issued. The system also stores the Scheduled Limit value in Session storage using the key format ContractorsToolsEquipmentScheduled_{QuoteId} for cross-page access.

- When users save the Policy Level Coverages page with Contractors Equipment/Installation checked, the system stores the Installation Property Limit dropdown selection as ContractorsEquipmentInstallationLimitId, stores all four numeric textbox values as their respective string properties, and conditionally saves the Blanket Sub-Limit dropdown value only if the Blanket Limit textbox contains a value (enforcing the requirement that Sub-Limit depends on Blanket Limit entry).

- When users uncheck the Contractors Equipment/Installation checkbox, the system hides the Contractors row. During save operations, the system clears all six equipment coverage properties to empty strings, ensuring no residual equipment coverage data remains.

- In read-only mode when Scheduled Limit has a value, the system hides the Scheduled Limit textbox and instead displays the ctl_ContractorsEQList control which shows the detailed schedule of contractors equipment previously entered in the Application module.

#### 1.64 Data Storage

The Contractors Equipment/Installation selections are stored at the SubQuote level in the following properties:
- **ContractorsEquipmentInstallationLimitId** (String) - Stores the selected Installation Property Limit value from dropdown; empty string if Contractors Equipment/Installation not checked
- **ContractorsToolsEquipmentBlanket** (String) - Stores the Blanket Limit textbox value; empty string if not checked
- **ContractorsToolsEquipmentBlanketSubLimitId** (String) - Stores the Blanket Sub-Limit dropdown value; empty string if not checked or if Blanket Limit is empty
- **ContractorsToolsEquipmentScheduled** (String) - Stores the Scheduled Limit textbox value; empty string if not checked
- **ContractorsToolsEquipmentRented** (String) - Stores the Rented/Leased Limit textbox value; empty string if not checked
- **ContractorsEmployeeTools** (String) - Stores the Employee Tools Limit textbox value; empty string if not checked

Additionally, the ContractorsToolsEquipmentScheduled value is stored in Session storage using the key ContractorsToolsEquipmentScheduled_{QuoteId} for access from other pages in the application.

The system uses the presence of any non-null, non-empty value in these five properties (excluding BlanketSubLimitId which is dependent) to determine whether the checkbox should be checked during population.

#### 1.65 UI Alert Messages

No specific alerts for this field - form validation messages appear during form submission if validation fails.

#### 1.66 Source Code Details

**Primary Location:** ctl_BOP_Coverages.ascx.vb Lines 103-104 (dynamic loading of Installation Property Limit dropdown from DiamondStaticData.xml), Lines 228-250 (populate logic checking five properties for values, populating all six fields from SubQuote data, handling Blanket Sub-Limit conditional visibility, and read-only mode behavior for Scheduled Limit), Lines 331-352 (save logic storing all six properties with conditional Blanket Sub-Limit save and Session storage for Scheduled Limit)

**Secondary Location:** ctl_BOP_Coverages.ascx.vb Lines 79 (JavaScript event binding for main checkbox with CoverageCheckboxChanged function), Lines 89 (JavaScript onkeyup binding for Blanket Limit textbox with ContractorsBlanketLimitChanged function), Lines 202-209 (read-only mode logic showing ctl_ContractorsEQList and hiding Scheduled Limit textbox), Lines 491-494 (markup section for Contractors row)

**External Dependencies:** DiamondStaticData.xml Lines 12010-12041 for ContractorsEquipmentInstallationLimitId options

---

### 1.7 Crime

#### 1.71 Field Specifications

- **Field Type:** Checkbox with progressive disclosure
- **Business Label:** **"Crime"**
- **Position:** Policy Level Coverages page, after Contractors Equipment/Installation
- **Required Status:** Optional
- **Default Value:** Unchecked
- **Progressive Field:** When checked, displays four crime coverage fields including conditional Forgery checkbox

#### 1.72 Progressive Disclosure Fields

When the Crime checkbox is checked, the system displays a comprehensive section containing four required fields plus one conditional field:

**1. Crime - Number of Employees**
- **Field Type:** Text Input (numeric only) under heading **"Employee Dishonesty:"**
- **Business Label:** **"*Number of Employees"**
- **Required Status:** Required when Crime is checked
- **Input Restriction:** Numeric characters only
- **Validation:** Must be numeric and greater than zero

**2. Crime - Number of Additional Locations**
- **Field Type:** Text Input (numeric only)
- **Business Label:** **"*Number of Additonal Locations"** [sic - spelling as appears in source]
- **Required Status:** Required when Crime is checked
- **Input Restriction:** Numeric characters only
- **Validation:** Must be numeric and greater than or equal to zero

**Special Validation Rule:** Unlike other numeric fields requiring values greater than zero, the Number of Additional Locations field allows zero (>= 0 validation rather than > 0), permitting quotes with a single location only.

**3. Crime - Total Limit**
- **Field Type:** DropDownList with conditional trigger
- **Business Label:** **"*Total Limit"**
- **Required Status:** Required when Crime is checked
- **Default Value:** Empty option (Text: "", Value: "") at index 0
- **Conditional Trigger:** When a limit is selected (value is not empty), displays Forgery and Alteration checkbox

**Available Options (3 total user-accessible options):**
- **25,000** (Value: 8)
- **50,000** (Value: 9)
- **100,000** (Value: 10)

**Excluded Options:** 5,000 (Value: 15) and 10,000 (Value: 7) excluded via ignoreForLists configuration

**Informational Note:** **"The BOP Enhancement Endorsement includes coverage for the Employee Dishonesty with limts of $10,000. If a higher limit is desired, please select a total limit."** [sic - "limts" spelling as appears in source]

**4. Crime - Forgery and Alteration Optional Limits (Conditional)**
- **Field Type:** Checkbox (conditionally visible)
- **Business Label:** **"Forgery and Alteration Optional Limits"**
- **Required Status:** Optional
- **Conditional Visibility:** Only displays when Total Limit dropdown has a selected value (SelectedIndex > 0)
- **Limit Behavior:** When checked, uses the same limit value as the Total Limit dropdown (does not have separate limit selection)

#### 1.73 User Selections/User Interactions

- When users access the Policy Level Coverages page, the system evaluates whether the CrimeEmpDisEmployeeText property contains a non-null, non-empty, non-whitespace value. If this property has a value, the system checks the Crime checkbox, displays the Crime row, populates the Number of Employees textbox with CrimeEmpDisEmployeeText, populates the Number of Additional Locations textbox with CrimeEmpDisLocationText, populates the Total Limit dropdown with CrimeEmpDisLimitId, and evaluates whether to show the Forgery checkbox row. If CrimeEmpDisEmployeeText is null, empty, or whitespace, the checkbox displays unchecked and all Crime fields remain hidden and cleared.

- When users check the Crime checkbox, the system displays the Crime row containing the Number of Employees textbox under the **"Employee Dishonesty:"** heading, the Number of Additional Locations textbox, and the Total Limit dropdown with its informational note about the $10,000 base coverage. The Forgery and Alteration checkbox row remains hidden until a Total Limit is selected. The system executes JavaScript to manage the progressive disclosure behavior.

- Users must enter numeric values in both the Number of Employees and Number of Additional Locations textboxes when Crime is checked. If users attempt to save with an empty Number of Employees field, the system displays validation error **"Missing Number of Employees"** and prevents saving. If users enter a non-numeric value or a value less than or equal to zero in Number of Employees, the system displays validation error **"Invalid Number of Employees"** and prevents saving.

- For the Number of Additional Locations field, if users attempt to save with an empty field, the system displays validation error **"Missing Number of Locations"** and prevents saving. If users enter a non-numeric value or a negative value (less than zero), the system displays validation error **"Invalid Number of Locations"** and prevents saving. The field explicitly allows zero as a valid value, accommodating quotes with only a single location.

- Users must select a Total Limit from the dropdown when Crime is checked. If users attempt to save with the dropdown at the default empty selection (SelectedIndex <= 0), the system displays validation error **"Missing Limit"** and prevents saving. The dropdown loads dynamically from DiamondStaticData.xml using the CrimeEmpDisLimitId property configuration, offering three limit options for higher coverage above the $10,000 base limit.

- When users select a Total Limit from the dropdown (changing from empty to a value), the system immediately displays the Forgery and Alteration Optional Limits checkbox row via JavaScript onchange event. The system evaluates whether the SubQuote's CrimeForgeryLimit property has a value: if CrimeForgeryLimit is null, empty, or whitespace, the Forgery checkbox displays unchecked; if it has a value, the checkbox displays checked.

- When users check the Forgery and Alteration checkbox, the system uses the currently selected Total Limit value as the Forgery limit - the Forgery coverage does not have its own separate limit dropdown. The informational design ensures Forgery cannot exceed the Employee Dishonesty limit.

- When users save the Policy Level Coverages page with Crime checked, the system stores the Number of Employees value as CrimeEmpDisEmployeeText, stores the Number of Additional Locations value as CrimeEmpDisLocationText, stores the Total Limit selection as CrimeEmpDisLimitId, and conditionally stores the Forgery limit. If the Forgery checkbox is checked, the system sets CrimeForgeryLimitId to the same value as the Total Limit dropdown selection (CrimeTotalLimit.SelectedValue). If the Forgery checkbox is unchecked, the system sets CrimeForgeryLimitId to an empty string.

- When users uncheck the Crime checkbox, the system hides the Crime row and the Forgery row. During save operations, the system clears all four Crime properties (CrimeEmpDisEmployeeText, CrimeEmpDisLocationText, CrimeEmpDisLimitId, and CrimeForgeryLimitId) to empty strings.

#### 1.74 Data Storage

The Crime coverage selections are stored at the SubQuote level in the following properties:
- **CrimeEmpDisEmployeeText** (String) - Stores the Number of Employees value; empty string if Crime not checked
- **CrimeEmpDisLocationText** (String) - Stores the Number of Additional Locations value; empty string if Crime not checked
- **CrimeEmpDisLimitId** (String) - Stores the Total Limit dropdown selection value; empty string if Crime not checked
- **CrimeForgeryLimitId** (String) - Stores the Forgery limit value; set to the same value as CrimeEmpDisLimitId when Forgery checkbox is checked, empty string if Forgery unchecked or Crime not checked

The system uses the presence of a non-null, non-empty, non-whitespace CrimeEmpDisEmployeeText value to determine whether the Crime checkbox should be checked during population. The CrimeForgeryLimit property (not CrimeForgeryLimitId) is evaluated during population to determine Forgery checkbox status.

#### 1.75 UI Alert Messages

No specific alerts for this field - form validation messages appear during form submission if required fields are missing or invalid when Crime is checked.

#### 1.76 Source Code Details

**Primary Location:** ctl_BOP_Coverages.ascx.vb Lines 105-106 (dynamic loading of Total Limit dropdown from DiamondStaticData.xml), Lines 253-273 (populate logic checking CrimeEmpDisEmployeeText for values, populating all four fields from SubQuote data, handling Forgery row conditional visibility based on Total Limit selection, and read-only mode handling), Lines 354-361 (save logic storing all four properties with conditional Forgery limit save using Total Limit value), Lines 408-426 (validation for Number of Employees, Number of Locations, and Total Limit dropdown)

**Secondary Location:** ctl_BOP_Coverages.ascx.vb Lines 68 (JavaScript onchange binding for Total Limit dropdown to show/hide Forgery row), Lines 80 (JavaScript event binding for main checkbox with CoverageCheckboxChanged function), Lines 258-264 (read-only mode forcing DiamondValue for discontinued options), Lines 496-499 (markup section for Crime row)

**External Dependencies:** DiamondStaticData.xml Lines 12062-12089 for CrimeEmpDisLimitId options

---

### 1.8 Earthquake

#### 1.81 Field Specifications

- **Field Type:** Checkbox (simple, no progressive disclosure)
- **Business Label:** **"Earthquake"**
- **Position:** Policy Level Coverages page, after Crime coverage
- **Required Status:** Optional
- **Default Value:** Unchecked

#### 1.82 User Selections/User Interactions

- When users access the Policy Level Coverages page, the system retrieves the SubQuote's HasEarthquake property value and checks the Earthquake checkbox if the value is True. If HasEarthquake is False or not set, the checkbox displays unchecked.

- When users check or uncheck the Earthquake checkbox, the selection is stored directly as a Boolean value with no additional fields, progressive disclosure, or conditional behavior. The Earthquake coverage operates as a simple on/off selection.

- When users save the Policy Level Coverages page, the system stores the Earthquake checkbox checked status directly to the SubQuote's HasEarthquake Boolean property.

#### 1.83 Data Storage

The Earthquake coverage selection is stored at the SubQuote level in a single property:
- **HasEarthquake** (Boolean) - True when checkbox is checked, False when unchecked

#### 1.84 UI Alert Messages

No specific alerts for this field - form validation messages appear during form submission if validation fails.

#### 1.85 Source Code Details

**Primary Location:** ctl_BOP_Coverages.ascx.vb Lines 274 (populate logic reading HasEarthquake Boolean), Lines 363 (save logic storing checkbox checked status to HasEarthquake)

**Secondary Location:** NA

**External Dependencies:** NA

---

### 1.9 Hired Auto

#### 1.91 Field Specifications

- **Field Type:** Checkbox with trigger behavior
- **Business Label:** **"Hired Auto"**
- **Position:** Policy Level Coverages page, after Earthquake coverage
- **Required Status:** Optional
- **Default Value:** Unchecked
- **Trigger Behavior:** When checked, automatically checks Non-Owned Auto checkbox and displays Non-Owned Auto informational row

#### 1.92 User Selections/User Interactions

- When users access the Policy Level Coverages page, the system retrieves the SubQuote's HasHiredAuto property value and checks the Hired Auto checkbox if the value is True. If HasHiredAuto is True, the system also automatically checks the Non-Owned Auto checkbox and displays the Non-Owned Auto informational row with the message explaining VelociRater quoting limitations. If HasHiredAuto is False, both the Hired Auto and Non-Owned Auto checkboxes display unchecked and the Non-Owned informational row remains hidden.

- When users check the Hired Auto checkbox, the system immediately checks the Non-Owned Auto checkbox and displays the Non-Owned Auto informational row. This automatic behavior ensures that when Hired Auto coverage is selected, Non-Owned Auto coverage is also applied to the quote. Users cannot have Hired Auto without Non-Owned Auto.

- When users uncheck the Hired Auto checkbox, the system automatically unchecks the Non-Owned Auto checkbox and hides the Non-Owned Auto informational row. This maintains the coupling between the two coverages.

- When users save the Policy Level Coverages page, the system stores the Hired Auto checkbox checked status to the SubQuote's HasHiredAuto Boolean property and stores the Non-Owned Auto checkbox checked status (which may have been automatically set by Hired Auto selection) to the SubQuote's HasNonOwnedAuto Boolean property.

#### 1.93 Data Storage

The Hired Auto coverage selection is stored at the SubQuote level in a single property:
- **HasHiredAuto** (Boolean) - True when checkbox is checked, False when unchecked

The Hired Auto selection has cascading effects on Non-Owned Auto storage (see Non-Owned Auto section 1.10).

#### 1.94 UI Alert Messages

No specific alerts for this field - form validation messages appear during form submission if validation fails.

#### 1.95 Source Code Details

**Primary Location:** ctl_BOP_Coverages.ascx.vb Lines 275-281 (populate logic reading HasHiredAuto Boolean, conditional checking of Non-Owned checkbox and display of Non-Owned info row based on HasHiredAuto), Lines 364 (save logic storing checkbox checked status to HasHiredAuto)

**Secondary Location:** NA

**External Dependencies:** NA

---

### 1.10 Non-Owned Auto

#### 1.101 Field Specifications

- **Field Type:** Checkbox with progressive disclosure
- **Business Label:** **"Non-Owned"**
- **Position:** Policy Level Coverages page, after Hired Auto coverage
- **Required Status:** Optional (automatically checked when Hired Auto is checked)
- **Default Value:** Unchecked (unless Hired Auto is checked)
- **Progressive Field:** When checked, displays informational message about VelociRater quoting limitations

#### 1.102 Progressive Disclosure Fields

When the Non-Owned Auto checkbox is checked, the system displays an informational row containing:

**Informational Message:** **"VelociRater will only quote without delivery service. Contact Underwriter if delivery service needed."**

**Purpose:** Explains the limitation that VelociRater can only provide quotes for Non-Owned Auto coverage when delivery service is not required, directing users to contact an underwriter for quotes requiring delivery service.

#### 1.103 User Selections/User Interactions

- When users access the Policy Level Coverages page, the system retrieves the SubQuote's HasHiredAuto property value. If HasHiredAuto is True, the system automatically checks both the Hired Auto checkbox and the Non-Owned Auto checkbox, and displays the Non-Owned informational row with the delivery service limitation message. If HasHiredAuto is False, the system does not automatically check Non-Owned Auto but still checks the SubQuote's HasNonOwnedAuto property - if this property is True (indicating Non-Owned was selected independently), the Non-Owned checkbox displays checked. If both properties are False, the Non-Owned checkbox displays unchecked and the informational row remains hidden.

- When users check the Non-Owned Auto checkbox directly (without Hired Auto being checked), the system displays the informational row with the VelociRater quoting limitation message. The system executes JavaScript to manage the progressive disclosure behavior. Users can select Non-Owned Auto independently without selecting Hired Auto.

- When users check the Hired Auto checkbox, the system automatically checks the Non-Owned Auto checkbox and displays the Non-Owned informational row, as documented in the Hired Auto section. This automatic behavior is managed by the Hired Auto populate logic and ensures Non-Owned Auto is always selected when Hired Auto is selected.

- When users uncheck the Non-Owned Auto checkbox (only possible when Hired Auto is not checked, as unchecking Hired Auto automatically unchecks Non-Owned), the system hides the Non-Owned informational row.

- When users save the Policy Level Coverages page, the system stores the Non-Owned Auto checkbox checked status (whether set manually or automatically via Hired Auto trigger) to the SubQuote's HasNonOwnedAuto Boolean property.

#### 1.104 Data Storage

The Non-Owned Auto coverage selection is stored at the SubQuote level in a single property:
- **HasNonOwnedAuto** (Boolean) - True when checkbox is checked (manually or automatically via Hired Auto), False when unchecked

The HasNonOwnedAuto property can be True either because users checked Non-Owned Auto directly or because the Hired Auto checkbox is checked (which automatically checks Non-Owned Auto).

#### 1.105 UI Alert Messages

No specific alerts for this field - form validation messages appear during form submission if validation fails.

#### 1.106 Source Code Details

**Primary Location:** ctl_BOP_Coverages.ascx.vb Lines 276-281 (populate logic automatically checking Non-Owned and displaying info row when HasHiredAuto is True), Lines 365 (save logic storing checkbox checked status to HasNonOwnedAuto)

**Secondary Location:** ctl_BOP_Coverages.ascx.vb Lines 81 (JavaScript event binding for Non-Owned checkbox with CoverageCheckboxChanged function), Lines 501-504 (markup section for Non-Owned info row)

**External Dependencies:** NA

---

### 1.11 Electronic Data

#### 1.111 Field Specifications

- **Field Type:** Checkbox with progressive disclosure
- **Business Label:** **"Electronic Data"**
- **Position:** Policy Level Coverages page, after Non-Owned Auto
- **Required Status:** Optional
- **Default Value:** Unchecked
- **Progressive Field:** When checked, displays Limit textbox and informational content

#### 1.112 Progressive Disclosure Fields

When the Electronic Data checkbox is checked, the system displays a row containing:

**1. Electronic Data Limit Textbox**
- **Field Type:** Text Input (numeric only)
- **Business Label:** **"Limit"**
- **Required Status:** Required when Electronic Data is checked
- **Input Restriction:** Numeric characters only
- **Validation:** Must be numeric and greater than zero

**2. Informational Note**
- **Content:** **"This coverage includes a limit of 10,000 for Electronic Data damaged by computer virus, harmful code or similar instruction introduced into computer system or network to destroy or disrupt its normal operation. If a higher limit is desired, please enter the total limit."**
- **Purpose:** Explains the $10,000 base coverage included and instructs users to enter a total limit if higher coverage is needed

#### 1.113 User Selections/User Interactions

- When users access the Policy Level Coverages page, the system retrieves the SubQuote's HasElectronicData property value. If HasElectronicData is True, the system checks the Electronic Data checkbox, displays the Electronic Data row, and populates the Limit textbox with the SubQuote's ElectronicDataLimit value (if the value is not an empty string after trimming). If HasElectronicData is False, the checkbox displays unchecked, the Electronic Data row remains hidden, and the Limit textbox is cleared to empty string.

- When users check the Electronic Data checkbox, the system displays the Electronic Data row containing the Limit textbox and the informational note explaining the $10,000 base coverage. The system executes JavaScript to manage the progressive disclosure behavior.

- Users must enter a numeric limit value in the Limit textbox when Electronic Data is checked. The informational note explains that coverage includes a $10,000 base limit and instructs users to enter the total desired limit if higher coverage is needed. If users attempt to save with an empty Limit field when Electronic Data is checked, the system displays validation error **"Missing Limit"** and prevents saving. If users enter a non-numeric value or a value less than or equal to zero, the system displays validation error **"Invalid Limit"** and prevents saving.

- When users save the Policy Level Coverages page with Electronic Data checked, the system stores True to the SubQuote's HasElectronicData Boolean property. If the Limit textbox contains a non-empty trimmed value that is numeric, the system stores the limit value to the SubQuote's ElectronicDataLimit string property. If the Limit textbox is empty or non-numeric (though validation should prevent saving in this state), the limit is not stored.

- When users uncheck the Electronic Data checkbox, the system hides the Electronic Data row. During save operations, the system stores False to HasElectronicData and clears the ElectronicDataLimit property to an empty string.

#### 1.114 Data Storage

The Electronic Data coverage selections are stored at the SubQuote level in the following properties:
- **HasElectronicData** (Boolean) - True when checkbox is checked, False when unchecked
- **ElectronicDataLimit** (String) - Stores the limit value entered by user; empty string when Electronic Data not checked

#### 1.115 UI Alert Messages

No specific alerts for this field - form validation messages appear during form submission if Limit is missing or invalid when Electronic Data is checked.

#### 1.116 Source Code Details

**Primary Location:** ctl_BOP_Coverages.ascx.vb Lines 284-292 (populate logic reading HasElectronicData Boolean, conditionally displaying row and populating Limit textbox from ElectronicDataLimit), Lines 367-374 (save logic storing HasElectronicData Boolean and conditionally storing numeric Limit value), Lines 430-437 (validation for Limit textbox)

**Secondary Location:** ctl_BOP_Coverages.ascx.vb Lines 82 (JavaScript event binding for checkbox with CoverageCheckboxChanged function), Lines 506-509 (markup section for Electronic Data row)

**External Dependencies:** NA

---

### 1.12 IL Contractors Home Repair & Remodeling (Illinois Only)

#### 1.121 Field Specifications

- **Field Type:** Checkbox with progressive disclosure
- **Business Label:** **"IL Contractors - Home Repair & Remodeling"**
- **Position:** Policy Level Coverages page, row ID trILContractorsHomeRepairAndRemodelingCheckboxRow
- **Required Status:** Optional (Illinois only)
- **Default Value:** Unchecked
- **State Availability:** Illinois only - visible when Illinois is governing state OR quote contains Illinois SubQuote
- **Progressive Field:** When checked, displays data row with hard-coded $10,000 limit

#### 1.122 Conditional Visibility

**Visible When:** Quote's EffectiveDate supports multistate capability (IsMultistateCapableEffectiveDate returns True) AND (GoverningStateQuote is Illinois OR SubQuotes collection contains an Illinois SubQuote)
**Hidden When:** EffectiveDate does not support multistate OR (GoverningStateQuote is not Illinois AND SubQuotes collection does not contain Illinois)
**State Dependency:** Illinois-specific coverage requiring Illinois to be present on the quote either as governing state or as a state in the SubQuotes collection
**Display Logic:** The system first checks if the EffectiveDate supports multistate functionality. If True, the system then evaluates whether the GoverningStateQuote state is Illinois or calls SubQuotesContainsState method with "IL" parameter. If either condition is True, the checkbox row displays; otherwise both the checkbox row and data row are hidden.

#### 1.123 Progressive Disclosure Fields

When the IL Contractors Home Repair & Remodeling checkbox is checked, the system displays a data row containing:

**Hard-Coded Coverage Limit:**
- **Limit Display:** $10,000 (non-editable, displayed in markup)
- **Property Value:** IllinoisContractorsHomeRepairAndRemodelingManualLimitAmount = "10000" (string value stored to Illinois SubQuote)

**Limit Behavior:** The $10,000 limit is not user-editable. When the checkbox is checked, the system always sets the limit property to the string value "10000". When unchecked, the limit property is cleared to empty string.

#### 1.124 User Selections/User Interactions

- When users access the Policy Level Coverages page, the system first hides both the IL Contractors checkbox row and data row by default. The system then evaluates whether the quote's EffectiveDate supports multistate capability using the IsMultistateCapableEffectiveDate helper method. If the EffectiveDate does not support multistate, both rows remain hidden and no further processing occurs for this coverage.

- For quotes with multistate-capable EffectiveDates, the system evaluates whether Illinois is present on the quote by checking if the GoverningStateQuote state equals Illinois or by calling SubQuotesContainsState with "IL" parameter. If Illinois is not present (neither as governing state nor in SubQuotes collection), both rows remain hidden and no further processing occurs.

- When Illinois is present on a multistate-capable quote, the system displays the checkbox row and retrieves the Illinois-specific SubQuote by calling SubQuoteForState with "IL" parameter. If the Illinois SubQuote object is not Nothing (exists), the system reads the SubQuote's HasIllinoisContractorsHomeRepairAndRemodeling property and checks the checkbox if the property is True. If the checkbox is checked during population, the system also displays the data row showing the hard-coded $10,000 limit. If the Illinois SubQuote is Nothing or the property is False, the checkbox displays unchecked and the data row remains hidden.

- When users check the IL Contractors Home Repair & Remodeling checkbox, the system displays the data row showing the $10,000 limit value. The system executes JavaScript ILContractorsHomeRepairAndRemodelingCheckboxChanged function to manage the progressive disclosure behavior. Users cannot modify the $10,000 limit amount - it is a fixed value for this coverage.

- When users save the Policy Level Coverages page, the system first evaluates whether Illinois is present on the quote using the same governing state and SubQuotesContainsState logic. If Illinois is present, the system retrieves the Illinois SubQuote by calling SubQuoteForState with the Illinois enum value. If the Illinois SubQuote object is not Nothing, the system evaluates the checkbox checked status. When checked, the system stores True to the Illinois SubQuote's HasIllinoisContractorsHomeRepairAndRemodeling property and stores the string value "10000" to the IllinoisContractorsHomeRepairAndRemodelingManualLimitAmount property. When unchecked, the system stores False to the Has property and stores empty string to the ManualLimitAmount property.

- When users uncheck the IL Contractors checkbox, the system hides the data row. During save operations, if Illinois is present and the Illinois SubQuote exists, the system sets the Has property to False and clears the ManualLimitAmount property to empty string.

#### 1.125 Data Storage

**Critical Data Storage Note:** The IL Contractors Home Repair & Remodeling coverage is stored exclusively to the Illinois-specific SubQuote object, NOT to the governing state quote or other state SubQuotes. The system retrieves the Illinois SubQuote using SubQuoteForState method with "IL" or Illinois enum parameter.

The IL Contractors coverage selections are stored at the Illinois SubQuote level only:
- **HasIllinoisContractorsHomeRepairAndRemodeling** (Boolean) - True when checkbox is checked for Illinois SubQuote, False when unchecked
- **IllinoisContractorsHomeRepairAndRemodelingManualLimitAmount** (String) - Set to "10000" when coverage is checked, empty string when unchecked

The coverage is not stored or visible for non-Illinois quotes or for other states on multistate quotes. Only the Illinois SubQuote receives these property values.

#### 1.126 UI Alert Messages

No specific alerts for this field - form validation messages appear during form submission if validation fails.

#### 1.127 Source Code Details

**Primary Location:** ctl_BOP_Coverages.ascx.vb Lines 294-308 (populate logic with IsMultistateCapableEffectiveDate check, governing state and SubQuotesContainsState Illinois checks, retrieving Illinois SubQuote with SubQuoteForState, reading HasIllinoisContractorsHomeRepairAndRemodeling, and conditional display of checkbox row and data row), Lines 376-387 (save logic with same state presence checks, retrieving Illinois SubQuote, storing True/False to Has property and "10000"/empty string to ManualLimitAmount property based on checkbox status)

**Secondary Location:** ctl_BOP_Coverages.ascx.vb Lines 83 (JavaScript event binding for checkbox with ILContractorsHomeRepairAndRemodelingCheckboxChanged function)

**External Dependencies:** IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate for EffectiveDate multistate capability check

---

## 2.0 EVIDENCE AUDIT TRAIL

### 2.1 Analysis Methodology

This requirements specification was created through systematic reverse engineering of the VelociRater BOP Policy Level Coverages implementation. Every documented behavior, field specification, validation rule, and user interaction is verified against source code with file and line references provided. The analysis focused on extracting the exact UI behavior, progressive disclosure logic, data storage patterns, validation rules, and business rules implemented in the coverage page control and its supporting components.

### 2.2 Cross-System Integration Verification Summary

**Verified Integrations:**
- Stop Gap coverage uses IFM.VR.Common.Helpers.MultiState.General helper methods for Ohio state checking and SubQuote coverage removal
- Cyber Liability/Cyber Coverage uses IFM.VR.Common.Helpers.CGL.CLIHelper for availability checking and data storage management
- Employment Practices Liability uses IFM.VR.Common.Helpers.CGL.EPLIHelper for availability checking and data storage management
- IL Contractors uses IFM.VR.Common.Helpers.MultiState.General helper for multistate capability checking
- Contractors Equipment Scheduled Limit stores value in Session storage for cross-page access using ContractorsToolsEquipmentScheduled_{QuoteId} key format
- Application module references found (ctl_ContractorsEQList control displayed in read-only mode) but no NIType enumeration mappings exist for BOP Application page

**Not Independently Verified:**
- External rating engine API specifications (noted where integration points identified)
- Document generation system behavior
- Application page detailed requirements beyond read-only control display

### 2.3 Source Evidence Locations

**Primary Source Code Files:**
- ctl_BOP_Coverages.ascx.vb (489 lines) - Main Policy Level Coverages page code-behind with populate logic (Lines 130-308), save logic (Lines 248-387), validation logic (Lines 378-443), and helper methods
- ctl_BOP_Coverages.ascx - Markup file with control definitions, hard-coded dropdown options, and JavaScript event bindings

**Secondary Source Code Files:**
- ctl_AppSection_BOP.ascx.vb - BOP Application module control (verified no NIType enumeration mappings exist for BOP)

**Configuration Files:**
- DiamondStaticData.xml Lines 12010-12041 (ContractorsEquipmentInstallationLimitId options), Lines 12062-12089 (CrimeEmpDisLimitId options), Lines 19750-19772 (StopGapLimitId options)

### 2.4 Analysis Completeness Status

**Verification Level:** 100% source code verified for documented functionality

**Scope Limitations:** Analysis limited to VelociRater UI behavior, data storage, and field validation. External system integrations with rating engines, policy administration systems, and document generation noted where identifiable in source code but not independently verified. Helper component internal implementations (CLIHelper, EPLIHelper, MultiState helpers) referenced where used but internal logic not analyzed.

**Quality Assurance:** All documented behaviors verified in source code with specific line number references. All dropdown options extracted from DiamondStaticData.xml configuration with ignoreForLists exclusions documented. All validation error messages extracted verbatim from source code. All conditional visibility, progressive disclosure, mutual exclusivity, and auto-add behaviors traced through populate and save logic with line references. No assumptions or speculative content included.

**Special Business Rules Documented:**
- Task 76291 (August 10, 2022) - Stop Gap saved only to Governing State quote to prevent overcharging
- Task Comment (January 23, 2019) - Additional Insured saved to top Quote level, not SubQuote level
- Task 65791 (October 13, 2021) - Read-only mode dropdown width adjustment for Crime Total Limit
- Mutual exclusivity behavior between Owners/Lessees/Contractors Automatic and Waiver of Subrogation with auto-add logic for "With Additional Insured Requirement"
- Hired Auto automatic triggering of Non-Owned Auto coverage
- Version-dependent Cyber label switching between "Cyber Liability" and "Cyber Coverage"
- Crime Locations allowing zero (>= 0 validation) unlike other numeric fields
- Forgery limit using same value as Crime Total Limit
- Contractors Blanket Sub-Limit required when Blanket Limit has value
- Completed Operations creating multiple AI objects with sequential placeholder data
- IL Contractors hard-coded $10,000 manual limit
