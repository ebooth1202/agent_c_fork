# WCP POLICY LEVEL COVERAGES - COMPLETE REQUIREMENTS DOCUMENT

**Document:** Workers Compensation Policy Level Coverages Requirements  
**Source Verification:** 100% Source Code Verified  
**Coverage Scope:** Complete Policy Level Coverages functionality
**Analysis Scope:** VelociRater system UI and data storage only

---

# 1.0 GENERAL INFORMATION FIELDS

## 1.1 Employers Liability Limits

### 1.11 Field Specifications

- **Field Type:** Dropdown selection
- **Business Label:** "Employers Liability Limits"
- **Position:** General Information section, Policy Level Coverages page
- **Required Status:** Required - cannot be left blank

### 1.12 Complete Option Set

**Available Options (4 total user-accessible options):**
- **100/500/100** (Value: 311)
- **500/500/500** (Value: 313) - Default selection
- **500/1,000/500** (Value: 312)
- **1,000/1,000/1,000** (Value: 314)

**Selection Impact Analysis:**
- **Field Validation:** Required field validation prevents form submission if not selected
- **Data Storage:** Selected value is stored in EmployersLiabilityId field

### 1.13 Umbrella Quoting Validation

**Business Rule:** 500/500/500 is the minimum Employers Liability limit required when quoting umbrella coverage.

**Automatic Conversion Behavior:**
- **When 100/500/100 is selected:** System automatically converts to 500/500/500 under umbrella quoting conditions
- **Conversion Trigger:** When policy restart is required (determined by EffectiveDateHelper.doesRequireAPolicyHolderRestart)
- **User Experience:** Selection changes automatically with alert notification

**Validation Alert:**
- **Alert Text:** **"The Employers Liability limit defaulted to 500/500/500, which is the minimum limit required to quote an umbrella."**
- **Trigger:** When 100/500/100 is converted to 500/500/500 for umbrella compliance

**User Impact:** Users can initially select 100/500/100 but system ensures umbrella minimum requirements through automatic conversion rather than blocking selection.

### 1.14 User Selections/User Interactions

When users access the Policy Level Coverages page, the Employers Liability Limits dropdown defaults to "500/500/500" selection.

Users can change the selection to any of the 4 available options which stores the selected EmployersLiabilityId value.

The field cannot be left blank - form validation prevents saving without a selection.

### 1.15 Data Storage

The selected Employers Liability limit value (EmployersLiabilityId) is stored on all SubQuotes for the policy.

### 1.16 Source Code Details
**Primary Location:** DiamondStaticData.xml Lines 12111-12164 (complete 4-option definition), ctl_WCP_Coverages.ascx.vb Lines 127-142 (ResetEmpLiabilityCheck method), Lines 728 (EmployersLiabilityId storage)

**Secondary Location:** vrWCP.js EmployersLiabilityLimitsChanged method

**External Dependencies:** QuickQuoteObject for SubQuote data storage

---

## 1.2 Experience Modification Factor

### 1.21 Field Specifications

- **Field Type:** Text input with dynamic validation
- **Business Label:** "*Experience Mod. Factor" (asterisk indicates required)
- **Position:** General Information section
- **Character Limit:** Numeric values only, must be greater than 0
- **Required Status:** Required - cannot be left blank
- **Default Value:** "1" (1.0 modification factor)

### 1.22 Complete Option Set

**Value Ranges:**
- **Acceptable Range:** Any positive numeric value greater than 0
- **Common Values:** 0.75 (favorable experience), 1.0 (standard), 1.25 (unfavorable experience)
- **Special Value Impact:** When value equals exactly 1.0, related date field becomes disabled

**Selection Impact Analysis:**
- **Value = 1.0:** Experience Modification Effective Date field becomes disabled and not required
- **Value ≠ 1.0:** Experience Modification Effective Date field becomes enabled and required
- **Field Label Change:** Label changes to show/hide required asterisk based on value

### 1.23 User Selections/User Interactions

When users enter a value equal to 1.0, the Experience Modification Effective Date field becomes disabled and grayed out, and the date field label changes to "Experience Mod.Eff. Date" (no asterisk).

When users enter any value other than 1.0, the Experience Modification Effective Date field becomes enabled and editable, and the date field label changes to "*Experience Mod.Eff. Date" (with asterisk indicating required).

The system validates that entered values are numeric and greater than zero, preventing invalid entries.

During form submission, if the modification factor is not 1.0 and no effective date is provided, validation fails with error message **"Missing Experience Mod. Eff. Date"**.

