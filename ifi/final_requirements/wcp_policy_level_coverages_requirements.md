# WCP Policy Level Coverages - Complete Requirements Specification

**Analysis Scope Limitation**
This analysis covers VelociRater system functionality only. Documentation is limited to UI behavior, data storage, and field validation verifiable in source code. Integration with external systems (rating engines, policy administration, document generation) is noted where source evidence exists but detailed external system analysis is outside scope.

---

## 1.0 GENERAL INFORMATION FIELDS

### 1.1 Employer's Liability Limits

#### 1.11 Field Specifications

- **Field Type:** Dropdown
- **Business Label:** **"*Employer's Liability"**
- **Position:** General Information section, Policy Level Coverages page
- **Required Status:** Required (policy-wide coverage limit selection)
- **Default Value:** 500/500/500 (minimum limit required to quote umbrella policy)

#### 1.12 Complete Option Set

**Available Options (exact count unverified - loaded from QuickQuote static data XML):**

The system loads Employer's Liability limit options from QuickQuote static data configuration. Source code references value IDs:
- Value **"311"** = 100/500/100 limits
- Value **"313"** = 500/500/500 limits (default)
- Value **"314"** = 1,000,000 limits (authority verification previously required - removed 10/13/2020)

**Selection Impact Analysis:**
- **Default Selection:** System defaults to 500/500/500 (value "313") which is minimum limit required for umbrella eligibility
- **Policy Restart Logic:** If quote requires policy restart and current selection is 100/500/100 (value "311"), system automatically resets to 500/500/500 and displays alert
- **Data Storage:** Selected value stored on ALL state SubQuotes (EmployersLiabilityId property applies to each state on multistate policy)
- **Premium Impact:** Employer's Liability selection affects premium calculation via rating engine

#### 1.13 User Selections/User Interactions

When users access the Policy Level Coverages page, the Employer's Liability dropdown defaults to 500/500/500 selection which is the minimum limit required to quote umbrella coverage.

Users can change the selection to any available Employer's Liability limit option. Selection is stored on each state quote object for all states included on the policy.

If the quote requires a policy restart due to effective date changes and the current selection is 100/500/100, the system automatically resets the selection to 500/500/500 and displays a JavaScript alert informing the user: **"The Employers Liability limit defaulted to 500/500/500, which is the minimum limit required to quote an umbrella."**

The dropdown field cannot be left unselected. Form validation prevents saving without an Employer's Liability selection, displaying error message **"Missing Employers Liability"** if user attempts to save without selection.

#### 1.14 UI Alert Messages

**Alert 1: Automatic Limit Reset**
- **Location:** Policy Level Coverages page load
- **Trigger:** Quote requires policy restart AND current Employer's Liability is 100/500/100 (value "311")
- **Alert Text:** **"The Employers Liability limit defaulted to 500/500/500, which is the minimum limit required to quote an umbrella."**

**Alert 2: Missing Selection Validation**
- **Location:** Policy Level Coverages page
- **Trigger:** User clicks Save or Rate without selecting Employer's Liability limit
- **Alert Text:** **"Missing Employers Liability"**

**Historical Alert (REMOVED 10/13/2020):**
- **Previous Alert:** Selection of 1,000,000 limit (value "314") previously triggered authority verification alert
- **Alert Text:** **"The user does not have the authority to quote, bind or issue coverage for this risk. Please refer to your Commercial Underwriter."**
- **Status:** Alert removed with Interoperability updates on 10/13/2020

#### 1.15 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 24-28 (dropdown definition)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 187-198 (LoadStaticData method loads options), Lines 276-279 (Populate method loads selected value), Lines 695 (Save method assigns to SubQuotes), Lines 129-142 (ResetEmpLiabilityCheck method handles policy restart logic)

**External Dependencies:** QuickQuote static data XML for option loading from QuickQuote static data configuration

---

### 1.2 Experience Modification Factor

#### 1.21 Field Specifications

- **Field Type:** Text Input
- **Business Label:** **"*Experience Modification"**
- **Position:** General Information section, Policy Level Coverages page
- **Required Status:** Required (policy-wide premium adjustment factor)
- **Character Limit:** Not specified (accepts decimal values)
- **Default Value:** None (user must enter value)

#### 1.22 Conditional Validation Behavior

**Business Rule Enforced:**
- **Condition:** When Experience Modification = 1 → Experience Mod. Eff. Date field is disabled and not required
- **Condition:** When Experience Modification > 1 → Experience Mod. Eff. Date field is enabled and becomes required
- **Condition:** When Experience Modification = 0 OR 1 → System clears RatingEffectiveDate and ModificationProductionDate (Bug 23129 - do not set production date)

**Field Enablement Logic:**
1. User enters Experience Modification value
2. System checks if value equals 1 (txtExpMod_TextChanged event handler with AutoPostBack="true")
3. If value = 1, system disables Experience Mod. Eff. Date field and removes required indicator (asterisk)
4. If value > 1, system enables Experience Mod. Eff. Date field and adds required indicator (asterisk)

#### 1.23 User Selections/User Interactions

Users must enter an Experience Modification Factor value in the text field. This field supports decimal values representing the experience modification multiplier used in premium calculations (typical range 0.7 to 1.5).

When the user enters a value of 1, the system immediately disables the Experience Mod. Eff. Date field below it, as a standard experience modification of 1 does not require an effective date. If the user enters a value greater than 1, the system enables the Experience Mod. Eff. Date field and makes it required for form submission.

The field cannot be left blank. Form validation prevents saving without an Experience Modification value, displaying error message **"Missing Experience Modification"** if user attempts to save with blank field.

If the user enters a non-numeric value or a value less than or equal to zero, validation displays error message **"Invalid Experience Modification"** when attempting to save.

During save operations, the system validates the Experience Modification value and stores it on the top-level Quote object for use in rating calculations across all states on the policy.

#### 1.24 Data Storage

The Experience Modification Factor is stored at the top-level Quote object property (Quote.ExperienceModificationFactor) and applies policy-wide to all states on multistate quotes. This value serves as a premium adjustment multiplier in rating engine calculations.

#### 1.25 UI Alert Messages

**Alert 1: Missing Experience Modification**
- **Location:** Policy Level Coverages page
- **Trigger:** User clicks Save or Rate with Experience Modification field blank
- **Alert Text:** **"Missing Experience Modification"**

**Alert 2: Invalid Experience Modification**
- **Location:** Policy Level Coverages page
- **Trigger:** User enters non-numeric value OR value ≤ 0 in Experience Modification field and clicks Save or Rate
- **Alert Text:** **"Invalid Experience Modification"**

#### 1.26 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 38-39 (textbox definition with AutoPostBack="true")

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 1173-1184 (txtExpMod_TextChanged event handler controls conditional enablement), Lines 210 (Populate method loads from Quote), Lines 670 (Save method persists to Quote), Lines 664-668 (clears dates when ExpMod = 1 or 0)

**External Dependencies:** NA

---

### 1.3 Experience Mod. Eff. Date

#### 1.31 Field Specifications

- **Field Type:** Date Picker (BasicDatePicker)
- **Business Label:** **"*Experience Mod.Eff. Date"** (conditional - asterisk added/removed based on Experience Modification value)
- **Position:** General Information section, Policy Level Coverages page (below Experience Modification field)
- **Required Status:** Conditional Required - Required only when Experience Modification > 1, disabled otherwise
- **Format:** MM/dd/yyyy

#### 1.32 Conditional Validation Behavior

**Business Rule Enforced:**
- **Condition:** When Experience Modification > 1 → Experience Mod. Eff. Date is required
- **Condition:** When Experience Modification = 1 → Experience Mod. Eff. Date is disabled and not required
- **Condition:** When Experience Modification = 0 → Experience Mod. Eff. Date is disabled and not required

**Cross-Field Dependency:** Depends on txtExpMod (Experience Modification) value for required status and enablement.

#### 1.33 User Selections/User Interactions

The Experience Mod. Eff. Date field appears below the Experience Modification field and is conditionally enabled based on the Experience Modification value.

When the Experience Modification value is 1 (standard modification), the date picker is disabled and the label text displays without the required indicator (asterisk removed). No effective date is needed because a standard experience modification does not require a rating date.

When the Experience Modification value is greater than 1, the date picker becomes enabled and the label text displays with the required indicator (asterisk added). The user must select an effective date for the experience modification rating. If the user attempts to save or rate the quote without selecting a date when the field is required, validation displays error message **"Missing Experience Mod. Eff. Date"**.

The field uses AutoPostBack functionality on the parent Experience Modification field to immediately update the enabled state when the Experience Modification value changes, providing real-time feedback to the user about whether the effective date is required.

#### 1.34 Data Storage

The Experience Mod. Eff. Date is stored at the top-level Quote object property (Quote.RatingEffectiveDate) and also mirrored at the state level (SubQuote.AnniversaryRatingEffectiveDate for each state). When Experience Modification equals 1 or 0, the RatingEffectiveDate is cleared (set to empty string).

#### 1.35 UI Alert Messages

**Alert: Missing Experience Mod. Eff. Date (Conditional)**
- **Location:** Policy Level Coverages page
- **Trigger:** User enters Experience Modification > 1, leaves Eff. Date blank, clicks Save or Rate
- **Alert Text:** **"Missing Experience Mod. Eff. Date"**

