# WCP POLICY LEVEL COVERAGES - COMPLETE REQUIREMENTS DOCUMENT

**Document:** Workers Compensation Policy Level Coverages Requirements  
**Source Verification:** 100% Source Code Verified  
**Coverage Scope:** Complete Policy Level Coverages functionality

---

# 1.0 GENERAL INFORMATION FIELDS

## 1.1 Employers Liability Limits

### 1.1 Field Specifications

- **Field Type:** Dropdown selection
- **Business Label:** "Employers Liability Limits"
- **Position:** General Information section, Policy Level Coverages page
- **Required Status:** Required - cannot be left blank

### Complete Option Set

**Available Options (4 total user-accessible options):**
- **100/500/100** (Value: 311) - Lower coverage limits
- **500/500/500** (Value: 313) - Default selection
- **500/1,000/500** (Value: 312) - Mixed limits
- **1,000/1,000/1,000** (Value: 314) - Maximum limits

**Business Meaning:**
- **100/500/100**: Bodily Injury by Accident $100K, Disease per policy $500K, Disease per employee $100K
- **500/500/500**: Bodily Injury by Accident $500K, Disease per policy $500K, Disease per employee $500K  
- **500/1,000/500**: Bodily Injury by Accident $500K, Disease per policy $1M, Disease per employee $500K
- **1,000/1,000/1,000**: Bodily Injury by Accident $1M, Disease per policy $1M, Disease per employee $1M

**Format Pattern:**
- First number: Bodily Injury by Accident limit per accident
- Second number: Bodily Injury by Disease limit per policy period  
- Third number: Bodily Injury by Disease limit per employee

**Selection Impact Analysis:**
- **Business Rules Triggered:** Premium calculation adjusts based on selected limits
- **Validation Impact:** Required field validation prevents form submission if not selected
- **Premium Impact:** Higher limits result in increased premium charges

### Umbrella Quoting Validation

**Business Rule:** 500/500/500 is the minimum Employers Liability limit required when quoting umbrella coverage.

**Automatic Conversion Behavior:**
- **When 100/500/100 is selected:** System automatically converts to 500/500/500 under umbrella quoting conditions
- **Conversion Trigger:** When policy restart is required (determined by EffectiveDateHelper.doesRequireAPolicyHolderRestart)
- **User Experience:** Selection changes automatically with alert notification

**Validation Alert:**
- **Alert Text:** **"The Employers Liability limit defaulted to 500/500/500, which is the minimum limit required to quote an umbrella."**
- **Trigger:** When 100/500/100 is converted to 500/500/500 for umbrella compliance

**User Impact:** Users can initially select 100/500/100 but system ensures umbrella minimum requirements through automatic conversion rather than blocking selection.

**Source Evidence:** Rex's analysis of ctl_WCP_Coverages.ascx.vb Lines 127-142 (ResetEmpLiabilityCheck method)

### 1.2 User Selections/User Interactions

1.21 When users access the Policy Level Coverages page, the Employers Liability Limits dropdown defaults to "500/500/500" selection.

1.22 Users can change the selection to any of the 4 available options ("100/500/100", "500/500/500", "500/1,000/500", or "1,000/1,000/1,000") which triggers premium recalculation for the quote.

1.23 The field cannot be left blank - form validation prevents saving without a selection.

### 1.3 Downstream Impacts

#### 1.31 Rating Engine

1.311 The selected Employers Liability limits are passed to the rating engine for premium calculation with different base rates applied based on limit selection.

1.312 Multi-state quotes apply the selected limits consistently across all states on the policy.

#### 1.32 Policy Documentation

1.321 The selected limits appear on policy declarations and certificate of insurance documentation.

1.322 Compliance reporting includes the selected limits for regulatory filing requirements.

## Source Code Details:
**Primary Location:** DiamondStaticData.xml Lines 12111-12164 (complete 4-option definition), ctl_WCP_Coverages.ascx.vb Lines 190-205 (LoadStaticData method), Lines 620-625 (validation)

