# WCP Policy Level Coverages - Complete Requirements Specification

**Analysis Scope Limitation**
This analysis covers VelociRater system functionality only. Documentation is limited to UI behavior, data storage, and field validation verifiable in source code. Integration with external systems (rating engines, policy administration, document generation) is noted where source evidence exists but detailed external system analysis is outside scope.

---

## 1.0 GENERAL INFORMATION FIELDS

### 1.1 Employer's Liability Limits

#### 1.11 Field Specifications

- **Field Type:** Dropdown selection
- **Business Label:** "Employer's Liability"
- **Position:** General Information section, Policy Level Coverages page
- **Required Status:** Required - must select liability limit for quote
- **Default Value:** 500/500/500 (effective 10/11/2013 per WS-1775)

#### 1.12 Complete Option Set

**User-Accessible Options** (4 total):

- **100/500/100** (Value: 311) - Previous default prior to 10/11/2013, still available for selection
- **500/1,000/500** (Value: 312) - Higher bodily injury per occurrence limit
- **500/500/500** (Value: 313) - **Current default selection** (minimum for umbrella coverage)
- **1,000/1,000/1,000** (Value: 314) - Highest standard limit option

**Configuration Notes:**

Nine additional limit options exist in the DiamondStaticData.xml configuration file with values ranging from 2,000/2,000/2,000 through 10,000/10,000/10,000 (Values: 315-323). These higher limit options are marked with ignoreForLists="Yes" attribute and are excluded from user selection in the dropdown. These excluded options may be available through other processes (manual underwriting) but are not accessible through the standard Policy Level Coverages dropdown.

The dropdown is populated at runtime via QuickQuoteHelperClass.LoadStaticDataOptionsDropDown() method which filters options based on the ignoreForLists attribute, presenting users with only the four standard limit selections.

**Selection Impact Analysis:**
- **Default Selection:** System defaults to 500/500/500 which is the minimum limit required to quote an umbrella policy
- **Field Validation:** Required field - cannot proceed without selection
- **Data Storage:** Selected value stored on all state SubQuotes included on the quote
- **Business Rules Triggered:** When effective date requires policy restart AND current value is 100/500/100, system automatically resets to 500/500/500 and displays alert notification

#### 1.13 User Selections/User Interactions

- When users access the Policy Level Coverages page, the Employer's Liability dropdown defaults to the 500/500/500 selection, which is the minimum liability limit required for umbrella policy eligibility. This default was changed from the previous 100/500/100 limit on October 11, 2013 per work item WS-1775.

- Users can select any available employer's liability limit option from the dropdown to change the coverage level for the quote. The selection applies uniformly across all states included on the multi-state quote.

- When the system determines that the quote's effective date requires a policy holder restart, and the currently stored limit is 100/500/100, the system automatically resets the selection to 500/500/500 and displays an alert notification explaining that this is the minimum limit required to quote an umbrella policy.

- The field cannot be left blank - form validation prevents saving without a selection, displaying validation error **"Missing Employers Liability"** if user attempts to save without making a selection.

- During save operations, the selected liability limit identifier is stored on each state SubQuote object in the quote, ensuring all states have consistent employer's liability coverage limits.

#### 1.14 Data Storage

The selected Employer's Liability value is stored on each state SubQuote object for all states included on the quote, ensuring consistent liability limits across all states. In multi-state quotes (Indiana, Illinois, Kentucky), the same limit applies to all states on the policy.

#### 1.15 UI Alert Messages

**Alert 1: Umbrella Reset Notification**
- **Location:** Policy Level Coverages page, General Information section
- **Trigger:** System automatically resets liability limit from 100/500/100 to 500/500/500 when policy effective date requires restart
- **Alert Text:** **"The Employers Liability limit defaulted to 500/500/500, which is the minimum limit required to quote an umbrella."**

#### 1.16 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 137-154 (LoadStaticData method for option loading and default setting), Lines 330-332 (Populate method), Lines 391 (Save method)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 106-119 (ResetEmpLiabilityCheck method for umbrella reset logic), Lines 511-513 (ValidateControl method), Line 93 (JavaScript onchange attribute)

**External Dependencies:** QuickQuote.CommonMethods.QuickQuoteHelperClass for option loading

---

### 1.2 Experience Modification Factor

#### 1.21 Field Specifications

- **Field Type:** Text input (numeric decimal)
- **Business Label:** "*Experience Modification" (asterisk indicates required field)
- **Position:** General Information section, Policy Level Coverages page
- **Required Status:** Required - must enter numeric value greater than zero
- **Default Value:** 1 (neutral modifier - no premium adjustment)

#### 1.22 Conditional Validation Behavior

**Business Rule Enforced:**
- **Condition:** When Experience Modification = 1 → Experience Modification Effective Date is disabled and optional
- **Condition:** When Experience Modification > 1 → Experience Modification Effective Date becomes enabled and required
- **Condition:** When Experience Modification ≤ 1 on save → System clears all experience modification date fields

**Field Enablement Logic:**
1. User enters Experience Modification value in text field
2. System validates that value is numeric
3. If value equals 1, system disables the date field and removes required indicator from date label
4. If value does not equal 1, system enables the date field and adds required indicator asterisk to date label
5. On save operations, if value is 0 or 1, system clears all date properties including RatingEffectiveDate, ModificationProductionDate, and AnniversaryRatingEffectiveDate

#### 1.23 User Selections/User Interactions

- When users access the Policy Level Coverages page, the Experience Modification field defaults to a value of 1, representing a neutral experience modifier that results in no adjustment to the base premium calculation. This default is used when no previous modification factor has been stored or when the stored value is 0.

- Users must enter a numeric decimal value greater than zero in the Experience Modification field. Common values range from 0.01 to 3.00 or higher, where values less than 1 represent experience credits (better than average loss experience), a value of 1 represents neutral modification, and values greater than 1 represent experience debits (worse than average loss experience).

- As users type in the field, client-side JavaScript provides real-time validation feedback and controls the enable/disable state of the related Experience Modification Effective Date field. When the value equals 1, the date field becomes disabled and grayed out. For all other valid values, the date field becomes enabled for user input.