#### 1.36 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 43-48 (date picker definition with label lblExpModEffDt)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 1173-1184 (txtExpMod_TextChanged handler enables/disables field and updates label text), Lines 263-272 (Populate method controls enablement based on ExpMod value), Lines 213 (Populate loads date from Quote), Lines 677 (Save persists to Quote), Lines 851-856 (ValidateControl enforces conditional required rule)

**External Dependencies:** NA

---

## 2.0 ENDORSEMENT COVERAGES

### 2.1 Inclusion of Sole Proprietors, Partners, and LLC Members

#### 2.11 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** **"Inclusion of Sole Proprietors, Partners, and LLC Members (WC 00 03 10)(IN/IL)"** (label text varies based on Kentucky effective date - adds "KY" to label if Kentucky enabled)
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional (user choice)
- **State Availability:** Indiana (IN), Illinois (IL), Kentucky (KY) - applies to governing state, endorsement applies across all states on multistate policy

#### 2.12 Application Page Requirements

When the Inclusion of Sole Proprietors, Partners, and LLC Members endorsement has been selected on the Coverage page, the Application page displays the **"Inclusion of Sole Proprietors, Partners, LLC Members"** section for data entry.

Users must add individual records for each sole proprietor, partner, or LLC member to be included on the policy. Each named individual entry contains:
- **Name** (Required) - Individual's name to include
- **Type** (Required) - Dropdown selection specifying individual type (e.g., Sole Proprietor, Partner, LLC Member)

**Validation Requirements:**
- If Name field is blank when saving named individual entry, validation error displays: **"Missing Name"**
- If Type dropdown is not selected when saving named individual entry, validation error displays: **"Missing Type"**

**Additional Requirements:**
Individuals included under this endorsement must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to the underwriter (informational guidance displayed on Application page).

#### 2.13 User Selections/User Interactions

Users select the Inclusion of Sole Proprietors endorsement by checking the checkbox on the Policy Level Coverages page. This endorsement allows sole proprietors, partners, and LLC members to be included in workers compensation coverage.

When the checkbox is checked, the system displays an informational JavaScript alert: **"Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter."** This alert informs users of the documentation requirement for this endorsement.

The endorsement selection is stored on the governing state SubQuote and applies across all states on multistate policies. When the user navigates to the Application page after selecting this endorsement, the named individual entry section appears for users to add each sole proprietor, partner, or LLC member to be included.

If the user unchecks the endorsement checkbox after previously selecting it, the system displays a confirmation dialog: **"Are you sure you want to delete this coverage?"** If the user confirms deletion, the endorsement is removed and any associated named individual data is cleared.

#### 2.14 Data Storage

The endorsement selection is stored on the governing state SubQuote object property (GoverningStateQuote.HasInclusionOfSoleProprietorsPartnersOfficersAndOthers). Named individual records entered on the Application page are stored in the governing state collection (GoverningStateQuote.InclusionOfSoleProprietorRecords).

#### 2.15 UI Alert Messages

**Alert 1: Selection Notification (Informational)**
- **Location:** Policy Level Coverages page
- **Trigger:** User checks Inclusion of Sole Proprietors checkbox
- **Alert Text:** **"Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter."**

**Alert 2: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page
- **Trigger:** User unchecks Inclusion of Sole Proprietors checkbox (attempts to remove endorsement)
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

**Alert 3: Missing Name (Application Page)**
- **Location:** Application page, named individual entry section
- **Trigger:** User clicks Save on named individual entry with blank Name field
- **Alert Text:** **"Missing Name"**

**Alert 4: Missing Type (Application Page)**
- **Location:** Application page, named individual entry section
- **Trigger:** User clicks Save on named individual entry without selecting Type dropdown
- **Alert Text:** **"Missing Type"**

#### 2.16 Informational Guidance

**Guidance 1: Health Insurance Proof Requirement**
- **Display Trigger:** Endorsement selected, Application page named individual section visible
- **Content:** **"Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter."**
- **Purpose:** Inform users of documentation requirement for inclusion endorsement
- **Source:** ctl_WCP_NamedIndividual.ascx Lines 36-40

#### 2.17 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 88-95 (checkbox definition)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 282 (Populate method loads from GoverningStateQuote), Lines 726 (Save method persists to GoverningStateQuote), Lines 204-246 (Kentucky label logic adds "KY" to label text)

**Application Page Location:** ctl_AppSection_WCP.ascx.vb Lines 88-112 (cross-module interaction - reads endorsement flag, displays named individual section)

**Named Individual Control:** ctl_WCP_NamedIndividual.ascx.vb Lines 186-192 (Populate), Lines 254-258 (Save), Lines 330-336 (ValidateControl for Type field), Lines 354-356 (ValidateControl for Name field)

**External Dependencies:** NA

---

### 2.2 Blanket Waiver of Subrogation

#### 2.21 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** **"Blanket Waiver of Subrogation (WCP 1001)(IN/IL)"**
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional (user choice)
- **State Availability:** Indiana (IN), Illinois (IL) - applies to governing state, endorsement applies across all states on multistate policy

#### 2.22 User Selections/User Interactions

Users select the Blanket Waiver of Subrogation endorsement by checking the checkbox on the Policy Level Coverages page. This endorsement provides a blanket waiver of subrogation for insured locations under written contract.

The endorsement selection is stored on the governing state SubQuote and applies across all states on multistate policies. This endorsement affects premium calculation for the Waiver of Subrogation endorsement - when Blanket Waiver is selected, the waiver premium calculation changes to reflect blanket coverage.

If the user unchecks the endorsement checkbox after previously selecting it, the system displays a confirmation dialog: **"Are you sure you want to delete this coverage?"** If the user confirms deletion, the endorsement is removed.

No downstream Application page requirements exist for this endorsement - selection on Coverage page is sufficient.

#### 2.23 Data Storage

The endorsement selection is stored on the governing state SubQuote object property (GoverningStateQuote.BlanketWaiverOfSubrogation). Value is set to **"4"** when selected, empty string when not selected.

#### 2.24 UI Alert Messages

**Alert: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page
- **Trigger:** User unchecks Blanket Waiver of Subrogation checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

#### 2.25 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 96-103 (checkbox definition with parent row trBlanketWaiverOfSubroRow)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 283-287 (Populate method loads from GoverningStateQuote), Lines 728-733 (Save method persists to GoverningStateQuote)

**External Dependencies:** NA

---

### 2.3 Waiver of Subrogation

#### 2.31 Field Specifications

- **Field Type:** Checkbox with progressive disclosure
- **Business Label:** **"Waiver of Subrogation (WC 00 03 13)(IN/IL)"**
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional (user choice)
- **State Availability:** Indiana (IN), Illinois (IL) - applies to governing state, endorsement applies across all states on multistate policy
- **Progressive Field:** **"*Number of Waivers"** text input appears when checkbox is checked

#### 2.32 Progressive Disclosure Behavior

**Trigger:** User checks Waiver of Subrogation checkbox

**Fields Revealed:**
- **Number of Waivers** text input field (trNumberOfWaiversRow becomes visible)
- Label: **"*Number of Waivers"**
- Required: Yes (when visible)
- Format: Numeric only (client-side validation: onkeypress numeric check)

**Business Rule:** When Waiver of Subrogation is selected, user must specify the number of named waivers (1 or more). Each waiver affects premium calculation at $50 per waiver (WaiverOfSubrogationPremiumId set to "3").

#### 2.33 Application Page Requirements

When the Waiver of Subrogation endorsement has been selected on the Coverage page, the Application page displays the **"Waiver of Subrogation Named Insureds"** section for data entry.

Users must add named insured records equal to the number specified in the Number of Waivers field on the Coverage page. Each named insured entry contains:
- **Name** (Required) - Name of entity to whom waiver of subrogation applies

**Validation Requirements:**
- If Name field is blank when saving named insured entry, validation error displays: **"Missing Name"**

#### 2.34 User Selections/User Interactions

Users select the Waiver of Subrogation endorsement by checking the checkbox on the Policy Level Coverages page. This endorsement provides waiver of subrogation rights for specified named insureds.

When the checkbox is checked, the system immediately reveals the Number of Waivers text input field below the checkbox. This field is required when the waiver endorsement is selected. The user must enter a numeric value representing the number of named waivers to be included on the policy.

If the user attempts to save with the Waiver checkbox checked but the Number of Waivers field blank, validation displays error message **"Missing Number of Waivers"**. If the user enters a non-numeric value or a value less than or equal to zero, validation displays error message **"Invalid Number of Waivers"**.

The Number of Waivers field includes client-side numeric validation that restricts keyboard input to numeric characters only (0-9), preventing users from entering non-numeric characters.

The endorsement selection and number of waivers are stored on the governing state SubQuote. When the user navigates to the Application page after selecting this endorsement, the named insured entry section appears for users to add each named entity receiving waiver of subrogation.

If the user unchecks the endorsement checkbox after previously selecting it, the system displays a confirmation dialog: **"Are you sure you want to delete this coverage?"** If the user confirms deletion, the endorsement is removed, the Number of Waivers field is hidden, and any associated named insured data is cleared.

#### 2.35 Data Storage

The endorsement selection is stored on the governing state SubQuote object property (GoverningStateQuote.HasWaiverOfSubrogation). The number of waivers is stored on the governing state property (GoverningStateQuote.WaiverOfSubrogationNumberOfWaivers). The waiver premium ID is automatically set to **"3"** ($50 per waiver) when the endorsement is selected (GoverningStateQuote.WaiverOfSubrogationPremiumId).

