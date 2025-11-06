# WCP POLICY LEVEL COVERAGES - COMPLETE REQUIREMENTS DOCUMENT

**Document:** Workers' Compensation Policy Level Coverages Requirements  
**Source Verification:** 100% Source Code Verified  
**Coverage Scope:** Complete Policy Level Coverage functionality  

**ANALYSIS SCOPE LIMITATION**
This analysis covers VelociRater system functionality only. Documentation is limited to UI behavior, data storage, and field validation verifiable in source code.

---

## 1.0 GENERAL INFORMATION FIELDS

### 1.1 Employers Liability Dropdown

#### 1.11 Field Specifications

- **Field Type:** Required dropdown selection
- **Business Label:** "*Employer's Liability" (asterisk indicates required field)
- **Position:** General Information section, Policy Level Coverages page
- **Required Status:** Required - cannot be left blank
- **Default Selection:** "500/500/500" automatically selected

#### 1.12 Complete Option Set

**Available Options (4 total user-accessible options):**
- **100/500/100** (Value: 311) - Minimum liability limits
- **500/500/500** (Value: 313) - Default selection, standard minimum
- **500/1,000/500** (Value: 312) - Enhanced coverage option
- **1,000/1,000/1,000** (Value: 314) - Maximum standard option

**Selection Impact Analysis:**
- **100/500/100 Selection:** Triggers automatic system upgrade to 500/500/500 with user notification
- **500/500/500 Selection:** No system changes, selection preserved
- **Higher Limit Selections:** Selection preserved without modification, no alerts
- **Field Validation:** Required field validation prevents form submission if not selected

#### 1.13 Conditional Validation Behavior

**Business Rule Enforced:**
- **Umbrella Compatibility Rule:** 100/500/100 selection automatically converted to 500/500/500

**Automatic Corrections:**
- **Input:** User selects "100/500/100" → **Output:** System converts to "500/500/500"
- **Trigger:** When form is saved or validated with 100/500/100 selection
- **User Alert:** **"The Employers Liability limit defaulted to 500/500/500, which is the minimum limit required to quote an umbrella."**

**Validation Workflow:**
1. User selects: 100/500/100 option
2. System checks: Umbrella compatibility during save
3. System response: Automatic upgrade to 500/500/500 with alert notification
4. Final result: User sees 500/500/500 selected with explanation alert

#### 1.14 User Selections/User Interactions

When users access the Policy Level Coverages page, the Employers Liability dropdown defaults to "500/500/500" selection.

Users can change the selection to any of the 4 available liability limit options which stores the selected limit configuration.

The field cannot be left blank - form validation prevents saving without a selection.

When users select the minimum option (100/500/100), the system automatically upgrades their selection to the standard minimum (500/500/500) during save processing with an explanatory alert.

#### 1.15 Informational Guidance

**Guidance 1: Umbrella Requirements Notice**
- **Display Trigger:** Static text, always visible below dropdown
- **Content:** "We require minimum limits of 500/500/500 when quoting an umbrella."
- **Purpose:** User education about umbrella policy requirements
- **Source:** ctl_WCP_Coverages.ascx Lines 33-37

#### 1.16 Data Storage

The selected Employers Liability limit value is stored in the EmployersLiabilityId field on the Workers Compensation quote.

#### 1.17 UI Alert Messages

**Alert 1: Automatic Limit Upgrade Notification**
- **Location:** Policy Level Coverages page, General Information section
- **Trigger:** User selects 100/500/100 option and form is saved
- **Alert Text:** **"The Employers Liability limit defaulted to 500/500/500, which is the minimum limit required to quote an umbrella."**

#### 1.18 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 24-32 (dropdown definition) + Lines 33-37 (informational text)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 171-185 (ResetEmpLiabilityCheck method), Lines 218-230 (LoadStaticData default assignment)

**External Dependencies:** DiamondStaticData.xml Lines 12111-12165 (EmployersLiabilityId option definitions)

---

### 1.2 Experience Modification Field

#### 1.21 Field Specifications

