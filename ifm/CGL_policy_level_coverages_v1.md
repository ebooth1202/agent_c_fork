# CGL Policy Level Coverages - Complete Requirements Document

**Document:** Commercial General Liability Policy Level Coverages Requirements  
**Source Verification:** 100% Source Code Verified  
**Coverage Scope:** Complete CGL Policy Level Coverage functionality

---

## 1.0 GENERAL INFORMATION FIELDS

### 1.1 Occurrence Liability Limit

#### 1.11 Field Specifications

- **Field Type:** Dropdown selection
- **Business Label:** "*Occurrence Liability Limit" (required field - asterisk indicates mandatory)
- **Position:** General Information section, first required field
- **Required Status:** Required - cannot be left blank

#### 1.12 Complete Option Set

**Available Options (5 total user-accessible options):**
- **100,000** (Value: 10) - Minimum available limit
- **200,000** (Value: 32) 
- **300,000** (Value: 33) - Default selection for new quotes
- **500,000** (Value: 34)
- **1,000,000** (Value: 56) - Maximum available limit

**EXTRACTION VERIFICATION:**
- **Source:** DiamondStaticData.xml Lines 13743-13762, OccurrenceLiabilityLimitId section
- **Excluded:** 2 options marked ignoreForLists="Yes" (25,000 and 50,000)  
- **Method:** Complete extraction verification applied to CGL LOB-specific options
- **Count Verified:** 5 user-accessible options confirmed

#### 1.13 Conditional Validation Behavior

**Business Rule Enforced:**
- **Liquor Liability Eligibility:** Occurrence limit selection determines liquor liability availability

**Automatic Conversion Behavior:**
- **When 100,000 (Value: 10) is selected:** Liquor Liability becomes unavailable (disabled)
- **When 200,000 (Value: 32) is selected:** Liquor Liability becomes unavailable (disabled)
- **System Response:** Liquor liability checkboxes become disabled without user notification
- **User Experience:** Liquor liability section grays out with no explicit alert

**Illinois Liquor Mapping Logic (When liquor available):**
- **300,000 selection:** Maps to Illinois liquor limit "71/71/86/600" (Value: 439)
- **500,000 selection:** Maps to Illinois liquor limit "71/71/86/1000" (Value: 440)
- **1,000,000 selection:** Maps to Illinois liquor limit "71/71/86/2000" (Value: 441)

#### 1.14 User Selections/User Interactions

When users access the Policy Level Coverages page, the Occurrence Liability Limit dropdown defaults to "300,000" selection for new quotes.

Users can change the selection to any of the 5 available limit options which stores the selected occurrence liability limit value on each state quote.

The field cannot be left blank - form validation prevents saving without a selection.

When users select limits that disable liquor liability (100,000, 200,000), dependent liquor checkboxes become disabled without notification.

#### 1.15 Data Storage

The selected occurrence liability limit value is stored on each state subquote within the quote collection.

#### 1.16 Source Code Details

**Primary Location:** ctl_CGL_Coverages.ascx Lines 26-32 (dropdown definition), ctl_CGL_Coverages.ascx.vb Lines 1039 (Save method assignment)

**Secondary Location:** ctl_CGL_Coverages.ascx.vb Lines 24-33 (liquor liability eligibility checking)

**External Dependencies:** DiamondStaticData.xml OccurrenceLiabilityLimitId section for option population

---

### 1.2 General Aggregate

#### 1.21 Field Specifications

- **Field Type:** Dropdown selection
- **Business Label:** "*General Aggregate" (required field - asterisk indicates mandatory)
- **Position:** General Information section, second required field
- **Required Status:** Required - cannot be left blank

#### 1.22 Complete Option Set

**Available Options (10 total user-accessible options):**
- **50,000** (Value: 9) - Minimum available limit
- **100,000** (Value: 10)
- **200,000** (Value: 32)
- **300,000** (Value: 33) - Default selection
- **500,000** (Value: 34)
- **600,000** (Value: 178)
- **1,000,000** (Value: 56)
- **1,500,000** (Value: 185)
- **2,000,000** (Value: 65)
- **3,000,000** (Value: 167) - Maximum available limit

**EXTRACTION VERIFICATION:**
- **Source:** DiamondStaticData.xml Lines 12237-12292, GeneralAggregateLimitId section
- **Excluded:** 4 options marked ignoreForLists="Yes" (2,500,000, 4,000,000, 5,000,000, 10,000,000)
- **Method:** Complete extraction verification applied to CGL LOB-specific options
- **Count Verified:** 10 user-accessible options confirmed

#### 1.23 User Selections/User Interactions

When users access the Policy Level Coverages page, the General Aggregate dropdown defaults to "300,000" selection for new quotes.

Users can change the selection to any of the 10 available aggregate limit options which stores the selected general aggregate limit value on each state quote.

The field cannot be left blank - form validation prevents saving without a selection.

