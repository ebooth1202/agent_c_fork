# WORKERS' COMPENSATION - COMPLETE REQUIREMENTS DOCUMENT

**Document:** Workers' Compensation (WCP) Line of Business Requirements  
**Source Verification:** 100% Source Code Verified  
**Coverage Scope:** Complete WCP functionality

---

## 1. UW Questions System

### Field Specifications

**Basic Field Configuration:**
- **Field Type:** Complex modal popup interface with accordion sections
- **Business Label:** "Underwriting Questions" button trigger
- **Position:** Primary workflow step after general information
- **Required Status:** All questions must be answered before quote continuation
- **Total Questions:** 30 questions (6 Kill Questions + 24 Workers Compensation Questions)

### Complete Option Set

**Section 1 - Risk Grade Questions (Kill Questions):**
1. "Does Applicant own, operate or lease aircraft or watercraft?" (Diamond Code: 9341)
2. "Do/have past, present or discontinued operations involve(d) storing, treating, discharging, applying, disposing, or transporting of hazardous material? (e.g. landfills, wastes, fuel tanks, etc.)" (Diamond Code: 9086)
3. "Do any employees live outside the state(s) of [governing states]?" (Diamond Code: 9573/9342 - Dynamic text)
4. "Any prior coverage declined, cancelled or non-renewed during the prior 3 years?" (Diamond Code: 9343)
5. "Is the Applicant involved in the operation of a professional employment organization, employee leasing operation, or temporary employment agency?" (Diamond Code: 9344)
6. "Any tax liens or bankruptcy within the last 5 years? (If 'Yes', please specify)" (Diamond Code: 9107) **[CRITICAL KILL QUESTION]**

**Available Options for All Questions:** Yes, No (Radio button selection)

**Section 2 - Workers Compensation Questions:**
- **Question Count:** 24 questions (21 required, 3 optional)
- **Answer Options:** Yes, No with conditional text area for "Yes" responses
- **Text Area Limit:** 125 characters maximum
- **Additional Information Field:** Appears when "Yes" selected

### 1.1 Conditional Validation Behavior

**Business Rules Enforced:**
- **Kill Question Rule**: When Question 6 ("Any tax liens or bankruptcy within the last 5 years?") answered "Yes" → System displays confirmation dialog and archives quote if confirmed
- **Required Answer Rule**: All 21 required questions must be answered before form submission
- **Character Limit Rule**: Additional Information text areas limited to 125 characters with real-time validation

**Automatic Corrections:**
- **Input:** User exceeds 125 characters in text area → **Output:** Text input disabled except backspace
- **Trigger:** Character count reaches 125 in any Additional Information field
- **User Alert:** **"Maximum of 125 characters exceeded"** (displayed in red text with red border)

**Critical Kill Question Validation Workflow:**
1. User selects: "Yes" for Question 6 (Diamond Code 9107)
2. System checks: Confirmation dialog appears
3. System response: **"The risk is ineligible, if answered 'Yes' in error select 'Cancel'. If answered correctly, select 'OK'"**
4. Final result: If "OK" selected → Quote archived and user returned to MyVelocirater; If "Cancel" selected → Radio button cleared to "No"

### 1.2 User Selections/User Interactions

**User Interaction Flow & UI Behavior:**

**Initial Display:**
- **Modal Popup:** Accordion-style sections (collapsed Risk Grade Questions, collapsed Workers Compensation Questions)
- **Required Indicator:** Red asterisks (*) appear next to required questions
- **Dynamic Elements:** Question 3 text updates based on quote states

**User Action: Question Selection (Standard Questions)**
- **System Response:** When "Yes" selected → Additional Information text area appears with label "Additional Information"
- **Text Area Specifications:**
  - **Label:** "Additional Information"
  - **Text Box Type:** Multi-line text area with character counter
  - **Styling:** 125-character limit with real-time countdown display
  - **Required:** Yes, when parent question answered "Yes"

**User Action: Kill Question 6 Selection ("Yes")**
- **System Response:** Confirmation dialog appears immediately
- **Dialog Text:** **"The risk is ineligible, if answered 'Yes' in error select 'Cancel'. If answered correctly, select 'OK'"**
- **Business Rule:** Quote becomes ineligible if bankruptcy/tax liens confirmed
- **Integration:** Quote archival system activated with navigation to MyVelocirater