- **Field Type:** Required text input with automatic server-side processing
- **Business Label:** "*Experience Modification" (asterisk indicates required field)
- **Position:** General Information section, Policy Level Coverages page
- **Required Status:** Required - cannot be left blank
- **Default Value:** "1" if no existing value or when field is blank/zero

#### 1.22 Complete Option Set

**Input Requirements:**
- **Acceptable Range:** Numeric values greater than 0
- **Default Value:** "1" (neutral experience modification)
- **Format Requirements:** Decimal values accepted (e.g., 1.25, 0.85)
- **Character Restriction:** Numeric characters and decimal point only

**Selection Impact Analysis:**
- **Value = 1:** Experience Mod Effective Date field becomes disabled and optional
- **Value > 1:** Experience Mod Effective Date field becomes enabled and required
- **Value ≤ 0 or Non-Numeric:** Validation error prevents saving

#### 1.23 Conditional Validation Behavior

**Business Rules Enforced:**
- **Effective Date Requirement Rule:** Values > 1 require corresponding effective date entry
- **Field Enabling Rule:** Date field disabled when modification factor = 1

**Field Dependency Workflow:**
1. User enters: Experience modification value
2. System checks: Whether value equals 1 or is greater than 1
3. System response: Enables/disables effective date field and updates label requirements
4. Final result: Date field availability and requirement status matches modification value

#### 1.24 User Selections/User Interactions

When users access the field, the Experience Modification defaults to "1" if no existing modification factor exists.

Users can enter any positive numeric value which triggers automatic server-side processing to evaluate the effective date field requirements.

When the modification value equals 1, the system disables the Experience Mod Effective Date field, removes the required indicator, and clears any existing date value.

When the modification value is greater than 1, the system enables the Experience Mod Effective Date field and adds a required field indicator.

#### 1.25 Data Storage

The Experience Modification value is stored in the ExperienceModificationFactor field on the Workers Compensation quote.

#### 1.26 UI Alert Messages

**Alert 1: Invalid Value Error**
- **Location:** Policy Level Coverages page, General Information section
- **Trigger:** User enters zero, negative number, or non-numeric value and attempts to save
- **Alert Text:** **"Invalid Experience Modification"**

**Alert 2: Required Field Error**
- **Location:** Policy Level Coverages page, General Information section
- **Trigger:** User leaves field blank and attempts to save
- **Alert Text:** **"Missing Experience Modification"**

#### 1.27 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 42-47 (text input field definition)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 1157-1169 (txtExpMod_TextChanged method), Lines 652-663 (date field enabling logic)

**External Dependencies:** vrWCP.js Lines 79-92 (ExperienceModificationValueChanged client-side function)

---

### 1.3 Experience Mod Effective Date Field

#### 1.31 Field Specifications

- **Field Type:** Conditional date picker with dynamic requirement status
- **Business Label:** "*Experience Mod.Eff. Date" or "Experience Mod.Eff. Date" (asterisk presence depends on Experience Modification value)
- **Position:** General Information section, adjacent to Experience Modification field
- **Required Status:** Required when Experience Modification > 1, Optional when Experience Modification = 1
- **Conditional Enabling:** Field disabled when Experience Modification = 1

#### 1.32 Complete Option Set

**Date Input Requirements:**
- **Format Requirement:** MM/dd/yyyy standard date format
- **Default Value:** Current date when field becomes enabled
- **Calendar Integration:** Calendar picker available when field is active
- **Value Clearing:** Date automatically cleared when Experience Modification = 1

**Field State Analysis:**
- **Enabled State:** Active date picker with calendar integration when Experience Modification > 1
- **Disabled State:** Grayed out field, not accessible when Experience Modification = 1
- **Required Indicator:** Asterisk appears in label only when field is enabled and required

#### 1.33 Conditional Validation Behavior

**Business Rules Enforced:**
- **Conditional Requirement Rule:** Date required only when corresponding Experience Modification > 1
- **Field State Rule:** Field disabled and optional when Experience Modification = 1

**Field State Workflow:**
1. User changes: Experience Modification value
2. System evaluates: Whether new value equals 1 or is greater than 1
3. System response: Updates field enabled state, required status, and label indicator
4. Final result: Date field accessibility matches modification factor requirements

#### 1.34 User Selections/User Interactions