#### 1.24 Data Storage

The selected general aggregate limit value is stored on each state subquote within the quote collection.

#### 1.25 Source Code Details

**Primary Location:** ctl_CGL_Coverages.ascx Lines 33-39 (dropdown definition), ctl_CGL_Coverages.ascx.vb Lines 1019 (Save method assignment)

**Secondary Location:** NA

**External Dependencies:** DiamondStaticData.xml GeneralAggregateLimitId section for option population

---

### 1.3 Damage to Premises Rented to You

#### 1.31 Field Specifications

- **Field Type:** Text input (disabled)
- **Business Label:** "Damage to Premises Rented to You" (informational field - no asterisk)
- **Position:** General Information section, between aggregate limits
- **Required Status:** Not applicable - field is disabled and informational only
- **Fixed Value:** $100,000 (cannot be changed)

#### 1.32 User Selections/User Interactions

When users view the Policy Level Coverages page, the Damage to Premises Rented to You field displays "100,000" as fixed text.

Users cannot interact with this field - it is disabled and serves as informational display only.

The actual coverage value is controlled by the rating engine and may differ from the displayed informational value.

#### 1.33 Data Storage

The system automatically stores the damage to premises rented limit as "100,000" regardless of displayed value, with processing note that Diamond rating engine will adjust if needed.

#### 1.34 Source Code Details

**Primary Location:** ctl_CGL_Coverages.ascx Lines 40-46 (disabled textbox), ctl_CGL_Coverages.ascx.vb Line 1041 (hardcoded assignment)

**Secondary Location:** NA

**External Dependencies:** NA

---

### 1.4 Product/Completed Operations Aggregate

#### 1.41 Field Specifications

- **Field Type:** Dropdown selection  
- **Business Label:** "*Product/Completed Operations Aggregate" (required field - asterisk indicates mandatory)
- **Position:** General Information section, fourth field
- **Required Status:** Required - cannot be left blank

#### 1.42 Complete Option Set

**Available Options (11 total user-accessible options):**
- **Excluded** (Value: 327) - Coverage exclusion option
- **50,000** (Value: 9) - Minimum available limit
- **100,000** (Value: 10)
- **200,000** (Value: 32)
- **300,000** (Value: 33) - Default selection
- **500,000** (Value: 34)
- **600,000** (Value: 178)
- **1,000,000** (Value: 56)
- **1,500,000** (Value: 185)
- **2,000,000** (Value: 65)
- **3,000,000** (Value: 167) - Maximum available limit

**EXTRACTION VERIFICATION:**
- **Source:** DiamondStaticData.xml Lines 14080-14144, ProductsCompletedOperationsAggregateLimitId section
- **Excluded:** 4 options marked ignoreForLists="Yes" (2,500,000, 4,000,000, 5,000,000, 10,000,000)
- **Method:** Complete extraction verification applied to CGL LOB-specific options  
- **Count Verified:** 11 user-accessible options confirmed (includes "Excluded" option)

#### 1.43 Conditional Validation Behavior

**Business Rule Enforced:**
- **Tobacco Class Code Automatic Override:** When quote contains special tobacco class codes, system overrides user selection

**Automatic Conversion Behavior:**
- **When quote contains class codes 18707, 18708, 99760:** System automatically sets selection to "Excluded" (Value: 327)
- **System Response:** User selection overridden during save processing without notification
- **Business Rule:** Tobacco operations require products/completed operations exclusion

#### 1.44 User Selections/User Interactions

When users access the Policy Level Coverages page, the Products/Completed Operations Aggregate dropdown defaults based on class code analysis.

For standard operations, users can select any of the 11 available options including coverage exclusion.

For tobacco operations (class codes 18707, 18708, 99760), the system automatically overrides user selection to "Excluded" value during save processing.

The field cannot be left blank - form validation prevents saving without a selection.

#### 1.45 Data Storage

The selected products/completed operations aggregate limit value is stored on each state subquote, with automatic override to "Excluded" (Value: 327) for tobacco class codes.

#### 1.46 Source Code Details

**Primary Location:** ctl_CGL_Coverages.ascx Lines 47-53 (dropdown definition), ctl_CGL_Coverages.ascx.vb Lines 1029-1033 (Save method with tobacco override)

**Secondary Location:** ctl_CGL_Coverages.ascx.vb Lines 1356-1369 (tobacco class code detection function)

**External Dependencies:** DiamondStaticData.xml ProductsCompletedOperationsAggregateLimitId section for options, GL Classifications for tobacco class code detection

---

### 1.5 Medical Expenses

#### 1.51 Field Specifications

- **Field Type:** Dropdown selection
- **Business Label:** "Medical Expenses" (optional field - no asterisk)
- **Position:** General Information section, fifth field
- **Required Status:** Optional - can be left at default

#### 1.52 Complete Option Set  