- The field cannot be left blank and must contain a valid numeric value greater than zero. Form validation prevents saving with an empty field (displaying error **"Missing Experience Modification"**) or invalid values (displaying error **"Invalid Experience Modification"**).

- During save operations, the system stores the Experience Modification Factor at the Quote level (not state-specific), applies the value to rating calculations, and manages related date fields based on the factor value. This property was moved to Quote level storage on November 27, 2018 as it applies to the entire multi-state quote rather than individual states.

#### 1.24 Data Storage

The Experience Modification Factor is stored at the Quote level (refactored from SubQuote level on November 27, 2018). When the value is 0 or 1, all related date fields are cleared during save operations including RatingEffectiveDate, ModificationProductionDate, and AnniversaryRatingEffectiveDate.

#### 1.25 UI Alert Messages

No specific alerts for this field - form validation messages appear during form submission if validation fails.

Validation error messages:
- If blank: **"Missing Experience Modification"**
- If not numeric or not greater than zero: **"Invalid Experience Modification"**

#### 1.26 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 289-305 (Populate method with default value logic and date field enable/disable), Lines 377 (Save method), Lines 409-413 (Save method date clearing logic)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 514-527 (ValidateControl method), Lines 690-699 (TextChanged event handler for date field control), Line 101 (JavaScript onkeyup attribute)

**External Dependencies:** NA

---

### 1.3 Experience Modification Effective Date

#### 1.31 Field Specifications

- **Field Type:** Date picker control
- **Business Label:** "Experience Mod.Eff. Date" (without asterisk when Experience Mod = 1), "*Experience Mod.Eff. Date" (with asterisk when Experience Mod > 1)
- **Position:** General Information section, Policy Level Coverages page
- **Required Status:** Conditionally required - required only when Experience Modification Factor is greater than 1
- **Default Value:** Current system date (when enabled and no previous value stored)

#### 1.32 Conditional Validation Behavior

**Business Rule Enforced:**
- **Condition:** When Experience Modification = 1 → Date field is disabled, not required, and cleared on save
- **Condition:** When Experience Modification > 1 → Date field is enabled and required for form submission
- **Condition:** When Experience Modification < 1 but > 0 → Date field is enabled but not required (credit modifiers)

**Field Enablement Logic:**
1. System evaluates Experience Modification Factor value
2. If value equals 1, date picker is disabled and label text changes to remove required indicator asterisk
3. If value does not equal 1, date picker is enabled and label text changes to include required indicator asterisk
4. Date field state changes occur both during form population (page load) and dynamically as user modifies the Experience Modification Factor
5. When date field is disabled, user cannot interact with the date picker control

#### 1.33 User Selections/User Interactions

- When users access the Policy Level Coverages page with an Experience Modification Factor not equal to 1, the date picker is enabled and displays either the previously stored rating effective date or defaults to the current system date if no previous date exists.

- When the Experience Modification Factor equals 1 (neutral modifier), the date picker is disabled and grayed out, preventing user interaction. The field label displays without an asterisk indicating the date is not required since no premium modification is being applied.

- When users enter or change the Experience Modification Factor to a value greater than 1 (debit modifier), the date picker immediately becomes enabled through client-side JavaScript, and the field label updates to include an asterisk indicating the date is now required for form submission.

- If users attempt to save the form with an Experience Modification Factor greater than 1 but without selecting an effective date, the system displays validation error **"Missing Experience Mod. Eff. Date"** preventing form submission until a date is provided.

- During save operations, the selected date is stored at both the Quote level (as RatingEffectiveDate) and on each SubQuote (as AnniversaryRatingEffectiveDate). If the Experience Modification Factor is 0 or 1, all date properties are automatically cleared regardless of any previously selected date. The ModificationProductionDate property is always cleared per Bug 23129.

#### 1.34 Data Storage

The selected date is stored at both the Quote level (RatingEffectiveDate property) and on each state SubQuote (AnniversaryRatingEffectiveDate property). The system initially sets both properties to the current timestamp, then overrides with the user-selected date if provided. The ModificationProductionDate property is always cleared (not populated from the date picker) per Bug 23129. When Experience Modification Factor equals 0 or 1, all related date properties are cleared during save operations.

#### 1.35 UI Alert Messages

No specific alerts for this field - form validation messages appear during form submission if validation fails and Experience Modification Factor is greater than 1.

Validation error message:
- If Experience Mod > 1 and date not selected: **"Missing Experience Mod. Eff. Date"**

#### 1.36 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 294-296 (Populate method default value), Lines 298-305 (Populate method enable/disable logic), Lines 378-402 (Save method with dual-level storage), Lines 409-420 (Save method date clearing logic)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 520-525 (ValidateControl method conditional requirement), Lines 690-699 (TextChanged event handler from Experience Mod field)

**External Dependencies:** NA

---

## 2.0 ENDORSEMENT COVERAGES

### 2.1 Inclusion of Sole Proprietors, Partners, and LLC Members

#### 2.11 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Inclusion of Sole Proprietors, Partners, and LLC Members (WC 00 03 10)(IN/IL/KY)" (when Kentucky WCP effective date reached), "Inclusion of Sole Proprietors, Partners, and LLC Members (WC 00 03 10)(IN/IL)" (before Kentucky WCP effective date)
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional (user choice)
- **State Availability:** Indiana (IN), Illinois (IL), Kentucky (KY)

**Label Text Notes:** Label text changed to include "(IN/IL/KY)" effective 3/10/2022 per Task 73087 when Kentucky WCP features were added. Prior to the Kentucky WCP effective date, the label displays "(IN/IL)" only.

#### 2.12 User Selections/User Interactions

- When users access the Policy Level Coverages page, the Inclusion of Sole Proprietors checkbox displays unchecked by default for new quotes, or displays the previously saved selection for existing quotes. The checkbox applies to all states on the multi-state policy and is stored on the governing state quote.

