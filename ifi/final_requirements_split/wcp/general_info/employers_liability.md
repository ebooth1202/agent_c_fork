# Employer's Liability

## Field Specifications

- **Field Type:** Dropdown selection
- **Label:** *Employer's Liability
- **Control ID:** ddlEmployersLiability
- **Required:** Yes (asterisk indicates required status)
- **Default Value:** **"500 / 500 / 500"** (Value ID: 313)
- **Options:** 4 user-selectable limit combinations
- **Data Binding:** Loaded from DiamondStaticData.xml configuration
- **Page Location:** General Information section, Policy Level Coverages page

## Complete Option Set

Users can select from the following Employer's Liability limit combinations:

- **"100 / 500 / 100"** (Value ID: 311)
- **"500 / 500 / 500"** (Value ID: 313) - (Default)
- **"500 / 1,000 / 500"** (Value ID: 314)
- **"1,000 / 1,000 / 1,000"** (Value ID: 316)

**Hidden Options:** The configuration file contains 9 additional options marked with `ignoreForLists="Yes"` that are not presented to users in the dropdown. These hidden options represent deprecated or system-reserved limit combinations.

## User Selections/User Interactions

Upon initial page load, the **"Employer's Liability"** dropdown defaults to **"500 / 500 / 500"**. Users must select one of the four available limit combinations from the dropdown before saving or rating the quote. The field is mandatory and cannot be left unselected.

If the policy requires umbrella coverage restart, the system automatically adjusts the Employer's Liability selection to meet underwriting requirements. When a user has previously selected **"100 / 500 / 100"** (the lowest available limit) and the policy now requires umbrella coverage, the system automatically upgrades the selection to **"500 / 500 / 500"** without user intervention. The system then displays an informational alert notifying the user of this automatic adjustment: **"The Employers Liability limit defaulted to 500/500/500, which is the minimum limit required to quote an umbrella."**

Users can manually change their Employer's Liability selection at any time by selecting a different option from the dropdown and clicking any of the save buttons (**"Save General Info"**, **"Save Endorsements"**, **"Save"**, or **"Save Classifications"**).

## Data Storage

The selected Employer's Liability limit value is stored on ALL state-level SubQuote objects in the Quote hierarchy using the `EmployersLiabilityId` property. This state-level storage pattern ensures each state on the quote has the same Employer's Liability limit, reflecting the policy-level nature of this coverage selection.

**Storage Pattern:**
- **Property Name:** SubQuote.EmployersLiabilityId
- **Storage Level:** State-level SubQuotes (all states on quote)
- **Data Type:** String (stores Value ID from DiamondStaticData.xml)
- **Persistence:** Saved to database via QuoteSaveHelpers.SaveQuote method

On page load, the Coverage page Populate method reads the `EmployersLiabilityId` value from the first SubQuote object (`SubQuoteFirst.EmployersLiabilityId`) and sets the dropdown's selected value accordingly.

## Conditional Validation

**Required Field Validation:** The **"Employer's Liability"** field is subject to required field validation when users attempt to save the Coverage page. If the dropdown has no selection (`SelectedIndex < 0`), the system adds a validation error to the validation summary.

**Error Message:** **"Missing Employers Liability"**

**Umbrella Business Rule:** When a policy requires umbrella coverage restart (determined by `EffectiveDateHelper.doesRequireAPolicyHolderRestart` method), the system enforces a minimum Employer's Liability limit of **"500 / 500 / 500"**. If the user has previously selected **"100 / 500 / 100"** (Value ID 311), the system automatically upgrades the selection to **"500 / 500 / 500"** (Value ID 313) during the Populate method and displays an informational alert.

This business rule ensures underlying Employer's Liability limits meet umbrella policy underwriting requirements without requiring manual user correction.

## UI Alert Messages

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 1: Missing Employers Liability

- **Trigger:** User leaves ddlEmployersLiability dropdown unselected and attempts to save
- **Message:** **"Missing Employers Liability"**
- **Type:** Validation error (appears in validation summary)

</div>

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 2: Umbrella Minimum Requirement Auto-Upgrade

- **Trigger:** Policy requires umbrella restart AND previous limit was **"100 / 500 / 100"** → System auto-upgrades to **"500 / 500 / 500"**
- **Message:** **"The Employers Liability limit defaulted to 500/500/500, which is the minimum limit required to quote an umbrella."**
- **Type:** Informational (JavaScript alert popup)

</div>

## Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Line 39 (dropdown definition)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 167-183 (ResetEmpLiabilityCheck umbrella logic), Lines 244-247 (Populate method LoadStaticData call), Lines 616-653 (Save method SubQuote storage), Lines 790-792 (required field validation), Line 136 (umbrella alert message)

**External Dependencies:** DiamondStaticData.xml Lines 12110-12164 for option loading
