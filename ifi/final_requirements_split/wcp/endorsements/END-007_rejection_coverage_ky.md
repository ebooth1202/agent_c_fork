# Rejection of Coverage Endorsement

## Field Specifications

- **Field Type:** Checkbox
- **Label:** Rejection of Coverage Endorsement (WC 16 03 01)(KY)
- **Control ID:** chkRejectionOfCoverageEndorsement
- **Required:** No (optional endorsement selection)
- **Default Value:** Unchecked
- **State Availability:** Kentucky (KY) only - visible only when Kentucky is present on the quote AND effective date is on or after Kentucky WCP launch date
- **Page Location:** Endorsements section, Policy Level Coverages page
- **Application Page Requirements:** Yes (requires individual rejection records with Name field)

## User Selections/User Interactions

The **"Rejection of Coverage Endorsement (KY)"** checkbox allows users to document individuals who are rejecting Workers Compensation coverage under Kentucky law. This Kentucky-specific endorsement accommodates state regulations allowing certain individuals to opt out of coverage.

This endorsement is visible only when Kentucky is present as a covered state on the quote AND the quote's effective date is on or after the Kentucky WCP effective date (stored in configuration as `IFM.VR.Common.Helpers.MultiState.General.KentuckyWCPEffectiveDate`). For pre-Kentucky-launch quotes, this endorsement is not available even if Kentucky becomes a covered state.

Users can check or uncheck this checkbox at any time. When users check the checkbox and save the Coverage page, they must navigate to the Application page to enter individual-level data for each person rejecting coverage.

**Implementation Note:** Unlike the other 6 endorsement checkboxes, the Rejection of Coverage Endorsement checkbox does NOT have a deselection confirmation dialog in the current implementation. Users can uncheck this checkbox without receiving a **'Are you sure you want to delete this coverage?'** confirmation. This represents an inconsistency in the user experience compared to other endorsements.

## Application Page Requirements

When the **"Rejection of Coverage Endorsement"** is selected on the Coverage page, the Application page displays a Named Individual section with the following required fields for each individual rejecting coverage:

**Required Fields:**

- **Name** (txtName) - Full name of the individual rejecting coverage
  - **Validation:** Required field (cannot be blank)
  - **Error Message:** **"Missing Name"**
  - **Storage:** Name.CommercialName1 property on QuickQuoteKentuckyRejectionOfCoverageEndorsement object

**Record Management:**

Users can add multiple rejection records using the **"Add New"** link button and remove records using the **"Delete"** link button on the Application page. Each rejection creates a new QuickQuoteKentuckyRejectionOfCoverageEndorsement in the Kentucky SubQuote's KentuckyRejectionOfCoverageEndorsementRecords collection.

## Data Storage

**Coverage Page Storage:**
- **Property Name:** Kentucky SubQuote.HasKentuckyRejectionOfCoverageEndorsement
- **Storage Level:** Kentucky state quote only
- **Data Type:** Boolean (True when checkbox checked, False when unchecked)
- **Persistence:** Saved to database via QuoteSaveHelpers.SaveQuote method
- **Conditional Availability:** Only stored when (effective date >= Kentucky WCP effective date AND Kentucky is subquote state) OR Kentucky is governing state

**Application Page Storage:**
- **Collection Property:** Kentucky SubQuote.KentuckyRejectionOfCoverageEndorsementRecords
- **Collection Type:** List(Of QuickQuoteKentuckyRejectionOfCoverageEndorsement)
- **Record Properties:**
  - Name.CommercialName1 (individual's full name)
  - Name.TypeId = "2" (hardcoded commercial name type)
- **Storage Level:** Kentucky state quote only

The Save method checks if the effective date is on or after the Kentucky WCP launch date AND Kentucky is present on the quote, OR if Kentucky is the governing state. If either condition is true, the `HasKentuckyRejectionOfCoverageEndorsement` property is set on the Kentucky SubQuote.

## UI Alert Messages

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 1: Missing Name (Application Page)

- **Trigger:** User leaves Name field blank for any rejection record on Application page and attempts to save
- **Message:** **"Missing Name"**
- **Type:** Validation error (appears in validation summary)

</div>

**Note:** No coverage deletion confirmation dialog exists for this endorsement in the current implementation (see User Selections/User Interactions section above).

## Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Line 162 (checkbox definition)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 257-263 (KY governing state visibility), Lines 397-421 (KY subquote date-dependent visibility), Lines 744-750 (Save method storage), ctl_WCP_NamedIndividual.ascx.vb Lines 70-77 (record collection property), Lines 401-410 (add record), Lines 478-488 (delete record), Lines 282-285 (Save method), Lines 309-311 (Name validation)

**External Dependencies:** NA
