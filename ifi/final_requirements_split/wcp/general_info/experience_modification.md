# Experience Modification

## Field Specifications

- **Field Type:** Textbox (numeric input)
- **Label:** *Experience Modification
- **Control ID:** txtExpMod
- **Required:** Yes (asterisk indicates required status)
- **Default Value:** "1" (no modification applied)
- **Input Restrictions:** Numeric values greater than 0
- **Validation:** Required field, numeric format, range validation (value > 0)
- **Page Location:** General Information section, Policy Level Coverages page
- **AutoPostBack:** Yes (triggers bdpExpModEffDate field enablement logic)

## User Selections/User Interactions

The **"Experience Modification"** field defaults to "1" on new quotes, representing the standard rate with no experience modification applied. Users must enter a numeric value greater than 0 in this field. Common values include "1" for standard rates, or decimal values such as "0.75" (favorable experience credit) or "1.25" (unfavorable experience debit).

When users change the **"Experience Modification"** value, the system immediately processes the change to control the **"Experience Mod.Eff. Date"** field. This progressive disclosure pattern creates a dynamic relationship between the two fields:

- **When Experience Modification = 1:** The **"Experience Mod.Eff. Date"** field becomes disabled and not required. The field label changes to **"Experience Mod.Eff. Date"** (no asterisk). The business logic recognizes that an experience modification factor of 1.0 means "no modification" (standard rate), making an effective date unnecessary.

- **When Experience Modification ≠ 1 (greater than or less than 1):** The **"Experience Mod.Eff. Date"** field becomes enabled and required. The field label changes to **"*Experience Mod.Eff. Date"** (asterisk added). Users must select an effective date from the date picker, documenting when the modified rate became effective.

This conditional enablement logic provides immediate visual feedback to users about whether the Experience Mod Effective Date is required for their specific quote.

## Data Storage

The Experience Modification factor is stored at the top-level Quote object using the `ExperienceModificationFactor` property. This policy-level storage reflects that the experience modification applies to the entire Workers Compensation policy, not individual states.

**Storage Pattern:**
- **Property Name:** Quote.ExperienceModificationFactor
- **Storage Level:** Top-level Quote object (policy-level)
- **Data Type:** Decimal (stored as string representation)
- **Persistence:** Saved to database via QuoteSaveHelpers.SaveQuote method

During the Save method, if the `txtExpMod.Text` is blank or contains "0", the system defaults the value to "1" before saving to the Quote object. On page load, the Populate method reads `Quote.ExperienceModificationFactor` and populates the textbox, applying this default logic if the stored value is blank or zero.

## Conditional Validation

**Required Field Validation:** The **"Experience Modification"** field is always required. If the textbox is blank when users attempt to save, the system adds a validation error.

**Error Message:** **"Missing Experience Modification"**

**Format and Range Validation:** After verifying the field is not blank, the system validates that the value is numeric and greater than 0. If the value is non-numeric (e.g., "abc", "N/A") or less than or equal to 0 (e.g., "0", "-5"), the system adds a validation error.

**Error Message:** **"Invalid Experience Modification"**

**Cross-Field Dependency:** When Experience Modification value is greater than 1, the system enforces conditional required validation on the **"Experience Mod.Eff. Date"** field. The validation logic checks if `bdpExpModEffDate.SelectedValue Is Nothing` when `txtExpMod > 1`, and if so, adds a validation error for the missing date.

This cross-field dependency ensures that modified rates (ExpMod ≠ 1) are properly documented with an effective date, while standard rates (ExpMod = 1) do not require date documentation.

## UI Alert Messages

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 1: Missing Experience Modification

- **Trigger:** User leaves txtExpMod textbox blank and attempts to save
- **Message:** **"Missing Experience Modification"**
- **Type:** Validation error (appears in validation summary)

</div>

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 2: Invalid Experience Modification

- **Trigger 1:** User enters non-numeric value and attempts to save
- **Trigger 2:** User enters numeric value ≤ 0 and attempts to save
- **Message:** **"Invalid Experience Modification"**
- **Type:** Validation error (appears in validation summary)

</div>

## Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Lines 43-44 (txtExpMod textbox definition with AutoPostBack)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 303-309 (Populate method default value logic), Lines 655-658 (Save method storage), Lines 913-923 (txtExpMod_TextChanged event handler), Lines 793-806 (validation logic), Lines 794-795 (Missing error), Lines 798-799 (Invalid error)

**External Dependencies:** NA