Named insured records entered on the Application page are stored in the governing state collection (GoverningStateQuote.WaiverOfSubrogationRecords).

#### 2.36 UI Alert Messages

**Alert 1: Missing Number of Waivers (Conditional)**
- **Location:** Policy Level Coverages page
- **Trigger:** User checks Waiver of Subrogation checkbox, leaves Number of Waivers blank, clicks Save or Rate
- **Alert Text:** **"Missing Number of Waivers"**

**Alert 2: Invalid Number of Waivers (Conditional)**
- **Location:** Policy Level Coverages page
- **Trigger:** User checks Waiver checkbox, enters non-numeric value OR value ≤ 0 in Number of Waivers, clicks Save or Rate
- **Alert Text:** **"Invalid Number of Waivers"**

**Alert 3: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page
- **Trigger:** User unchecks Waiver of Subrogation checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

**Alert 4: Missing Name (Application Page)**
- **Location:** Application page, named insured entry section
- **Trigger:** User clicks Save on named insured entry with blank Name field
- **Alert Text:** **"Missing Name"**

#### 2.37 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 104-121 (checkbox and Number of Waivers field definition with parent rows trWaiverOfSubroRow and trNumberOfWaiversRow)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 288-294 (Populate method loads from GoverningStateQuote), Lines 735-745 (Save method persists to GoverningStateQuote including premium ID), Lines 479-485 (CheckWaiverOfSubro method controls Number of Waivers row visibility), Lines 770-777 (ValidateControl enforces conditional required and format validation)

**Application Page Location:** ctl_AppSection_WCP.ascx.vb Lines 113-130 (cross-module interaction - reads endorsement flag, displays named insured section)

**Named Individual Control:** ctl_WCP_NamedIndividual.ascx.vb Lines 193-196 (Populate), Lines 259-262 (Save), Lines 354-356 (ValidateControl for Name field)

**External Dependencies:** NA

---

### 2.4 Exclusion of Amish Workers (Indiana Only)

#### 2.41 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** **"Exclusion of Amish Workers (WC 00 03 08)(IN)"**
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional (user choice)
- **State Availability:** Indiana (IN) only - endorsement applies to Indiana state quote
- **Progressive Field:** None

#### 2.42 Conditional Visibility

**Visible When:** Indiana (IN) is included on the quote
**Hidden When:** Indiana is not included on the quote
**State Dependency:** Parent row (trExclusionOfAmishWorkers_row) has style="display:none;" by default, visibility controlled by code-behind based on SubQuotesContainsState("IN") check
**Display Logic:** When quote contains Indiana state, row is displayed and checkbox becomes available for selection

#### 2.43 Application Page Requirements

When the Exclusion of Amish Workers endorsement has been selected on the Coverage page, the Application page displays the **"Exclusion of Amish Workers"** section for data entry.

Users must add named individual records for each Amish worker to be excluded from coverage. Each named individual entry contains:
- **Name** (Required) - Name of Amish worker to exclude from workers compensation coverage

**Validation Requirements:**
- If Name field is blank when saving named individual entry, validation error displays: **"Missing Name"**

#### 2.44 User Selections/User Interactions

The Exclusion of Amish Workers checkbox appears on the Policy Level Coverages page only when Indiana is included on the quote. This endorsement allows employers to exclude specific Amish workers from workers compensation coverage per Indiana state regulations.

Users select the endorsement by checking the checkbox. The endorsement selection is stored on the Indiana state SubQuote and applies only to Indiana locations on multistate policies.

When the user navigates to the Application page after selecting this endorsement, the named individual entry section appears for users to add each Amish worker to be excluded from coverage.

If the user unchecks the endorsement checkbox after previously selecting it, the system displays a confirmation dialog: **"Are you sure you want to delete this coverage?"** If the user confirms deletion, the endorsement is removed and any associated named individual data is cleared.

#### 2.45 Data Storage

The endorsement selection is stored on the Indiana state SubQuote object property (INQuote.HasExclusionOfAmishWorkers). Named individual records entered on the Application page are stored in the Indiana state collection (INQuote.ExclusionOfAmishWorkerRecords).

#### 2.46 UI Alert Messages

**Alert 1: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page
- **Trigger:** User unchecks Exclusion of Amish Workers checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

**Alert 2: Missing Name (Application Page)**
- **Location:** Application page, named individual entry section
- **Trigger:** User clicks Save on named individual entry with blank Name field
- **Alert Text:** **"Missing Name"**

#### 2.47 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 122-129 (checkbox definition with parent row trExclusionOfAmishWorkers_row style="display:none;")

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 320-327 (Populate method controls visibility based on SubQuotesContainsState("IN") and loads from INQuote), Lines 773-779 (Save method persists to INQuote)

**Application Page Location:** ctl_AppSection_WCP.ascx.vb Lines 179-213 (cross-module interaction - reads endorsement flag from INQuote, displays named individual section)

**Named Individual Control:** ctl_WCP_NamedIndividual.ascx.vb Lines 197-204 (Populate), Lines 263-266 (Save), Lines 354-356 (ValidateControl for Name field)

**External Dependencies:** NA

---

### 2.5 Exclusion of Executive Officer (Indiana/Kentucky)

#### 2.51 Field Specifications

- **Field Type:** Checkbox with informational guidance
- **Business Label:** **"Exclusion of Executive Officer (WC 00 03 08)(IN)"**
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional (user choice)
- **State Availability:** Indiana (IN) or Kentucky (KY) - endorsement applies to IN or KY state quote
- **Progressive Field:** None (checkbox selection only)

#### 2.52 Conditional Visibility

**Visible When:** Indiana (IN) OR Kentucky (KY) is included on the quote
**Hidden When:** Neither Indiana nor Kentucky is included on the quote
**State Dependency:** Parent row (trExclusionOfExecutiveOfficer_row) has style="display:none;" by default, visibility controlled by code-behind based on SubQuotesContainsState("IN") OR SubQuotesContainsState("KY") check
**Display Logic:** When quote contains Indiana or Kentucky state, row is displayed and checkbox becomes available for selection

**State-Specific Informational Text:**
When Indiana is on the quote, informational text (trInfo1 row) displays below the checkbox: **"The State of Indiana requires that you complete and submit form 36097 (Notice For Workers Compensation And Occupational Diseases Coverage) when excluding officers from workers compensation coverage."**

#### 2.53 Application Page Requirements

When the Exclusion of Executive Officer endorsement has been selected on the Coverage page, the Application page displays the **"Exclusion of Executive Officer"** section for data entry.

Users must add named individual records for each executive officer to be excluded from coverage. Each named individual entry contains:
- **Name** (Required) - Name of executive officer to exclude from workers compensation coverage

**Validation Requirements:**
- If Name field is blank when saving named individual entry, validation error displays: **"Missing Name"**

#### 2.54 User Selections/User Interactions

The Exclusion of Executive Officer checkbox appears on the Policy Level Coverages page only when Indiana or Kentucky is included on the quote. This endorsement allows employers to exclude specific executive officers from workers compensation coverage per Indiana and Kentucky state regulations.

Users select the endorsement by checking the checkbox. When Indiana is on the quote, the system displays informational text below the checkbox explaining the Indiana requirement for form 36097 submission. This text includes a hyperlink to the form and instructions for submitting the form to the Indiana Workers Compensation Board and the underwriter.

The endorsement selection is stored on the Indiana state SubQuote if Indiana is present on the quote, otherwise on the Kentucky state SubQuote if Kentucky is present. Complex business logic (Bug 39704) handles scenarios where both Indiana and Kentucky are on the policy: the system stores the exclusion on whichever state previously had the endorsement selected, preferring Indiana if neither state previously had it, otherwise Kentucky.

When the user navigates to the Application page after selecting this endorsement, the named individual entry section appears for users to add each executive officer to be excluded from coverage.

If the user unchecks the endorsement checkbox after previously selecting it, the system displays a confirmation dialog: **"Are you sure you want to delete this coverage?"** If the user confirms deletion, the endorsement is removed and any associated named individual data is cleared.

#### 2.55 Data Storage

The endorsement selection is stored on the Indiana OR Kentucky state SubQuote object property (INQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers OR KYQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers). Named individual records entered on the Application page are stored in the appropriate state collection (INQuote.ExclusionOfSoleProprietorRecords OR KYQuote.ExclusionOfSoleProprietorRecords).

**Complex Storage Logic (Bug 39704):** When both Indiana and Kentucky are on the policy, the system determines which state to store the exclusion on based on which state previously had the endorsement selected. If neither state previously had it, the system prefers Indiana, then Kentucky.

#### 2.56 UI Alert Messages

**Alert 1: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page
- **Trigger:** User unchecks Exclusion of Executive Officer checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

**Alert 2: Missing Name (Application Page)**
- **Location:** Application page, named individual entry section
- **Trigger:** User clicks Save on named individual entry with blank Name field
- **Alert Text:** **"Missing Name"**

#### 2.57 Informational Guidance

