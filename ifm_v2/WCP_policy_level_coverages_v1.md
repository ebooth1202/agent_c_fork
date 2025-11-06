# WCP Policy Level Coverages - Stakeholder Requirements Document

**Document Date:** Current  
**Source System:** VelociRater WebSystems  
**LOB:** Workers' Compensation (WCP) - Commercial  
**Scope:** Policy Level Coverages functionality  
**Documentation Type:** Individual Component Structure with Evidence-Based Analysis

**ANALYSIS SCOPE LIMITATION**
This analysis covers VelociRater system functionality only.

---

# 1.0 GENERAL INFORMATION FIELDS

## 1.1 Employer's Liability

### 1.11 Field Specifications

- **Field Type:** Dropdown selection
- **Business Label:** "*Employer's Liability" (asterisk indicates required field)
- **Position:** General Information section, top position
- **Required Status:** Required - form validation prevents submission without selection
- **Default Selection:** "500/500/500"

### 1.12 Complete Option Set

**Available Options (4 total user-accessible options):**
- **100/500/100** (Value: 311) - Default selection
- **500/500/500** (Value: 313)
- **500/1,000/500** (Value: 312)
- **1,000/1,000/1,000** (Value: 314)

**Selection Impact Analysis:**
- **Field Validation:** Required field validation prevents form submission if not selected
- **Data Storage:** Selected value is stored in EmployersLiabilityId field across all state quotes

### 1.13 User Selections/User Interactions

When users access the Policy Level Coverages page, the Employer's Liability dropdown defaults to "100/500/100" selection.

Users can change the selection to any of the 4 available options which stores the selected EmployersLiabilityId value across all state quotes on the policy.

The field cannot be left blank - form validation prevents saving without a selection.

### 1.14 Data Storage

The selected Employer's Liability limit value (EmployersLiabilityId) is stored on each state quote object within the policy structure.

### 1.15 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 31-35 (dropdown control), ctl_WCP_Coverages.ascx.vb Lines 170-180 (LoadStaticData method)

**Secondary Location:** DiamondStaticData.xml Lines 12111-12165 (option configuration), vrWCP.js EmployersLiabilityLimitsChanged method

**External Dependencies:** QuickQuote XML helper for dropdown population

---

## 1.2 Experience Modification

### 1.21 Field Specifications

- **Field Type:** Text input with automatic validation
- **Business Label:** "*Experience Modification" (asterisk indicates required field)
- **Position:** General Information section, second position
- **Required Status:** Required - cannot be left blank, must be numeric value greater than 0
- **Default Value:** "1" (when no previous value exists)

### 1.22 Input Requirements

**Acceptable Range:** Any numeric value greater than 0
**Default Value:** "1" (when no previous value exists)
**Format Requirements:** Decimal values accepted, automatic decimal point validation via JavaScript

**Selection Impact Analysis:**
- **Value = 1:** Experience Mod Effective Date field becomes disabled and not required
- **Value > 1:** Experience Mod Effective Date field becomes enabled and required
- **Value ≤ 0:** Validation error prevents form submission

### 1.23 User Selections/User Interactions

When users access the Policy Level Coverages page, the Experience Modification field defaults to "1" if no previous value exists.

Users can enter any positive numeric value which immediately triggers AutoPostBack behavior to enable or disable the related date field.

The system validates input in real-time through JavaScript and enforces business rules through server-side validation on form submission.

### 1.24 Data Storage

The entered Experience Modification value (ExperienceModificationFactor) is stored at the top-level Quote object and applies to all states on the policy.

### 1.25 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 41-44 (text input control), ctl_WCP_Coverages.ascx.vb Lines 890-900 (TextChanged event)

**Secondary Location:** vrWCP.js ExperienceModificationValueChanged method Lines 85-95 (client-side validation), Populate method Lines 280-295 (field population)

**External Dependencies:** AutoPostBack validation framework, JavaScript decimal point validation

---

## 1.3 Experience Mod Effective Date

### 1.31 Field Specifications

- **Field Type:** Date picker
- **Business Label:** "Experience Mod.Eff. Date" OR "*Experience Mod.Eff. Date" (asterisk appears conditionally)
- **Position:** General Information section, third position
- **Required Status:** Conditionally required - required only when Experience Modification > 1
- **Default Value:** Current date when enabled

### 1.32 Conditional Field Behavior

**Enabled When:** Experience Modification value is greater than 1
**Disabled When:** Experience Modification value equals 1
**Label Changes:** Asterisk appears/disappears based on enabled state