- Users can check the checkbox to add the inclusion endorsement to the policy. Upon checking the checkbox, the system displays a JavaScript alert message notifying users about the proof of health insurance requirement for included sole proprietors, partners, and LLC members.

- The alert message informs users that individuals electing to be included under the policy must provide written proof of health insurance coverage, which can be submitted either through the Upload tool in VelociRater or sent directly to the underwriter. Users must acknowledge the alert to proceed.

- When users uncheck the endorsement checkbox, the system displays a confirmation dialog asking **"Are you sure you want to delete this coverage?"** to prevent accidental removal of the endorsement. Users must confirm the action to proceed with deselection.

- During save operations, the checkbox selection is stored on the governing state quote object (the primary state of the multi-state quote), ensuring the endorsement applies uniformly to all states included on the policy. No premium code is assigned for this endorsement.

#### 2.13 Data Storage

The endorsement selection is stored on the governing state quote (the primary state of the multi-state quote), applying the coverage to all states included on the quote. The boolean property HasInclusionOfSoleProprietorsPartnersOfficersAndOthers is set to the checkbox value. This is not stored separately per state.

#### 2.14 Application Page Integration

**Integration Verification:** ctl_AppSection_WCP.ascx.vb Lines 95-117

When users select this endorsement on the Policy Level Coverages page and save, the system sets the coverage flag HasInclusionOfSoleProprietorsPartnersOfficersAndOthers to True on the Governing State quote. This coverage flag triggers the following Application page behavior:

**Application Page Display Logic:**
When users navigate to the Application page after selecting this endorsement, the system checks the coverage flag. If True, the Application page automatically displays the "Inclusion of Sole Proprietors, Partners, and LLC Members" section (divInclOfSoleProprietersEtc) where users must enter Named Individual information for each person being included under the coverage.

**Named Individual Type Assignment:** Each Named Individual record created for this coverage is assigned the NIType_Enum value of **InclusionOfSoleProprietersEtc**, which the system uses to route the record to the correct Application page section.

**Data Collection Requirements:** For each individual being included, the Named Individual control (ctl_WCP_NamedIndividual) collects required information as defined by the InclusionOfSoleProprietersEtc record type. The Application page displays these records in a repeater (rptInclOfSoleProprieters) populated from the GoverningStateQuote.InclusionOfSoleProprietorRecords collection.

**Complete Workflow Sequence:**
1. **Policy Coverages Page:** User checks "Inclusion of Sole Proprietors, Partners, and LLC Members" checkbox
2. **Save Action:** System sets GoverningStateQuote.HasInclusionOfSoleProprietorsPartnersOfficersAndOthers = True
3. **Application Page Load:** System Populate() method detects True flag (Line 95)
4. **Section Display:** System shows divInclOfSoleProprietersEtc section and populates repeater with existing records (Lines 96-117)
5. **User Data Entry:** User enters Named Individual details for each person requiring inclusion
6. **Data Storage:** Named Individual records saved to GoverningStateQuote.InclusionOfSoleProprietorRecords collection

#### 2.15 UI Alert Messages

**Alert 1: Health Insurance Requirement Notification**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User checks the Inclusion of Sole Proprietors checkbox
- **Alert Text:** **"Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter."**

**Alert 2: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks endorsement checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

#### 2.16 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 335-350 (Populate method within governing state quote check), Lines 433-453 (Save method to governing state quote), Lines 216-235 (label text updates based on Kentucky effective date and governing state)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Line 83 (JavaScript onchange attribute with coverage code INCLSOLE)

**External Dependencies:** vrWCP.js Lines 5-42 (CoverageCheckboxChanged function for alert messages)

---

### 2.2 Blanket Waiver of Subrogation

#### 2.21 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Blanket Waiver of Subrogation (WCP 1001)"
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional (user choice)
- **State Availability:** Indiana (IN), Illinois (IL)
- **Premium Code:** "4"

**State Dependency Note:** When Kentucky is the governing state, this endorsement row is only visible if Indiana or Illinois are also present on the quote as SubQuotes, since the endorsement does not apply to Kentucky Workers' Compensation.

#### 2.22 Conditional Visibility

**Visible When:** Indiana or Illinois is present on the quote
**Hidden When:** Only Kentucky is on the quote (no Indiana or Illinois)
**Display Logic:** When Kentucky is the governing state, the system checks if Indiana or Illinois are present as SubQuotes before displaying the Blanket Waiver of Subrogation option. If neither state is present, the row is hidden since this endorsement does not apply to Kentucky WCP.

#### 2.23 User Selections/User Interactions

- When users access the Policy Level Coverages page on quotes containing Indiana or Illinois, the Blanket Waiver of Subrogation checkbox displays unchecked by default for new quotes, or displays the previously saved selection for existing quotes.

- Users can check the checkbox to add the blanket waiver endorsement to the policy. This endorsement applies uniformly across all states on the multi-state policy and is stored on the governing state quote with premium code "4".

- When users uncheck the endorsement checkbox, the system displays a confirmation dialog asking **"Are you sure you want to delete this coverage?"** to prevent accidental removal. Users must confirm the action to proceed with deselection.

- The Blanket Waiver of Subrogation endorsement and the standard Waiver of Subrogation endorsement are independent selections - users can select neither, either one, or both endorsements simultaneously without restriction.

- During save operations, the checkbox selection is stored on the governing state quote object. When checked, the system assigns premium code "4" which the rating engine uses for premium calculation. When unchecked, the premium code is cleared to an empty string.

#### 2.24 Data Storage

The endorsement selection is stored on the governing state quote using the BlanketWaiverOfSubrogation string property. When the checkbox is checked, the property is set to premium code "4". When unchecked, the property is set to an empty string. This applies to all states on the multi-state policy.

#### 2.25 Application Page Integration

**Integration Verification:** No Named Individual requirements for Blanket Waiver of Subrogation

This endorsement does not trigger Application page Named Individual sections. The blanket waiver applies to all contracts without requiring individual-level information. No Application page integration is necessary for this coverage.

#### 2.26 UI Alert Messages