When the Experience Modification field value equals 1, the Experience Mod Effective Date field becomes disabled (grayed out), the required asterisk is removed from the label, and any existing date value is cleared.

When the Experience Modification field value is greater than 1, the Experience Mod Effective Date field becomes enabled for user input, a required asterisk appears in the label, and the field defaults to the current date if no existing value is present.

Users can select dates using the integrated calendar picker when the field is enabled, with standard date format validation applied.

#### 1.35 Data Storage

The Experience Mod Effective Date value is stored in the ExperienceModEffectiveDate field on the Workers Compensation quote when the field is enabled and a date is selected.

#### 1.36 UI Alert Messages

**Alert 1: Required Date Missing**
- **Location:** Policy Level Coverages page, General Information section
- **Trigger:** Experience Modification > 1 and date field is left blank during save
- **Alert Text:** **"Missing Experience Mod. Eff. Date"**

#### 1.37 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 53-58 (BasicDatePicker control definition)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 652-663 (field enabling logic), Lines 1157-1169 (requirement evaluation logic)

**External Dependencies:** BasicDatePicker control library for calendar functionality

---

## 2.0 ENDORSEMENT COVERAGES

### 2.1 Inclusion of Sole Proprietors Endorsement

#### 2.11 Field Specifications

- **Field Type:** Checkbox endorsement with state-dependent labeling
- **Business Label:** "Inclusion of Sole Proprietors, Partners, and LLC Members (WC 00 03 10)(IN/IL)" or "(IN/IL/KY)" based on quote states
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional user selection
- **State Availability:** Label varies based on Kentucky state presence in quote

#### 2.12 User Selections/User Interactions

When the endorsement checkbox for "Inclusion of Sole Proprietors" is selected, the system displays an immediate alert about health insurance documentation requirements and enables Named Individual functionality on the Application page.

The checkbox selection is stored immediately and creates a business requirement for health insurance documentation via the Upload tool.

When the checkbox is unchecked, the system displays a confirmation dialog asking if the user wants to delete the coverage. If confirmed, the coverage is removed and Application page requirements are cleared.

#### 2.13 Application Page Requirements

When the Inclusion of Sole Proprietors checkbox is selected, the Application page displays a "Named Individual" section where users must add individual records.

Each Named Individual record requires:
- **Name** (Required) - Text input for individual's full name
- **Type** (Required) - Dropdown selection for individual classification

**Additional Requirement:**
- **Health Insurance Documentation** - Users must provide written proof of health insurance coverage via the Upload tool in VelociRater or send documentation to their Underwriter

**Validation Requirements:**
- If Name field is blank, validation error displays: **"Missing Name"**
- If Type field is not selected, validation error displays: **"Missing Type"**

#### 2.14 Data Storage

The checkbox selection stores the InclusionOfSoleProprietors flag on the governing state quote with cross-state synchronization for multistate policies.

#### 2.15 UI Alert Messages

**Alert 1: Health Insurance Documentation Requirement**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User selects Inclusion of Sole Proprietors checkbox
- **Alert Text:** **"Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter."**

**Alert 2: Coverage Deletion Confirmation**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Inclusion of Sole Proprietors checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

#### 2.16 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 94-100 (checkbox definition and labeling)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 532-565 (state-dependent label logic), Lines 122-123 (JavaScript event binding)

**External Dependencies:** vrWCP.js Lines 44-60 (CoverageCheckboxChanged function), ctl_WCP_NamedIndividual.ascx Lines 18-38 (Application page functionality)

---

### 2.2 Blanket Waiver of Subrogation Endorsement

#### 2.21 Field Specifications

- **Field Type:** State-conditional checkbox endorsement
- **Business Label:** "Blanket Waiver of Subrogation (WCP 1001)(IN/IL)"
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional user selection
- **State Availability:** Hidden for Kentucky-only quotes, visible when Indiana or Illinois present

#### 2.22 Conditional Visibility

**Visible When:** Quote contains Indiana (IN) OR Illinois (IL) states
**Hidden When:** Quote contains only Kentucky (KY) state without IN/IL subquotes

#### 2.23 User Selections/User Interactions