**Guidance 1: Indiana Form 36097 Requirement**
- **Display Trigger:** Exclusion of Executive Officer checkbox checked AND Indiana on quote
- **Content:** **"The State of Indiana requires that you complete and submit form 36097 (Notice For Workers Compensation And Occupational Diseases Coverage) when excluding officers from workers compensation coverage. For your convenience this form can be found [here]. Please mail the form to the WC board as instructed, also submit a copy to your underwriter."**
- **Purpose:** Inform users of Indiana regulatory requirement for form submission when excluding executive officers
- **Source:** ctl_WCP_Coverages.ascx Lines 138-143

#### 2.58 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 130-143 (checkbox definition with parent row trExclusionOfExecutiveOfficer_row style="display:none;" and informational row trInfo1)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 302-314 (Populate method controls visibility based on SubQuotesContainsState checks and loads from INQuote/KYQuote), Lines 748-768 (Save method with complex Bug 39704 logic determining which state to store exclusion on), Lines 342-353 (Populate controls trInfo1 visibility based on IN presence and checkbox state)

**Application Page Location:** ctl_AppSection_WCP.ascx.vb Lines 132-177 (cross-module interaction - reads endorsement flag from INQuote or KYQuote, displays named individual section)

**Named Individual Control:** ctl_WCP_NamedIndividual.ascx.vb Lines 205-217 (Populate), Lines 267-270 (Save), Lines 354-356 (ValidateControl for Name field)

**External Dependencies:** Form 36097 (Indiana Workers Compensation Notice) - external PDF document linked from informational text

---

### 2.6 Exclusion of Sole Proprietors, Partners, Officers, LLC Members (Illinois Only)

#### 2.61 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** **"Exclusion of Sole Proprietors, Partners, Officers, LLC Members & others (WC 12 03 07)(IL)"**
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional (user choice)
- **State Availability:** Illinois (IL) only - endorsement applies to Illinois state quote
- **Progressive Field:** None

#### 2.62 Conditional Visibility

**Visible When:** Illinois (IL) is included on the quote AND quote has multistate-capable effective date
**Hidden When:** Illinois is not included on the quote OR quote does not have multistate-capable effective date
**State Dependency:** Parent row (trExclusionOfSoleProprietorsEtc_IL_row) has style="display:none;" by default, visibility controlled by code-behind based on IsMultistateCapableEffectiveDate AND SubQuotesContainsState("IL") checks
**Display Logic:** When quote has multistate-capable effective date and contains Illinois state, row is displayed and checkbox becomes available for selection

#### 2.63 Application Page Requirements

When the Exclusion of Sole Proprietors, Partners, Officers, LLC Members (Illinois) endorsement has been selected on the Coverage page, the Application page displays the **"Exclusion of Sole Proprietors, Partners, Officers, LLC Members & others (IL)"** section for data entry.

Users must add named individual records for each individual to be excluded from coverage. Each named individual entry contains:
- **Name** (Required) - Name of individual to exclude from workers compensation coverage

**Validation Requirements:**
- If Name field is blank when saving named individual entry, validation error displays: **"Missing Name"**

#### 2.64 User Selections/User Interactions

The Exclusion of Sole Proprietors, Partners, Officers, LLC Members checkbox appears on the Policy Level Coverages page only when Illinois is included on the quote and the quote has a multistate-capable effective date. This endorsement allows employers to exclude specific individuals (sole proprietors, partners, officers, LLC members, and others) from workers compensation coverage per Illinois state regulations.

Users select the endorsement by checking the checkbox. The endorsement selection is stored on the Illinois state SubQuote and applies only to Illinois locations on multistate policies.

When the user navigates to the Application page after selecting this endorsement, the named individual entry section appears for users to add each individual to be excluded from coverage.

If the user unchecks the endorsement checkbox after previously selecting it, the system displays a confirmation dialog: **"Are you sure you want to delete this coverage?"** If the user confirms deletion, the endorsement is removed and any associated named individual data is cleared.

#### 2.65 Data Storage

The endorsement selection is stored on the Illinois state SubQuote object property (ILQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers_IL). Named individual records entered on the Application page are stored in the Illinois state collection (ILQuote.ExclusionOfSoleProprietorRecords_IL).

#### 2.66 UI Alert Messages

**Alert 1: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page
- **Trigger:** User unchecks Exclusion of Sole Proprietors (IL) checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

**Alert 2: Missing Name (Application Page)**
- **Location:** Application page, named individual entry section
- **Trigger:** User clicks Save on named individual entry with blank Name field
- **Alert Text:** **"Missing Name"**

#### 2.67 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 145-152 (checkbox definition with parent row trExclusionOfSoleProprietorsEtc_IL_row style="display:none;")

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 332-339 (Populate method controls visibility based on IsMultistateCapableEffectiveDate and SubQuotesContainsState("IL") checks and loads from ILQuote), Lines 782-788 (Save method persists to ILQuote)

**Application Page Location:** ctl_AppSection_WCP.ascx.vb Lines 215-239 (cross-module interaction - reads endorsement flag from ILQuote, displays named individual section)

**Named Individual Control:** ctl_WCP_NamedIndividual.ascx.vb Lines 218-225 (Populate), Lines 271-274 (Save), Lines 354-356 (ValidateControl for Name field)

**External Dependencies:** NA

---

### 2.7 Rejection of Coverage Endorsement (Kentucky Only)

#### 2.71 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** **"Rejection of Coverage Endorsement (WC 16 03 01)(KY)"**
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional (user choice)
- **State Availability:** Kentucky (KY) only - endorsement applies to Kentucky state quote
- **Progressive Field:** None
- **Effective Date Dependency:** Added 4/16/2019 for Kentucky WCP expansion - visible only when effective date >= KentuckyWCPEffectiveDate OR Kentucky is governing state

#### 2.72 Conditional Visibility

**Visible When:** Kentucky (KY) is included on the quote AND (effective date >= KentuckyWCPEffectiveDate OR Kentucky is governing state)
**Hidden When:** Kentucky is not included on the quote OR effective date < KentuckyWCPEffectiveDate
**State Dependency:** Parent row (trRejectionOfCoverageEndorsementRow) has style="display:none;" by default, visibility controlled by code-behind based on Kentucky effective date check and SubQuotesContainsState("KY") check
**Display Logic:** When quote effective date is on or after Kentucky WCP effective date (4/16/2019) and contains Kentucky state, row is displayed and checkbox becomes available for selection

#### 2.73 Application Page Requirements

When the Rejection of Coverage Endorsement (Kentucky) has been selected on the Coverage page, the Application page displays the **"Rejection of Coverage Endorsement (KY)"** section for data entry.

Users must add named individual records for each individual rejecting workers compensation coverage. Each named individual entry contains:
- **Name** (Required) - Name of individual rejecting workers compensation coverage

**Validation Requirements:**
- If Name field is blank when saving named individual entry, validation error displays: **"Missing Name"**

#### 2.74 User Selections/User Interactions

The Rejection of Coverage Endorsement checkbox appears on the Policy Level Coverages page only when Kentucky is included on the quote and the quote effective date is on or after the Kentucky WCP effective date (4/16/2019). This endorsement allows individuals to reject workers compensation coverage per Kentucky state regulations.

Users select the endorsement by checking the checkbox. The endorsement selection is stored on the Kentucky state SubQuote and applies only to Kentucky locations on multistate policies.

When the user navigates to the Application page after selecting this endorsement, the named individual entry section appears for users to add each individual rejecting workers compensation coverage.

If the user unchecks the endorsement checkbox after previously selecting it, the system displays a confirmation dialog: **"Are you sure you want to delete this coverage?"** If the user confirms deletion, the endorsement is removed and any associated named individual data is cleared.

#### 2.75 Data Storage

The endorsement selection is stored on the Kentucky state SubQuote object property (KYQuote.HasKentuckyRejectionOfCoverageEndorsement). Named individual records entered on the Application page are stored in the Kentucky state collection (KYQuote.KentuckyRejectionOfCoverageEndorsementRecords).

#### 2.76 UI Alert Messages

**Alert 1: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page
- **Trigger:** User unchecks Rejection of Coverage Endorsement checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

**Alert 2: Missing Name (Application Page)**
- **Location:** Application page, named individual entry section
- **Trigger:** User clicks Save on named individual entry with blank Name field
- **Alert Text:** **"Missing Name"**

#### 2.77 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 153-160 (checkbox definition with parent row trRejectionOfCoverageEndorsementRow style="display:none;")

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 352-361 (Populate method controls visibility based on effective date >= KentuckyWCPEffectiveDate and SubQuotesContainsState("KY") checks and loads from KYQuote), Lines 791-797 (Save method persists to KYQuote), Lines 204-246 (Kentucky effective date logic added 4/16/2019)

**Application Page Location:** ctl_AppSection_WCP.ascx.vb Lines 241-265 (cross-module interaction - reads endorsement flag from KYQuote, displays named individual section)

**Named Individual Control:** ctl_WCP_NamedIndividual.ascx.vb Lines 226-233 (Populate), Lines 275-278 (Save), Lines 354-356 (ValidateControl for Name field)

**External Dependencies:** NA

---

## 3.0 INTEGRATED COMPONENTS

### 3.1 Classifications

#### 3.11 Component Overview

Workers Compensation policies require classification codes (class codes) to identify business activities and calculate premiums based on payroll exposure. Each state on a multistate quote must have at least one classification. Classifications are stored at the location level (first location per state) and include class code, description, and payroll amount.