**User Action: Character Limit Exceeded**
- **Visual Indicator:** Text area border changes to red
- **Border/Color Changes:** Normal border to red border transition
- **Label Changes:** Character counter changes to red text with **"Maximum of 125 characters exceeded"**
- **Validation Block:** Further character entry prevented (only backspace allowed)

**User Action: Character Count Correction**
- **Visual Recovery:** Red border returns to normal, character counter returns to black
- **Form Status:** Validation error cleared, submission enabled

**User Action: Form Submission with Missing Answers**
- **System Response:** Accordion sections auto-expand to show unanswered questions
- **Business Rule:** **"All required questions must be answered"** message displayed
- **Integration:** Form submission blocked until all required questions completed

### 1.3 Downstream Impacts

#### 1.31 Applications Page
**Note:** Workers' Compensation UW Questions are self-contained within quote workflow and do not generate additional application page requirements.

#### 1.32 Quote Archival System
When Kill Question 6 triggers quote archival, the entire quote becomes unavailable for further processing and user is redirected to MyVelocirater main page for new quote creation.

### 1.4 UI Alert Messages

**Alert 1: Character Limit Exceeded**
- **Location:** Individual question text areas within UW Questions modal
- **Trigger:** User enters more than 125 characters in Additional Information field
- **Alert Text:** **"Maximum of 125 characters exceeded"**

**Alert 2: Kill Question Confirmation**
- **Location:** Modal dialog overlay when Kill Question 6 answered "Yes"
- **Trigger:** User selects "Yes" for "Any tax liens or bankruptcy within the last 5 years?"
- **Alert Text:** **"The risk is ineligible, if answered 'Yes' in error select 'Cancel'. If answered correctly, select 'OK'"**

**Alert 3: Form Validation Error**
- **Location:** Top of UW Questions modal
- **Trigger:** User attempts form submission with unanswered required questions
- **Alert Text:** **"All required questions must be answered"**

## Source Code Details:
**Primary Location:** ctlCommercialUWQuestionList.ascx Lines 1-600 (JavaScript functions) + UWQuestions.vb Lines 1857-2248 (question definitions)  
**Secondary Location:** ctlCommercialUWQuestionItem.ascx (individual question rendering)  
**External Dependencies:** UWHandler.ashx (quote archival service)

---

## 2. General Information Section

### 2.1 Employers Liability Limits Selection

### Field Specifications

**Basic Field Configuration:**
- **Field Type:** Dropdown selection
- **Business Label:** "Employers Liability Limits"
- **Position:** General Information section, coverage selections area
- **Required Status:** Required field with default selection
- **Default Value:** 500/500/500 (Value: 313)

### Complete Option Set

**Available Options:**
- **100/500/100** (Value: 311) - One Hundred Thousand per Employee / Five Hundred Thousand per Accident / One Hundred Thousand Policy Aggregate
- **500/500/500** (Value: 313) - Five Hundred Thousand per Employee / Five Hundred Thousand per Accident / Five Hundred Thousand Policy Aggregate **[Default]**
- **500/1,000/500** (Value: 312) - Five Hundred Thousand per Employee / One Million per Accident / Five Hundred Thousand Policy Aggregate  
- **1,000/1,000/1,000** (Value: 314) - One Million per Employee / One Million per Accident / One Million Policy Aggregate

**Business Meaning:**
- **First Number:** Bodily injury by disease - each employee limit
- **Second Number:** Bodily injury by accident limit
- **Third Number:** Bodily injury by disease - policy aggregate limit

### 2.1.1 Conditional Validation Behavior

**Business Rules Enforced:**
- **Umbrella Minimum Rule**: When 100/500/100 selected AND umbrella quote requirement detected → System automatically converts to 500/500/500
- **Business Justification**: Umbrella policies require minimum 500/500/500 employers liability limits

**Automatic Corrections:**
- **Input:** User selects 100/500/100 → **Output:** System changes selection to 500/500/500
- **Trigger:** Policy holder restart required OR umbrella quote detection in system
- **User Alert:** **"The Employers Liability limit defaulted to 500/500/500, which is the minimum limit required to quote an umbrella."**