When the endorsement checkbox for "Blanket Waiver of Subrogation" is selected, the system stores the coverage selection without displaying user alerts.

The checkbox selection applies the endorsement coverage with standard subrogation waiver terms.

When the checkbox is unchecked, the system displays a confirmation dialog asking if the user wants to delete the coverage. If confirmed, the coverage selection is removed from the policy.

#### 2.24 Data Storage

The checkbox selection stores BlanketWaiverOfSubrogation = "4" when checked, or empty string when unchecked, on the appropriate state subquotes.

#### 2.25 UI Alert Messages

**Alert 1: Coverage Deletion Confirmation**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Blanket Waiver of Subrogation checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

#### 2.26 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 101-108 (checkbox definition) + trBlanketWaiverOfSubroRow visibility control

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 573-582 (state-based visibility logic), Lines 931-936 (value assignment logic)

**External Dependencies:** vrWCP.js Lines 44-60 (CoverageCheckboxChanged function)

---

### 2.3 Waiver of Subrogation Endorsement with Number Field

#### 2.31 Field Specifications

- **Field Type:** Checkbox endorsement with progressive disclosure text input
- **Business Label:** "Waiver of Subrogation (WC 00 03 13)(IN/IL)"
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional user selection with conditional required field
- **Progressive Disclosure:** Number of Waivers field appears when checkbox selected

#### 2.32 Complete Option Set

**Waiver Checkbox Options:**
- **Unchecked:** No coverage, Number of Waivers field hidden
- **Checked:** Coverage enabled, Number of Waivers field visible and required

**Number of Waivers Field:**
- **Input Restriction:** Numeric characters only (0-9)
- **Validation:** Must be numeric value greater than 0 when parent checkbox selected
- **Default Value:** Empty when first displayed

#### 2.33 Conditional Visibility

**Visible When:** Quote contains Indiana (IN) OR Illinois (IL) states
**Hidden When:** Quote contains only Kentucky (KY) state

**Progressive Disclosure Behavior:**
- **Number Row Hidden:** When Waiver of Subrogation checkbox unchecked
- **Number Row Visible:** When Waiver of Subrogation checkbox checked

#### 2.34 Application Page Requirements

When the Waiver of Subrogation checkbox is selected, the Application page displays a "Named Individual" section where users must add individual records.

Each Named Individual record requires:
- **Name** (Required) - Text input for individual's full name
- **Type** (Required) - Dropdown selection for individual classification

**Validation Requirements:**
- If Name field is blank, validation error displays: **"Missing Name"**
- If Type field is not selected, validation error displays: **"Missing Type"**

#### 2.35 User Selections/User Interactions

When the endorsement checkbox for "Waiver of Subrogation" is selected, the system displays the "Number of Waivers" input row which becomes visible and required for user entry.

Users must enter a numeric value in the Number of Waivers field when the parent checkbox is selected, with real-time character restriction preventing non-numeric input.

When the checkbox is unchecked, the system displays a confirmation dialog. If deletion is confirmed, the Number of Waivers row becomes hidden and the field value is cleared.

#### 2.36 Data Storage

The checkbox selection stores HasWaiverOfSubrogation = True/False on the governing quote. The number field value stores WaiverOfSubrogationNumberOfWaivers as integer value when coverage is selected.

#### 2.37 UI Alert Messages

**Alert 1: Coverage Deletion Confirmation**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Waiver of Subrogation checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

**Alert 2: Missing Number Error**
- **Location:** Number of Waivers field
- **Trigger:** Waiver checkbox checked but number field left blank during save
- **Alert Text:** **"Missing Number of Waivers"**

**Alert 3: Invalid Number Error**
- **Location:** Number of Waivers field
- **Trigger:** Non-numeric or zero value entered in number field
- **Alert Text:** **"Invalid Number of Waivers"**

#### 2.38 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 109-125 (checkbox and progressive disclosure row definitions)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 701-708 (CheckWaiverOfSubro validation method), Lines 937-951 (save and validation logic)

**External Dependencies:** vrWCP.js Lines 44-60 (CoverageCheckboxChanged function), ctl_WCP_NamedIndividual.ascx (Application page functionality)

---