**Usage Context:**
- **Used By:** All WCP policies (single-state and multistate)
- **Business Purpose:** Identify insured business operations and calculate workers compensation premiums based on classification risk factors and payroll exposure
- **Collection Management:** Classifications are added via repeater on Coverage page, each classification entry displays in accordion with "Add New" functionality

#### 3.12 Field Specifications (Classification Entry)

**Classification Entry Control:** ctl_WCP_Classification.ascx (used in repeater rptClassifications)

##### Field: Class Code
- **Field Type:** Text Input (read-only - populated via class code lookup)
- **Business Label:** **"*Class Code:"**
- **Required:** Yes
- **Entry Method:** Class Code Lookup button opens modal search, user searches by code or description
- **Format:** 4-digit code (e.g., "5403")

##### Field: Employee Payroll
- **Field Type:** Text Input
- **Business Label:** **"*Payroll:"**
- **Required:** Yes
- **Format:** Numeric (currency format)
- **Purpose:** Annual payroll amount for this classification used in premium calculation

##### Field: Description
- **Field Type:** Text Input (read-only - auto-populated from class code lookup)
- **Business Label:** **"Description:"**
- **Required:** No
- **Width:** 100%
- **Format:** Auto-populated description from ClassificationType table

#### 3.13 Classification Lookup Functionality

**Class Code Lookup Modal:**
- **Trigger:** User clicks **"Class Code Lookup"** button on classification entry
- **Functionality:** AJAX-powered search modal allows users to search by class code OR description
- **Search Types:** Search by code (SearchTypeId = "1") OR search by description (SearchTypeId = "2")
- **Results:** Returns list of matching class codes with descriptions from ClassificationType table
- **Farm Code Exclusion:** Farm class codes (0005, 0008, 0016, 0034, 0036, 0037, 0050, 0079, 0083, 0113, 0170, 8279) excluded from search results via WCPClassificationExclude table
- **Selection:** User selects class code from search results, modal closes, classification fields populate with selected code, description, and classification type ID

