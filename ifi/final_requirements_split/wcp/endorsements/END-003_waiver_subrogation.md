# Waiver of Subrogation

## Field Specifications

- **Field Type:** Checkbox with progressive disclosure textbox
- **Label:** Waiver of Subrogation (WC 00 03 13)(IN/IL)
- **Control ID:** chkWaiverofSubro
- **Required:** No (optional endorsement selection)
- **Default Value:** Unchecked
- **State Availability:** Indiana (IN) and/or Illinois (IL) - available when either state is on the quote
  - **Special Visibility Rule:** When Kentucky is the governing state, this endorsement is visible only if Indiana or Illinois is also present as a subquote state
- **Page Location:** Endorsements section, Policy Level Coverages page
- **Progressive Disclosure:** When checked, reveals **"Number of Waivers"** field (txtNumberOfWaivers)
- **Application Page Requirements:** Yes (requires individual waiver records with count matching Number of Waivers value)

## Complete Option Set (Number of Waivers Field)

**Progressive Disclosure Field:**
- **Field Type:** Textbox (numeric input)
- **Label:** *Number of Waivers (asterisk indicates required when visible)
- **Control ID:** txtNumberOfWaivers
- **Required:** Yes (when Waiver of Subrogation checkbox is checked)
- **Input Restrictions:** Numeric characters only (0-9), enforced via client-side onkeypress attribute
- **Validation:** Required field (when visible), numeric format, range validation (value > 0)
- **Visibility:** Hidden by default (display:none), becomes visible when chkWaiverofSubro is checked

Users must enter a positive integer specifying how many individual waiver records they need to create on the Application page. Common values include 1, 2, 5, 10, or any positive integer representing the number of contracts or entities for which subrogation rights are being waived.

## User Selections/User Interactions

The **"Waiver of Subrogation"** checkbox allows users to add named waiver coverage that waives the insurer's subrogation rights for specific contracts or entities. Unlike the blanket waiver, this endorsement requires documenting each individual waiver on the Application page.

When users check the **"Waiver of Subrogation"** checkbox, the system immediately reveals the **"Number of Waivers"** field. Additional fields appear below the checkbox, and users must enter a numeric value specifying how many waiver records they need to create on the Application page. For example, if a business has 5 contracts requiring waivers, the user enters "5" in the **"Number of Waivers"** field.

The **"Number of Waivers"** textbox restricts input to numeric characters only (0-9). If users attempt to type alphabetic or special characters, those keystrokes are blocked. However, users can still paste non-numeric text, so server-side validation enforces the numeric requirement definitively.

When users save the Coverage page with this endorsement selected and a valid number of waivers entered, they must navigate to the Application page to complete individual waiver data entry. The Application page displays Named Individual sections matching the count specified in the **"Number of Waivers"** field.

If users attempt to uncheck the checkbox after previously selecting it, the system displays a confirmation dialog: **'Are you sure you want to delete this coverage?'** If users click **"OK"**, the checkbox unchecks, the **"Number of Waivers"** field row becomes hidden again, the field value is cleared, and any Application page waiver records are removed. If users click **"Cancel"**, the checkbox remains checked and the field remains visible.

## Application Page Requirements

When the **"Waiver of Subrogation"** endorsement is selected on the Coverage page, the Application page displays Named Individual sections with the following required fields for each waiver:

**Required Fields:**

- **Name** (txtName) - Name of entity or description of contract for which subrogation is waived
  - **Validation:** Required field (cannot be blank)
  - **Error Message:** **"Missing Name"**
  - **Storage:** Name.CommercialName1 property on QuickQuoteWaiverOfSubrogationRecord object

**Record Count Requirement:**

The number of individual waiver records entered on the Application page must exactly match the count specified in the **"Number of Waivers"** field on the Coverage page. For example, if users entered "5" for Number of Waivers, they must create exactly 5 Named Individual records on the Application page before the quote can proceed to rating.

This count-matching requirement is enforced implicitly through the Application page workflow - the page displays individual entry sections matching the specified count, and users must complete all sections.