**Selection Impact Analysis:**
- **Field Enabled:** Required for form validation, contributes to rating effective date calculation
- **Field Disabled:** Not required, excluded from validation, values cleared automatically
- **Data Storage:** When disabled, related date fields are cleared to empty strings

### 1.33 User Selections/User Interactions

When the Experience Modification field value changes, the system immediately evaluates whether the date field should be enabled or disabled.

Users can only interact with the date picker when the Experience Modification is greater than 1, at which point date selection becomes required for form submission.

The system automatically clears stored date values when the field becomes disabled to maintain data consistency.

### 1.34 Conditional Validation Behavior

**Business Rule Enforced:**
- **Condition:** Experience Modification > 1
- **System Response:** Date field becomes required for validation

**Clearing Logic:**
1. System checks if Experience Modification equals 0 or 1
2. If true, system clears RatingEffectiveDate and ModificationProductionDate
3. Field becomes disabled and excluded from validation requirements

### 1.35 Data Storage

The selected date value contributes to multiple date fields: RatingEffectiveDate (top-level Quote), ModificationProductionDate (top-level Quote), and AnniversaryRatingEffectiveDate (state-level quotes).

When the field is disabled, all related date fields are cleared to empty strings.

### 1.36 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 47-51 (date picker control), ctl_WCP_Coverages.ascx.vb Lines 890-900 (enable/disable logic)

**Secondary Location:** Save method Lines 450-470 (date clearing logic), Populate method Lines 285-295 (field state management)

**External Dependencies:** BasicDatePicker control, AutoPostBack framework for real-time state changes

---

# 2.0 ENDORSEMENT COVERAGES

## 2.1 Inclusion of Sole Proprietors, Partners, and LLC Members Endorsement

### 2.11 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Inclusion of Sole Proprietors, Partners, and LLC Members (WC 00 03 10)(IN/IL)" OR "(IN/IL/KY)" (state list changes based on effective date)
- **Position:** Endorsements section, first position
- **Required Status:** Optional (user choice)
- **State Availability:** Available for Indiana, Illinois, and Kentucky (when multistate-capable effective date)

### 2.12 User Selections/User Interactions

When the endorsement checkbox for "Inclusion of Sole Proprietors" is selected, the system immediately displays a JavaScript alert providing required documentation guidance.

The checkbox selection is stored on the governing state quote object and applies the coverage to the entire policy structure.

When the checkbox is unchecked, the system displays a deselection confirmation dialog before clearing the related data and removing the coverage from the policy.

### 2.13 Application Page Requirements

When the Inclusion of Sole Proprietors checkbox is selected, the Application page displays an "Inclusion of Sole Proprietors, Partners & LLC Members" section where users must add individual inclusion records.

Each inclusion record requires:
- **NAME field** (Required) - Text input for individual name
- **TYPE field** (Required) - Dropdown selection for position/title type

**Validation Requirements:**
- If NAME field is blank, validation error displays: **"Missing Name"**
- If TYPE field is not selected, validation error displays: **"Missing Type"**

### 2.14 UI Alert Messages

**Alert 1: Documentation Requirement**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User selects Inclusion of Sole Proprietors checkbox
- **Alert Text:** **"Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter."**

**Alert 2: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Inclusion of Sole Proprietors checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

### 2.15 Data Storage

The checkbox selection stores HasInclusionOfSoleProprietorsPartnersOfficersAndOthers flag on the governing state quote object.

### 2.16 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 88-95 (checkbox control), ctl_WCP_Coverages.ascx.vb Lines 140-145 (JavaScript event attachment)

**Secondary Location:** vrWCP.js CoverageCheckboxChanged method Lines 35-65 (alert handling), Save method Lines 580-585 (data storage)

**External Dependencies:** Governing state quote determination logic, multistate effective date validation

---

## 2.2 Blanket Waiver of Subrogation Endorsement

### 2.21 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Blanket Waiver of Subrogation (WCP 1001)(IN/IL)"
- **Position:** Endorsements section, second position  
- **Required Status:** Optional (user choice)
- **State Availability:** Available for Indiana and Illinois states only
- **Conditional Visibility:** Hidden when only Kentucky is on quote

### 2.22 Conditional Visibility

**Visible When:** Quote contains Indiana or Illinois states
**Hidden When:** Quote contains only Kentucky state without Indiana or Illinois

### 2.23 User Selections/User Interactions

When users select the Blanket Waiver of Subrogation checkbox, the system stores the selection on the governing state quote object.

The checkbox becomes visible or hidden based on the state combination present on the quote, following state-specific availability rules.

When unchecked, the system displays standard deselection confirmation dialog before clearing the coverage data.