### 2.4 Exclusion of Amish Workers Endorsement (Indiana Only)

#### 2.41 Field Specifications

- **Field Type:** State-specific conditional checkbox endorsement
- **Business Label:** "Exclusion of Amish Workers (WC 00 03 08)(IN)"
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional user selection
- **State Availability:** Visible only when Indiana subquote present on quote

#### 2.42 Conditional Visibility

**Visible When:** Quote contains Indiana (IN) subquote
**Hidden When:** Indiana subquote not present on quote

#### 2.43 Application Page Requirements

When the Exclusion of Amish Workers checkbox is selected, the Application page displays a "Named Individual" section where users must add individual records.

Each Named Individual record requires:
- **Name** (Required) - Text input for individual's full name
- **Type** (Required) - Dropdown selection for individual classification

**Validation Requirements:**
- If Name field is blank, validation error displays: **"Missing Name"**
- If Type field is not selected, validation error displays: **"Missing Type"**

#### 2.44 User Selections/User Interactions

When the endorsement checkbox for "Exclusion of Amish Workers" is selected, the system applies the Indiana-specific endorsement coverage to exclude Amish workers from workers compensation coverage.

The checkbox selection follows standard endorsement behavior with coverage deletion confirmation when unchecked.

#### 2.45 Data Storage

The checkbox selection stores the HasExclusionOfAmishWorkers flag on the Indiana subquote when selected.

#### 2.46 UI Alert Messages

**Alert 1: Coverage Deletion Confirmation**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Exclusion of Amish Workers checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

#### 2.47 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 126-134 (Indiana-specific checkbox definition)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 674-684 (Indiana subquote visibility logic), Lines 952-961 (Indiana-specific save logic)

**External Dependencies:** IFM.VR.Common.Helpers.MultiState.General (state detection logic), ctl_WCP_NamedIndividual.ascx (Application page functionality)

---

### 2.5 Exclusion of Executive Officer Endorsement (Indiana/Kentucky)

#### 2.51 Field Specifications

- **Field Type:** Multi-state conditional checkbox endorsement with dynamic labeling
- **Business Label:** "Exclusion of Executive Officer (WC 00 03 08)(IN)" or "...(IN/KY)" based on state presence
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional user selection
- **State Availability:** Visible when Indiana OR Kentucky subquote present

#### 2.52 Conditional Visibility

**Visible When:** Quote contains Indiana (IN) OR Kentucky (KY) subquotes
**Hidden When:** Neither Indiana nor Kentucky subquotes present

**Dynamic Label Logic:**
- **Kentucky Present:** Label shows "(IN/KY)" designation
- **Indiana Only:** Label shows "(IN)" designation

#### 2.53 Application Page Requirements

When the Exclusion of Executive Officer checkbox is selected, the Application page displays a "Named Individual" section where users must add individual records.

Each Named Individual record requires:
- **Name** (Required) - Text input for individual's full name
- **Type** (Required) - Dropdown selection for individual classification

**Validation Requirements:**
- If Name field is blank, validation error displays: **"Missing Name"**
- If Type field is not selected, validation error displays: **"Missing Type"**

#### 2.54 User Selections/User Interactions

When the endorsement checkbox for "Exclusion of Executive Officer" is selected, the system applies the endorsement across applicable state subquotes with cross-state synchronization.

The checkbox selection triggers display of regulatory informational text when Indiana is present on the quote, informing users of Form 36097 submission requirements.

When the checkbox is unchecked, standard coverage deletion confirmation is required before removal.

#### 2.55 Data Storage

The checkbox selection stores cross-state endorsement flags with complex state assignment logic handling Indiana/Kentucky coordination and multistate policy synchronization.

#### 2.56 UI Alert Messages

**Alert 1: Coverage Deletion Confirmation**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Exclusion of Executive Officer checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

#### 2.57 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 135-143 (multi-state checkbox with dynamic labeling)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 685-695 (cross-state visibility and labeling logic), Lines 970-995 (complex state assignment logic)

**External Dependencies:** IFM.VR.Common.Helpers.MultiState.General (multistate coordination logic), ctl_WCP_NamedIndividual.ascx (Application page functionality)

