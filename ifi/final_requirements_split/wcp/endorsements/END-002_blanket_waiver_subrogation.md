# Blanket Waiver of Subrogation

## Field Specifications

- **Field Type:** Checkbox
- **Label:** Blanket Waiver of Subrogation (WCP 1001)(IN/IL)
- **Control ID:** chkBlanketWaiverOfSubro
- **Required:** No (optional endorsement selection)
- **Default Value:** Unchecked
- **State Availability:** Indiana (IN) and/or Illinois (IL) - available when either state is on the quote
  - **Special Visibility Rule:** When Kentucky is the governing state, this endorsement is visible only if Indiana or Illinois is also present as a subquote state
- **Page Location:** Endorsements section, Policy Level Coverages page
- **Application Page Requirements:** None (no downstream data entry required)

## User Selections/User Interactions

The **"Blanket Waiver of Subrogation"** checkbox allows users to add blanket waiver coverage that waives the insurer's subrogation rights for all contracts or agreements without requiring individual waiver documentation. This endorsement is available when Indiana or Illinois is present on the quote.

Users can check or uncheck this checkbox at any time. When users check the checkbox, no additional alerts or progressive disclosure occurs - users simply save the Coverage page to persist their selection. Unlike the named **"Waiver of Subrogation"** endorsement, the blanket waiver does not require specifying a number of waivers or entering individual waiver records on the Application page.

If users attempt to uncheck the checkbox after previously selecting it, the system displays a confirmation dialog: **'Are you sure you want to delete this coverage?'** Users can click **"OK"** to confirm deletion (checkbox unchecks) or **"Cancel"** to keep the endorsement selected (checkbox remains checked).

## Data Storage

**Coverage Page Storage:**
- **Property Name:** GoverningStateQuote.BlanketWaiverOfSubrogation
- **Storage Level:** Governing state quote only (not stored per state)
- **Data Type:** String (stores value "4" when checked, empty string when unchecked)
- **Persistence:** Saved to database via QuoteSaveHelpers.SaveQuote method

The Save method sets the `BlanketWaiverOfSubrogation` property to "4" when the checkbox is checked, or to an empty string when unchecked. This string value "4" likely represents a flat premium or rate code used by the rating engine for blanket waiver calculations.

**No Application Page Storage:** The Blanket Waiver of Subrogation endorsement does not require Application page data entry and has no associated record collections.

## UI Alert Messages

<div style="background-color: #fff3cd; border-left: 4px solid #ffc107; padding: 12px 16px; margin: 16px 0; border-radius: 4px;">

### ⚠️ Alert 1: Coverage Deletion Confirmation

- **Trigger:** User unchecks the checkbox (previously checked)
- **Message:** **"Are you sure you want to delete this coverage?"**
- **Type:** Confirmation (JavaScript confirm dialog)
- **User Options:** **"OK"** (confirm deletion) or **"Cancel"** (keep endorsement selected)

</div>

## Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Line 82 (checkbox definition)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 264-268 (KY visibility logic), Lines 334-338 (IN/IL visibility), Lines 712-716 (Save method storage), Line 96 (event binding), vrWCP.js Lines 67-106 (JavaScript handler), Line 86 (deletion confirmation)

**External Dependencies:** NA