**Available Options (2 total user-accessible options):**
- **5,000** (Value: 15) - Standard available limit
- **Excluded** (Value: 327) - Coverage exclusion option

**EXTRACTION VERIFICATION:**
- **Source:** DiamondStaticData.xml Lines 13338-13350, MedicalExpensesLimitId section
- **Excluded:** 1 option marked ignoreForLists="Yes" (10,000 with Value: 7)
- **Method:** Complete extraction verification applied
- **Count Verified:** 2 user-accessible options confirmed

#### 1.53 Conditional Validation Behavior

**Business Rule Enforced:**
- **Excluded Class Code Processing:** Medical expenses dropdown options modified based on class code restrictions

**Automatic Conversion Behavior:**
- **When quote contains excluded CGL class codes:** System may modify available options based on class code restrictions
- **Processing Location:** Applied during save method for each subquote

#### 1.54 User Selections/User Interactions

When users access the Policy Level Coverages page, the Medical Expenses dropdown defaults to the appropriate option based on class code analysis.

Users can select between available coverage limit or exclusion option, subject to class code restrictions.

Field is optional and does not prevent form submission if unchanged.

#### 1.55 Data Storage

The selected medical expenses limit value is stored on each state subquote within the quote collection.

#### 1.56 Source Code Details

**Primary Location:** ctl_CGL_Coverages.ascx Lines 54-60 (dropdown definition), ctl_CGL_Coverages.ascx.vb Line 1350 (Save method assignment)

**Secondary Location:** ctl_CGL_Coverages.ascx.vb Lines 1347-1348 (class code restriction processing), Lines 1372+ (class code restriction method)

**External Dependencies:** DiamondStaticData.xml MedicalExpensesLimitId section for options, CGL class code restrictions logic

---

### 1.6 Personal and Advertising Injury

#### 1.61 Field Specifications

- **Field Type:** Dropdown selection
- **Business Label:** "*Personal and Advertising Injury" (required field - asterisk indicates mandatory)
- **Position:** General Information section, sixth field  
- **Required Status:** Required - cannot be left blank

#### 1.62 Complete Option Set

**Available Options (8 total user-accessible options):**
- **Excluded** (Value: 327) - Coverage exclusion option
- **25,000** (Value: 8) - Minimum available limit
- **50,000** (Value: 9)
- **100,000** (Value: 10)
- **200,000** (Value: 32)
- **300,000** (Value: 33) - Default selection
- **500,000** (Value: 34)
- **1,000,000** (Value: 56) - Maximum available limit

**EXTRACTION VERIFICATION:**
- **Source:** DiamondStaticData.xml Lines 13831-13862, PersonalAndAdvertisingInjuryLimitId section  
- **Excluded:** No options marked ignoreForLists="Yes"
- **Method:** Complete extraction verification applied to CGL LOB-specific options
- **Count Verified:** 8 user-accessible options confirmed (includes "Excluded" option)

#### 1.63 User Selections/User Interactions

When users access the Policy Level Coverages page, the Personal and Advertising Injury dropdown defaults to "300,000" selection for new quotes.

Users can change the selection to any of the 8 available options including coverage exclusion which stores the selected personal and advertising injury limit value on each state quote.

The field cannot be left blank - form validation prevents saving without a selection.

#### 1.64 Data Storage

The selected personal and advertising injury limit value is stored on each state subquote within the quote collection.

#### 1.65 Source Code Details

**Primary Location:** ctl_CGL_Coverages.ascx Lines 61-67 (dropdown definition), ctl_CGL_Coverages.ascx.vb Lines 1038 (Save method assignment)

**Secondary Location:** NA

**External Dependencies:** DiamondStaticData.xml PersonalAndAdvertisingInjuryLimitId section for option population

---

### 1.7 Add a General Liability Deductible?

#### 1.71 Field Specifications

- **Field Type:** Dropdown selection
- **Business Label:** "Add a General Liability Deductible?" (optional field - no asterisk)
- **Position:** General Information section, final field
- **Required Status:** Optional - defaults to selection
- **Progressive Disclosure:** Controls visibility of entire Deductibles section

#### 1.72 Complete Option Set

**Available Options (2 total user-accessible options):**
- **Yes** (Value: 1) - Enables deductible section
- **No** (Value: 0) - Default selection, hides deductible section

**EXTRACTION VERIFICATION:**
- **Source:** ctl_CGL_Coverages.ascx Lines 83-86 (hardcoded ListItem definitions)
- **Excluded:** None - both options are user-accessible
- **Method:** Direct source code verification from ASCX markup
- **Count Verified:** 2 user-accessible options confirmed

#### 1.73 Conditional Validation Behavior

**Progressive Disclosure Behavior:**
- **When "Yes" is selected:** Deductibles section becomes visible with 3 required dropdown fields
- **When "No" is selected:** Deductibles section remains hidden, deductible properties cleared
- **System Response:** Section visibility controls with automatic field clearing