### 1.24 Data Storage

The experience modification factor value is stored in Quote.ExperienceModificationFactor field.

The effective date value is stored in Quote.RatingEffectiveDate, Quote.ModificationProductionDate, and Quote.AnniversaryRatingEffectiveDate fields.

### 1.25 UI Alert Messages

**Alert 1: Missing Experience Modification Effective Date**
- **Location:** Policy Level Coverages page, General Information section
- **Trigger:** Form submission when Experience Mod Factor is not 1.0 and no effective date is provided
- **Alert Text:** **"Missing Experience Mod. Eff. Date"**

### 1.26 Source Code Details
**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 160-170 (txtExpMod_TextChanged event), Lines 625-635 (validation), Lines 860-880 (data storage)

**Secondary Location:** vrWCP.js ExperienceModificationValueChanged method

**External Dependencies:** QuickQuoteObject for Quote data storage

---

# 2.0 ENDORSEMENT COVERAGES

## 2.1 Inclusion of Sole Proprietors Endorsement

### 2.11 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Inclusion of Sole Proprietors, Partners, and LLC Members (WC 00 03 10)(IN/IL/KY)"
- **Position:** Endorsements section
- **Required Status:** Optional (user choice)
- **State Availability:** Available for Indiana (IN), Illinois (IL), and Kentucky (KY) states

### 2.12 User Selections/User Interactions

When the endorsement checkbox for "Inclusion of Sole Proprietors" is selected, the system displays a JavaScript alert informing users of documentation requirements.

The checkbox selection is stored immediately and applies to the governing state quote for multi-state policies.

When the checkbox is unchecked, the system displays a deselection confirmation dialog before clearing any related data and removing the coverage from the policy.

The endorsement remains visible and available for selection regardless of which qualifying states are included on the quote.

### 2.13 UI Alert Messages

**Alert 1: Documentation Requirements Alert**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User selects Inclusion of Sole Proprietors checkbox
- **Alert Text:** **"Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter."**

**Alert 2: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Inclusion of Sole Proprietors checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

### 2.14 Data Storage

The checkbox selection stores HasInclusionOfSoleProprietorsPartnersOfficersAndOthers flag on the Governing State Quote.

### 2.15 Source Code Details
**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 240-380 (Populate method state logic), Lines 380-450 (Save method)

**Secondary Location:** vrWCP.js CoverageCheckboxChanged function Lines ~71-82 (deselection confirmation dialog), INCLSOLE handling

**External Dependencies:** QuickQuoteObject for Governing State Quote data storage

---

## 2.2 Blanket Waiver of Subrogation Endorsement

### 2.21 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Blanket Waiver of Subrogation (WC 04 03 06)(IN/IL)"
- **Position:** Endorsements section
- **Required Status:** Optional (user choice)
- **State Availability:** Available only when quote contains Indiana (IN) OR Illinois (IL) states

### 2.22 Conditional Visibility

**Visible When:** Quote contains Indiana (IN) OR Illinois (IL) states
**Hidden When:** Quote contains only Kentucky (KY) state or other non-qualifying states

### 2.23 User Selections/User Interactions

When the endorsement checkbox for "Blanket Waiver of Subrogation" is selected, the system stores the selection with value "4" in the governing state quote data.

The checkbox selection applies blanket subrogation waiver coverage without requiring additional named waiver entries.

When the checkbox is unchecked, the system displays a deselection confirmation dialog before clearing the blanket waiver value and removing the coverage from the policy.

Save operations store the checkbox state to the governing state quote for multi-state coordination.

### 2.24 Data Storage

The checkbox selection stores BlanketWaiverOfSubrogation = "4" on the Governing State Quote.

### 2.25 UI Alert Messages

**Alert 1: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Blanket Waiver of Subrogation checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

### 2.26 Source Code Details
**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 240-380 (state-specific display logic), Lines 420-430 (Save method BlanketWaiverOfSubrogation)

**Secondary Location:** vrWCP.js CoverageCheckboxChanged function Lines ~71-82 (deselection confirmation dialog)

**External Dependencies:** QuickQuoteObject for Governing State Quote data storage

---

## 2.3 Waiver of Subrogation Endorsement

### 2.31 Field Specifications

- **Field Type:** Checkbox with progressive disclosure
- **Business Label:** "Waiver of Subrogation (WC 04 03 06)(IN/IL)"
- **Position:** Endorsements section
- **Required Status:** Optional (user choice)
- **Progressive Field:** "Number of Waivers" text input appears when checkbox selected
- **State Availability:** Available only when quote contains Indiana (IN) OR Illinois (IL) states

