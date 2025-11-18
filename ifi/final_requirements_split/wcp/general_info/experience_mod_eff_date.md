# Experience Mod Effective Date

## Field Specifications

- **Field Type:** Date Picker (BasicDatePicker control)
- **Label:** *Experience Mod.Eff. Date (asterisk appears/disappears dynamically)
- **Control ID:** bdpExpModEffDate
- **Required:** Conditionally (required only when Experience Modification > 1)
- **Default Value:** None (blank unless previously saved)
- **Validation:** Conditional required field validation based on txtExpMod value
- **Page Location:** General Information section, Policy Level Coverages page
- **Dynamic Enablement:** Enabled/disabled based on Experience Modification value

## User Selections/User Interactions

The **"Experience Mod.Eff. Date"** field has dynamic required status controlled by the **"Experience Modification"** field value. The field label and enablement state change automatically when users modify the Experience Modification value:

- **When Experience Modification = 1:** The label displays **"Experience Mod.Eff. Date"** (no asterisk), indicating the field is not required. The date picker is disabled (grayed out), preventing users from entering a date. This reflects the business rule that standard rates (ExpMod = 1) do not need an effective date.

- **When Experience Modification ≠ 1:** The label displays **"*Experience Mod.Eff. Date"** (asterisk added), indicating the field is now required. The date picker is enabled, allowing users to select an effective date. Users must select a valid date before saving the quote when the Experience Modification is greater than or less than 1.

This conditional enablement provides clear visual feedback about field requirements. Users cannot accidentally enter a date when it's not needed (field disabled), and the required asterisk clearly indicates when date entry is mandatory.

If users attempt to save the Coverage page with Experience Modification greater than 1 and no date selected, the system displays a validation error requiring date entry before proceeding.

## Data Storage

The Experience Mod Effective Date is stored at the top-level Quote object using the `RatingEffectiveDate` property. This policy-level storage reflects that the experience modification effective date applies to the entire Workers Compensation policy rating calculation.

**Storage Pattern:**
- **Property Name:** Quote.RatingEffectiveDate
- **Storage Level:** Top-level Quote object (policy-level)
- **Data Type:** Date
- **Persistence:** Saved to database via QuoteSaveHelpers.SaveQuote method

During the Save method, the system reads the date picker's selected value (`bdpExpModEffDate.SelectedValue`) and stores it in `Quote.RatingEffectiveDate`. On page load, the Populate method reads `Quote.RatingEffectiveDate` and populates the date picker control.

## Conditional Validation

**Conditional Required Field Validation:** The **"Experience Mod.Eff. Date"** field is subject to conditional required validation based on the **"Experience Modification"** value. The validation logic only applies when Experience Modification is greater than 1:

- **When txtExpMod > 1 AND bdpExpModEffDate has no value:** System adds validation error
- **When txtExpMod = 1:** Field validation is skipped (field is disabled and not required)

**Error Message:** **"Missing Experience Mod. Eff. Date"**

**Business Rule:** Experience Modification factor of 1.0 means "no modification" (standard rate). Since there is no modified rate to document, an effective date is unnecessary. Only modified rates (ExpMod ≠ 1) require documenting when the modification became effective for accurate premium calculation.

## UI Alert Messages

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 1: Missing Experience Mod. Eff. Date

- **Trigger:** txtExpMod value > 1 AND bdpExpModEffDate is blank and user attempts to save
- **Message:** **"Missing Experience Mod. Eff. Date"**
- **Type:** Validation error (appears in validation summary)
- **Note:** This alert only triggers when Experience Modification is greater than 1. When Experience Modification equals 1, the field is disabled and validation is skipped.

</div>

## Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 45-48 (bdpExpModEffDate date picker and label definition)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 913-923 (txtExpMod_TextChanged event handler), Lines 659-661 (Save method storage), Lines 800-805 (conditional validation), Lines 802-804 (validation error message)

**External Dependencies:** NA