### 2.24 Data Storage

The checkbox selection stores BlanketWaiverOfSubrogation value as "4" when checked, empty string when unchecked, on the governing state quote object.

### 2.25 UI Alert Messages

**Alert: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Blanket Waiver of Subrogation checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

### 2.26 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 96-104 (checkbox control with conditional row), ctl_WCP_Coverages.ascx.vb Lines 250-260 (state visibility logic)

**Secondary Location:** vrWCP.js CoverageCheckboxChanged method Lines 35-65 (confirmation dialog), Save method Lines 590-600 (data storage with value "4")

**External Dependencies:** SubQuotesContainsState helper method, governing state quote logic

---

## 2.3 Waiver of Subrogation Endorsement

### 2.31 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Waiver of Subrogation (WC 00 03 13)(IN/IL)"
- **Position:** Endorsements section, third position
- **Required Status:** Optional (user choice)
- **State Availability:** Available for Indiana and Illinois states only
- **Progressive Disclosure:** Enables "Number of Waivers" text field when selected

### 2.32 User Experience & Validation

When users select the Waiver of Subrogation checkbox, the system immediately displays the "Number of Waivers" text input field through progressive disclosure.

The checkbox selection stores coverage data on the governing state quote and enables related validation requirements for the number field.

When unchecked, the system hides the Number of Waivers field and clears all related data after confirmation dialog.

### 2.33 Progressive Disclosure Requirements

When the Waiver of Subrogation checkbox is selected, the system displays additional fields requiring user input:

- **Number of Waivers** (Required when parent checkbox selected) - Numeric input for waiver count

### 2.34 Application Page Requirements

When the Waiver of Subrogation checkbox is selected, the Application page displays a "Waiver of Subrogation" section where users must add individual waiver records.

Each waiver record requires:
- **NAME field** (Required) - Text input for entity/individual name to be waived

**Validation Requirements:**
- If NAME field is blank, validation error displays: **"Missing Name"**

### 2.35 UI Alert Messages

**Alert: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Waiver of Subrogation checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

### 2.35 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 96-104 (checkbox control with progressive disclosure), ctl_WCP_Coverages.ascx.vb Lines 260-270 (parent-child field management)

**Secondary Location:** vrWCP.js CoverageCheckboxChanged method Lines 35-65 (visibility control logic), governing state quote data storage system

**External Dependencies:** Premium calculation system for waiver coverage cost integration

---

## 2.4 Number of Waivers

### 2.41 Field Specifications

- **Field Type:** Text input with numeric restriction
- **Business Label:** "*Number of Waivers" (asterisk indicates conditional requirement)
- **Position:** Endorsements section, nested under Waiver of Subrogation
- **Required Status:** Conditionally required - required only when parent Waiver of Subrogation checkbox is selected
- **Input Restriction:** Numeric characters only

### 2.42 Conditional Visibility Requirements

**Visible When:** Waiver of Subrogation checkbox is selected
**Hidden When:** Waiver of Subrogation checkbox is unchecked

### 2.43 Input Requirements

**Acceptable Range:** Positive integers greater than 0
**Format Requirements:** Numeric characters only via input filtering
**Validation Requirements:** Must be numeric value greater than 0 when parent checkbox selected

**Business Rules:**
- **Field Validation:** Required field validation when parent checkbox selected prevents form submission
- **Data Storage:** Numeric value contributes to waiver coverage configuration
- **Premium Impact:** Contributes to waiver premium calculation

### 2.44 User Experience & Validation

Users can only interact with this field when the parent Waiver of Subrogation checkbox is selected, at which point numeric input becomes required.

The system enforces numeric-only input through input filtering and validates positive integer values on form submission.

The field automatically becomes hidden and data is cleared when the parent checkbox is deselected.

### 2.45 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 105-109 (text input control with numeric filtering), ctl_WCP_Coverages.ascx.vb Lines 270-280 (conditional validation)

**Secondary Location:** vrWCP.js NumericInputFilter method Lines 95-105 (input filtering), field visibility control system

**External Dependencies:** Premium calculation system for waiver cost determination

---

## 2.5 Exclusion of Executive Officer Endorsement

### 2.51 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Exclusion of Executive Officer (WC 00 03 08)(IN)" OR "(IN/KY)" (state list changes based on effective date and available states)
- **Position:** Endorsements section, fifth position
- **Required Status:** Optional (user choice)
- **State Availability:** Available for Indiana and/or Kentucky states only
- **Conditional Visibility:** Hidden when quote contains neither Indiana nor Kentucky states

### 2.52 Conditional Visibility Requirements