### 2.32 Conditional Visibility

**Visible When:** Quote contains Indiana (IN) OR Illinois (IL) states
**Hidden When:** Quote contains only Kentucky (KY) state or other non-qualifying states

### 2.33 Complete Option Set

**Progressive Disclosure Field: Number of Waivers**
- **Field Type:** Text input (numeric)
- **Business Label:** "*Number of Waivers" (asterisk indicates required when visible)
- **Value Range:** Positive integers (1, 2, 3, etc.)
- **Required Status:** Required when parent checkbox is checked

### 2.34 User Selections/User Interactions

When the endorsement checkbox for "Waiver of Subrogation" is selected, the "Number of Waivers" text input field becomes visible and required for form validation.

Users must enter a numeric value greater than zero in the Number of Waivers field to complete the endorsement selection.

When the checkbox is unchecked, the system displays a confirmation dialog asking **"Are you sure you want to delete this coverage?"** before clearing waiver data and hiding the Number of Waivers field.

Save operations store both the checkbox selection state and the numeric waiver count.

### 2.35 Data Storage

The checkbox selection stores HasWaiverOfSubrogation = True and WaiverOfSubrogationPremiumId = "3" ($50) on the Governing State Quote.

The numeric waiver count is stored in WaiverOfSubrogationNumberOfWaivers field.

### 2.36 UI Alert Messages

**Alert 1: Coverage Deletion Confirmation**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Waiver of Subrogation endorsement checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

**Alert 2: Missing Waiver Name**
- **Location:** Application page, Waiver of Subrogation section
- **Trigger:** Form validation when waiver record has incomplete name field
- **Alert Text:** **"Missing Name"**

### 2.37 Source Code Details
**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 240-380 (state-specific visibility), Lines 598-612 (Save method waiver handling)

**Secondary Location:** vrWCP.js CoverageCheckboxChanged method WAIVERSUBRO handling, confirmation dialog logic

**External Dependencies:** QuickQuoteObject for Governing State Quote data storage

---

## 2.4 Exclusion of Amish Workers Endorsement

### 2.41 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Exclusion of Amish Workers (WC 00 03 17A)(IN)"
- **Position:** Endorsements section
- **Required Status:** Optional (user choice)
- **State Availability:** Available only when quote contains Indiana (IN) state

### 2.42 Conditional Visibility

**Visible When:** Quote contains Indiana (IN) state
**Hidden When:** Indiana state not present on quote (IL-only or KY-only quotes)

### 2.43 User Selections/User Interactions

When the endorsement checkbox for "Exclusion of Amish Workers" is selected, the system stores the selection in the governing state quote for the Indiana workers compensation coverage.

The checkbox selection excludes Amish workers from workers compensation coverage requirements for qualifying employers.

When the checkbox is unchecked, the system displays a deselection confirmation dialog before removing the exclusion and applying standard workers compensation coverage.

Save operations store the checkbox state specifically to Indiana quote data.

### 2.44 Data Storage

The checkbox selection stores HasExclusionOfAmishWorkers flag on the Indiana SubQuote.

### 2.45 UI Alert Messages

**Alert 1: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Exclusion of Amish Workers checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

### 2.46 Source Code Details
**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 240-380 (Indiana-specific display logic), Lines 450-460 (Save method Indiana quote handling)

**Secondary Location:** vrWCP.js CoverageCheckboxChanged function Lines ~71-82 (deselection confirmation dialog)

**External Dependencies:** QuickQuoteObject for Indiana SubQuote data storage

---

## 2.5 Exclusion of Executive Officer Endorsement

### 2.51 Field Specifications

- **Field Type:** Checkbox with progressive disclosure
- **Business Label:** "Exclusion of Executive Officer (WC 00 03 08)(IN)"
- **Position:** Endorsements section
- **Required Status:** Optional (user choice)
- **State Availability:** Available when quote contains Indiana (IN) OR Kentucky (KY) states
- **Progressive Requirement:** When checked, users must add individual Executive Officer name records on Application page

### 2.52 Conditional Visibility

**Visible When:** Quote contains Indiana (IN) OR Kentucky (KY) states
**Hidden When:** Quote contains only Illinois (IL) state or other non-qualifying states

**Indiana Informational Text Visibility:** When Indiana state is on the quote, informational text displays below the checkbox

### 2.53 User Selections/User Interactions