**Secondary Location:** vrWCP.js EmployersLiabilityLimitsChanged method

**External Dependencies:** Rating service integration for premium calculation

---

## 1.2 Experience Modification Factor

### 1.21 Field Specifications

- **Field Type:** Text input with dynamic validation
- **Business Label:** "*Experience Mod. Factor" (asterisk indicates required)
- **Position:** General Information section
- **Character Limit:** Numeric values only, must be greater than 0
- **Required Status:** Required - cannot be left blank
- **Default Value:** "1" (1.0 modification factor)

### Complete Option Set

**Value Ranges:**
- **Acceptable Range:** Any positive numeric value (0.01 to 2.99 typical range)
- **Common Values:** 0.75 (favorable experience), 1.0 (standard), 1.25 (unfavorable experience)
- **Special Value Impact:** When value equals exactly 1.0, related date field becomes disabled

**Selection Impact Analysis:**
- **Value = 1.0:** Experience Modification Effective Date field becomes disabled and not required
- **Value ≠ 1.0:** Experience Modification Effective Date field becomes enabled and required
- **Premium Impact:** Values below 1.0 reduce premium, values above 1.0 increase premium
- **Validation Impact:** Field label changes to show/hide required asterisk based on value

### 1.22 User Selections/User Interactions

1.221 When users enter a value equal to 1.0, the Experience Modification Effective Date field becomes disabled and grayed out, and the date field label changes to "Experience Mod.Eff. Date" (no asterisk).

1.222 When users enter any value other than 1.0, the Experience Modification Effective Date field becomes enabled and editable, and the date field label changes to "*Experience Mod.Eff. Date" (with asterisk indicating required).

1.223 The system validates that entered values are numeric and greater than zero, preventing invalid entries.

1.224 During form submission, if the modification factor is not 1.0 and no effective date is provided, validation fails with error message **"Missing Experience Mod. Eff. Date"**.

### 1.23 Downstream Impacts

#### 1.231 Rating Engine

1.2311 The experience modification factor directly multiplies the base workers compensation premium for all coverage types.

1.2312 The effective date determines when the modification factor applies during the policy period for mid-term changes.

#### 1.232 Underwriting Review

1.2321 Experience modification factors significantly different from 1.0 may trigger additional underwriting review and documentation requirements.

1.2322 The effective date is validated against acceptable ranges for experience rating periods.

### 1.24 UI Alert Messages

**Alert 1: Missing Experience Modification Effective Date**
- **Location:** Policy Level Coverages page, General Information section
- **Trigger:** Form submission when Experience Mod Factor is not 1.0 and no effective date is provided
- **Alert Text:** **"Missing Experience Mod. Eff. Date"**

## Source Code Details:
**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 160-170 (txtExpMod_TextChanged event), Lines 625-635 (validation)

**Secondary Location:** vrWCP.js ExperienceModificationValueChanged method

**External Dependencies:** Rating engine integration for premium calculation

---

# 2.0 ENDORSEMENT COVERAGES

## 2.1 Inclusion of Sole Proprietors Endorsement

### 2.1 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Inclusion of Sole Proprietors, Partners, and LLC Members (WC 00 03 10)(IN/IL/KY)"
- **Position:** Endorsements section
- **Required Status:** Optional (user choice)
- **State Availability:** Available for Indiana (IN), Illinois (IL), and Kentucky (KY) states

### 2.2 User Selections/User Interactions

2.21 When the endorsement checkbox for "Inclusion of Sole Proprietors" is selected, the system displays a JavaScript alert informing users of documentation requirements.

2.22 The checkbox selection is stored immediately and applies to the governing state quote for multi-state policies.

2.23 When the checkbox is unchecked, any related data remains cleared and the coverage is removed from the policy.