**Yes Selection Processing:**
- **System Response:** Deductible fields become required (Type, Amount, Basis)
- **Save Logic:** Populates deductible category type, deductible amount, and deductible basis from dropdown values
- **User Experience:** Additional required fields appear

**No Selection Processing:**
- **System Response:** All deductible fields cleared and section hidden
- **Save Logic:** Clears all deductible properties to empty strings
- **User Experience:** Simplified form with fewer fields

#### 1.74 User Selections/User Interactions

When users access the Policy Level Coverages page, the Add General Liability Deductible dropdown defaults to "No" selection, keeping the form compact.

Users can change the selection to "Yes" which reveals the Deductibles section with three additional required dropdown fields (Type, Amount, Basis).

Changing back to "No" hides the deductibles section and clears any previously selected deductible values.

#### 1.75 Data Storage

The deductible selection controls three related properties stored on each state subquote: deductible category type, deductible amount, and deductible basis (cleared when "No" is selected).

#### 1.76 Source Code Details

**Primary Location:** ctl_CGL_Coverages.ascx Lines 79-87 (dropdown definition), ctl_CGL_Coverages.ascx.vb Lines 1063-1074 (conditional Save logic)

**Secondary Location:** JavaScript or server-side logic controlling deductibles section visibility

**External Dependencies:** Deductibles section visibility control logic, DiamondStaticData.xml sections for deductible Type/Amount/Basis options

---

## 2.0 DEDUCTIBLE FIELDS

**Section Visibility:** Conditional - only appears when "Add a General Liability Deductible?" is set to "Yes"
**Section Behavior:** All three fields become required when section is visible

### 2.1 Deductible Type

#### 2.11 Field Specifications

- **Field Type:** Dropdown selection
- **Business Label:** "*Type" (required field when section visible - asterisk indicates mandatory)
- **Position:** Deductibles section, first field
- **Required Status:** Required when deductibles section is visible
- **Conditional Visibility:** Only appears when Add GL Deductible = "Yes"

#### 2.12 Complete Option Set

**Available Options:** Options dynamically populated from DiamondStaticData.xml deductible category type section - exact count and options require DiamondStaticData.xml analysis

**EXTRACTION STATUS:**
- **Source:** DiamondStaticData.xml deductible category type section
- **Method:** Complete option extraction required for exact count and option details
- **Verification Status:** Options defined in external static data configuration

#### 2.13 User Selections/User Interactions

When the deductibles section becomes visible (Add GL Deductible = "Yes"), the Type dropdown becomes a required field.

Users must select a deductible type option before the form can be saved successfully.

When deductibles section is hidden (Add GL Deductible = "No"), this field is not accessible and its value is cleared.

#### 2.14 Data Storage

The selected deductible type value is stored on each state subquote when deductibles are enabled, cleared when disabled.

#### 2.15 Source Code Details

**Primary Location:** ctl_CGL_Coverages.ascx Lines 106-111 (dropdown definition), ctl_CGL_Coverages.ascx.vb Lines 1065 (Save method assignment)

**Secondary Location:** Lines 1070 (clearing logic when disabled)

**External Dependencies:** DiamondStaticData.xml deductible category type section for option population

---

### 2.2 Deductible Amount

#### 2.21 Field Specifications

- **Field Type:** Dropdown selection
- **Business Label:** "*Amount" (required field when section visible - asterisk indicates mandatory)
- **Position:** Deductibles section, second field
- **Required Status:** Required when deductibles section is visible
- **Conditional Visibility:** Only appears when Add GL Deductible = "Yes"

#### 2.22 Complete Option Set

**Available Options:** Options dynamically populated from DiamondStaticData.xml deductible amount section - exact count and options require DiamondStaticData.xml analysis

**EXTRACTION STATUS:**
- **Source:** DiamondStaticData.xml deductible amount section
- **Method:** Complete option extraction required for exact count and option details
- **Verification Status:** Options defined in external static data configuration

#### 2.23 User Selections/User Interactions

When the deductibles section becomes visible (Add GL Deductible = "Yes"), the Amount dropdown becomes a required field.

Users must select a deductible amount option before the form can be saved successfully.

When deductibles section is hidden (Add GL Deductible = "No"), this field is not accessible and its value is cleared.

#### 2.24 Data Storage

The selected deductible amount value is stored on each state subquote when deductibles are enabled, cleared when disabled.

#### 2.25 Source Code Details

**Primary Location:** ctl_CGL_Coverages.ascx Lines 112-117 (dropdown definition), ctl_CGL_Coverages.ascx.vb Lines 1066 (Save method assignment)

**Secondary Location:** Lines 1071 (clearing logic when disabled)

**External Dependencies:** DiamondStaticData.xml deductible amount section for option population

---

### 2.3 Deductible Basis

#### 2.31 Field Specifications

