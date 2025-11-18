# Exclusion of Executive Officer

## Field Specifications

- **Field Type:** Checkbox with conditional informational guidance
- **Label:** Exclusion of Executive Officer (WC 00 03 08)(IN/KY)
  - **Note:** Label text changes dynamically based on quote effective date. When Kentucky WCP is enabled (effective date >= Kentucky WCP launch date), label displays "(IN/KY)". On older quotes, label displays "(IN)" only.
- **Control ID:** chkExclusionOfExecutiveOfficer
- **Required:** No (optional endorsement selection)
- **Default Value:** Unchecked
- **State Availability:** Indiana (IN) and/or Kentucky (KY) - visible when either state is present on the quote
- **Page Location:** Endorsements section, Policy Level Coverages page
- **Progressive Disclosure:** When checked AND Indiana is on the quote, reveals informational guidance row (trInfo1) about Indiana Form 36097 requirement
- **Application Page Requirements:** Yes (requires individual exclusion records with Name field)

## User Selections/User Interactions

The **"Exclusion of Executive Officer"** checkbox allows users to exclude executive officers (corporate officers, LLC managers, sole proprietors, or partners) from Workers Compensation coverage. This endorsement accommodates state laws allowing business owners and executive officers to opt out of workers compensation coverage.

This endorsement is available when Indiana or Kentucky is present as a covered state on the quote. Users can check or uncheck the checkbox at any time. When users check the checkbox on a quote that includes Indiana, the system immediately reveals an informational guidance row below the checkbox containing important form submission requirements:

**Indiana Form 36097 Guidance (displayed when Indiana is on quote):**
**"The State of Indiana requires that you complete and submit form 36097 (Notice For Workers Compensation And Occupational Diseases Coverage) when excluding officers from workers compensation coverage. For your convenience this form can be found [here]. Please mail the form to the WC board as instructed, also submit a copy to your underwriter."**

This informational guidance educates users about regulatory documentation requirements specific to Indiana. The guidance row is only visible when both the checkbox is checked AND Indiana is present on the quote. For Kentucky-only quotes, the guidance does not appear.

When users save the Coverage page with this endorsement selected, they must navigate to the Application page to enter individual-level data for each executive officer being excluded.

If users attempt to uncheck the checkbox after previously selecting it, the system displays a confirmation dialog: **'Are you sure you want to delete this coverage?'** If users click **"OK"**, the checkbox unchecks, the Indiana form guidance row becomes hidden (if it was visible), and any Application page exclusion records are removed. If users click **"Cancel"**, the checkbox remains checked and the guidance row remains visible (if Indiana is on quote).

## Application Page Requirements

When the **"Exclusion of Executive Officer"** endorsement is selected on the Coverage page, the Application page displays a Named Individual section with the following required fields for each excluded officer:

**Required Fields:**

- **Name** (txtName) - Full name of the executive officer being excluded from coverage
  - **Validation:** Required field (cannot be blank)
  - **Error Message:** **"Missing Name"**
  - **Storage:** Name.CommercialName1 property on QuickQuoteExclusionOfSoleProprietorRecord object

**Record Management:**

Users can add multiple exclusion records using the **"Add New"** link button and remove records using the **"Delete"** link button on the Application page. Each excluded officer creates a new QuickQuoteExclusionOfSoleProprietorRecord in the appropriate state quote's ExclusionOfSoleProprietorRecords collection.

## Data Storage

**Coverage Page Storage (Multi-State Fallback Pattern):**
- **Property Name:** Indiana SubQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers OR Kentucky SubQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers
- **Storage Level:** State-specific (preference given to Indiana, fallback to Kentucky)
- **Data Type:** Boolean (True when checkbox checked, False when unchecked)
- **Persistence:** Saved to database via QuoteSaveHelpers.SaveQuote method
- **Fallback Logic:** If Indiana is on the quote, property is set on Indiana SubQuote. If Indiana is NOT on the quote but Kentucky is, property is set on Kentucky SubQuote.

**Application Page Storage (Multi-State Fallback Pattern):**
- **Collection Property:** Indiana SubQuote.ExclusionOfSoleProprietorRecords OR Kentucky SubQuote.ExclusionOfSoleProprietorRecords
- **Collection Type:** List(Of QuickQuoteExclusionOfSoleProprietorRecord)
- **Record Properties:**
  - Name.CommercialName1 (officer's full name)
  - Name.TypeId = "2" (hardcoded commercial name type)
- **Storage Level:** State-specific with same fallback logic (prefer IN, fallback to KY)
- **Fallback Logic:** Application page MyNamedIndividual property checks for Indiana SubQuote first. If Indiana quote exists, returns Indiana's ExclusionOfSoleProprietorRecords. If Indiana quote does not exist, checks for Kentucky SubQuote and returns Kentucky's ExclusionOfSoleProprietorRecords.

This multi-state fallback pattern ensures the endorsement data is stored on the appropriate state quote when both Indiana and Kentucky are present on the policy, or when only one of the two states is present.

## UI Alert Messages

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 1: Coverage Deletion Confirmation

- **Trigger:** User unchecks the checkbox (previously checked)
- **Message:** **"Are you sure you want to delete this coverage?"**
- **Type:** Confirmation (JavaScript confirm dialog)
- **User Options:** **"OK"** (confirm deletion - checkbox unchecks, trInfo1 guidance hidden if visible) or **"Cancel"** (keep endorsement - checkbox remains checked, trInfo1 remains visible if Indiana on quote)

</div>

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 2: Missing Name (Application Page)

- **Trigger:** User leaves Name field blank for any exclusion record on Application page and attempts to save
- **Message:** **"Missing Name"**
- **Type:** Validation error (appears in validation summary)

</div>

## Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Line 145 (checkbox definition)

**Secondary Location:** ctl_WCP_Coverages.ascx Lines 148-152 (IN form guidance row), ctl_WCP_Coverages.ascx.vb Lines 253-280 (dynamic label logic), Lines 260-263 (KY label change), Lines 275-280 (effective date check), Lines 357-370 (IN/KY visibility), Lines 397-407 (guidance progressive disclosure), Lines 681-704 (Save method IN/KY fallback), Lines 693-697 (prefer IN), Lines 698-702 (fallback KY), Line 108 (event binding with IN), Line 114 (event binding without IN), vrWCP.js Lines 67-106 (JavaScript handler), Line 86 (deletion confirmation), Lines 86-94 (hide guidance row), ctl_WCP_NamedIndividual.ascx.vb Lines 48-59 (record collection IN/KY fallback), Lines 381-390 (add record), Lines 456-466 (delete record), Lines 274-277 (Save method), Lines 309-311 (Name validation)

**External Dependencies:** NA
