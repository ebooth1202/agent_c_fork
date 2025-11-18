# Exclusion of Amish Workers

## Field Specifications

- **Field Type:** Checkbox
- **Label:** Exclusion of Amish Workers (WC 00 03 08)(IN)
- **Control ID:** chkExclusionOfAmishWorkers
- **Required:** No (optional endorsement selection)
- **Default Value:** Unchecked
- **State Availability:** Indiana (IN) only - visible only when Indiana is present on the quote
- **Page Location:** Endorsements section, Policy Level Coverages page
- **Application Page Requirements:** Yes (requires individual exclusion records with Name field)

## User Selections/User Interactions

The **"Exclusion of Amish Workers"** checkbox allows users to exclude Amish workers from Workers Compensation coverage. This Indiana-specific endorsement accommodates religious exemptions permitted under Indiana workers compensation law for Amish community members.

This endorsement is visible only when Indiana is present as a covered state on the quote. Users can check or uncheck the checkbox at any time. When users check the checkbox and save the Coverage page, they must navigate to the Application page to enter individual-level data for each Amish worker being excluded.

If users attempt to uncheck the checkbox after previously selecting it, the system displays a confirmation dialog: **'Are you sure you want to delete this coverage?'** If users click **"OK"**, the checkbox unchecks and any Application page exclusion records are removed. If users click **"Cancel"**, the checkbox remains checked.

## Application Page Requirements

When the **"Exclusion of Amish Workers"** endorsement is selected on the Coverage page, the Application page displays a Named Individual section with the following required fields for each excluded worker:

**Required Fields:**

- **Name** (txtName) - Full name of the Amish worker being excluded from coverage
  - **Validation:** Required field (cannot be blank)
  - **Error Message:** **"Missing Name"**
  - **Storage:** Name.CommercialName1 property on QuickQuoteExclusionOfAmishWorkerRecord object

**Record Management:**

Users can add multiple exclusion records using the **"Add New"** link button and remove records using the **"Delete"** link button on the Application page. Each excluded worker creates a new QuickQuoteExclusionOfAmishWorkerRecord in the Indiana SubQuote's ExclusionOfAmishWorkerRecords collection.

## Data Storage

**Coverage Page Storage:**
- **Property Name:** Indiana SubQuote.HasExclusionOfAmishWorkers
- **Storage Level:** Indiana state quote only (not governing state or other states)
- **Data Type:** Boolean (True when checkbox checked, False when unchecked)
- **Persistence:** Saved to database via QuoteSaveHelpers.SaveQuote method

**Application Page Storage:**
- **Collection Property:** Indiana SubQuote.ExclusionOfAmishWorkerRecords
- **Collection Type:** List(Of QuickQuoteExclusionOfAmishWorkerRecord)
- **Record Properties:**
  - Name.CommercialName1 (worker's full name)
  - Name.TypeId = "2" (hardcoded commercial name type)
- **Storage Level:** Indiana state quote only

The Save method checks if Indiana is present on the quote using `SubQuotesContainsState("IN")` and, if so, sets the `HasExclusionOfAmishWorkers` property on the Indiana SubQuote. On the Application page, records are stored in the Indiana SubQuote's ExclusionOfAmishWorkerRecords collection.

## UI Alert Messages

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 1: Coverage Deletion Confirmation

- **Trigger:** User unchecks the checkbox (previously checked)
- **Message:** **"Are you sure you want to delete this coverage?"**
- **Type:** Confirmation (JavaScript confirm dialog)
- **User Options:** **"OK"** (confirm deletion) or **"Cancel"** (keep endorsement selected)

</div>

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 2: Missing Name (Application Page)

- **Trigger:** User leaves Name field blank for any exclusion record on Application page and attempts to save
- **Message:** **"Missing Name"**
- **Type:** Validation error (appears in validation summary)

</div>

## Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Line 137 (checkbox definition)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 373-382 (IN visibility logic), Lines 727-731 (Save method storage), Line 98 (event binding), vrWCP.js Lines 67-106 (JavaScript handler), Line 86 (deletion confirmation), ctl_WCP_NamedIndividual.ascx.vb Lines 38-46 (record collection property), Lines 371-380 (add record), Lines 445-455 (delete record), Lines 270-273 (Save method), Lines 309-311 (Name validation)

**External Dependencies:** NA