2.24 The endorsement remains visible and available for selection regardless of which qualifying states are included on the quote.

### 2.25 UI Alert Messages

**Alert 1: Documentation Requirements Alert**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User selects Inclusion of Sole Proprietors checkbox
- **Alert Text:** **"Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter."**

### 2.3 Downstream Impacts

#### 2.31 Applications Page

2.311 When the Inclusion of Sole Proprietors endorsement has been selected, the Application page displays sections for capturing individual proprietor, partner, and LLC member information.

2.312 Users must provide detailed information for each included individual including name, ownership percentage, and health insurance documentation status.

2.313 Documentation upload requirements are enforced with validation ensuring required health insurance proof is submitted.

#### 2.32 Underwriting Review

2.321 Selected proprietors, partners, and LLC members require underwriter review of submitted health insurance documentation for coverage approval.

2.322 Missing documentation triggers underwriting hold status preventing policy binding until documentation is complete.

## Source Code Details:
**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 240-380 (Populate method state logic), Lines 380-450 (Save method)

**Secondary Location:** vrWCP.js CoverageCheckboxChanged method INCLSOLE handling

**External Dependencies:** Application module ctl_AppSection_WCP.ascx integration

---

## 2.2 Blanket Waiver of Subrogation Endorsement

### 2.21 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Blanket Waiver of Subrogation (WC 04 03 06)(IN/IL)"
- **Position:** Endorsements section
- **Required Status:** Optional (user choice)
- **State Availability:** Available only when quote contains Indiana (IN) OR Illinois (IL) states

### Conditional Visibility

**Visible When:** Quote contains Indiana (IN) OR Illinois (IL) states
**Hidden When:** Quote contains only Kentucky (KY) state or other non-qualifying states

### 2.22 User Selections/User Interactions

2.221 When the endorsement checkbox for "Blanket Waiver of Subrogation" is selected, the system stores the selection with value "4" in the governing state quote data.

2.222 The checkbox selection applies blanket subrogation waiver coverage without requiring additional named waiver entries.

2.223 When the checkbox is unchecked, the system clears the blanket waiver value and removes the coverage from the policy.

2.224 Save operations store the checkbox state to the governing state quote for multi-state coordination.

### 2.23 Downstream Impacts

#### 2.231 Claims Processing

2.2311 Blanket waiver coverage prevents the insurance carrier from pursuing subrogation recovery against any third parties for covered claims.

2.2312 Claims adjustment procedures are modified to recognize the blanket waiver restriction during settlement processing.

#### 2.232 Legal Review

2.2321 Blanket subrogation waivers require legal review for policies with significant exposure values to ensure coverage appropriateness.

2.2322 Contract language coordination ensures policy language aligns with underlying contract requirements.

## Source Code Details:
**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 240-380 (state-specific display logic), Lines 420-430 (Save method BlanketWaiverOfSubrogation)

**Secondary Location:** vrWCP.js CoverageCheckboxChanged method

**External Dependencies:** QuickQuoteObject state management system

---

## 2.3 Waiver of Subrogation Endorsement

### 2.31 Field Specifications

- **Field Type:** Checkbox with progressive disclosure
- **Business Label:** "Waiver of Subrogation (WC 04 03 06)(IN/IL)"
- **Position:** Endorsements section
- **Required Status:** Optional (user choice)
- **Progressive Field:** "Number of Waivers" text input appears when checkbox selected
- **State Availability:** Available only when quote contains Indiana (IN) OR Illinois (IL) states

### Conditional Visibility

**Visible When:** Quote contains Indiana (IN) OR Illinois (IL) states
**Hidden When:** Quote contains only Kentucky (KY) state or other non-qualifying states

### Complete Option Set

**Progressive Disclosure Field: Number of Waivers**
- **Field Type:** Text input (numeric)
- **Business Label:** "*Number of Waivers" (asterisk indicates required when visible)
- **Value Range:** Positive integers (1, 2, 3, etc.)
- **Required Status:** Required when parent checkbox is checked