**Premium Calculation:**

Each waiver incurs a flat premium of $50. This premium amount is hardcoded as PremiumId "3" and is stored on the governing state quote's `WaiverOfSubrogationPremiumId` property during the Coverage page Save method. The rating engine uses this premium ID to calculate the total waiver premium (Number of Waivers × $50).

**Record Management:**

Users can add individual waiver records using the **"Add New"** link button and remove records using the **"Delete"** link button on the Application page. Each waiver creates a new QuickQuoteWaiverOfSubrogationRecord in the governing state quote's WaiverOfSubrogationRecords collection.

## Data Storage

**Coverage Page Storage (Endorsement Selection and Count):**
- **Property Name:** GoverningStateQuote.HasWaiverOfSubrogation
- **Storage Level:** Governing state quote only
- **Data Type:** Boolean (True when checkbox checked, False when unchecked)

- **Property Name:** GoverningStateQuote.WaiverOfSubrogationNumberOfWaivers
- **Data Type:** Integer (stored as string or numeric)
- **Value:** Equals txtNumberOfWaivers.Text value when checkbox checked, 0 when unchecked

- **Property Name:** GoverningStateQuote.WaiverOfSubrogationPremiumId
- **Data Type:** String
- **Value:** "3" (represents $50 flat premium per waiver) when checkbox checked, empty string when unchecked

**Application Page Storage (Individual Waiver Records):**
- **Collection Property:** GoverningStateQuote.WaiverOfSubrogationRecords
- **Collection Type:** List(Of QuickQuoteWaiverOfSubrogationRecord)
- **Record Properties:**
  - Name.CommercialName1 (entity name or contract description)
  - Name.TypeId = "2" (hardcoded commercial name type)
- **Storage Level:** Governing state quote only

## UI Alert Messages

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 1: Coverage Deletion Confirmation

- **Trigger:** User unchecks the checkbox (previously checked)
- **Message:** **"Are you sure you want to delete this coverage?"**
- **Type:** Confirmation (JavaScript confirm dialog)
- **User Options:** **"OK"** (confirm deletion - checkbox unchecks, field hidden, value cleared) or **"Cancel"** (keep endorsement - checkbox remains checked, field remains visible)

</div>

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 2: Missing Number of Waivers

- **Trigger:** Checkbox checked AND txtNumberOfWaivers is blank and user attempts to save Coverage page
- **Message:** **"Missing Number of Waivers"**
- **Type:** Validation error (appears in validation summary)

</div>

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 3: Invalid Number of Waivers

- **Trigger 1:** Checkbox checked AND txtNumberOfWaivers contains non-numeric value and user attempts to save
- **Trigger 2:** Checkbox checked AND txtNumberOfWaivers value ≤ 0 and user attempts to save
- **Message:** **"Invalid Number of Waivers"**
- **Type:** Validation error (appears in validation summary)

</div>

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 4: Missing Name (Application Page)

- **Trigger:** User leaves Name field blank for any waiver record on Application page and attempts to save
- **Message:** **"Missing Name"**
- **Type:** Validation error (appears in validation summary)

</div>

## Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Line 85 (checkbox definition)

**Secondary Location:** ctl_WCP_Coverages.ascx Lines 107-116 (progressive disclosure row), Line 113 (numeric textbox), ctl_WCP_Coverages.ascx.vb Lines 264-268 (KY visibility), Lines 334-338 (IN/IL visibility), Lines 625-631 (progressive disclosure server logic), Line 97 (event binding), Lines 717-726 (Save method storage), Lines 807-816 (validation), Lines 769-771 (missing validation), Lines 772-776 (invalid validation), vrWCP.js Lines 67-106 (JavaScript handler), Line 73 (show field), Lines 86-94 (hide/clear field), ctl_WCP_NamedIndividual.ascx.vb Lines 30-36 (record collection property), Lines 361-370 (add record), Lines 434-444 (delete record), Lines 266-269 (Save method), Lines 309-311 (Name validation)

**External Dependencies:** NA