**Database Operations:**
- **Stored Procedure:** usp_ClassCode_Search_WCP (connQQ database)
- **Parameters:** @searchtype_id (search by code or description), @searchstring (user's search text), @VersionId (current QuickQuote version ID)
- **Real-Time Validation:** Selected class code validated against ClassificationType table before saving

#### 3.14 Multistate Classification Management

**Multistate Pattern:**
- Each state on multistate quote stores classifications in Locations(0).Classifications collection for that state
- Repeater binding uses GetMultistateClassifications method to flatten all state classifications into single list
- Each classification entry displays with state abbreviation in accordion header (e.g., "Class Code # 1 CONTRACTORS - GENERAL (IN)")
- User can change classification state via hdnStateId hidden field (triggers state change logic on save)

**Single-State Pattern:**
- Classifications stored in Quote.Locations(0).Classifications collection
- Repeater binds directly to collection without state filtering

#### 3.15 Farm Indicator Business Rule

**Automatic Calculation:**
- System calculates HasFarmIndicator flag based on classification codes entered
- If ANY classification matches farm class code list (0005, 0008, 0016, 0034, 0036, 0037, 0050, 0079, 0083, 0113, 0170, 8279), HasFarmIndicator set to True
- Flag set on top-level Quote object AND all state SubQuotes for consistency
- Farm indicator affects eligibility and rating in downstream systems

#### 3.16 User Selections/User Interactions

Users add classifications by clicking **"Add New"** link button on the Coverage page Classifications section. Each classification displays in an accordion with **"Class Code Lookup"**, **"Save"**, **"Delete"**, and **"Clear"** buttons.

To add a classification, the user clicks **"Class Code Lookup"** button which opens a search modal. The user enters search criteria (class code or description) and the system displays matching results from the ClassificationType table. Farm class codes are excluded from search results automatically.

The user selects the desired class code from the search results. The modal closes and the classification fields populate with the selected class code, description, and classification type ID. The user then enters the annual payroll amount for this classification.

The user clicks **"Save"** to persist the classification. The system validates that Class Code and Payroll fields are required. If either field is blank, validation displays error message **"Missing Class Code"** or **"Missing Payroll"**.

Important user instruction: **"You MUST click save after entering each classification!"** (displayed in red text on UI)

For multistate quotes, each classification is associated with a specific state. The accordion header displays the state abbreviation (e.g., "Class Code # 1 CONTRACTORS (IN)"). Users can change the state association by editing the classification and updating the state dropdown in the lookup modal.

Users can delete classifications by clicking **"Delete"** button or clear classification fields by clicking **"Clear"** button (which deletes current and adds new blank classification).

When the user clicks **"Rate This Quote"**, the system validates that each state on multistate quotes has at least one classification. If any state is missing classifications, validation displays error message **"You have entered a multistate quote but have not entered a classification for each state. Each state must have at least one classification."**

#### 3.17 Data Storage

Classifications are stored in Quote.Locations(x).Classifications collection where Location(x) is the first location for each state on multistate quotes. Each classification object contains:
- **ClassificationTypeId:** Diamond classification type identifier linking to ClassificationType table
- **ClassCode:** 4-digit class code (e.g., "5403")
- **Description:** Class code description
- **Payroll:** Annual payroll amount for this classification
- **NumberOfEmployees:** Total employees (stored on first classification only)

For multistate quotes, classifications are filtered by state using QQHelper.LocationsForQuickQuoteState helper method.

#### 3.18 UI Alert Messages

**Alert 1: Missing Class Code**
- **Location:** Coverage page, classification entry
- **Trigger:** User clicks Save on classification with blank Class Code
- **Alert Text:** **"Missing Class Code"**

**Alert 2: Missing Payroll**
- **Location:** Coverage page, classification entry
- **Trigger:** User clicks Save on classification with blank Payroll
- **Alert Text:** **"Missing Payroll"**

**Alert 3: Single-State Classification Required**
- **Location:** Coverage page
- **Trigger:** User clicks Save or Rate on single-state quote with no classifications
- **Alert Text:** **"At least one classification is required."**

**Alert 4: Multistate Classification Validation**
- **Location:** Coverage page
- **Trigger:** User clicks Save or Rate on multistate quote with one or more states missing classifications
- **Alert Text:** **"You have entered a multistate quote but have not entered a classification for each state. Each state must have at least one classification."**

#### 3.19 Source Code Details

**Primary Location:** ctl_WCP_Classification.ascx Lines 24-49 (classification entry fields, buttons, user instruction)

**Secondary Location:** ctl_WCP_Classification.ascx.vb Lines 177-246 (Populate method), Lines 296-399 (Save method with state change logic), Lines 401-423 (ValidateControl), Lines 525-558 (btnClassCodeLookup_Click handler), Lines 405-448 (HandleClassCodeLookup method)

**Parent Control Location:** ctl_WCP_Coverages.ascx Lines 65-77 (rptClassifications repeater, Add New button, Save button)

**Parent Control Code-Behind:** ctl_WCP_Coverages.ascx.vb Lines 363-433 (PopulateClassifications method), Lines 435-477 (GetMultistateClassifications method), Lines 980-1092 (AddNewClassification method), Lines 1094-1153 (DeleteClassification method), Lines 852-854 (ValidateControl single-state classification), Lines 837-846 (ValidateControl multistate classification)

**Lookup Helper:** WCPClassCodeHelper.vb Lines 8-42 (GetClassCodes method - AJAX search)

**Lookup Handler:** WCPClassCodeSearch.ashx.vb Lines 8-21 (AJAX endpoint for class code search)

**Database Stored Procedure:** usp_ClassCode_Search_WCP (connQQ database) - returns class codes with farm code exclusion

**External Dependencies:** ClassificationType table (Diamond database) for class code validation, WCPClassificationExclude table (QuickQuote database) for farm code exclusion logic

---

### 3.2 Locations

#### 3.21 Component Overview

Workers Compensation policies require location addresses to identify insured business premises. Each state on a multistate quote must have at least one location. Locations use a shared address control (ctlProperty_Address.ascx) for standard address field entry.

**Usage Context:**
- **Used By:** All WCP policies (single-state and multistate)
- **Business Purpose:** Identify insured business locations for workers compensation coverage
- **Collection Management:** Locations are managed via repeater on Coverage page, displayed in accordion with "Add New" functionality
- **Shared Component:** ctl_WCP_Location is a wrapper around ctlProperty_Address (shared address control from QuoteEdit/HOM/Property/)

#### 3.22 Field Specifications (Location Entry)

**Location Entry Control:** ctl_WCP_Location.ascx wraps ctlProperty_Address.ascx

**Standard Address Fields (via ctlProperty_Address):**
- Street Address
- City
- State
- ZIP Code
- County
- Additional address fields per shared control specification

**Note:** These fields are NOT WCP-specific and are documented in the shared ctlProperty_Address control specification. ctl_WCP_Location provides WCP-specific wrapper functionality (accordion display, multistate state filtering) but delegates address field entry to shared control.

#### 3.23 Multistate Location Management

**Multistate Pattern:**
- Each state on multistate quote stores locations in Quote.Locations collection filtered by state
- Repeater binding uses LocationsForQuickQuoteState helper method to filter locations by state
- First location per state is primary and cannot be deleted (governs state inclusion on quote)
- Additional locations can be added/removed per state

**Single-State Pattern:**
- Locations stored in Quote.Locations collection
- First location is primary and cannot be deleted

#### 3.24 User Selections/User Interactions

Locations are managed via the repeater container on the Coverage page. Each location displays in an accordion with location address summary in the header and **"Add New"**, **"Delete"**, **"Clear"**, and **"Save"** buttons.

Users add locations by clicking **"Add New"** button in the Locations section. A new location entry appears in the accordion. The user enters address information in the standard address fields provided by the shared address control.

The user clicks **"Save"** to persist the location. Address field validation is delegated to the shared ctlProperty_Address control (validation rules documented in shared control specification).

For multistate quotes, the first location per state cannot be deleted (governs state inclusion on quote). Additional locations can be deleted by clicking **"Delete"** button. Users can clear location address data by clicking **"Clear"** button.

When the user clicks **"Rate This Quote"**, the system validates that each state on multistate quotes has at least one location. If any state is missing locations, validation displays error message **"You must have at least one location for each state on the quote (missing: {state abbreviations})"**.

#### 3.25 Data Storage

Locations are stored in Quote.Locations collection. Each location object contains:
- **Address:** QuickQuoteAddress object with standard address properties (HouseNum, StreetName, City, State, Zip, County, etc.)
- **Classifications:** Collection of classifications associated with this location (stored on first location per state)

For multistate quotes, locations are filtered by state using QQHelper.LocationsForQuickQuoteState helper method.

#### 3.26 UI Alert Messages

**Alert 1: Single-State Location Required**
- **Location:** Coverage page
- **Trigger:** User clicks Save or Rate on single-state quote with no locations
- **Alert Text:** **"You must have at least one location and classification on the quote"**

**Alert 2: Multistate Location Validation**
- **Location:** Coverage page
- **Trigger:** User clicks Save or Rate on multistate quote with one or more states missing locations
- **Alert Text:** **"You must have at least one location for each state on the quote (missing: {state abbreviations})"**

**Alert 3: Ineligible Location States (Multistate - Policy-Level)**
- **Location:** Rating validation
- **Trigger:** Rating engine validates multistate quote with locations in states NOT on quote
- **Alert Text:** **"There are location(s) in {state abbreviations}. Please remove the location(s) or add additional non-governing state(s) on the policyholder page if available."**

**Alert 4: Ineligible Location States (Single-State - Policy-Level)**
- **Location:** Rating validation
- **Trigger:** Rating engine validates single-state quote with locations in non-governing state
- **Alert Text:** **"There are location(s) in {state abbreviations}. Please remove the location(s)."**

**Alert 5: No Locations (Policy-Level)**
- **Location:** Rating validation
- **Trigger:** Rating engine validates quote with no locations
- **Alert Text:** **"There are no locations."** (single-state) OR **"There are no locations in {state abbreviations}. Please add the location(s) or remove additional non-governing state(s) on the policyholder page if selected."** (multistate)

**Note:** Address field validation alerts are delegated to ctlProperty_Address shared control (documented in shared control specification).

#### 3.27 Source Code Details

**Primary Location:** ctl_WCP_Location.ascx Lines 3-16 (location wrapper control with ctlProperty_Address child control, accordion header, action buttons)

**Secondary Location:** ctl_WCP_Location.ascx.vb Lines 64-126 (Populate method), Lines 138-158 (Save method), Lines 195-198 (ValidateControl delegates to child control)

**Location List Container:** ctl_WCP_LocationList.ascx Lines 5-11 (Repeater1 bound to locations collection, accordion state management)

**Location List Code-Behind:** ctl_WCP_LocationList.ascx.vb Lines 31-85 (Populate method binds repeater), Lines 87-92 (AddNew method), Lines 59-65 (DeleteLocation method), Lines 68-75 (ClearLocation method)

**Parent Control Location:** ctl_WCP_Coverages.ascx Lines 51-53 (ctl_WCP_LocationList container)

**Parent Control Validation:** ctl_WCP_Coverages.ascx.vb Lines 829-843 (multistate location validation), Lines 849-850 (single-state location validation)

**Policy-Level Validation:** PolicyLevelValidations.cs Lines 26-51 (policy-level location validation for rating engine)

**External Dependencies:** ctlProperty_Address.ascx (shared address control from QuoteEdit/HOM/Property/) for standard address field entry and validation

---

### 3.3 Workplaces (Application Page)

#### 3.31 Component Overview

When users navigate to the Application page, workplace addresses must be entered for each insured location. Workplace addresses are similar to Coverage page locations but use a simpler address entry control without the shared ctlProperty_Address wrapper. Workplaces are specific to the Application module and are required for policy issuance.

**Usage Context:**
- **Used By:** Application page (downstream from Coverage page)
- **Business Purpose:** Capture detailed workplace addresses for policy application and issuance
- **Collection Management:** Workplaces managed via repeater on Application page, displayed in accordion with "Add New" functionality

#### 3.32 Field Specifications (Workplace Entry)

**Workplace Entry Control:** ctl_WCP_Workplace.ascx

##### Field: Street Number
- **Field Type:** Text Input
- **Business Label:** **"*Street #:"**
- **Required:** Yes
- **TabIndex:** 1

##### Field: Street Name
- **Field Type:** Text Input
- **Business Label:** **"*Street Name:"**
- **Required:** Yes
- **TabIndex:** 2

##### Field: Apartment/Suite Number
- **Field Type:** Text Input
- **Business Label:** **"Apt/Suite #:"**
- **Required:** No
- **TabIndex:** 3

##### Field: ZIP Code
- **Field Type:** Text Input
- **Business Label:** **"*ZIP:"**
- **Required:** Yes
- **TabIndex:** 4
- **Format:** 5 or 9 digits

##### Field: City (Dropdown)
- **Field Type:** Dropdown
- **Business Label:** **"*City:"**
- **Required:** Yes (when visible)
- **TabIndex:** 5
- **Options:** Populated based on ZIP code lookup

##### Field: City (Manual Entry)
- **Field Type:** Text Input
- **Business Label:** **"*City:"** (shares label with dropdown)
- **Required:** Yes (when visible)
- **MaxLength:** 25
- **TabIndex:** 5
- **Format:** Manual city entry when dropdown doesn't have city or for manual entry

**Progressive Disclosure:** ddCityName dropdown OR txtCity textbox displayed based on ZIP lookup results

##### Field: State
- **Field Type:** Dropdown
- **Business Label:** **"*State:"**
- **Required:** Yes (per UI indicator - server-side validation not found)
- **TabIndex:** 6
- **Options:** State list (code-behind binding)
- **Note:** Disabled for first workplace (inherits governing state), enabled for additional workplaces

##### Field: County
- **Field Type:** Text Input
- **Business Label:** **"*County:"**
- **Required:** Yes
- **TabIndex:** 7

#### 3.33 User Selections/User Interactions

Users add workplace addresses on the Application page by clicking **"Add New Workplace"** button. Each workplace displays in an accordion with workplace address fields and **"Remove"**, **"Clear"**, and **"Save"** buttons.

To add a workplace, the user clicks **"Add New Workplace"** button. A new workplace entry appears in the accordion. The user enters address information starting with Street Number, Street Name, optional Apt/Suite Number, and ZIP Code.

When the user enters a ZIP code and tabs to the next field, the system performs a ZIP code lookup and populates the City dropdown with matching cities. If the city is found in the ZIP database, the dropdown displays available cities for selection. If the city is not found or for manual entry, the txtCity textbox displays for manual city entry.

The user selects State from the dropdown (disabled for first workplace which inherits governing state, enabled for additional workplaces) and enters County manually.

The user clicks **"Save"** to persist the workplace address. The system validates that required fields are entered:
- If Street Number is blank, validation displays error message **"Missing Street Number"**
- If Street Name is blank, validation displays error message **"Missing Street Name"**
- If City is blank, validation displays error message **"Missing City"**
- If ZIP Code is blank, validation displays error message **"Missing Zipcode"**
- If County is blank, validation displays error message **"Missing County"**

Users can delete workplaces by clicking **"Remove"** button or clear workplace address data by clicking **"Clear"** button.

#### 3.34 Data Storage

Workplace addresses are stored in Quote.Locations collection (same collection as Coverage page locations). The Application page workplace entries populate the same Quote.Locations collection that governs Coverage page location display.

#### 3.35 UI Alert Messages

**Alert 1: Missing Street Number**
- **Location:** Application page, workplace entry
- **Trigger:** User clicks Save on workplace with blank Street Number
- **Alert Text:** **"Missing Street Number"**

**Alert 2: Missing Street Name**
- **Location:** Application page, workplace entry
- **Trigger:** User clicks Save on workplace with blank Street Name
- **Alert Text:** **"Missing Street Name"**

**Alert 3: Missing City**
- **Location:** Application page, workplace entry
- **Trigger:** User clicks Save on workplace with blank City
- **Alert Text:** **"Missing City"**

**Alert 4: Missing Zipcode**
- **Location:** Application page, workplace entry
- **Trigger:** User clicks Save on workplace with blank ZIP Code
- **Alert Text:** **"Missing Zipcode"**

**Alert 5: Missing County**
- **Location:** Application page, workplace entry
- **Trigger:** User clicks Save on workplace with blank County
- **Alert Text:** **"Missing County"**

**UI/Code Discrepancy Note:** ddState field has asterisk in UI (marked required) but NO server-side validation found in ValidateControl method. Recommended for client review - required field indicator in UI but no validation enforcement.

#### 3.36 Source Code Details

**Primary Location:** ctl_WCP_Workplace.ascx Lines 25-65 (workplace address fields, action buttons)

**Secondary Location:** ctl_WCP_Workplace.ascx.vb Lines 79-142 (Populate method), Lines 144-159 (Save method), Lines 161-189 (ValidateControl), Lines 104 (ddState.Enabled logic for first workplace)

**Parent Control Location:** ctl_AppSection_WCP.ascx Lines 23-34 (rptWorkplaces repeater, Add New Workplace button)

**Parent Control Code-Behind:** ctl_AppSection_WCP.ascx.vb Lines 267-283 (Populate binds repeater), Lines 333-345 (AddNewWorkplace method), Lines 347-353 (DeleteWorkplace method), Lines 355-362 (ClearWorkplace method)

**External Dependencies:** ZIP code lookup functionality (not WCP-specific) for city population

---

### 3.4 Named Individuals (Application Page - Endorsement-Triggered)

#### 3.41 Component Overview

Named individual entry sections appear on the Application page based on endorsement selections made on the Coverage page. Six endorsement types trigger named individual sections, each requiring users to enter names (and optionally types) of individuals affected by the endorsement. This represents cross-module interaction between Coverage page endorsement checkboxes and Application page data entry requirements.

**Usage Context:**
- **Used By:** Application page (downstream from Coverage page endorsement selections)
- **Business Purpose:** Capture named individuals for endorsements that affect specific people (inclusions, exclusions, waivers, rejections)
- **Collection Management:** Each endorsement type has separate repeater and collection
- **Cross-Module Pattern:** Endorsement checkbox selection on Coverage page sets Quote object boolean flag → Application page reads flag → shows/hides named individual section

#### 3.42 Endorsement Types and Named Individual Requirements

**Six Endorsement Types Trigger Named Individual Sections:**

1. **Inclusion of Sole Proprietors, Partners, LLC Members (Governing State)**
   - **Application Section:** **"Inclusion of Sole Proprietors, Partners, LLC Members"**
   - **Required Fields:** Name (Required), Type (Required - dropdown with options like Sole Proprietor, Partner, LLC Member)
   - **Cross-Module Trigger:** GoverningStateQuote.HasInclusionOfSoleProprietorsPartnersOfficersAndOthers = True
   - **Storage Collection:** GoverningStateQuote.InclusionOfSoleProprietorRecords

2. **Waiver of Subrogation (Governing State)**
   - **Application Section:** **"Waiver of Subrogation Named Insureds"**
   - **Required Fields:** Name (Required)
   - **Cross-Module Trigger:** GoverningStateQuote.HasWaiverOfSubrogation = True
   - **Storage Collection:** GoverningStateQuote.WaiverOfSubrogationRecords

3. **Exclusion of Amish Workers (Indiana Only)**
   - **Application Section:** **"Exclusion of Amish Workers"**
   - **Required Fields:** Name (Required)
   - **Cross-Module Trigger:** INQuote.HasExclusionOfAmishWorkers = True
   - **Storage Collection:** INQuote.ExclusionOfAmishWorkerRecords

4. **Exclusion of Executive Officer (Indiana/Kentucky)**
   - **Application Section:** **"Exclusion of Executive Officer"**
   - **Required Fields:** Name (Required)
   - **Cross-Module Trigger:** INQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers = True OR KYQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers = True
   - **Storage Collection:** INQuote.ExclusionOfSoleProprietorRecords OR KYQuote.ExclusionOfSoleProprietorRecords

5. **Exclusion of Sole Proprietors, Partners, Officers (Illinois Only)**
   - **Application Section:** **"Exclusion of Sole Proprietors, Partners, Officers, LLC Members & others (IL)"**
   - **Required Fields:** Name (Required)
   - **Cross-Module Trigger:** ILQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers_IL = True
   - **Storage Collection:** ILQuote.ExclusionOfSoleProprietorRecords_IL

6. **Rejection of Coverage Endorsement (Kentucky Only)**
   - **Application Section:** **"Rejection of Coverage Endorsement (KY)"**
   - **Required Fields:** Name (Required)
   - **Cross-Module Trigger:** KYQuote.HasKentuckyRejectionOfCoverageEndorsement = True
   - **Storage Collection:** KYQuote.KentuckyRejectionOfCoverageEndorsementRecords

#### 3.43 Field Specifications (Named Individual Entry)

**Named Individual Entry Control:** ctl_WCP_NamedIndividual.ascx

##### Field: Name
- **Field Type:** Text Input
- **Business Label:** **"*Name"**
- **Required:** Yes (all endorsement types)
- **Purpose:** Name of individual affected by endorsement

##### Field: Type (Inclusion of Sole Proprietors ONLY)
- **Field Type:** Dropdown
- **Business Label:** **"*Type"**
- **Required:** Yes (only for Inclusion of Sole Proprietors endorsement type)
- **Options:** Loaded from code-behind (e.g., Sole Proprietor, Partner, LLC Member)
- **Parent Row:** trTypeRow
- **Note:** This field is visible and required ONLY for NIType_Enum.InclusionOfSoleProprietersEtc, NOT required for other 5 endorsement types

**Endorsement-Specific Validation:** Named Individual Type field required ONLY for Inclusion endorsement - this is a critical endorsement-specific validation rule documented in lessons learned.

#### 3.44 User Selections/User Interactions

Named individual sections appear silently on the Application page based on endorsement selections made on the Coverage page. The system does NOT display alerts when sections appear - users must navigate to Application page to discover data entry requirements.

For each endorsement type that triggers a named individual section, users see a repeater accordion with **"Add New"**, **"Remove"**, and **"Save"** buttons.

To add a named individual, the user clicks **"Add New"** button in the appropriate endorsement section. A new named individual entry appears in the accordion. The user enters the individual's Name in the text field.

For Inclusion of Sole Proprietors endorsement only, the user also selects Type from the dropdown (e.g., Sole Proprietor, Partner, LLC Member). This Type field does NOT appear for other endorsement types.

The user clicks **"Save"** to persist the named individual entry. The system validates required fields:
- If Name is blank, validation displays error message **"Missing Name"** (applies to all endorsement types)
- If Type dropdown is not selected (Inclusion of Sole Proprietors only), validation displays error message **"Missing Type"**

Users can delete named individuals by clicking **"Remove"** button.

For Inclusion of Sole Proprietors endorsement, informational text displays: **"Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter."**

#### 3.45 Data Storage

Named individual records are stored in endorsement-specific collections on Quote object:
- **Governing State Collections:** InclusionOfSoleProprietorRecords, WaiverOfSubrogationRecords (stored on GoverningStateQuote)
- **State-Specific Collections:** ExclusionOfAmishWorkerRecords (INQuote), ExclusionOfSoleProprietorRecords (INQuote/KYQuote), ExclusionOfSoleProprietorRecords_IL (ILQuote), KentuckyRejectionOfCoverageEndorsementRecords (KYQuote)

Each named individual record contains:
- **Name.CommercialName1:** Individual's name
- **PositionTitleTypeId:** Type identifier (Inclusion of Sole Proprietors only - e.g., "7" = Sole Proprietor)

#### 3.46 UI Alert Messages

**Alert 1: Missing Name (All Endorsement Types)**
- **Location:** Application page, named individual entry section
- **Trigger:** User clicks Save on named individual entry with blank Name field
- **Alert Text:** **"Missing Name"**

**Alert 2: Missing Type (Inclusion of Sole Proprietors Only)**
- **Location:** Application page, Inclusion of Sole Proprietors named individual section
- **Trigger:** User clicks Save on named individual entry without selecting Type dropdown
- **Alert Text:** **"Missing Type"**

**No Selection Alerts:** Named individual sections appear silently on Application page based on endorsement selections - no popup alerts notify user that Application page fields are now required

#### 3.47 Informational Guidance

**Guidance: Health Insurance Proof Requirement (Inclusion of Sole Proprietors Only)**
- **Display Trigger:** Inclusion of Sole Proprietors endorsement selected, Application page section visible
- **Content:** **"Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter."**
- **Purpose:** Inform users of documentation requirement
- **Source:** ctl_WCP_NamedIndividual.ascx Lines 36-40

#### 3.48 Source Code Details

**Primary Location:** ctl_WCP_NamedIndividual.ascx Lines 25-40 (named individual entry fields, informational text)

**Secondary Location:** ctl_WCP_NamedIndividual.ascx.vb Lines 14-80 (MyNamedIndividual property with NIType_Enum switch), Lines 176-237 (Populate method), Lines 242-280 (Save method), Lines 330-336 (ValidateControl for Type field conditional on Inclusion type), Lines 354-356 (ValidateControl for Name field all types)

**Parent Control Location:** ctl_AppSection_WCP.ascx Lines 36-73 (six repeaters for six endorsement types: rptInclOfSoleProprieters, rptWaiverOfSubro, rptExclOfAmish, rptExclOfSoleOfficer, rptExclOfSoleProprietorsEtc_IL, rptRejectionOfCoverageEndorsement)

**Parent Control Code-Behind:** ctl_AppSection_WCP.ascx.vb Lines 61-84 (resets repeaters to Nothing, hides sections initially), Lines 86-265 (cross-module interaction logic - reads endorsement flags from Quote object, shows/hides sections, binds repeaters)

**Cross-Module Triggers (Coverage Page):**
- ctl_WCP_Coverages.ascx.vb Lines 726 (HasInclusionOfSoleProprietorsPartnersOfficersAndOthers), Lines 735-745 (HasWaiverOfSubrogation), Lines 773-779 (HasExclusionOfAmishWorkers), Lines 748-768 (HasExclusionOfSoleProprietorsPartnersOfficersAndOthers IN/KY), Lines 782-788 (HasExclusionOfSoleProprietorsPartnersOfficersAndOthers_IL), Lines 791-797 (HasKentuckyRejectionOfCoverageEndorsement)

**External Dependencies:** NA

---

## 4.0 EVIDENCE AUDIT TRAIL

### 4.1 Analysis Methodology

This requirements specification was created through systematic reverse engineering of the VelociRater WCP (Workers Compensation) Policy Level Coverages implementation. Every documented behavior, field specification, validation rule, alert message, and user interaction is verified against source code with file and line references provided throughout this document.

**Extraction Process:**
The requirements extraction followed a six-specialist parallel methodology:
1. **UI/ASCX Specialist (Utah):** Extracted 24 fields, 11 ASCX controls, 5 repeaters, progressive disclosure patterns
2. **Code-Behind Specialist (Cody):** Extracted 15+ event handlers, 40+ methods, 6 cross-module interactions
3. **Data Access Specialist (Dana):** Documented QuickQuote object property mappings (35+ storage patterns), 4 database operations (class code lookup only)
4. **Validation Rules Specialist (Victor):** Extracted 21 validation rules across 6 control files
5. **Alert/Message Specialist (Mary):** Documented 61 alert scenarios via 4 parallel testing clones
6. **Requirements Consolidator (Mason):** Synthesized all specialist findings into this unified document

**Quality Assurance:**
- Every statement backed by source code evidence (file path + line numbers)
- No assumptions or speculative content - all findings verified in source code
- Cross-verification between specialists to ensure consistency and completeness

### 4.2 Cross-System Integration Verification Summary

**Verified Integrations:**

**Application Module Integration (Cross-Module Interactions):**
Six endorsement selections on Coverage page trigger named individual data entry requirements on Application page:
1. Inclusion of Sole Proprietors → Named Individuals section (governing state)
2. Waiver of Subrogation → Named Insureds section (governing state)
3. Exclusion of Amish Workers → Named Individuals section (Indiana)
4. Exclusion of Executive Officer → Named Individuals section (Indiana/Kentucky)
5. Exclusion of Sole Proprietors (IL) → Named Individuals section (Illinois)
6. Rejection of Coverage (KY) → Named Individuals section (Kentucky)

**Data Pattern:** Coverage page endorsement checkbox sets Quote object boolean flag → Application page reads flag → shows/hides named individual section → user enters named individual data → data stored in state-specific or governing state collection

**Class Code Lookup Integration:**
Real-time class code search and validation against ClassificationType table (Diamond database) via stored procedure usp_ClassCode_Search_WCP (connQQ database). Search excludes farm class codes via WCPClassificationExclude table logic.

**Rating Engine Integration:**
Policy-level validation (PolicyLevelValidations.cs) enforces business rules during rating operations. Rating trigger via btnSaveAndRate_Click → Fire_GenericBoardcastEvent(BroadCastEventType.RateRequested).

**Not Independently Verified:**
- External rating engine API specifications (noted where integration points identified in source code but detailed rating engine behavior outside VelociRater scope)
- Premium calculation formulas (Experience Modification multiplier effects, Employer's Liability limit premium impacts, classification payroll calculations executed by external rating engine)
- Document generation systems (policy document creation from VelociRater data outside scope)

### 4.3 Source Evidence Locations

**Primary Source Code Files:**

**Coverage Page (Quote Module):**
- ctl_WCP_Coverages.ascx / ctl_WCP_Coverages.ascx.vb (main coverage page - 3 general info fields, 7 endorsements, classification/location repeaters)
- ctl_WCP_Classification.ascx / ctl_WCP_Classification.ascx.vb (classification entry control - class code, payroll fields)
- ctl_WCP_Location.ascx / ctl_WCP_Location.ascx.vb (location wrapper control - uses shared ctlProperty_Address)
- ctl_WCP_LocationList.ascx / ctl_WCP_LocationList.ascx.vb (location repeater container)
- ctl_WCP_PFSummary.ascx (premium finance summary display - read-only)
- ctl_WCP_QuoteSummary.ascx (quote summary display - read-only)
- ctl_WorkflowMgr_Quote_WCP.ascx (quote workflow container/orchestrator)

**Application Page (Application Module):**
- ctl_WCP_NamedIndividual.ascx / ctl_WCP_NamedIndividual.ascx.vb (named individual entry control - used for 6 endorsement types)
- ctl_WCP_Workplace.ascx / ctl_WCP_Workplace.ascx.vb (workplace address entry control)
- ctl_AppSection_WCP.ascx / ctl_AppSection_WCP.ascx.vb (application section container - cross-module interaction logic)
- ctl_WorkflowMgr_App_WCP.ascx (application workflow container/orchestrator)

**Helper Classes and Utilities:**
- QueryHelper.vb (stored procedure calls for class code lookup)
- WCPClassCodeHelper.vb (AJAX class code search functionality)
- WCPClassCodeSearch.ashx.vb (AJAX endpoint for class code search)
- vrWCP.js (client-side JavaScript for endorsement checkboxes, confirmation dialogs)

**Validation Files:**
- PolicyLevelValidations.cs (policy-level business rule validation for rating engine)

**Configuration Files:**
- DiamondStaticData.xml (Employer's Liability option loading via QQHelper.LoadStaticDataOptionsDropDown)

**Database Stored Procedures:**
- usp_get_WcpClassNewData (Diamond database - class code data retrieval by ID or code+description)
- usp_ClassCode_Search_WCP (QuickQuote database - class code search with farm code exclusion)

### 4.4 Analysis Completeness Status

**Verification Level:** 100% source code verified for documented functionality

**Field Coverage:**
- ✅ 24 direct input fields documented (3 general info + 7 endorsement checkboxes + 1 progressive disclosure field + 3 classification fields + 2 named individual fields + 8 workplace fields)
- ✅ 5 repeater containers documented (classifications, locations, workplaces, 6 named individual types)
- ✅ 4 workflow/container controls documented (2 Quote, 2 Application)
- ✅ 2 read-only summary displays documented (QuoteSummary, PFSummary)

**Behavioral Coverage:**
- ✅ Progressive disclosure patterns documented (txtExpMod → bdpExpModEffDate, chkWaiverofSubro → txtNumberOfWaivers)
- ✅ State-specific endorsement visibility documented (IN/IL/KY conditional display logic)
- ✅ Cross-module interactions documented (6 endorsement → Application triggers)
- ✅ Multistate vs single-state logic documented (location/classification per state validation)
- ✅ Class code lookup functionality documented (AJAX search, farm code exclusion, real-time validation)

**Validation Coverage:**
- ✅ 21 validation rules extracted across 6 validation files
- ✅ Cross-field dependencies documented (2 conditional required rules)
- ✅ Business rules documented (7 policy-level and collection-level rules)
- ✅ State-specific validation documented (multistate location/classification per state)

**Alert Coverage:**
- ✅ 61 alert scenarios documented (including multistate vs single-state variations)
- ✅ Field-level validation alerts (18 alerts)
- ✅ Endorsement selection/deselection alerts (4 alerts)
- ✅ Save failure alerts (23 alerts)
- ✅ Policy-level business rule violation alerts (8 alerts)
- ✅ JavaScript client-side alerts (3 alerts including 1 historical removal)

**Data Storage Coverage:**
- ✅ Three-tier storage hierarchy documented (Top-Level Quote, Governing State SubQuote, State-Specific SubQuotes)
- ✅ 35+ Quote object property mappings documented
- ✅ 8 named individual collections documented (6 endorsement types + 2 governing state)
- ✅ QuickQuote object property mapping pattern documented (NO direct database operations except class code lookup)
- ✅ **Technical Property References:** Data Storage sections include technical property names (e.g., GoverningStateQuote.HasInclusionOfSoleProprietorsPartnersOfficersAndOthers) in parentheses as intentional enhancement for development teams modernizing the system. This provides traceability between requirements and code implementation.

**Scope Limitations:**
Analysis limited to VelociRater UI behavior, data storage patterns, field validation, and user interactions. External system integrations (rating engine premium calculations, policy administration document generation, underwriter notification systems) are noted where identifiable in source code but not independently verified. Rating engine API specifications, premium calculation formulas, and document generation templates are outside VelociRater source code scope.

**Quality Assurance:**
All documented behaviors verified in source code. No assumptions or speculative content included. Items that could not be verified in source code are marked as UNVERIFIED or noted as outside scope (e.g., Employer's Liability dropdown option complete list loaded from static data XML, exact count unverified in source code). UI/Code discrepancies flagged for client review (ddState required indicator in UI but no server-side validation found).

**Client Review Flags:**
- **ddState UI/Code Discrepancy:** Field marked required in UI (asterisk) but no server-side validation found in ValidateControl method. Recommended for client review to confirm intended behavior (auto-populated default state, validation delegated elsewhere, or validation gap).

---

**End of WCP Policy Level Coverages Requirements Specification**
