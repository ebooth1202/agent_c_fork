# Inclusion of Sole Proprietors, Partners, and LLC Members

## Field Specifications

- **Field Type:** Checkbox
- **Label:** Inclusion of Sole Proprietors, Partners, and LLC Members (WC 00 03 10)(IN/IL/KY)
  - **Note:** Label text changes dynamically based on quote effective date and governing state. When Kentucky WCP is enabled (effective date >= Kentucky WCP launch date), label displays "(IN/IL/KY)". On older quotes (effective date < Kentucky launch date), label displays "(IN/IL)" only.
- **Control ID:** chkInclusionOfSoleProp
- **Required:** No (optional endorsement selection)
- **Default Value:** Unchecked
- **State Availability:** Indiana (IN), Illinois (IL), Kentucky (KY) - available when any of these states is on the quote
- **Page Location:** Endorsements section, Policy Level Coverages page
- **Progressive Disclosure:** When checked, triggers Application page requirements for individual-level data entry

## User Selections/User Interactions

The **"Inclusion of Sole Proprietors, Partners, and LLC Members"** checkbox allows users to add coverage for business owners and LLC members who elect to be included under the Workers Compensation policy. This endorsement is available when Indiana, Illinois, or Kentucky is present on the quote.

When users check this checkbox, the system immediately displays a confirmation message with important health insurance documentation requirements: **'Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter.'** This informational alert educates users about regulatory requirements before they proceed to the Application page for data entry.

If users attempt to uncheck the checkbox after previously selecting it, the system displays a confirmation dialog: **'Are you sure you want to delete this coverage?'** Users can click **"OK"** to confirm deletion (checkbox unchecks and Application page records are cleared) or **"Cancel"** to keep the endorsement selected (checkbox remains checked).

Upon saving the Coverage page with this endorsement selected, users must navigate to the Application page to complete additional required data entry. The Application page displays a Named Individual section requiring users to enter information for each sole proprietor, partner, or LLC member to be included under the policy.

## Application Page Requirements

When the **"Inclusion of Sole Proprietors"** endorsement is selected on the Coverage page, the Application page displays a Named Individual section with the following required fields for each individual:

**Required Fields:**

- **Name** (txtName) - Full name of the individual to be included
  - **Validation:** Required field (cannot be blank)
  - **Error Message:** **"Missing Name"**
  - **Storage:** Name.CommercialName1 property on QuickQuoteInclusionOfSoleProprietorRecord object

- **Type** (ddlType) - Position/title type for the individual
  - **Validation:** Required field (must select an option)
  - **Error Message:** **"Missing Type"**
  - **Options:** Loaded from DiamondStaticData.xml via QuickQuotePropertyName.PositionTitleTypeId
  - **Default Value:** "7" (Sole Proprietor)
  - **Example Options:** Sole Proprietor, Partner, LLC Member, Managing Member
  - **Storage:** PositionTitleTypeId property on QuickQuoteInclusionOfSoleProprietorRecord object

**Informational Guidance:**

The Application page displays the same health insurance requirement message shown on the Coverage page: **"Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter."** This reminder reinforces the documentation requirement during individual data entry.

**Record Management:**

Users can add multiple individual records using the **"Add New"** link button. Each individual creates a new QuickQuoteInclusionOfSoleProprietorRecord in the governing state quote's InclusionOfSoleProprietorRecords collection. Users can delete individual records using the **"Delete"** link button.

## Data Storage

**Coverage Page Storage:**
- **Property Name:** GoverningStateQuote.HasInclusionOfSoleProprietorsPartnersOfficersAndOthers
- **Storage Level:** Governing state quote only (not stored per state)
- **Data Type:** Boolean (True when checkbox checked, False when unchecked)
- **Persistence:** Saved to database via QuoteSaveHelpers.SaveQuote method

**Application Page Storage:**
- **Collection Property:** GoverningStateQuote.InclusionOfSoleProprietorRecords
- **Collection Type:** List(Of QuickQuoteInclusionOfSoleProprietorRecord)
- **Record Properties:**
  - Name.CommercialName1 (individual's full name)
  - Name.TypeId = "2" (hardcoded commercial name type)
  - PositionTitleTypeId (selected from ddlType dropdown)
- **Storage Level:** Governing state quote only

When users check the endorsement checkbox on the Coverage page, the Save method sets `HasInclusionOfSoleProprietorsPartnersOfficersAndOthers = True` on the governing state quote. When users uncheck the checkbox, the property is set to False. On the Application page, individual records are added to or removed from the `InclusionOfSoleProprietorRecords` collection.

## UI Alert Messages

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 1: Health Insurance Requirement

- **Trigger:** User checks the Inclusion of Sole Proprietors checkbox
- **Message:** **"Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter."**
- **Type:** Informational (JavaScript alert popup)

</div>

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 2: Coverage Deletion Confirmation

- **Trigger:** User unchecks the checkbox (previously checked)
- **Message:** **"Are you sure you want to delete this coverage?"**
- **Type:** Confirmation (JavaScript confirm dialog)
- **User Options:** **"OK"** (confirm deletion) or **"Cancel"** (keep endorsement selected)

</div>

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 3: Missing Name (Application Page)

- **Trigger:** User leaves Name field blank on Application page and attempts to save
- **Message:** **"Missing Name"**
- **Type:** Validation error (appears in validation summary)

</div>

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 4: Missing Type (Application Page)

- **Trigger:** User does not select Type dropdown option on Application page and attempts to save
- **Message:** **"Missing Type"**
- **Type:** Validation error (appears in validation summary)

</div>

## Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Line 77 (chkInclusionOfSoleProp checkbox definition)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 251-280 (Populate method label updates), Lines 260-263 (KY gov state logic), Lines 275-280 (KY effective date check), Lines 706-710 (Save method storage), Line 95 (AddScriptWhenRendered event binding), vrWCP.js Lines 67-106 (CoverageCheckboxChanged function), Lines 71-72 (health insurance alert), Line 86 (deletion confirmation), ctl_WCP_NamedIndividual.ascx.vb Lines 22-28 (MyNamedIndividual property), Lines 351-360 (lnkNew_Click), Lines 423-433 (lnkDelete_Click), Lines 260-265 (Save method), Lines 305-318 (ValidateControl), Lines 309-311 (Name validation), Lines 316-318 (Type validation), Lines 127-148 (SetControlType), Line 191 (Populate default Type)

**External Dependencies:** NA