**Validation Workflow:**
1. User selects: 100/500/100 option
2. System checks: Umbrella requirements and policy restart conditions
3. System response: Automatic conversion to 500/500/500 with alert notification
4. Final result: User sees 500/500/500 selected with explanatory alert

### 2.1.2 User Selections/User Interactions

**User Action: Standard Limit Selection (500/500/500, 500/1,000/500, 1,000/1,000/1,000)**
- **System Response:** Selection maintained as entered, no additional validation
- **User Experience:** Standard dropdown selection behavior

**User Action: Minimum Limit Selection (100/500/100)**
- **System Response:** System evaluates umbrella requirements and policy conditions
- **Automatic Conversion:** Selection changes to 500/500/500 if umbrella minimum required
- **User Alert:** **"The Employers Liability limit defaulted to 500/500/500, which is the minimum limit required to quote an umbrella."**

### 2.1.3 Downstream Impacts

#### 2.1.31 Applications Page
Employers Liability limit selections are captured in quote workflow and do not require additional application page data entry.

#### 2.1.32 Rating Engine
Selected limits directly affect premium calculations and coverage scope for Employers Liability coverage.

### 2.1.4 UI Alert Messages

**Alert 1: Umbrella Minimum Conversion**
- **Location:** General Information section near Employers Liability dropdown
- **Trigger:** User selects 100/500/100 and system detects umbrella minimum requirement
- **Alert Text:** **"The Employers Liability limit defaulted to 500/500/500, which is the minimum limit required to quote an umbrella."**

## Source Code Details:
**Primary Location:** ctl_WCP_Coverages.ascx Lines 24-44 (UI markup) + ctl_WCP_Coverages.ascx.vb Lines 112-124 (validation logic)  
**Secondary Location:** vrWCP.js Lines 77-95 (client-side validation)  
**External Dependencies:** DiamondStaticData.xml Lines 12111-12165 (dropdown options)

---

## 2.2 Experience Modification Fields

### Field Specifications

**Experience Modification Factor Field:**
- **Field Type:** Numeric text input with decimal support
- **Business Label:** "*Experience Modification Factor"
- **Position:** General Information section
- **Default Value:** "1" (representing no modification)
- **Required Status:** Required field
- **Input Validation:** Must be numeric value greater than 0

**Experience Modification Effective Date Field:**
- **Field Type:** Date picker control
- **Business Label:** "*Experience Mod.Eff. Date" (changes to "Experience Mod.Eff. Date" when disabled)
- **Position:** Adjacent to Experience Modification Factor field
- **Required Status:** Conditional - Required only when Experience Modification Factor ≠ 1.0

### Complete Option Set

**Experience Modification Factor:**
- **Input Type:** Decimal numeric entry
- **Acceptable Values:** Any positive decimal number (e.g., 0.85, 1.0, 1.25, 1.50)
- **Business Meaning:** Multiplier for workers compensation premium based on claims history

**Experience Modification Effective Date:**
- **Input Type:** Date selection via date picker
- **Acceptable Values:** Valid dates
- **Business Meaning:** Date when experience modification factor becomes effective

### 2.2.1 Conditional Validation Behavior

**Business Rules Enforced:**
- **Date Field Requirement Rule**: When Experience Modification Factor = 1.0 → Experience Modification Effective Date becomes non-required and disabled
- **Date Field Requirement Rule**: When Experience Modification Factor ≠ 1.0 → Experience Modification Effective Date becomes required and enabled

**Field State Management:**
- **Input:** User enters "1" in Experience Modification Factor → **Output:** Date field disabled and label asterisk removed
- **Trigger:** Server-side postback when Experience Modification text changes
- **User Experience:** Required indicator changes from "*Experience Mod.Eff. Date" to "Experience Mod.Eff. Date"

**Validation Workflow:**
1. User enters: Experience Modification Factor value
2. System checks: If value equals 1.0
3. System response: Date field enabled/disabled based on value, required status updated
4. Final result: User sees appropriate field state and requirement indication

### 2.2.2 User Selections/User Interactions