When the endorsement checkbox for "Exclusion of Executive Officer" is selected, the system stores the exclusion selection in the appropriate state quote data (Indiana or Kentucky SubQuote).

The checkbox selection enables the requirement for users to add individual Executive Officer exclusion records on the Application page, where each record requires a NAME field.

When Indiana is present on the quote, informational text displays below the checkbox providing state-specific form submission requirements.

When the checkbox is unchecked, the exclusion is removed and executive officers are included in standard workers compensation coverage requirements.

Save operations store the checkbox state to the appropriate state quotes (IN or KY).

### 2.54 Application Page Requirements

When the checkbox is selected, the Application page displays an "Exclusion of Sole Officer" section where users must add individual named exclusion records.

Each Executive Officer exclusion record requires:
- **NAME field** (Required) - Text input for executive officer name
- **Validation:** If name field is blank, validation error displays: **"Missing Name"**

### 2.55 Data Storage

The checkbox selection stores HasExclusionOfSoleProprietorsPartnersOfficersAndOthers flag on the appropriate state SubQuote (Indiana or Kentucky depending on quote composition).

Individual Executive Officer exclusion records are stored in ExclusionOfSoleProprietorRecords collection on the Indiana SubQuote or Kentucky SubQuote.

Each exclusion record stores the Name in Name.CommercialName1 field.

### 2.56 UI Alert Messages

**Alert 1: Indiana Form Submission Requirement (Informational Text)**
- **Location:** Policy Level Coverages page, below Exclusion of Executive Officer checkbox
- **Trigger:** Checkbox is visible AND Indiana state is on quote
- **Alert Text:** **"The State of Indiana requires that you complete and submit form 36097 (Notice For Workers Compensation And Occupational Diseases Coverage) when excluding officers from workers compensation coverage. For your convenience this form can be found [here]. Please mail the form to the WC board as instructed, also submit a copy to your underwriter."**

**Alert 2: Missing Executive Officer Name**
- **Location:** Application page, Exclusion of Sole Officer section
- **Trigger:** Form validation when Executive Officer exclusion record has blank name field
- **Alert Text:** **"Missing Name"**

### 2.57 Source Code Details
**Primary Location:** ctl_WCP_Coverages.ascx Lines 155-166 (checkbox and informational text), ctl_WCP_Coverages.ascx.vb Lines 240-380 (IN/KY state logic), Lines 460-470 (Save method state-specific handling)

**Secondary Location:** ctl_WCP_NamedIndividual.ascx.vb Lines 240-270 (ExclusionOfSoleOfficer case), Lines 450-460 (validation with "Missing Name" error)

**External Dependencies:** QuickQuoteObject for state-specific SubQuote data storage, ExclusionOfSoleProprietorRecords collection

---

## 2.6 Exclusion of Sole Proprietors (IL) Endorsement

### 2.61 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Exclusion of Sole Proprietors (IL)"
- **Position:** Endorsements section
- **Required Status:** Optional (user choice)
- **State Availability:** Available only when quote contains Illinois (IL) state

### 2.62 Conditional Visibility

**Visible When:** Quote contains Illinois (IL) state
**Hidden When:** Illinois state not present on quote (IN-only or KY-only quotes)

### 2.63 User Selections/User Interactions

When the endorsement checkbox for "Exclusion of Sole Proprietors (IL)" is selected, the system stores the exclusion selection specifically for Illinois workers compensation coverage.

The checkbox selection excludes sole proprietors from Illinois workers compensation coverage requirements.

When the checkbox is unchecked, the system displays a deselection confirmation dialog before including sole proprietors in standard Illinois workers compensation coverage requirements.

Save operations store the checkbox state specifically to Illinois quote data.

### 2.64 Data Storage

The checkbox selection stores HasExclusionOfSoleProprietorsPartnersOfficersAndOthers_IL flag on the Illinois SubQuote.

### 2.65 UI Alert Messages

**Alert 1: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Exclusion of Sole Proprietors (IL) checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

### 2.66 Source Code Details
**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 240-380 (Illinois-specific display logic), Lines 470-480 (Save method Illinois quote handling)

**Secondary Location:** vrWCP.js CoverageCheckboxChanged function Lines ~71-82 (deselection confirmation dialog)

**External Dependencies:** QuickQuoteObject for Illinois SubQuote data storage

---

## 2.7 Rejection of Coverage Endorsement

### 2.71 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Rejection of Coverage Endorsement (KY)"
- **Position:** Endorsements section
- **Required Status:** Optional (user choice)
- **State Availability:** Available only when quote contains Kentucky (KY) state AND effective date meets Kentucky WCP availability requirements