**Visible When:** Quote contains Indiana state OR Kentucky state
**Hidden When:** Quote contains neither Indiana nor Kentucky state

### 2.53 User Experience & Validation

When users select the Exclusion of Executive Officer checkbox, the system stores the selection on the appropriate state quote (Indiana preferred, Kentucky if no Indiana).

The checkbox selection can trigger conditional display of informational guidance text based on Indiana state presence and multistate capability.

When unchecked, the system displays standard deselection confirmation dialog and may hide related informational text.

### 2.54 Application Page Requirements

When the Exclusion of Executive Officer checkbox is selected, the Application page displays an "Exclusion of Executive Officers" section where users must add individual named exclusion records.

Each Executive Officer exclusion record requires:
- **NAME field** (Required) - Text input for executive officer name

**Validation Requirements:**
- If NAME field is blank, validation error displays: **"Missing Name"**

### 2.55 State-Specific Business Logic Requirements

When the Exclusion of Executive Officer checkbox is selected, the system applies complex state prioritization logic:

- **Indiana Available:** Sets exclusion flag on Indiana state quote
- **Kentucky Only:** Sets exclusion flag on Kentucky state quote
- **Both Available:** Prioritizes Indiana state for the flag setting

### 2.56 UI Alert Messages

**Alert: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Exclusion of Executive Officer checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

### 2.57 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 110-118 (checkbox with multi-state logic), ctl_WCP_Coverages.ascx.vb Lines 280-295 (state prioritization)

**Secondary Location:** vrWCP.js StateDetection method Lines 110-120 (multi-state capability), conditional text display system

**External Dependencies:** State-specific regulatory compliance requirements, state quote data management across jurisdictions

---

## 2.6 Exclusion of Amish Workers Endorsement

### 2.61 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Exclusion of Amish Workers (WC 00 03 08)(IN)"
- **Position:** Endorsements section, sixth position
- **Required Status:** Optional (user choice)
- **State Availability:** Available for Indiana state only
- **Conditional Visibility:** Hidden when quote does not contain Indiana state

### 2.62 Conditional Visibility Requirements

**Visible When:** Quote contains Indiana state
**Hidden When:** Quote does not contain Indiana state

### 2.63 User Experience & Validation

When users select the Exclusion of Amish Workers checkbox, the system stores the selection specifically on the Indiana state quote.

The checkbox becomes visible only when Indiana state is present on the quote, maintaining state-specific coverage availability.

When unchecked, the system displays standard deselection confirmation dialog before clearing the coverage data.

### 2.64 Application Page Requirements

When the Exclusion of Amish Workers checkbox is selected, the Application page displays an "Exclusion of Amish Workers" section where users must add individual named exclusion records.

Each Amish Worker exclusion record requires:
- **NAME field** (Required) - Text input for worker name

**Validation Requirements:**
- If NAME field is blank, validation error displays: **"Missing Name"**

### 2.65 UI Alert Messages

**Alert: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Exclusion of Amish Workers checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

### 2.66 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 119-125 (Indiana state-specific checkbox), ctl_WCP_Coverages.ascx.vb Lines 295-305 (state detection)

**Secondary Location:** vrWCP.js IndianaStateValidation method Lines 125-135 (state quote data management), coverage deselection confirmation system

**External Dependencies:** Indiana regulatory compliance requirements for Amish worker exclusions

---

## 2.7 Exclusion of Sole Proprietors, Partners, Officers, LLC Members & Others (IL) Endorsement

### 2.71 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Exclusion of Sole Proprietors, Partners, Officers, LLC Members & others (WC 12 03 07)(IL)"
- **Position:** Endorsements section, seventh position
- **Required Status:** Optional (user choice)
- **State Availability:** Available for Illinois state only when multistate-capable effective date
- **Conditional Visibility:** Hidden when quote does not contain Illinois state or is not multistate-capable

### 2.72 Conditional Visibility Requirements

**Visible When:** Quote contains Illinois state AND is multistate-capable effective date
**Hidden When:** Quote does not contain Illinois state OR is not multistate-capable

### 2.73 User Experience & Validation

When users select the Exclusion of Sole Proprietors (IL) checkbox, the system stores the selection specifically on the Illinois state quote.

The checkbox becomes visible only when both Illinois state is present and the effective date is multistate-capable, maintaining version-specific availability.

When unchecked, the system displays standard deselection confirmation dialog before clearing the coverage data.

### 2.74 Application Page Requirements

When the Exclusion of Sole Proprietors (IL) checkbox is selected, the Application page displays an "Exclusion of Sole Proprietors, Partners, Officers, LLC Members & Others" section where users must add individual named exclusion records.