**User Action: Experience Modification Factor = 1.0**
- **System Response:** Experience Modification Effective Date field becomes disabled and non-required
- **Visual Change:** Field label changes from "*Experience Mod.Eff. Date" to "Experience Mod.Eff. Date" (asterisk removed)
- **Data Impact:** Date field value cleared or ignored for processing

**User Action: Experience Modification Factor ≠ 1.0**
- **System Response:** Experience Modification Effective Date field becomes enabled and required
- **Visual Change:** Field label shows "*Experience Mod.Eff. Date" with required asterisk
- **Validation:** Date selection becomes mandatory for quote continuation

### 2.2.3 Downstream Impacts

#### 2.2.31 Applications Page
Experience Modification factors and effective dates are captured in quote workflow and do not generate additional application page requirements.

#### 2.2.32 Rating Engine
Experience Modification factors directly affect premium calculations by applying the modifier to base workers compensation rates.

## Source Code Details:
**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 2026-2036 (txtExpMod_TextChanged method)  
**Secondary Location:** vrWCP.js (ExperienceModificationValueChanged function)  
**External Dependencies:** NA

---

## 3. Location Management System

### Field Specifications

**Basic Field Configuration:**
- **Field Type:** Dynamic location repeater with address management
- **Business Label:** "Location Information"
- **Position:** Dedicated section after general information
- **Required Status:** Minimum one location required for all quotes

### Complete Option Set

**Location Management Scenarios:**
- **Single-State Quotes:** One location required with classifications
- **Multi-State Quotes:** Minimum one location per state required with automatic state assignment

**Location Address Fields:**
- **Street Address:** Required text input
- **City:** Required text input  
- **State:** Required dropdown (affects state assignment for multi-state quotes)
- **ZIP Code:** Required text input

### 3.1 User Selections/User Interactions

**User Action: Add Location (Single-State Quote)**
- **System Response:** New location entry form appears with address fields
- **Business Rule:** Single location management with classification requirements
- **Validation:** At least one location with one classification required

**User Action: Add Location (Multi-State Quote)**
- **System Response:** New location entry form appears with state assignment logic
- **Business Rule:** System automatically assigns location to appropriate state based on address state
- **Validation:** Each state on quote must have minimum one location

**User Action: Delete Location**
- **System Response:** Location removed with validation check
- **Business Rule:** Cannot remove location if it would violate minimum location requirements per state
- **Error Handling:** **"You must have at least one location for each state on the quote (missing: [state list])"**

### 3.2 Downstream Impacts

#### 3.21 Applications Page
Location information captured in quote workflow may require additional documentation for specific locations or business operations.

#### 3.22 Rating Engine
Location addresses affect state-specific rating, multi-state coordination, and classification assignments for premium calculation.

## Source Code Details:
**Primary Location:** ctl_WCP_LocationList.ascx (location repeater) + ctl_WCP_Coverages.ascx.vb Lines 1790-1810 (validation logic)  
**Secondary Location:** ctl_WCP_Location.ascx (individual location control)  
**External Dependencies:** QuickQuote location management system

---

## 4. Classification Information Management

### Field Specifications

**Basic Field Configuration:**
- **Field Type:** Dynamic classification repeater with class code lookup
- **Business Label:** "Classification Information"
- **Position:** Follows location management section
- **Required Status:** Minimum one classification required per state/location

### Complete Option Set

**Classification Fields per Entry:**
- **Class Code:** Text input with lookup functionality
- **Class Description:** Auto-populated from class code selection
- **Payroll Amount:** Numeric input for annual payroll
- **State Assignment:** Automatic based on quote type (single-state vs multi-state)

### 4.1 User Selections/User Interactions

**User Action: Add New Classification**
- **System Response:** New blank classification added to appropriate location/state
- **Multi-State Logic:** Classification added to last state on multi-state quotes
- **Single-State Logic:** Classification added to single location
- **Post-Creation:** Classification index automatically assigned and form repopulated

**User Action: Delete Classification**  
- **System Response:** Classification removed from respective state/location with auto-save
- **Business Rule:** Minimum one classification required per state on multi-state quotes
- **Validation:** Cannot remove if minimum requirements would be violated

### 4.2 Downstream Impacts

#### 4.21 Applications Page
Classification information captured in quote workflow may require additional payroll documentation or business operation details.