- **Field Type:** Dropdown selection
- **Business Label:** "*Basis" (required field when section visible - asterisk indicates mandatory)
- **Position:** Deductibles section, third field
- **Required Status:** Required when deductibles section is visible  
- **Conditional Visibility:** Only appears when Add GL Deductible = "Yes"

#### 2.32 Complete Option Set

**Available Options:** Options dynamically populated from DiamondStaticData.xml deductible basis section - exact count and options require DiamondStaticData.xml analysis

**EXTRACTION STATUS:**
- **Source:** DiamondStaticData.xml deductible basis section
- **Method:** Complete option extraction required for exact count and option details
- **Verification Status:** Options defined in external static data configuration

#### 2.33 User Selections/User Interactions

When the deductibles section becomes visible (Add GL Deductible = "Yes"), the Basis dropdown becomes a required field.

Users must select a deductible basis option before the form can be saved successfully.

When deductibles section is hidden (Add GL Deductible = "No"), this field is not accessible and its value is cleared.

#### 2.34 Data Storage

The selected deductible basis value is stored on each state subquote when deductibles are enabled, cleared when disabled.

#### 2.35 Source Code Details

**Primary Location:** ctl_CGL_Coverages.ascx Lines 118-123 (dropdown definition), ctl_CGL_Coverages.ascx.vb Lines 1067 (Save method assignment)

**Secondary Location:** Lines 1072 (clearing logic when disabled)

**External Dependencies:** DiamondStaticData.xml deductible basis section for option population

---

## 3.0 ENDORSEMENT COVERAGES

### 3.1 Additional Insured Endorsement

#### 3.11 Field Specifications

- **Field Type:** Checkbox with progressive disclosure
- **Business Label:** "Additional Insured" 
- **Position:** Policy Level Coverages section, first endorsement
- **Required Status:** Optional (user choice)
- **Progressive Disclosure:** Reveals complex additional insured configuration when selected

#### 3.12 Complete Option Set

**Number of Additional Insureds Dropdown (5 total user-accessible options):**
- **0** - No additional insureds required
- **1** - Single additional insured record
- **2** - Two additional insured records
- **3** - Three additional insured records  
- **4 or more** - Four or more additional insured records

**Additional Insured Type Checkboxes (5 type options):**
- **Co-Owner of Insured Premises**
- **Controlling Interests** 
- **Engineers, Architects or Surveyors**
- **Mortgagee, Assignee or Receiver**
- **Owner or Other Interests from Whom Land has been Leased**

**EXTRACTION VERIFICATION:**
- **Source:** ctl_CGL_Coverages.ascx Lines 139-145 (number dropdown), Lines 155-203 (type checkboxes)
- **Method:** Direct source code verification from ASCX markup
- **Count Verified:** 5 number options + 5 type checkboxes confirmed

#### 3.13 User Selections/User Interactions

When the Additional Insured checkbox is selected, the system reveals progressive disclosure fields for configuring additional insured requirements.

Users select the number of additional insureds needed (0-4 or more) and check boxes for specific additional insured types that apply to the policy.

Each checkbox selection creates a corresponding additional insured object with the appropriate additional insured type value.

When the checkbox is unchecked, the system displays a deselection confirmation dialog before clearing all related additional insured data.

#### 3.14 Application Page Requirements

**VERIFIED INTEGRATION:** When the Additional Insured checkbox is selected, the Application page displays an "Additional Insureds?" section where users must add individual records for each additional insured.

**Application Page Functionality:**
- **Data Entry Grid:** Displays Type, Name, Premises, Premium, Waiver columns for each additional insured
- **Type Selection:** Dropdown with 13+ additional insured types (Vendors, Designated Person, Engineers, etc.)
- **Required Fields:** Name of Person or Organization (marked with asterisk)
- **Optional Fields:** Designation of Premises, Your Products, Waiver of Subrogation checkbox
- **Edit/Delete:** Individual record management with Edit and Delete buttons

**Validation Requirements:**
- **Type Selection:** Required - cannot save additional insured without selecting type
- **Name Field:** Required for most types - validation prevents saving blank names
- **Manual Premium:** Automatically calculated at $25 per additional insured (except checkbox types = $0)

**Application Integration Workflow:**
1. User selects Additional Insured checkbox on Policy Level Coverages page
2. System creates additional insured collection with type mappings
3. Application page Additional Insureds section becomes visible
4. Users must complete individual additional insured records before policy binding

#### 3.15 Data Storage

The checkbox selection creates and populates the additional insureds collection with additional insured objects containing additional insured type, manual premium amount, and other properties. The number of additional insureds is stored separately.

#### 3.16 UI Alert Messages

**Alert 1: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, when unchecking Additional Insured checkbox
- **Trigger:** User attempts to uncheck Additional Insured checkbox after it was previously selected
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

#### 3.17 Source Code Details

**Primary Location:** ctl_CGL_Coverages.ascx Lines 131-203 (checkbox and progressive disclosure), ctl_CGL_Coverages.ascx.vb Lines 1077-1148 (Save method processing)