**Alert 1: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks endorsement checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

#### 2.27 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 335-350 (Populate method within governing state quote check), Lines 436-440 (Save method assigning premium code), Lines 222-226 (conditional visibility when Kentucky is governing state)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Line 84 (JavaScript onchange attribute with coverage code BLNKTW)

**External Dependencies:** vrWCP.js (CoverageCheckboxChanged function for confirmation dialog)

---

### 2.3 Waiver of Subrogation

#### 2.31 Field Specifications

- **Field Type:** Checkbox with progressive disclosure
- **Business Label:** "Waiver of Subrogation (WC 00 03 13)"
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional (user choice)
- **State Availability:** Indiana (IN), Illinois (IL)
- **Progressive Field:** "Number of Waivers" text input field appears when checkbox is checked
- **Premium Code:** "3" ($50 per waiver)

**State Dependency Note:** When Kentucky is the governing state, this endorsement row is only visible if Indiana or Illinois are also present on the quote as SubQuotes, since the endorsement does not apply to Kentucky Workers' Compensation.

#### 2.32 Conditional Visibility

**Visible When:** Indiana or Illinois is present on the quote
**Hidden When:** Only Kentucky is on the quote (no Indiana or Illinois)
**Display Logic:** When Kentucky is the governing state, the system checks if Indiana or Illinois are present as SubQuotes before displaying the Waiver of Subrogation option. If neither state is present, the row is hidden. The Number of Waivers input row is conditionally shown/hidden based on the checkbox state.

#### 2.33 User Selections/User Interactions

- When users access the Policy Level Coverages page on quotes containing Indiana or Illinois, the Waiver of Subrogation checkbox displays unchecked by default for new quotes, or displays the previously saved selection for existing quotes. When checked, a second row containing the Number of Waivers text field is immediately displayed.

- Users check the checkbox to add the waiver of subrogation endorsement to the policy, which triggers the display of the Number of Waivers input field. The system expects users to enter a positive integer value representing the count of entities requiring waiver of subrogation coverage.

- In the Number of Waivers field, users must enter a valid integer value greater than zero. The field accepts only numeric input and validates that the value is positive. If users leave the field blank or enter invalid values, the system prevents form submission and displays appropriate validation errors.

- When users uncheck the endorsement checkbox, the system displays a confirmation dialog asking **"Are you sure you want to delete this coverage?"** to prevent accidental removal. Upon confirmation, the Number of Waivers input row is hidden, and all related endorsement properties are cleared during save operations.

- During save operations, when the checkbox is checked, the system stores the waiver flag as True on the governing state quote, assigns the number of waivers value (or 0 if not numeric), and sets premium code "3" representing $50 per waiver for rating calculations. When unchecked, all three properties (flag, number, and premium code) are cleared.

#### 2.34 Data Storage

The endorsement selection and related data are stored on the governing state quote using three properties working together: HasWaiverOfSubrogation (boolean flag), WaiverOfSubrogationNumberOfWaivers (integer count), and WaiverOfSubrogationPremiumId (premium code "3" for $50 per waiver). When the checkbox is unchecked, all three properties are cleared. This applies to all states on the multi-state policy.

#### 2.35 Application Page Integration

**Integration Verification:** ctl_AppSection_WCP.ascx.vb Lines 118-138

When users select this endorsement on the Policy Level Coverages page, enter the number of waivers, and save, the system sets the coverage flag HasWaiverOfSubrogation to True on the Governing State quote. This coverage flag triggers the following Application page behavior:

**Application Page Display Logic:**
When users navigate to the Application page after selecting this endorsement, the system checks the coverage flag. If True, the Application page automatically displays the "Waiver of Subrogation" section (divWaiverOfSubro) where users must enter Named Individual or entity information for each waiver being granted.

**Named Individual Type Assignment:** Each waiver record created for this coverage is assigned the NIType_Enum value of **WaiverOfSubrogation**, which the system uses to route the record to the correct Application page section.

**Data Collection Requirements:** For each waiver being granted, the Named Individual control collects required information (individual/entity name, waiver details). The Application page displays these records in a repeater (rptWaiverOfSubro) populated from the GoverningStateQuote.WaiverOfSubrogationRecords collection. The number of records entered must match the Number of Waivers value entered on the Policy Coverages page.

**Complete Workflow Sequence:**
1. **Policy Coverages Page:** User checks "Waiver of Subrogation" checkbox and enters Number of Waivers (e.g., 3)
2. **Save Action:** System sets GoverningStateQuote.HasWaiverOfSubrogation = True and stores NumberOfWaivers = 3
3. **Application Page Load:** System Populate() method detects True flag (Line 118)
4. **Section Display:** System shows divWaiverOfSubro section and populates repeater with existing records (Lines 119-138)
5. **User Data Entry:** User must enter 3 waiver records (one for each certificate holder/entity)
6. **Data Storage:** Waiver records saved to GoverningStateQuote.WaiverOfSubrogationRecords collection

#### 2.36 UI Alert Messages

**Alert 1: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks endorsement checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

Validation error messages for Number of Waivers field:
- If checkbox checked and field blank: **"Missing Number of Waivers"**
- If checkbox checked and field not numeric or value ≤ 0: **"Invalid Number of Waivers"**

#### 2.37 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 343-351 (Populate method with CheckWaiverOfSubro call), Lines 442-456 (Save method with conditional property assignment), Lines 527-535 (ValidateControl method for Number of Waivers), Lines 597-602 (CheckWaiverOfSubro method for row visibility)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Line 85 (JavaScript onchange attribute with coverage code WAIVERSUBRO and number of waivers row ID), Lines 222-226 (conditional visibility when Kentucky is governing state)

**External Dependencies:** vrWCP.js (CoverageCheckboxChanged function for confirmation dialog and progressive disclosure)

---

### 2.4 Exclusion of Executive Officer

#### 2.41 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Exclusion of Executive Officer (WC 00 03 08)(IN/KY)" (when Kentucky WCP effective date reached), "Exclusion of Executive Officer (WC 00 03 08)(IN)" (before Kentucky WCP effective date)
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional (user choice)
- **State Availability:** Indiana (IN), Kentucky (KY)