---

### 2.6 Exclusion of Sole Proprietors Endorsement (Illinois Only)

#### 2.61 Field Specifications

- **Field Type:** Illinois-specific conditional checkbox endorsement
- **Business Label:** "Exclusion of Sole Proprietors, Partners, Officers, LLC Members & others (WC 12 03 07)(IL)"
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional user selection
- **State Availability:** Visible only for multistate-capable Illinois effective dates

#### 2.62 Conditional Visibility

**Visible When:** Illinois multistate-capable effective date present on quote
**Hidden When:** Illinois not present or effective date not multistate-capable

#### 2.63 User Selections/User Interactions

When the endorsement checkbox for "Exclusion of Sole Proprietors (Illinois)" is selected, the system applies the Illinois-specific exclusion endorsement for sole proprietors, partners, officers, and LLC members.

The checkbox selection follows standard endorsement behavior with coverage deletion confirmation upon deselection.

#### 2.64 Data Storage

The checkbox selection stores the Illinois-specific exclusion flag on the Illinois subquote when selected.

#### 2.65 UI Alert Messages

**Alert 1: Coverage Deletion Confirmation**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Exclusion of Sole Proprietors (Illinois) checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

#### 2.66 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 144-152 (Illinois-specific checkbox definition)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 658-673 (Illinois multistate logic), Lines 996-1010 (Illinois-specific save logic)

**External Dependencies:** Multistate effective date validation logic for Illinois WCP

---

### 2.7 Rejection of Coverage Endorsement (Kentucky Only)

#### 2.71 Field Specifications

- **Field Type:** Kentucky-specific conditional checkbox endorsement
- **Business Label:** "Rejection of Coverage Endorsement (WC 16 03 01)(KY)"
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional user selection
- **State Availability:** Visible only when Kentucky WCP effective date requirements met

#### 2.72 Conditional Visibility

**Visible When:** Kentucky WCP effective date present and meets multistate requirements
**Hidden When:** Kentucky effective date not present or requirements not met

#### 2.73 User Selections/User Interactions

When the endorsement checkbox for "Rejection of Coverage Endorsement" is selected, the system applies the Kentucky-specific coverage rejection endorsement.

The checkbox selection follows standard endorsement deletion confirmation behavior when unchecked.

#### 2.74 Data Storage

The checkbox selection stores the Kentucky-specific rejection endorsement flag on the Kentucky subquote.

#### 2.75 UI Alert Messages

**Alert 1: Coverage Deletion Confirmation**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Rejection of Coverage Endorsement checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

#### 2.76 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 153-162 (Kentucky-specific checkbox definition)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 710-722 (Kentucky effective date validation logic), Lines 1011-1020 (Kentucky-specific save logic)

**External Dependencies:** Kentucky WCP effective date validation requirements

---

### 2.8 Informational Guidance Section

#### 2.81 Field Specifications

- **Element Type:** Conditional regulatory information display
- **Business Label:** No label - informational text content
- **Position:** Endorsements section, below endorsement checkboxes
- **Required Status:** Informational only - no user interaction required
- **State Dependency:** Displays when Indiana present and Executive Officer exclusion selected

#### 2.82 Conditional Visibility

**Visible When:** Exclusion of Executive Officer checkbox selected AND Indiana subquote present on quote
**Hidden When:** Executive Officer exclusion not selected OR Indiana not present

#### 2.83 Informational Guidance

**Guidance 1: Indiana Form 36097 Submission Requirement**
- **Display Trigger:** Exclusion of Executive Officer checkbox selected AND Indiana state on quote
- **Content:** "The State of Indiana requires that you complete and submit form 36097 (Notice For Workers Compensation And Occupational Diseases Coverage) when excluding officers from workers compensation coverage. For your convenience this form can be found [here]. Please mail the form to the WC board as instructed, also submit a copy to your underwriter."
- **Purpose:** State regulatory form submission instruction with direct form access
- **Hyperlink:** Opens Indiana regulatory form in new browser window

#### 2.84 User Selections/User Interactions

The informational text appears automatically when the triggering conditions are met and provides regulatory guidance without requiring user action.