Each exclusion record requires:
- **NAME field** (Required) - Text input for individual name

**Validation Requirements:**
- If NAME field is blank, validation error displays: **"Missing Name"**

### 2.75 UI Alert Messages

**Alert: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Exclusion of Sole Proprietors (IL) checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

### 2.76 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 126-132 (Illinois state-specific checkbox), ctl_WCP_Coverages.ascx.vb Lines 305-315 (multistate capability detection)

**Secondary Location:** vrWCP.js IllinoisStateValidation method Lines 140-150 (state quote data management), version-specific coverage validation

**External Dependencies:** Illinois regulatory compliance requirements for exclusion endorsements

---

## 2.8 Rejection of Coverage Endorsement (KY) Endorsement

### 2.81 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Rejection of Coverage Endorsement (WC 16 03 01)(KY)"
- **Position:** Endorsements section, eighth position
- **Required Status:** Optional (user choice)
- **State Availability:** Available for Kentucky state only when effective date meets Kentucky WCP requirements
- **Conditional Visibility:** Hidden when quote does not contain Kentucky state or does not meet Kentucky effective date requirements

### 2.82 Conditional Visibility Requirements

**Visible When:** Quote contains Kentucky state AND effective date >= Kentucky WCP effective date OR quote governing state is Kentucky
**Hidden When:** Quote does not meet Kentucky availability requirements

### 2.83 User Experience & Validation

When users select the Rejection of Coverage Endorsement checkbox, the system stores the selection specifically on the Kentucky state quote.

The checkbox becomes visible only when Kentucky state is present and the effective date meets the Kentucky WCP rollout requirements, maintaining version-specific availability.

When unchecked, the system displays standard deselection confirmation dialog before clearing the coverage data.

### 2.84 Application Page Requirements

When the Rejection of Coverage Endorsement checkbox is selected, the Application page displays a "Rejection of Coverage Endorsement" section where users must add individual named rejection records.

Each rejection record requires:
- **NAME field** (Required) - Text input for individual name

**Validation Requirements:**
- If NAME field is blank, validation error displays: **"Missing Name"**

### 2.85 UI Alert Messages

**Alert: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Rejection of Coverage Endorsement checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

### 2.86 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 133-139 (Kentucky state-specific checkbox), ctl_WCP_Coverages.ascx.vb Lines 315-325 (effective date validation)

**Secondary Location:** vrWCP.js KentuckyStateValidation method Lines 155-165 (state quote data management), Kentucky WCP rollout configuration

**External Dependencies:** Kentucky regulatory compliance requirements for coverage rejection, Kentucky WCP program rollout timeline management

---

# 3.0 INTEGRATED COMPONENTS

## 3.1 Informational Guidance Text - Indiana State Requirements

### 3.11 Field Specifications

- **Field Type:** Conditional informational text with hyperlink
- **Business Label:** N/A (informational content, not user input)
- **Position:** Endorsements section, below Exclusion of Executive Officer checkbox
- **Display Trigger:** Exclusion of Executive Officer checkbox selected AND Indiana state present on quote
- **Content Type:** Regulatory compliance guidance (non-blocking informational text)

### 3.12 Conditional Visibility Requirements

**Visible When:** Exclusion of Executive Officer checkbox is checked AND Indiana state is present on quote
**Hidden When:** Exclusion of Executive Officer checkbox is unchecked OR Indiana state not present

### 3.13 User Experience & Validation

Users cannot directly interact with this informational text component, but its visibility is controlled by the Exclusion of Executive Officer checkbox state.

The hyperlink within the informational text opens in a new browser window/tab to provide access to the required state form.

The text serves as regulatory guidance to inform users of Indiana state documentation requirements when excluding officers from coverage.

### 3.14 Informational Content Requirements

**Complete Text Content:**
"The State of Indiana requires that you complete and submit form 36097 (Notice For Workers Compensation And Occupational Diseases Coverage) when excluding officers from workers compensation coverage. For your convenience this form can be found [here](configurable hyperlink). Please mail the form to the WC board as instructed, also submit a copy to your underwriter."

**Hyperlink Configuration:** Dynamic link from system configuration

### 3.15 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 140-148 (conditional informational text display), ctl_WCP_Coverages.ascx.vb Lines 325-335 (hyperlink configuration management)

**Secondary Location:** vrWCP.js IndianaInfoTextVisibility method Lines 170-180 (state detection logic), checkbox state monitoring system

**External Dependencies:** Indiana state regulatory form management system, underwriter communication system for form submission requirements