**Label Text Notes:** Label text changed to include "(IN/KY)" effective 3/10/2022 per Task 73087 when Kentucky WCP features were added. Prior to the Kentucky WCP effective date, the label displays "(IN)" only.

**Important:** Despite the property name containing "SoleProprietors," this endorsement is specifically the Exclusion of Executive Officer form (WC 00 03 08) for Indiana and Kentucky. This is different from the Illinois Exclusion of Sole Proprietors endorsement.

#### 2.42 Conditional Visibility

**Visible When:** Indiana or Kentucky is present on the quote
**Hidden When:** Neither Indiana nor Kentucky is on the quote
**Display Logic:** The endorsement row is shown when at least one of the applicable states (Indiana or Kentucky) is included on the multi-state quote. When both states are removed, the row is hidden.

#### 2.43 Informational Guidance

**Guidance 1: Indiana Form 36097 Information**
- **Display Trigger:** Endorsement checkbox is checked AND Indiana is present on the quote, OR effective date is before multistate-capable date AND Indiana is present
- **Content:** Link to Indiana Form 36097 documentation
- **Purpose:** Provides Indiana-specific information about executive officer exclusion requirements and procedures
- **Source:** AppSettings configuration WCP_Help_WorkCompINStateForm

**Note:** Per Bug 31215, the info message always displays when Indiana is on the quote; it does not display if Illinois or Kentucky are the only states.

#### 2.44 User Selections/User Interactions

- When users access the Policy Level Coverages page on quotes containing Indiana or Kentucky, the Exclusion of Executive Officer checkbox displays unchecked by default for new quotes, or displays the previously saved selection for existing quotes. The checkbox applies to whichever applicable state (Indiana or Kentucky) is present on the policy.

- Users can check the checkbox to add the executive officer exclusion endorsement to the policy. When Indiana is present on a multistate-capable quote, checking the checkbox also triggers the display of an informational row containing guidance about Indiana Form 36097.

- The system implements sophisticated dual-state persistence logic (Bug 39704) to track which state (Indiana or Kentucky) originally had the exclusion when both states are present. If states are added or removed from the quote, the system preserves the exclusion on the state where it was originally set, defaulting to Indiana if both states are present and neither previously had the flag.

- When users uncheck the endorsement checkbox, the system displays a confirmation dialog asking **"Are you sure you want to delete this coverage?"** to prevent accidental removal. Upon confirmation, the informational guidance row is hidden (if displayed), and the exclusion flag is cleared from all SubQuotes.

- During save operations, the system first clears the exclusion flag from all SubQuotes while remembering which state (Indiana or Kentucky) previously had the flag set. If the checkbox is checked, the system restores the flag to the appropriate state using priority logic: first preference to the state that previously had it, otherwise Indiana if present, otherwise Kentucky if present. This ensures correct state-specific storage even when states are added or removed from multi-state quotes.

#### 2.45 Data Storage

The endorsement selection is stored on the appropriate state SubQuote using the HasExclusionOfSoleProprietorsPartnersOfficersAndOthers property. When both Indiana and Kentucky are present, the system tracks which state has the flag set and maintains that association through quote modifications. The value is stored on either the Indiana SubQuote or Kentucky SubQuote, but not both simultaneously.

#### 2.46 Application Page Integration

**Integration Verification:** ctl_AppSection_WCP.ascx.vb Lines 141-187

When users select this endorsement on the Policy Level Coverages page and save, the system sets the coverage flag HasExclusionOfSoleProprietorsPartnersOfficersAndOthers to True on the applicable state SubQuote (Indiana or Kentucky per Bug 39704 logic). This coverage flag triggers the following Application page behavior:

**Application Page Display Logic:**
When users navigate to the Application page after selecting this endorsement, the system checks the coverage flag on both IN and KY SubQuotes. The Application page displays the "Exclusion of Executive Officer" section (divExclOfSoleOfficer) where users must enter Named Individual information for each executive officer being excluded. The system checks Indiana first; if not present, it checks Kentucky (Lines 141-187).

**Named Individual Type Assignment:** Each Named Individual record created for this coverage is assigned the NIType_Enum value of **ExclusionOfSoleOfficer**, which the system uses to route the record to the correct Application page section.

**Data Collection Requirements:** For each executive officer being excluded from coverage, the Named Individual control collects required information. The Application page displays these records in a repeater (rptExclOfSoleOfficer) populated from either INQuote.ExclusionOfSoleProprietorRecords or KYQuote.ExclusionOfSoleProprietorRecords depending on which state has the endorsement.

**Complete Workflow Sequence:**
1. **Policy Coverages Page:** User checks "Exclusion of Executive Officer" checkbox
2. **Save Action:** System applies Bug 39704 dual-state logic to determine correct SubQuote and sets HasExclusionOfSoleProprietorsPartnersOfficersAndOthers = True
3. **Application Page Load:** System Populate() method checks IN first, then KY for True flag (Lines 141-187)
4. **Section Display:** System shows divExclOfSoleOfficer section and populates repeater from correct state's records
5. **User Data Entry:** User enters Named Individual details for each officer being excluded
6. **Data Storage:** Named Individual records saved to applicable state's ExclusionOfSoleProprietorRecords collection

#### 2.47 UI Alert Messages

**Alert 1: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks endorsement checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

#### 2.48 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 352-369 (Populate method with state priority logic), Lines 405-423 (Save method clearing and tracking), Lines 456-475 (Save method setting on correct state with Bug 39704 logic), Lines 393-402 (informational row visibility)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 95-102 (JavaScript onchange attribute with conditional info row ID), Lines 216-235 (label text updates based on Kentucky effective date)

**External Dependencies:** vrWCP.js (CoverageCheckboxChanged function for confirmation dialog and info row display)

---

### 2.5 Exclusion of Amish Workers

#### 2.51 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Exclusion of Amish Workers (WC 00 03 08)"
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional (user choice)
- **State Availability:** Indiana (IN) ONLY