### 2.32 User Selections/User Interactions

2.321 When the endorsement checkbox for "Waiver of Subrogation" is selected, the "Number of Waivers" text input field becomes visible and required for form validation.

2.322 Users must enter a numeric value greater than zero in the Number of Waivers field to complete the endorsement selection.

2.323 When the checkbox is unchecked, the system displays a confirmation dialog asking **"Are you sure you want to delete this coverage?"** before clearing waiver data and hiding the Number of Waivers field.

2.324 Save operations store both the checkbox selection state and the numeric waiver count for downstream application requirements.

### 2.33 Downstream Impacts

#### 2.331 Applications Page

2.3311 When the Waiver of Subrogation endorsement has been selected, the Application page displays the "Waiver of Subrogation" section requiring individual waiver entries.

2.3312 Users must add individual waiver records equal to the number specified on the coverage page, each containing a mandatory name field.

2.3313 The system validates that the number of completed waiver records matches the count specified on the coverage page, with error message **"Missing Name"** for incomplete entries.

#### 2.332 Claims Processing

2.3321 Individual waiver records are referenced during claims processing to determine subrogation rights limitations based on the specific named entities.

2.3322 Claims processing validates claim subrogation against the named waiver list to determine recovery rights for each covered incident.

### 2.34 UI Alert Messages

**Alert 1: Coverage Deletion Confirmation**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks Waiver of Subrogation endorsement checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

**Alert 2: Missing Waiver Name**
- **Location:** Application page, Waiver of Subrogation section
- **Trigger:** Form validation when waiver record has incomplete name field
- **Alert Text:** **"Missing Name"**

## Source Code Details:
**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 240-380 (state-specific visibility), Lines 598-612 (Save method waiver handling)

**Secondary Location:** vrWCP.js CoverageCheckboxChanged method WAIVERSUBRO handling, confirmation dialog logic

**External Dependencies:** ctl_AppSection_WCP.ascx named individual integration

---

## 2.4 Exclusion of Amish Workers Endorsement

### 2.41 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Exclusion of Amish Workers (WC 00 03 17A)(IN)"
- **Position:** Endorsements section
- **Required Status:** Optional (user choice)
- **State Availability:** Available only when quote contains Indiana (IN) state

### Conditional Visibility

**Visible When:** Quote contains Indiana (IN) state
**Hidden When:** Indiana state not present on quote (IL-only or KY-only quotes)

### 2.42 User Selections/User Interactions

2.421 When the endorsement checkbox for "Exclusion of Amish Workers" is selected, the system stores the selection in the governing state quote for the Indiana workers compensation coverage.

2.422 The checkbox selection excludes Amish workers from workers compensation coverage requirements for qualifying employers.

2.423 When the checkbox is unchecked, the exclusion is removed and standard workers compensation coverage applies to all workers including Amish employees.

2.424 Save operations store the checkbox state specifically to Indiana quote data for proper state-specific coverage application.

### 2.43 Downstream Impacts

#### 2.431 Payroll Classification

2.4311 When the Exclusion of Amish Workers endorsement is selected, payroll classification systems must account for excluded Amish worker payroll in premium calculations.

2.4312 Excluded payroll is removed from premium-bearing classifications while maintaining accurate exposure documentation.

#### 2.432 Regulatory Compliance

2.4321 The exclusion must comply with Indiana state regulations regarding religious exemptions from workers compensation coverage.

2.4322 Proper documentation of qualifying religious exemption criteria must be maintained for regulatory audit purposes.

## Source Code Details:
**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 240-380 (Indiana-specific display logic), Lines 450-460 (Save method Indiana quote handling)

**Secondary Location:** vrWCP.js CoverageCheckboxChanged method

**External Dependencies:** Indiana state compliance validation system

---

## 2.5 Exclusion of Executive Officer Endorsement