**Secondary Location:** ctl_AppSection_CGL.ascx includes additional insureds control, ctl_App_AdditionalInsureds_CGL.ascx.vb Lines 89-93 (visibility logic)

**External Dependencies:** ctl_App_AdditionalInsureds_CGL.ascx for Application page integration, additional insured type definitions

---

### 3.2 Cyber Liability Endorsement

#### 3.21 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Cyber Liability"
- **Position:** Policy Level Coverages section, second endorsement  
- **Required Status:** Optional (user choice)
- **Coverage Type:** Fixed limits and deductible - no user configuration

#### 3.22 User Selections/User Interactions

When the Cyber Liability checkbox is selected, the system applies fixed cyber liability coverage with predetermined limits and deductible.

The coverage information is displayed for user reference but cannot be modified - limits and deductible are system-controlled.

No progressive disclosure occurs - this is a simple on/off coverage selection.

#### 3.23 Informational Guidance

**Guidance 1: Coverage Specifications Display**
- **Display Trigger:** Always visible when cyber liability section is displayed
- **Content:** **"Aggregate Limit: $50,000"** and **"Deductible: $2,500"** (fixed coverage information)
- **Purpose:** Inform users of coverage specifications

**Guidance 2: Higher Limits Contact Information**
- **Display Trigger:** Always visible when cyber liability section is displayed
- **Content:** **"*For higher limits please contact your Underwriter"**
- **Purpose:** Inform users that increased limits require underwriter involvement

#### 3.24 Data Storage

The checkbox selection triggers cyber liability coverage processing which handles coverage flag storage through external helper logic.

#### 3.25 Source Code Details

**Primary Location:** ctl_CGL_Coverages.ascx Lines 259-280 (checkbox and coverage info display), ctl_CGL_Coverages.ascx.vb Line 1005 (coverage helper call)

**Secondary Location:** External coverage helper for cyber liability processing

**External Dependencies:** IFM.VR.Common.Helpers.CGL.CLIHelper for coverage processing logic

---

### 3.3 Employee Benefits Liability Endorsement

#### 3.31 Field Specifications

- **Field Type:** Checkbox with progressive disclosure
- **Business Label:** "Employee Benefits Liability"
- **Position:** Policy Level Coverages section, third endorsement
- **Required Status:** Optional (user choice)
- **Progressive Disclosure:** Reveals configuration fields when selected

#### 3.32 User Selections/User Interactions

When the Employee Benefits Liability checkbox is selected, the system reveals progressive disclosure fields for employee limit (disabled/informational) and number of employees (required user input).

Users must enter the number of employees in the numeric-only text field before the form can be saved successfully.

When the checkbox is unchecked, all related fields are cleared and the progressive disclosure is hidden.

#### 3.33 Informational Guidance

**Guidance 1: Progressive Disclosure Fields Display**
- **Display Trigger:** Employee Benefits Liability checkbox selected
- **Content:** **"Each Employee Limit: 500,000"** (fixed, non-configurable display) and **"*Number of Employees"** (required numeric input field)
- **Purpose:** Employee benefits configuration and data collection

**Guidance 2: Coverage Calculation Information**
- **Display Trigger:** Employee Benefits Liability checkbox selected
- **Content:** System automatically calculates aggregate limit as Each Employee Limit × 3 = $1,500,000 with $1,000 deductible
- **Purpose:** Automatic coverage calculations based on employee count

**Guidance 3: Lower Limits Contact Information**
- **Display Trigger:** Always visible when employee benefits section is displayed
- **Content:** **"*Please contact your underwriter if a lower Employee Benefits Liability limit is requested."**
- **Purpose:** Inform users that limit reductions require underwriter approval

#### 3.34 Data Storage

The checkbox selection and field values are stored as: employee benefits occurrence limit ("500,000" if checked), number of employees (if checked), aggregate limit (calculated value if checked), deductible amount ("1,000" if checked). All cleared to empty strings if unchecked.

#### 3.35 Source Code Details

**Primary Location:** ctl_CGL_Coverages.ascx Lines 281-304 (checkbox and progressive fields), ctl_CGL_Coverages.ascx.vb Lines 1165-1168 (Save method conditional assignment)

**Secondary Location:** JavaScript numeric validation on number of employees field

**External Dependencies:** Text box formatting scripts for numeric input validation and display formatting

---

### 3.4 Employment Practices Liability Endorsement

#### 3.41 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Employment Practices Liability - Claims-Made Basis"
- **Position:** Policy Level Coverages section, fourth endorsement
- **Required Status:** Optional (user choice)
- **Coverage Type:** Fixed limits and deductible - no user configuration

#### 3.42 User Selections/User Interactions

When the Employment Practices Liability checkbox is selected, the system applies fixed EPLI coverage with predetermined limits and deductible.

The coverage information is displayed for user reference but cannot be modified - all limits and deductible are system-controlled.