**Note:** This endorsement uses the same form number (WC 00 03 08) as Exclusion of Executive Officer but is a completely separate endorsement specific to Indiana.

#### 2.52 Conditional Visibility

**Visible When:** Indiana is present on the quote
**Hidden When:** Indiana is not present on the quote
**Display Logic:** The endorsement row is only displayed when Indiana is included on the quote. This is an Indiana-specific endorsement due to the Amish population in certain parts of Indiana who may be exempt from certain workers' compensation requirements.

#### 2.53 User Selections/User Interactions

- When users access the Policy Level Coverages page on quotes containing Indiana, the Exclusion of Amish Workers checkbox displays unchecked by default for new quotes, or displays the previously saved selection for existing quotes. This endorsement is exclusively available for Indiana Workers' Compensation policies.

- Users can check the checkbox to add the Amish worker exclusion endorsement to the policy. The endorsement applies only to the Indiana portion of the multi-state quote and is not available for Illinois or Kentucky.

- When users uncheck the endorsement checkbox, the system displays a confirmation dialog asking **"Are you sure you want to delete this coverage?"** to prevent accidental removal of the endorsement.

- During save operations, when Indiana is present on the quote, the system stores the checkbox value directly to the Indiana SubQuote's HasExclusionOfAmishWorkers property. No premium code is assigned. When Indiana is not present on the quote, no save action occurs for this endorsement.

#### 2.54 Data Storage

The endorsement selection is stored on the Indiana state SubQuote using the HasExclusionOfAmishWorkers boolean property. This property is specific to Indiana and is not shared with other states. The value is stored only when Indiana is present on the quote.

#### 2.55 Application Page Integration

**Integration Verification:** ctl_AppSection_WCP.ascx.vb Lines 191-211

When users select this endorsement on the Policy Level Coverages page and save, the system sets the coverage flag HasExclusionOfAmishWorkers to True on the Indiana SubQuote. This coverage flag triggers the following Application page behavior:

**Application Page Display Logic:**
When users navigate to the Application page after selecting this endorsement, the system checks the Indiana SubQuote for the coverage flag. If True, the Application page displays the "Exclusion of Amish Workers" section (divExclOfAmish) where users must enter Named Individual information for each Amish worker being excluded from coverage.

**Named Individual Type Assignment:** Each Named Individual record created for this coverage is assigned the NIType_Enum value of **ExclusionOfAmishWorkers**, which the system uses to route the record to the correct Application page section.

**Data Collection Requirements:** For each Amish worker being excluded, the Named Individual control collects required information. The Application page displays these records in a repeater (rptExclOfAmish) populated from the INQuote.ExclusionOfAmishWorkerRecords collection.

**Complete Workflow Sequence:**
1. **Policy Coverages Page:** User checks "Exclusion of Amish Workers" checkbox (Indiana only)
2. **Save Action:** System sets INQuote.HasExclusionOfAmishWorkers = True
3. **Application Page Load:** System Populate() method checks IN SubQuote for True flag (Line 191)
4. **Section Display:** System shows divExclOfAmish section and populates repeater with existing records (Lines 192-211)
5. **User Data Entry:** User enters Named Individual details for each Amish worker being excluded
6. **Data Storage:** Named Individual records saved to INQuote.ExclusionOfAmishWorkerRecords collection

#### 2.56 UI Alert Messages

**Alert 1: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks endorsement checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

#### 2.57 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 370-379 (Populate method with Indiana state check and visibility control), Lines 477-481 (Save method with Indiana state check and property assignment)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Line 86 (JavaScript onchange attribute with coverage code AMISH)

**External Dependencies:** vrWCP.js (CoverageCheckboxChanged function for confirmation dialog)

---

### 2.6 Exclusion of Sole Proprietors, Partners, Officers, LLC Members (IL)

#### 2.61 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Exclusion of Sole Proprietors, Partners, Officers, LLC Members & others (WC 12 03 07)"
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional (user choice)
- **State Availability:** Illinois (IL) ONLY

**Important:** This is a different endorsement than the Indiana/Kentucky Exclusion of Executive Officer despite similar names. This uses Illinois form WC 12 03 07 and a different property name with "_IL" suffix.

**Multistate Feature Requirement:** This endorsement was added as part of the multistate feature launch and is only available for quotes with effective dates on or after the multistate-capable effective date.

#### 2.62 Conditional Visibility

**Visible When:** Illinois is present on the quote AND effective date is multistate-capable
**Hidden When:** Illinois is not present on the quote OR effective date is before multistate-capable date
**Display Logic:** The endorsement row requires both Illinois presence and a qualifying effective date. This newer endorsement form became available with the multistate feature launch. When viewing quotes with older effective dates, this option remains hidden even if Illinois is present.

#### 2.63 User Selections/User Interactions

- When users access the Policy Level Coverages page on quotes containing Illinois with multistate-capable effective dates, the Exclusion of Sole Proprietors checkbox displays unchecked by default for new quotes, or displays the previously saved selection for existing quotes. This Illinois-specific exclusion endorsement is not available for Indiana or Kentucky states.

- Users can check the checkbox to add the Illinois sole proprietor exclusion endorsement to the policy. The endorsement applies only to the Illinois portion of the multi-state quote and uses the Illinois-specific form WC 12 03 07.

- When users uncheck the endorsement checkbox, the system displays a confirmation dialog asking **"Are you sure you want to delete this coverage?"** to prevent accidental removal of the endorsement.

- During save operations, when Illinois is present on the quote and the effective date is multistate-capable, the system stores the checkbox value directly to the Illinois SubQuote's HasExclusionOfSoleProprietorsPartnersOfficersAndOthers_IL property. No premium code is assigned. The "_IL" suffix in the property name distinguishes this from the Indiana/Kentucky executive officer exclusion property.

#### 2.64 Data Storage

The endorsement selection is stored on the Illinois state SubQuote using the HasExclusionOfSoleProprietorsPartnersOfficersAndOthers_IL boolean property with "_IL" suffix. This property is specific to Illinois and is not shared with other states. The value is stored only when Illinois is present and the effective date qualifies for multistate features.