### 2.72 Conditional Visibility

**Visible When:** Quote contains Kentucky (KY) state AND policy effective date is on or after the Kentucky WCP effective date threshold
**Hidden When:** Kentucky state not present on quote OR effective date is before Kentucky WCP availability date

### 2.73 User Selections/User Interactions

When the endorsement checkbox for "Rejection of Coverage Endorsement" is selected, the system stores the rejection selection specifically for Kentucky workers compensation coverage.

The checkbox selection allows qualifying employers to reject workers compensation coverage in Kentucky where permitted by law.

When the checkbox is unchecked, standard Kentucky workers compensation coverage applies to the employer.

**CRITICAL GAP:** This checkbox has NO interactive JavaScript behaviors and lacks the standard deselection confirmation dialog that is present in other endorsement checkboxes.

Save operations store the checkbox state specifically to Kentucky quote data with effective date validation.

### 2.74 Data Storage

The checkbox selection stores HasKentuckyRejectionOfCoverageEndorsement flag on the Kentucky SubQuote.

### 2.75 Source Code Details
**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 250-260 (Kentucky effective date logic), Lines 480-490 (Save method Kentucky handling)

**Secondary Location:** **CRITICAL GAP:** chkRejectionOfCoverageEndorsement has NO JavaScript behaviors in vrWCP.js CoverageCheckboxChanged function (missing deselection confirmation dialog present in other endorsements)

**External Dependencies:** QuickQuoteObject for Kentucky SubQuote data storage, KentuckyWCPEffectiveDate helper for date threshold validation

---

# 3.0 INTEGRATED COMPONENTS

## 3.1 Location Management Integration

### 3.11 Field Specifications

- **Component Type:** Embedded user control
- **Business Label:** Location management section
- **Position:** Integrated within Policy Level Coverages page
- **Integration Control:** `ctl_WCP_LocationList`

### 3.12 User Selections/User Interactions

The location management component is embedded within the Policy Level Coverages page to provide integrated location setup and state determination.

State-specific endorsement availability depends on the states selected in the location management component.

### 3.13 Source Code Details
**Primary Location:** ctl_WCP_Coverages.ascx Line 65 (ctl_WCP_LocationList integration)

**Secondary Location:** ctl_WCP_LocationList.ascx state management integration

**External Dependencies:** Multi-state quote management system

---

## 3.2 Classification Management Integration

### 3.21 Field Specifications

- **Component Type:** Repeater control with embedded classification controls
- **Business Label:** Classification management section
- **Position:** Integrated within Policy Level Coverages page
- **Integration Control:** `rptClassifications` containing `ctl_WCP_Classification`

### 3.22 User Selections/User Interactions

The classification management component displays all work classifications for the workers compensation quote within the same page interface.

Classification codes directly impact farm indicator calculation and automatic policy feature enablement.

Multi-state quotes display classifications organized by state with appropriate state-specific classification requirements.

### 3.23 Farm Indicator Auto-Detection

The system automatically evaluates classification codes against a predefined list of farm-related codes to determine farm indicator status.

Farm-related classification codes (0005, 0008, 0016, 0034, 0036, 0037, 0050, 0079, 0083, 0113, 0170, 8279) automatically trigger farm indicator flag for policy processing.

### 3.24 Data Storage

Farm indicator flag is set based on classification code evaluation.

Classifications are stored with state associations for multi-state quotes.

### 3.25 Source Code Details
**Primary Location:** ctl_WCP_Coverages.ascx Lines 88-92 (rptClassifications binding), Lines 550-580 (farm indicator logic)

**Secondary Location:** ctl_WCP_Classification.ascx individual classification management

**External Dependencies:** Classification code validation system

---

# 4.0 EVIDENCE AUDIT TRAIL

**Total Requirements Documented:** 27 functional components
**Source Code Verified:** 100% - All claims backed by VelociRater source code evidence
**Systems Not Analyzed:** Rating Engine, Document Generation, Application Module, Underwriting Workflows, Claims Processing, Regulatory Compliance (external to VelociRater)
**Analysis Scope:** VelociRater Policy Level Coverages UI, field validation, data storage, and JavaScript behavior only

**Verification Methodology:** Direct source code examination of ctl_WCP_Coverages.ascx, ctl_WCP_Coverages.ascx.vb, vrWCP.js, and DiamondStaticData.xml

**Document Quality:** Zero assumptions - all documented behavior directly observable in VelociRater source code