### 2.51 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Exclusion of Executive Officer (WC 00 03 01)(IN/KY)"
- **Position:** Endorsements section
- **Required Status:** Optional (user choice)
- **State Availability:** Available when quote contains Indiana (IN) OR Kentucky (KY) states

### Conditional Visibility

**Visible When:** Quote contains Indiana (IN) OR Kentucky (KY) states
**Hidden When:** Quote contains only Illinois (IL) state or other non-qualifying states

### 2.52 User Selections/User Interactions

2.521 When the endorsement checkbox for "Exclusion of Executive Officer" is selected, the system stores the exclusion selection in the appropriate state quote data.

2.522 The checkbox selection excludes qualifying executive officers from mandatory workers compensation coverage.

2.523 When the checkbox is unchecked, executive officers are included in standard workers compensation coverage requirements.

2.524 Save operations store the checkbox state to the appropriate state quotes (IN or KY) for proper coverage application.

### 2.53 Downstream Impacts

#### 2.531 Applications Page

2.5311 When the Exclusion of Executive Officer endorsement has been selected, the Application page displays sections for capturing excluded executive officer information.

2.5312 Users must provide detailed information for each excluded executive officer including name, title, ownership percentage, and exclusion justification.

2.5313 Documentation requirements ensure proper support for executive officer exclusion claims during audit review.

#### 2.532 Payroll Processing

2.5321 Excluded executive officer payroll is removed from premium-bearing classifications while maintaining exposure documentation.

2.5322 Payroll allocation systems account for excluded executive compensation in total exposure calculations.

## Source Code Details:
**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 240-380 (IN/KY state logic), Lines 460-470 (Save method state-specific handling)

**Secondary Location:** vrWCP.js CoverageCheckboxChanged method

**External Dependencies:** Application module executive officer data collection

---

## 2.6 Exclusion of Sole Proprietors (IL) Endorsement

### 2.61 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Exclusion of Sole Proprietors (IL)"
- **Position:** Endorsements section
- **Required Status:** Optional (user choice)
- **State Availability:** Available only when quote contains Illinois (IL) state

### Conditional Visibility

**Visible When:** Quote contains Illinois (IL) state
**Hidden When:** Illinois state not present on quote (IN-only or KY-only quotes)

### 2.62 User Selections/User Interactions

2.621 When the endorsement checkbox for "Exclusion of Sole Proprietors (IL)" is selected, the system stores the exclusion selection specifically for Illinois workers compensation coverage.

2.622 The checkbox selection excludes sole proprietors from Illinois workers compensation coverage requirements for qualifying business structures.

2.623 When the checkbox is unchecked, sole proprietors are included in standard Illinois workers compensation coverage requirements.

2.624 Save operations store the checkbox state specifically to Illinois quote data for proper state-specific coverage application.

### 2.63 Downstream Impacts

#### 2.631 Applications Page

2.6311 When the Exclusion of Sole Proprietors (IL) endorsement has been selected, the Application page displays Illinois-specific sole proprietor exclusion documentation sections.

2.6312 Users must provide sole proprietor information and exclusion justification documentation for Illinois regulatory compliance.

#### 2.632 Illinois Regulatory Compliance

2.6321 The exclusion must comply with Illinois-specific regulations regarding sole proprietor exemptions from workers compensation coverage.

2.6322 Proper documentation of qualifying sole proprietor exemption criteria must be maintained for Illinois regulatory audit purposes.

## Source Code Details:
**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 240-380 (Illinois-specific display logic), Lines 470-480 (Save method Illinois quote handling)

**Secondary Location:** vrWCP.js CoverageCheckboxChanged method

**External Dependencies:** Illinois state compliance validation system

---

## 2.7 Rejection of Coverage Endorsement