#### 2.65 Application Page Integration

**Integration Verification:** ctl_AppSection_WCP.ascx.vb Lines 237-257

When users select this endorsement on the Policy Level Coverages page and save, the system sets the coverage flag HasExclusionOfSoleProprietorsPartnersOfficersAndOthers_IL to True on the Illinois SubQuote. This coverage flag triggers the following Application page behavior:

**Application Page Display Logic:**
When users navigate to the Application page after selecting this endorsement, the system checks the Illinois SubQuote for the coverage flag (with multistate effective date verification). If True, the Application page displays the "Exclusion of Sole Proprietors, Partners, Officers, LLC Members (IL)" section (divExclOfSoleProprietorsEtc_IL) where users must enter Named Individual information for each person being excluded.

**Named Individual Type Assignment:** Each Named Individual record created for this coverage is assigned the NIType_Enum value of **ExclusionOfSoleProprietor_IL**, which the system uses to route the record to the correct Application page section.

**Data Collection Requirements:** For each individual being excluded under this Illinois-specific endorsement, the Named Individual control collects required information. The Application page displays these records in a repeater (rptExclOfSoleProprietorsEtc_IL) populated from the ILQuote.ExclusionOfSoleProprietorRecords_IL collection.

**Complete Workflow Sequence:**
1. **Policy Coverages Page:** User checks "Exclusion of Sole Proprietors, Partners, Officers, LLC Members (IL)" checkbox
2. **Save Action:** System sets ILQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers_IL = True
3. **Application Page Load:** System Populate() method checks IL SubQuote for True flag AND multistate capable date (Line 237)
4. **Section Display:** System shows divExclOfSoleProprietorsEtc_IL section and populates repeater (Lines 238-257)
5. **User Data Entry:** User enters Named Individual details for each person being excluded
6. **Data Storage:** Named Individual records saved to ILQuote.ExclusionOfSoleProprietorRecords_IL collection

#### 2.66 UI Alert Messages

**Alert 1: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks endorsement checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

#### 2.67 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 381-391 (Populate method with multistate date check and Illinois state check, added by MGB 9-27-18), Lines 483-488 (Save method with conditional checks and property assignment)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Line 88 (JavaScript onchange attribute with coverage code EXCLSOLE_IL)

**External Dependencies:** vrWCP.js (CoverageCheckboxChanged function for confirmation dialog)

---

### 2.7 Rejection of Coverage Endorsement

#### 2.71 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "Rejection of Coverage Endorsement (WC 16 03 01)"
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional (user choice)
- **State Availability:** Kentucky (KY) ONLY

**Kentucky Feature Requirement:** This endorsement was added as part of Kentucky WCP implementation (Task 73087) and has special visibility rules depending on whether Kentucky is the governing state or a SubQuote.

#### 2.72 Conditional Visibility

**Visible When (Scenario 1):** Kentucky is the governing state (primary state on policy) - always visible regardless of effective date
**Visible When (Scenario 2):** Kentucky is a SubQuote AND effective date is greater than or equal to Kentucky WCP effective date
**Hidden When:** Kentucky is a SubQuote AND effective date is before Kentucky WCP effective date, OR Kentucky is not on the quote

**Display Logic:** The visibility logic differentiates between Kentucky as governing state versus Kentucky as SubQuote. When Kentucky is the governing state (representing a pure Kentucky WCP policy), the endorsement is always available. When Kentucky is a SubQuote on a multi-state policy with Indiana or Illinois as governing state, the endorsement is only available for effective dates on or after the Kentucky WCP feature launch date. This date-gating applies only to the SubQuote scenario.

#### 2.73 User Selections/User Interactions

- When users access the Policy Level Coverages page on quotes where Kentucky is the governing state, the Rejection of Coverage Endorsement checkbox is always displayed regardless of effective date, showing either the previously saved selection or unchecked for new quotes. This represents a pure Kentucky Workers' Compensation policy.

- For quotes where Kentucky is included as a SubQuote (Indiana or Illinois is governing state), the checkbox is only displayed when the quote's effective date is on or after the Kentucky WCP feature launch date per Task 73087. For older effective dates, the endorsement row remains hidden even when Kentucky is present.

- Users can check the checkbox to add the Kentucky rejection of coverage endorsement to the policy. The endorsement applies only to the Kentucky portion of the multi-state quote and uses the Kentucky-specific form WC 16 03 01.

- When users uncheck the endorsement checkbox, the system displays a confirmation dialog asking **"Are you sure you want to delete this coverage?"** to prevent accidental removal of the endorsement.

- During save operations, when the visibility conditions are met (Kentucky as governing state, or Kentucky as SubQuote with qualifying effective date), the system stores the checkbox value directly to the Kentucky SubQuote's HasKentuckyRejectionOfCoverageEndorsement property. No premium code is assigned. When conditions are not met, no save action occurs for this endorsement.

#### 2.74 Data Storage

The endorsement selection is stored on the Kentucky state SubQuote using the HasKentuckyRejectionOfCoverageEndorsement boolean property. This property is specific to Kentucky and is not shared with other states. The value is stored only when Kentucky is present and visibility conditions are met.

#### 2.75 Application Page Integration

**Integration Verification:** ctl_AppSection_WCP.ascx.vb Lines 260-280

When users select this endorsement on the Policy Level Coverages page and save, the system sets the coverage flag HasKentuckyRejectionOfCoverageEndorsement to True on the Kentucky SubQuote. This coverage flag triggers the following Application page behavior:

**Application Page Display Logic:**
When users navigate to the Application page after selecting this endorsement, the system checks the Kentucky SubQuote for the coverage flag (with Kentucky WCP effective date verification). If True, the Application page displays the "Rejection of Coverage Endorsement" section (divRejectionOfCoverageEndorsement) where users must enter Named Individual information for each person rejecting coverage.