#### 4.22 Rating Engine
Classification codes and payroll amounts directly drive workers compensation premium calculations and rate applications.

## Source Code Details:
**Primary Location:** ctl_WCP_Classification.ascx (individual classification control) + ctl_WCP_Coverages.ascx.vb Lines 1132-1240 (populate logic)  
**Secondary Location:** ctl_WCP_Coverages.ascx Lines 48-60 (classification repeater)  
**External Dependencies:** Classification helper services and class code lookups

---

## 5. Endorsements Section

### 5.1 Inclusion of Sole Proprietors, Partners, and LLC Members

### Field Specifications

**Basic Field Configuration:**
- **Field Type:** Checkbox endorsement
- **Business Label:** Dynamic based on quote states - "Inclusion of Sole Proprietors, Partners, and LLC Members (WC 00 03 10)(IN/IL)" OR "Inclusion of Sole Proprietors, Partners, and LLC Members (WC 00 03 10)(IN/IL/KY)"
- **Position:** Endorsements section
- **Required Status:** Optional endorsement

### Complete Option Set

**Available Options:**
- **Checked:** Endorsement selected - Sole proprietors, partners, and LLC members included in coverage
- **Unchecked:** Endorsement not selected - Standard exclusions apply

**Label Variations:**
- **IN/IL Quotes:** "Inclusion of Sole Proprietors, Partners, and LLC Members (WC 00 03 10)(IN/IL)"
- **KY Governing State or KY Subquote:** "Inclusion of Sole Proprietors, Partners, and LLC Members (WC 00 03 10)(IN/IL/KY)"

### 5.1.1 User Selections/User Interactions

When the endorsement checkbox for "Inclusion of Sole Proprietors, Partners, and LLC Members" is selected, the system records the coverage election and displays an informational alert about documentation requirements.

The system stores the selection and applies the endorsement to appropriate states based on quote configuration (IN/IL or IN/IL/KY depending on states present).

### 5.1.2 Downstream Impacts

#### 5.1.21 Applications Page
When the Inclusion of Sole Proprietors, Partners, and LLC Members endorsement has been selected, users must provide written proof of health insurance coverage for each included person via the Upload tool in VelociRater or send documentation to their Underwriter.

#### 5.1.22 Rating Engine  
The endorsement election affects coverage scope and may impact premium calculations for included proprietors, partners, and members.

### 5.1.3 UI Alert Messages

**Alert 1: Documentation Requirement**
- **Location:** Endorsements section when checkbox selected
- **Trigger:** User checks the Inclusion of Sole Proprietors, Partners, and LLC Members checkbox
- **Alert Text:** **"Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter."**

## Source Code Details:
**Primary Location:** ctl_WCP_Coverages.ascx Lines 96-132 (endorsement markup) + ctl_WCP_Coverages.ascx.vb Lines 524-540 (label logic)  
**Secondary Location:** vrWCP.js Lines 29-30 (alert functionality)  
**External Dependencies:** NA

---

### 5.2 Blanket Waiver of Subrogation (IN/IL Only)

### Field Specifications

**Basic Field Configuration:**
- **Field Type:** Checkbox endorsement with state-specific availability
- **Business Label:** "Blanket Waiver of Subrogation (IN/IL Only)"
- **Position:** Endorsements section
- **Required Status:** Optional endorsement available only for IN/IL states

### Complete Option Set

**Available Options:**
- **Checked:** Blanket Waiver of Subrogation endorsement selected
- **Unchecked:** Blanket Waiver of Subrogation endorsement not selected

**State Availability:**
- **Visible When:** Quote contains Indiana (IN) OR Illinois (IL) states
- **Hidden When:** Quote contains only Kentucky (KY) state

### 5.2.1 User Selections/User Interactions

When the endorsement checkbox for "Blanket Waiver of Subrogation" is selected, the system records the waiver election for IN/IL states and applies the coverage modification.

When the endorsement checkbox is unchecked after being previously selected, the system displays a confirmation dialog to verify the user's intent to remove the coverage.

### 5.2.2 Downstream Impacts

#### 5.2.21 Applications Page
Blanket Waiver of Subrogation endorsement selections are captured in quote workflow and do not generate additional application page requirements.