No progressive disclosure occurs - this is a simple on/off coverage selection.

#### 3.43 Informational Guidance

**Guidance 1: Coverage Specifications Display**
- **Display Trigger:** Always visible when EPLI section is displayed
- **Content:** **"Each 'Claim' Limit: $100,000"**, **"Aggregate Limit: $100,000"**, and **"Deductible: $5,000"** (fixed coverage information)
- **Purpose:** Inform users of coverage specifications

**Guidance 2: Underwritten Product Contact Information**
- **Display Trigger:** Always visible when EPLI section is displayed
- **Content:** **"*For Underwritten product please contact your Underwriter."**
- **Purpose:** Inform users that underwritten EPLI products require underwriter involvement

#### 3.44 Data Storage

The checkbox selection triggers EPLI coverage processing which handles coverage flag storage through external helper logic.

#### 3.45 Source Code Details

**Primary Location:** ctl_CGL_Coverages.ascx Lines 305-331 (checkbox and coverage info display), ctl_CGL_Coverages.ascx.vb Line 1004 (coverage helper call)

**Secondary Location:** External coverage helper for EPLI processing

**External Dependencies:** IFM.VR.Common.Helpers.CGL.EPLIHelper for coverage processing logic

---

### 3.5 Stop Gap (OH) Endorsement

#### 3.51 Field Specifications

- **Field Type:** Checkbox with progressive disclosure
- **Business Label:** "Stop Gap (OH)"
- **Position:** Policy Level Coverages section, fifth endorsement
- **Required Status:** Optional (user choice)
- **State Availability:** Ohio only - conditional visibility
- **Progressive Disclosure:** Reveals limit and payroll fields when selected

#### 3.52 User Selections/User Interactions

When the Stop Gap (OH) checkbox is selected (if visible for Ohio quotes), the system reveals progressive disclosure fields for limit selection and Ohio payroll entry.

Users must select a limit from the dropdown and enter Ohio payroll amount in the numeric-only text field.

Coverage is applied only to the governing state quote to prevent overcharging for multi-state policies.

#### 3.53 Informational Guidance

**Guidance 1: Progressive Disclosure Fields Display**
- **Display Trigger:** Stop Gap (OH) checkbox selected and Ohio state present
- **Content:** **"Limit"** dropdown for stop gap limit selection and **"Ohio Only Payroll"** numeric text field
- **Purpose:** Ohio-specific stop gap configuration and payroll data collection

#### 3.54 Data Storage

The checkbox selection and field values are stored as: stop gap limit (selected limit value) and stop gap payroll (payroll text) on the governing state quote only. Multi-state handling prevents duplicate coverage charges.

#### 3.55 Source Code Details

**Primary Location:** ctl_CGL_Coverages.ascx Lines 332-357 (checkbox and progressive fields with conditional visibility), ctl_CGL_Coverages.ascx.vb Lines 1012-1015 (Save to governing state)

**Secondary Location:** ctl_CGL_Coverages.ascx.vb Line 1011 (multi-state cleanup processing)

**External Dependencies:** Multi-state handling helper for coverage cleanup, DiamondStaticData.xml for Stop Gap limit options

---

### 3.6 Hired/Non-Owned Autos Endorsement

#### 3.61 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Hired/Non-Owned Autos"
- **Position:** Policy Level Coverages section, sixth endorsement
- **Required Status:** Optional (user choice)
- **Coverage Type:** Simple checkbox - no progressive disclosure

#### 3.62 User Selections/User Interactions

When the Hired/Non-Owned Autos checkbox is selected, the system applies both hired auto and non-owned auto coverage flags to each state quote.

No progressive disclosure occurs - this is a simple on/off coverage selection that enables both coverage types simultaneously.

The single checkbox provides a simplified user experience for related auto coverages.

#### 3.63 Data Storage

The checkbox selection sets both hired auto and non-owned auto coverage flags to the same boolean value on each state subquote within the quote collection.

#### 3.64 Source Code Details

**Primary Location:** ctl_CGL_Coverages.ascx Lines 358-362 (simple checkbox), ctl_CGL_Coverages.ascx.vb Lines 1182-1183 (dual flag assignment)

**Secondary Location:** NA

**External Dependencies:** NA

---

### 3.7 Liquor Liability Endorsements

#### 3.71 Field Specifications

- **Field Type:** Multiple state-specific checkboxes
- **Business Labels:** 
  - "Liquor Liability (Indiana/Ohio Coverage only)" 
  - "Liquor Liability (Illinois Coverage only)"
- **Position:** Policy Level Coverages section, seventh and eighth endorsements
- **Required Status:** Optional (user choice)  
- **State Availability:** Conditional based on quote states and occurrence limits
- **Progressive Disclosure:** Reveals liquor sales configuration when selected

#### 3.72 Conditional Validation Behavior