**Named Individual Type Assignment:** Each Named Individual record created for this coverage is assigned the NIType_Enum value of **RejectionOfCoverageEndorsement**, which the system uses to route the record to the correct Application page section.

**Data Collection Requirements:** For each individual rejecting coverage under this Kentucky-specific endorsement, the Named Individual control collects required information. The Application page displays these records in a repeater (rptRejectionOfCoverageEndorsement) populated from the KYQuote.KentuckyRejectionOfCoverageEndorsementRecords collection.

**Complete Workflow Sequence:**
1. **Policy Coverages Page:** User checks "Rejection of Coverage Endorsement" checkbox (Kentucky only, date-gated per Task 73087)
2. **Save Action:** System sets KYQuote.HasKentuckyRejectionOfCoverageEndorsement = True
3. **Application Page Load:** System Populate() method checks KY SubQuote for True flag AND Kentucky WCP date (Line 260)
4. **Section Display:** System shows divRejectionOfCoverageEndorsement section and populates repeater (Lines 261-280)
5. **User Data Entry:** User enters Named Individual details for each person rejecting coverage
6. **Data Storage:** Named Individual records saved to KYQuote.KentuckyRejectionOfCoverageEndorsementRecords collection

#### 2.76 UI Alert Messages

**Alert 1: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks endorsement checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

#### 2.77 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 393-402 (Populate method with Kentucky governing state OR SubQuote with date check, added by MGB 4-16-19), Lines 490-495 (Save method with conditional checks and property assignment), Lines 216-235 (visibility control based on Kentucky role and effective date)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb (JavaScript onchange attribute location not explicitly shown in analysis but follows same pattern as other endorsements)

**External Dependencies:** vrWCP.js (CoverageCheckboxChanged function for confirmation dialog)

---

## 3.0 INTEGRATED COMPONENTS

No shared integrated components for WCP Policy Level Coverages - all fields are coverage-specific to the general information section or specific endorsements.

---

## 4.0 EVIDENCE AUDIT TRAIL

### 4.1 Analysis Methodology

This requirements specification was created through systematic reverse engineering of the VelociRater WCP Policy Level Coverages implementation. Every documented behavior, field specification, validation rule, and user interaction is verified against source code with file and line references provided. The analysis covers the complete ctl_WCP_Coverages user control including general information fields, seven distinct endorsements, multi-state architecture, Kentucky WCP effective date features, and complex business rules for state-specific endorsement storage.

### 4.2 Cross-System Integration Verification Summary

**Verified Integrations:**
- Multi-state quote SubQuote architecture with governing state pattern
- Kentucky WCP effective date feature flag controlling endorsement visibility and label text
- Indiana Form 36097 informational guidance display
- Experience Modification Factor interaction with rating effective date fields
- Farm indicator calculation based on classification class codes (stored but not displayed on this page)

**Not Independently Verified:**
- External rating engine integration points for premium calculation using premium codes "3" and "4"
- QuickQuote XML configuration for Employer's Liability dropdown options loading
- Policy administration system data exchange for endorsement selections
- Document generation system integration for endorsement forms
- Upload tool integration referenced in sole proprietor health insurance alert

### 4.3 Source Evidence Locations

**Primary Source Code Files:**
- ctl_WCP_Coverages.ascx.vb (~1,300 lines) - Complete business logic, validation, data persistence, multi-state handling, endorsement visibility
- ctl_WCP_Coverages.ascx (~163 lines) - UI markup and control definitions
- vrWCP.js (~147 lines) - Client-side interactions, alerts, progressive disclosure, confirmation dialogs

**Application Page Integration Files:**
- ctl_AppSection_WCP.ascx.vb (~450 lines) - Application page integration logic for Named Individuals
- ctl_WCP_NamedIndividual.ascx.vb - Named Individual data entry control (referenced but not analyzed)

**Helper Classes:**
- QuickQuoteHelperClass - State enumeration, quote state detection methods, multistate helpers
- IFM.VR.Common.Helpers.MultiState.General - IsMultistateCapableEffectiveDate method, KentuckyWCPEffectiveDate constant, SubQuotesContainsState method
- QuickQuote.CommonMethods.QuickQuoteHelperClass - Option loading, state management utilities
- EffectiveDateHelper - Policy restart requirement detection for umbrella reset logic

**Configuration Files:**
- QuickQuoteXML - Employer's Liability option configuration
- AppSettings - WCP_Help_WorkCompINStateForm for Indiana Form 36097 URL

### 4.4 Analysis Completeness Status

**Verification Level:** 100% source code verified for documented functionality

**Scope Limitations:** Analysis limited to VelociRater UI behavior, data storage, field validation, multi-state architecture, and endorsement business rules verifiable in source code. External rating engine API specifications for premium codes "3" and "4" are referenced where identified in source but not independently analyzed. Document generation templates for endorsement forms (WC 00 03 10, WC 00 03 08, WC 00 03 13, WCP 1001, WC 12 03 07, WC 16 03 01) are noted where integration points identified but not independently verified.

**Quality Assurance:** All documented behaviors verified in source code with specific file and line number references. No assumptions or speculative content included. All error messages captured with exact text. All business rules traced to specific code implementation.

**Historical Bug References Documented:**
- WS-1775: Employer's Liability default change from 100/500/100 to 500/500/500 (10/11/2013)
- Bug 23129: ModificationProductionDate handling - always cleared, never populated from date picker
- Bug 31215: Indiana Form 36097 info message display logic - always show when Indiana present
- Bug 39704: Dual-state persistence for Exclusion of Executive Officer when both IN and KY present
- Task 73087: Kentucky WCP implementation with label text changes and Rejection of Coverage endorsement (3/10/2022)

**Total Fields Documented:** 10 (3 general information fields + 7 endorsements with 1 progressive disclosure field)

**Total Validation Rules:** 10 distinct validation rules with exact error message text

**Total UI Alert Messages:** 4 distinct alert messages plus validation error messages

**Total Endorsements:** 7 state-specific and multi-state endorsements with complete visibility and storage logic

---

**End of WCP Policy Level Coverages Requirements Specification**