#### 5.2.22 Rating Engine
The endorsement affects subrogation rights and may impact premium calculations and coverage terms for IN/IL states.

### 5.2.3 UI Alert Messages

**Alert 1: Coverage Removal Confirmation**
- **Location:** Endorsements section when checkbox unchecked
- **Trigger:** User unchecks previously selected Blanket Waiver of Subrogation checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

## Source Code Details:
**Primary Location:** ctl_WCP_Coverages.ascx Lines 133-139 (endorsement markup)  
**Secondary Location:** vrWCP.js Lines 43-70 (confirmation dialog)  
**External Dependencies:** NA

---

### 5.3 Waiver of Subrogation (IN/IL Only)

### Field Specifications

**Basic Field Configuration:**
- **Field Type:** Checkbox endorsement with conditional number input field
- **Business Label:** "Waiver of Subrogation (IN/IL Only)"
- **Position:** Endorsements section
- **Required Status:** Optional endorsement with conditional required field

**Associated Number Field:**
- **Field Type:** Numeric input
- **Business Label:** "Number of Waivers"
- **Visibility:** Conditional - Appears only when checkbox selected
- **Required Status:** Required when parent checkbox is selected

### Complete Option Set

**Available Options:**
- **Checkbox States:** Checked (endorsement selected) / Unchecked (endorsement not selected)
- **Number Field Values:** Positive numeric values when endorsement selected

**State Availability:**
- **Visible When:** Quote contains Indiana (IN) OR Illinois (IL) states
- **Hidden When:** Quote contains only Kentucky (KY) state

### 5.3.1 User Selections/User Interactions

When the endorsement checkbox for "Waiver of Subrogation" is selected, the system enables the "Number of Waivers" field and makes it required for form completion.

When the endorsement checkbox is unchecked, the system hides the "Number of Waivers" field and clears any previously entered value.

The "Number of Waivers" field accepts numeric input and validates that the value is greater than 0 when the endorsement is selected.

### 5.3.2 Downstream Impacts

#### 5.3.21 Applications Page  
When the Waiver of Subrogation endorsement has been selected, users must provide individual waiver details for the specified number of waivers through additional data entry or documentation upload.

#### 5.3.22 Rating Engine
The number of waivers affects premium calculations and coverage modifications for IN/IL states with individual waiver tracking.

## Source Code Details:
**Primary Location:** ctl_WCP_Coverages.ascx Lines 140-155 (endorsement and number field markup)  
**Secondary Location:** CheckWaiverOfSubro method (conditional field management)  
**External Dependencies:** NA

---

### 5.4 Exclusion of Amish Workers (IN Only)

### Field Specifications

**Basic Field Configuration:**
- **Field Type:** Checkbox endorsement with Indiana-specific availability  
- **Business Label:** "Exclusion of Amish Workers (IN Only)"
- **Position:** Endorsements section
- **Required Status:** Optional endorsement available only for Indiana quotes

### Complete Option Set

**Available Options:**
- **Checked:** Exclusion of Amish Workers endorsement selected
- **Unchecked:** Exclusion of Amish Workers endorsement not selected

**State Availability:**
- **Visible When:** Quote contains Indiana (IN) state
- **Hidden When:** Indiana not present on quote (`style="display:none"` applied)

### 5.4.1 User Selections/User Interactions

When the endorsement checkbox for "Exclusion of Amish Workers" is selected, the system records the exclusion election specifically for Indiana state coverage and applies the worker category exclusion.

The endorsement is only displayed when Indiana state is present on the quote, ensuring state-specific compliance requirements are met.

### 5.4.2 Downstream Impacts

#### 5.4.21 Applications Page
Exclusion of Amish Workers endorsement selections are captured in quote workflow and do not generate additional application page requirements.

#### 5.4.22 Rating Engine
The endorsement affects coverage scope by excluding specific worker categories and may impact premium calculations for Indiana coverage.

## Source Code Details:
**Primary Location:** ctl_WCP_Coverages.ascx Lines 156-162 (endorsement markup) + Lines 706-715 (state logic)  
**Secondary Location:** NA  
**External Dependencies:** NA

---