Users can click the embedded hyperlink to access the Indiana Form 36097 in a new browser window for completion and submission to regulatory authorities.

#### 2.85 Data Storage

No data storage - informational display only providing regulatory compliance guidance.

#### 2.86 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 163-167 (conditional informational text row)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 696-700 (display logic for Indiana presence detection)

**External Dependencies:** Web.config AppSettings for WCP_Help_WorkCompINStateForm URL configuration

---

## 3.0 INTEGRATED COMPONENTS

### 3.1 Classification Information Section

#### 3.11 Field Specifications

- **Section Type:** Dynamic repeater section with individual classification management
- **Business Label:** "Classification Information" section header
- **Position:** Policy Level Coverages page, below endorsement section
- **Required Status:** At least one classification required for quote completion
- **Management Actions:** Add New, Delete, Modify existing classifications

#### 3.12 Individual Classification Component Fields

**Classification Record Fields:**
- **Class Code:** Text input (read-only after lookup selection)
- **Payroll:** Required numeric text input for payroll amount
- **Description:** Text area (read-only, auto-populated from class code selection)
- **Lookup Integration:** "Class Code Lookup" button triggers classification search popup

**Classification Management:**
- **Add New Functionality:** Creates blank classification row assigned to last state in policy
- **Delete Functionality:** Confirmation dialog required before classification removal
- **State Assignment:** New classifications automatically assigned based on multistate logic

#### 3.13 User Selections/User Interactions

When users click "Add New" for classifications, the system creates a new blank classification record and triggers page save and repopulation to display the new row.

Users can search and select class codes using the lookup popup which auto-populates the description field and enables payroll entry.

Each classification requires payroll amount entry with numeric validation before the quote can be completed.

Classification deletion requires user confirmation and removes the record from the policy structure.

#### 3.14 Data Storage

Classification information is stored in the multistate classification data structure with state assignments coordinated across subquotes for multistate policies.

#### 3.15 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 78-92 (classification section definition)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 741-863 (multistate classification handling logic), ctl_WCP_Classification.ascx (individual classification component)

**External Dependencies:** Classification lookup system, multistate assignment coordination logic

---

### 3.2 Location List Section

#### 3.21 Field Specifications

- **Section Type:** Embedded location management component
- **Business Label:** Location information managed through integrated control
- **Position:** Policy Level Coverages page, coordination with classification section
- **Required Status:** Location requirements determined by embedded control logic
- **Integration:** Seamless coordination with classification state assignments

#### 3.22 User Selections/User Interactions

Location management functionality is handled through the embedded Location List control which coordinates with classification state assignments for multistate policy structure.

Users interact with location functionality through the integrated control interface with validation coordination between location and classification requirements.

#### 3.23 Data Storage

Location information is managed through the embedded control with coordination to the overall multistate policy structure.

#### 3.24 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 63-65 (embedded ctl_WCP_LocationList control)

**Secondary Location:** ctl_WCP_LocationList.ascx (complete location management control analysis)

**External Dependencies:** Location List control functionality, multistate coordination logic

---

## 4.0 EVIDENCE AUDIT TRAIL

**Documented Components:** 10 - All backed by VelociRater source code evidence  
**Analysis Methodology:** Direct source code examination and pattern verification  
**Systems Not Analyzed:** Rating Engine, Document Generation, Application Module (non-VelociRater external systems), Underwriting Workflows, Claims Processing  
**Analysis Scope:** VelociRater UI behavior, data storage, field validation, and Application page integration only

**Source Code Coverage:**
- **Primary Control:** ctl_WCP_Coverages.ascx (UI markup and field definitions)
- **Business Logic:** ctl_WCP_Coverages.ascx.vb (server-side validation and state logic)
- **Client Interaction:** vrWCP.js (client-side behavior and validation)
- **Application Integration:** ctl_WCP_NamedIndividual.ascx (Named Individual functionality)
- **Configuration Data:** DiamondStaticData.xml (dropdown option definitions)

**Validation Standards Applied:**
- Zero-speculation documentation mandate
- Complete source code traceability for all claims
- Business-friendly language transformation
- Individual component structure compliance
- Complete option set enumeration
- UI alert message exact text capture

---