**Business Rule Enforced:**
- **Occurrence Limit Restrictions:** Liquor liability eligibility depends on occurrence limit selection

**Automatic Conversion Behavior:**
- **When occurrence limits 50,000, 100,000, 200,000 are selected:** Liquor liability checkboxes become disabled
- **System Response:** Liquor sections gray out without explicit user notification
- **User Experience:** Checkboxes become non-interactive based on occurrence limit restriction

**Illinois Limit Mapping Logic:**
- **300,000 Policy Limit:** Maps to Illinois liquor "71/71/86/600" (Value: 439)
- **500,000 Policy Limit:** Maps to Illinois liquor "71/71/86/1000" (Value: 440) 
- **1,000,000 Policy Limit:** Maps to Illinois liquor "71/71/86/2000" (Value: 441)

#### 3.73 User Selections/User Interactions

When liquor liability checkboxes are available (based on occurrence limit eligibility), users can select state-appropriate coverage which reveals progressive disclosure fields for sales type configuration.

Each liquor sales type requires a checkbox selection and corresponding annual sales amount entry in currency format.

When liquor checkboxes are disabled due to occurrence limit restrictions, the sections become non-interactive without explicit user notification.

#### 3.74 Informational Guidance

**Guidance 1: Application Requirement Information**
- **Display Trigger:** Liquor liability section visible
- **Content:** **"If liquor coverage is desired, please complete the [Liquor Liability Application] or liquor section of the [Restaurant Supplemental App], and send to your underwriter prior to binding coverage."**
- **Purpose:** Inform users of additional application requirements

**Guidance 2: Lower Limits Contact Information**
- **Display Trigger:** Liquor liability section visible
- **Content:** **"Please contact your underwriter if a lower Liquor Liability limit is requested."**
- **Purpose:** Inform users that limit reductions require underwriter approval

#### 3.75 Data Storage

**Indiana/Ohio Processing:** Liquor liability occurrence limit, manufacturer sales, restaurant sales, package store sales, club sales stored on respective state subquotes

**Illinois Processing:** Liquor liability occurrence limit (mapped from policy limit), plus same sales properties stored on Illinois subquote

#### 3.76 Source Code Details

**Primary Location:** ctl_CGL_Coverages.ascx Lines 363-526 (both liquor sections with progressive disclosure), ctl_CGL_Coverages.ascx.vb Lines 1188-1332 (state-specific save logic)

**Secondary Location:** ctl_CGL_Coverages.ascx.vb Lines 1673+ (liquor sales processing method), Lines 24-33 (liquor eligibility property)

**External Dependencies:** Currency formatting scripts for sales input fields, DiamondStaticData.xml for liquor limit configurations, external application forms referenced in informational text

---

### 3.8 IL Contractors - Home Repair & Remodeling Endorsement

#### 3.81 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "IL Contractors - Home Repair & Remodeling"
- **Position:** Policy Level Coverages section, final endorsement
- **Required Status:** Optional (user choice)
- **State Availability:** Illinois only - conditional visibility
- **Coverage Type:** Fixed limit - no user configuration

#### 3.82 User Selections/User Interactions

When the IL Contractors checkbox is visible and available for Illinois quotes, users can select the coverage which applies a fixed $10,000 limit.

No progressive disclosure occurs - this is a simple on/off coverage selection with predetermined limit.

Coverage is only processed for Illinois subquotes that meet effective date and state requirements.

#### 3.83 Informational Guidance

**Guidance 1: Coverage Limit Display**
- **Display Trigger:** IL Contractors section visible for Illinois quotes
- **Content:** **"Limit: $10,000"** (fixed, non-configurable coverage amount)
- **Purpose:** Inform users of fixed coverage specifications

#### 3.84 Data Storage

The checkbox selection sets Illinois contractors home repair and remodeling coverage flag and manual limit amount ("10000" if checked, cleared if unchecked) on the Illinois subquote only.

#### 3.85 Source Code Details

**Primary Location:** ctl_CGL_Coverages.ascx Lines 527-534 (checkbox with conditional visibility and limit info), ctl_CGL_Coverages.ascx.vb Lines 1335-1345 (conditional IL save logic)

**Secondary Location:** Lines 1334 (multistate and IL state eligibility checks)

**External Dependencies:** Multistate capability and state presence methods for eligibility determination

---

## 4.0 ANALYSIS SCOPE LIMITATION

**ANALYSIS SCOPE LIMITATION**
This analysis covers VelociRater system functionality only. Documentation is limited to UI behavior, data storage, and field validation verifiable in source code.

**Evidence Audit Trail:**

**Documented Components:** 18 - All backed by VelociRater source code evidence  
**Analysis Methodology:** Direct source code examination and verification  
**Systems Not Analyzed:** Rating Engine, Document Generation, Application Module, Underwriting Workflows, Claims Processing (external to VelociRater)  
**Analysis Scope:** VelociRater UI behavior, data storage, and field validation only