### 5.5 Exclusion of Executive Officer (IN/KY Only)

### Field Specifications

**Basic Field Configuration:**
- **Field Type:** Checkbox endorsement with dynamic label and informational text
- **Business Label:** "Exclusion of Executive Officer (IN)" OR "Exclusion of Executive Officer (IN/KY)" based on KY effective date
- **Position:** Endorsements section  
- **Required Status:** Optional endorsement with conditional informational display

**Associated Informational Text:**
- **Display Condition:** Appears when checkbox selected AND Indiana state present on quote
- **Content:** Links to Indiana WC form with submission instructions

### Complete Option Set

**Available Options:**
- **Checked:** Exclusion of Executive Officer endorsement selected
- **Unchecked:** Exclusion of Executive Officer endorsement not selected

**Label Variations:**
- **Pre-KY Effective Date:** "Exclusion of Executive Officer (IN)"
- **KY Effective Date Reached:** "Exclusion of Executive Officer (IN/KY)"

### 5.5.1 User Selections/User Interactions

When the endorsement checkbox for "Exclusion of Executive Officer" is selected, the system records the exclusion election for applicable states (IN or IN/KY based on effective date) and displays state-specific informational content.

The system updates the label text dynamically based on whether the Kentucky effective date has been reached, changing from "(IN)" to "(IN/KY)" as appropriate.

When the endorsement is selected and Indiana state is present on the quote, additional informational text displays with form references and submission instructions.

### 5.5.2 Downstream Impacts

#### 5.5.21 Applications Page
When the Exclusion of Executive Officer endorsement has been selected, users may need to complete Indiana WC form 36097 and submit it with additional officer information as specified in the informational guidance.

#### 5.5.22 Rating Engine
The endorsement affects coverage scope by excluding executive officers from coverage and impacts premium calculations for IN/KY states.

## Source Code Details:
**Primary Location:** ctl_WCP_Coverages.ascx Lines 163-175 (endorsement markup) + Lines 176-179 (informational text)  
**Secondary Location:** NA  
**External Dependencies:** NA

---

### 5.6 Exclusion of Sole Proprietors, Partners, Officers, LLC Members & others (IL Only)

### Field Specifications  

**Basic Field Configuration:**
- **Field Type:** Checkbox endorsement with Illinois-specific availability
- **Business Label:** "Exclusion of Sole Proprietors, Partners, Officers, LLC Members & others (IL Only)"
- **Position:** Endorsements section
- **Required Status:** Optional endorsement available only for Illinois multistate-capable effective dates

### Complete Option Set

**Available Options:**
- **Checked:** IL-specific exclusion endorsement selected
- **Unchecked:** IL-specific exclusion endorsement not selected

**State Availability:**
- **Visible When:** Multistate-capable effective dates AND Illinois (IL) state present on quote
- **Hidden When:** Pre-multistate effective dates OR Illinois not present on quote

### 5.6.1 User Selections/User Interactions

When the endorsement checkbox for "Exclusion of Sole Proprietors, Partners, Officers, LLC Members & others (IL Only)" is selected, the system records the Illinois-specific exclusion election separately from Indiana/Kentucky exclusions.

The endorsement is only displayed for multistate-capable effective dates when Illinois state is present on the quote, ensuring proper state-specific exclusion handling.

### 5.6.2 Downstream Impacts

#### 5.6.21 Applications Page
Exclusion of Sole Proprietors, Partners, Officers, LLC Members & others (IL Only) endorsement selections are captured in quote workflow and do not generate additional application page requirements.

#### 5.6.22 Rating Engine
The endorsement affects Illinois coverage scope by excluding specified categories and impacts premium calculations specifically for Illinois coverage.

## Source Code Details:
**Primary Location:** ctl_WCP_Coverages.ascx Lines 180-186 (endorsement markup) + Lines 741-749 (IL logic)  
**Secondary Location:** NA  
**External Dependencies:** NA

---

### 5.7 Rejection of Coverage Endorsement (KY Only)

### Field Specifications

**Basic Field Configuration:**
- **Field Type:** Checkbox endorsement with Kentucky-specific availability and effective date logic
- **Business Label:** "Rejection of Coverage Endorsement (KY Only)"
- **Position:** Endorsements section
- **Required Status:** Optional endorsement available only for Kentucky effective dates

