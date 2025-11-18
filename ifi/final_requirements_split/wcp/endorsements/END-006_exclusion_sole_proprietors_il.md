# Exclusion of Sole Proprietors, Partners, Officers, LLC Members & others (IL)

## Field Specifications

- **Field Type:** Checkbox
- **Label:** Exclusion of Sole Proprietors, Partners, Officers, LLC Members & others (WC 12 03 07)(IL)
- **Control ID:** chkExclusionOfSoleProprietorsEtc_IL
- **Required:** No (optional endorsement selection)
- **Default Value:** Unchecked
- **State Availability:** Illinois (IL) only - visible only when Illinois is present on the quote AND effective date supports multistate functionality
- **Page Location:** Endorsements section, Policy Level Coverages page
- **Application Page Requirements:** Yes (requires individual exclusion records with Name field)

## User Selections/User Interactions

The **"Exclusion of Sole Proprietors, Partners, Officers, LLC Members & others (IL)"** checkbox allows users to exclude business owners, partners, officers, and LLC members from Workers Compensation coverage under Illinois law. This is the Illinois-specific version of the executive officer exclusion endorsement.

This endorsement is visible only when Illinois is present as a covered state on the quote AND the quote's effective date is on or after the multistate WCP launch date (determined by `IsMultistateCapableEffectiveDate` helper method). For pre-multistate quotes, this endorsement is not available even if Illinois is covered.

Users can check or uncheck the checkbox at any time. When users check the checkbox and save the Coverage page, they must navigate to the Application page to enter individual-level data for each person being excluded.

If users attempt to uncheck the checkbox after previously selecting it, the system displays a confirmation dialog: **'Are you sure you want to delete this coverage?'** If users click **"OK"**, the checkbox unchecks and any Application page exclusion records are removed. If users click **"Cancel"**, the checkbox remains checked.

## Application Page Requirements

When the **"Exclusion of Sole Proprietors (IL)"** endorsement is selected on the Coverage page, the Application page displays a Named Individual section with the following required fields for each excluded individual:

**Required Fields:**

- **Name** (txtName) - Full name of the individual being excluded from coverage
  - **Validation:** Required field (cannot be blank)
  - **Error Message:** **"Missing Name"**
  - **Storage:** Name.CommercialName1 property on QuickQuoteExclusionOfSoleProprietorRecord_IL object

**Record Management:**

Users can add multiple exclusion records using the **"Add New"** link button and remove records using the **"Delete"** link button on the Application page. Each excluded individual creates a new QuickQuoteExclusionOfSoleProprietorRecord_IL in the Illinois SubQuote's ExclusionOfSoleProprietorRecords_IL collection.

## Data Storage

**Coverage Page Storage:**
- **Property Name:** Illinois SubQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers_IL
- **Storage Level:** Illinois state quote only
- **Data Type:** Boolean (True when checkbox checked, False when unchecked)
- **Persistence:** Saved to database via QuoteSaveHelpers.SaveQuote method
- **Conditional Availability:** Only stored when `IsMultistateCapableEffectiveDate(Quote.EffectiveDate) = True` AND Illinois is on quote

**Application Page Storage:**
- **Collection Property:** Illinois SubQuote.ExclusionOfSoleProprietorRecords_IL
- **Collection Type:** List(Of QuickQuoteExclusionOfSoleProprietorRecord_IL)
- **Record Properties:**
  - Name.CommercialName1 (individual's full name)
  - Name.TypeId = "2" (hardcoded commercial name type)
- **Storage Level:** Illinois state quote only

The Save method checks if the effective date supports multistate functionality AND Illinois is present on the quote using `IsMultistateCapableEffectiveDate(Quote.EffectiveDate) AndAlso SubQuotesContainsState("IL")`. If both conditions are true, the `HasExclusionOfSoleProprietorsPartnersOfficersAndOthers_IL` property is set on the Illinois SubQuote.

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

**Primary Location:** ctl_WCP_Coverages.ascx Line 157 (checkbox definition)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 386-394 (IL date-dependent visibility), Lines 735-741 (Save method storage), Line 101 (event binding), vrWCP.js Lines 67-106 (JavaScript handler), Line 86 (deletion confirmation), ctl_WCP_NamedIndividual.ascx.vb Lines 61-68 (record collection property), Lines 391-400 (add record), Lines 467-477 (delete record), Lines 278-281 (Save method), Lines 309-311 (Name validation)

**External Dependencies:** NA