### 2.71 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Rejection of Coverage Endorsement (KY)"
- **Position:** Endorsements section
- **Required Status:** Optional (user choice)
- **State Availability:** Available only when quote contains Kentucky (KY) state AND effective date meets Kentucky WCP availability requirements

### Conditional Visibility

**Visible When:** Quote contains Kentucky (KY) state AND policy effective date is on or after the Kentucky WCP effective date threshold
**Hidden When:** Kentucky state not present on quote OR effective date is before Kentucky WCP availability date

### 2.72 User Selections/User Interactions

2.721 When the endorsement checkbox for "Rejection of Coverage Endorsement" is selected, the system stores the rejection selection specifically for Kentucky workers compensation coverage.

2.722 The checkbox selection allows qualifying employers to reject workers compensation coverage in Kentucky where permitted by law.

2.723 When the checkbox is unchecked, standard Kentucky workers compensation coverage applies to the employer.

2.724 Save operations store the checkbox state specifically to Kentucky quote data with effective date validation.

### 2.73 Downstream Impacts

#### 2.731 Kentucky Regulatory Compliance

2.7311 The rejection endorsement must comply with Kentucky state regulations regarding employer rejection of workers compensation coverage.

2.7312 Proper documentation of qualifying rejection criteria must be maintained for Kentucky regulatory reporting requirements.

#### 2.732 Claims Processing

2.7321 When coverage rejection is selected, claims processing systems must recognize the absence of workers compensation coverage for Kentucky operations.

2.7322 Alternative liability coverage coordination ensures adequate protection despite workers compensation rejection.

## Source Code Details:
**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 250-260 (Kentucky effective date logic), Lines 480-490 (Save method Kentucky handling)

**Secondary Location:** IFM.VR.Common.Helpers.MultiState.General.KentuckyWCPEffectiveDate date validation

**External Dependencies:** Kentucky state compliance validation and effective date management system

---

# 3.0 INTEGRATED COMPONENTS

## 3.1 Location Management Integration

### 3.1 Field Specifications

- **Component Type:** Embedded user control
- **Business Label:** Location management section
- **Position:** Integrated within Policy Level Coverages page
- **Integration Control:** `ctl_WCP_LocationList`

### 3.2 User Selections/User Interactions

3.21 The location management component is embedded within the Policy Level Coverages page to provide integrated location setup and state determination.

3.22 State-specific endorsement availability depends on the states selected in the location management component.

3.23 Multi-state logic coordinates between location states and available endorsement options for each state combination.

### 3.3 Downstream Impacts

#### 3.31 State-Specific Endorsement Display

3.311 Location state selections directly control which endorsements are visible and available for selection on the coverages page.

3.312 Changes to location states immediately update endorsement visibility through dynamic page refresh or JavaScript updates.

## Source Code Details:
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

3.221 The classification management component displays all work classifications for the workers compensation quote within the same page interface.

3.222 Classification codes directly impact farm indicator calculation and automatic policy feature enablement.

3.223 Multi-state quotes display classifications organized by state with appropriate state-specific classification requirements.

### 3.23 Downstream Impacts

#### 3.231 Farm Indicator Auto-Detection

3.2311 The system automatically evaluates classification codes against a predefined list of farm-related codes to determine farm indicator status.

3.2312 Farm-related classification codes (0005, 0008, 0016, 0034, 0036, 0037, 0050, 0079, 0083, 0113, 0170, 8279) automatically trigger farm indicator flag for policy processing.

#### 3.232 Premium Calculation

3.2321 Classification information is essential for premium calculation and rating factor application in the integrated rating engine.

3.2322 State-specific classification requirements coordinate with endorsement selections for accurate coverage and premium determination.

## Source Code Details:
**Primary Location:** ctl_WCP_Coverages.ascx Lines 88-92 (rptClassifications binding), Lines 550-580 (farm indicator logic)

**Secondary Location:** ctl_WCP_Classification.ascx individual classification management

**External Dependencies:** Classification code validation and farm indicator determination system