### Complete Option Set

**Available Options:**
- **Checked:** Rejection of Coverage Endorsement selected
- **Unchecked:** Rejection of Coverage Endorsement not selected

**State and Date Availability:**
- **Visible When:** KY effective date reached AND Kentucky (KY) state present on quote
- **Hidden When:** Pre-KY effective date OR Kentucky not present on quote

### 5.7.1 User Selections/User Interactions

When the endorsement checkbox for "Rejection of Coverage Endorsement" is selected, the system records the coverage rejection election specifically for Kentucky state coverage.

The endorsement is only displayed when both the Kentucky effective date has been reached and Kentucky state is present on the quote, ensuring proper state and timing compliance.

### 5.7.2 Downstream Impacts

#### 5.7.21 Applications Page
Rejection of Coverage Endorsement selections are captured in quote workflow and may require additional documentation regarding coverage rejection reasons and alternative coverage arrangements.

#### 5.7.22 Rating Engine
The endorsement affects Kentucky coverage by enabling coverage rejection options and impacts premium calculations and coverage scope for Kentucky coverage.

## Source Code Details:
**Primary Location:** ctl_WCP_Coverages.ascx Lines 187-193 (endorsement markup) + Lines 764-773 (KY logic)  
**Secondary Location:** NA  
**External Dependencies:** IFM.VR.Common.Helpers.MultiState.General (state logic helpers)

---

## 6. Supporting Controls

### 6.1 Quote Summary Control

### Field Specifications

**Basic Field Configuration:**
- **Field Type:** Read-only display control
- **Business Label:** Quote summary information
- **Position:** Supporting area of WCP interface
- **Required Status:** Display only - no user interaction required

**Function:** Displays premium calculations and coverage summaries pulled from rated quote data.

### 6.2 Email UW Control

### Field Specifications

**Basic Field Configuration:**
- **Field Type:** Action button interface
- **Business Label:** Email underwriter functionality
- **Position:** Supporting area of WCP interface
- **Required Status:** Optional user action

**Function:** Provides escalation path for complex risks by allowing users to email underwriter for assistance.

### 6.3 IRPM (Insurance Rate and Premium Manual) Control

### Field Specifications

**Basic Field Configuration:**
- **Field Type:** Rating calculation interface
- **Business Label:** Rate and premium development
- **Position:** Integrated with WCP rating workflow
- **Required Status:** System component - automatic operation

**Function:** Interfaces with Diamond rating engine for rate calculation and premium development with background processing.

## Source Code Details:
**Primary Location:** ctl_WCP_QuoteSummary.ascx + ctl_WCP_PFSummary.ascx + ctlCommercial_IRPM.ascx  
**Secondary Location:** VR3WCP.aspx (main page integration)  
**External Dependencies:** Diamond rating services and email system

---

## 7. JavaScript and Client-Side Behavior

### 7.1 Coverage Management Functions

### Field Specifications

**VR WCP JavaScript Module (vrWCP.js):**
- **Function Type:** Client-side behavior management
- **Primary Functions:** Coverage checkbox management, validation, and user interaction handling
- **Integration:** Works with server-side validation and form processing

### Complete Functional Set

**Coverage Checkbox Management:**
- **Function:** `CoverageCheckboxChanged()` - Handles all endorsement checkbox interactions
- **Parameters:** 7 parameters including checkbox ID, data rows, and info row for complex display logic
- **Behavior:** Shows/hides related fields, displays confirmation dialogs, triggers alerts

**Experience Modification Validation:**
- **Function:** `ExperienceModificationValueChanged()` - Validates decimal input format
- **Validation:** Regex pattern ensures single decimal point format
- **Integration:** Works with server-side date field enable/disable logic

**Employers Liability Change Handler:**
- **Function:** `EmployersLiabilityLimitsChanged()` - Previously triggered authority alerts (removed 10/13/2020)
- **Current State:** No active client-side validation

## Source Code Details:
**Primary Location:** vrWCP.js Lines 1-100 (complete JavaScript module)  
**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 160-200 (JavaScript injection)  
**External Dependencies:** jQuery for DOM manipulation

---

**End of Document**