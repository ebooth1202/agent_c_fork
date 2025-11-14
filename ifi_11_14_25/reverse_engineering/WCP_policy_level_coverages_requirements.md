# WCP Policy Level Coverages - Requirements Documentation

**Document Version:** 1.0  
**Analysis Date:** November 13, 2025  
**Line of Business:** Workers' Compensation (WCP)  
**Scope:** Policy Level Coverages Only  

---

## SCOPE LIMITATION

This document covers **Policy Level Coverages ONLY** for the Workers' Compensation (WCP) line of business. This includes:
- General information fields (Employer's Liability, Experience Modification, Experience Mod Eff. Date)
- Policy-level endorsement coverages (checkboxes with optional progressive disclosure fields)
- Application page requirements for endorsements requiring downstream data entry
- Integrated components shared by multiple endorsements

**Out of Scope:**
- Location and classification management
- Class code definitions and payroll entry
- Quote workflow and kill questions
- Rating logic and premium calculations
- Policy state transitions

---

## 1.0 GENERAL INFORMATION FIELDS

### 1.1 Employer's Liability

**Field Specifications:**
- **Control Type:** DropDownList (ddlEmployersLiability)
- **Required Status:** Required (asterisk in UI label)
- **Default Value:** "500/500/500" (Value ID: 313)

**Complete Option Set:**
| Display Text | Value ID | Notes |
|--------------|----------|-------|
| 100/500/100 | 311 | Auto-upgrades to 500/500/500 if selected (legacy) |
| 500/500/500 | 313 | Default, minimum for umbrella quotes |
| 500/1,000/500 | 312 | |
| 1,000/1,000/1,000 | 314 | |
| 2,000/2,000/2,000 | 315 | ignoreForLists="Yes" |
| 3,000/3,000/3,000 | 316 | ignoreForLists="Yes" |
| 4,000/4,000/4,000 | 317 | ignoreForLists="Yes" |
| 5,000/5,000/5,000 | 318 | ignoreForLists="Yes" |
| 6,000/6,000/6,000 | 319 | ignoreForLists="Yes" |
| 7,000/7,000/7,000 | 320 | ignoreForLists="Yes" |
| 8,000/8,000/8,000 | 321 | ignoreForLists="Yes" |
| 9,000/9,000/9,000 | 322 | ignoreForLists="Yes" |
| 10,000/10,000/10,000 | 323 | ignoreForLists="Yes" |

**UI Alert Messages:**
- **"Missing Employers Liability"** - Shown when dropdown not selected
- **"The Employers Liability limit defaulted to 500/500/500, which is the minimum limit required to quote an umbrella."** - Alert shown when legacy value 100/500/100 (ID 311) auto-upgraded to 500/500/500 (ID 313) due to policy holder restart requirement

**User Selections/User Interactions:**
User selects from dropdown of employer's liability limit options formatted as BodyInjury/PropertyDamage/BodyInjury (e.g., "500/500/500"). Default selection is "500/500/500". UI displays informational text: "We require minimum limits of 500/500/500 when quoting an umbrella." Client-side JavaScript function Wcp.EmployersLiabilityLimitsChanged() fires on dropdown change.

**Source Code Details:**
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (lines 16-26)
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx.vb (lines 158-177 LoadStaticData method, lines 178-191 ResetEmpLiabilityCheck method, lines 555-557 ValidateControl method)
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/DiamondStaticData.xml (lines 12111-12165)

---

### 1.2 Experience Modification

**Field Specifications:**
- **Control Type:** TextBox (txtExpMod)
- **Required Status:** Required (asterisk in UI label)
- **Default Value:** "1" (if blank or "0")
- **Input Validation:** Numeric only, must be > 0
- **AutoPostBack:** True (triggers txtExpMod_TextChanged event)

**Complete Option Set:**
N/A - Free-form numeric input

**UI Alert Messages:**
- **"Missing Experience Modification"** - Required field validation
- **"Invalid Experience Modification"** - Must be numeric and greater than 0

**User Selections/User Interactions:**
User enters numeric value representing experience modification factor. Default is "1" (no modification). When value is exactly 1, the Experience Mod Eff. Date field becomes disabled and loses required status (label changes to remove asterisk). When value is greater than 1, Experience Mod Eff. Date becomes enabled and required. AutoPostBack triggers re-evaluation of dependent field enablement. Client-side JavaScript function Wcp.ExperienceModificationValueChanged() fires on keyup.

**Source Code Details:**
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (lines 27-32)
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx.vb (lines 296-305 Populate method, lines 558-567 ValidateControl method, lines 648-659 txtExpMod_TextChanged event handler)

---

### 1.3 Experience Mod.Eff. Date

**Field Specifications:**
- **Control Type:** BasicDatePicker (bdpExpModEffDate)
- **Required Status:** CONDITIONAL - Required only when Experience Modification > 1
- **Label Text:** "*Experience Mod.Eff. Date" when required, "Experience Mod.Eff. Date" when not required
- **Default Value:** Today's date if blank
- **Enabled Status:** Disabled when Experience Modification = 1, Enabled otherwise

**Complete Option Set:**
N/A - Date picker control

**UI Alert Messages:**
- **"Missing Experience Mod. Eff. Date"** - Required field validation (only when Experience Modification > 1)

**User Selections/User Interactions:**
User selects date using date picker control (calendar popup on textbox focus). Field is conditionally required based on Experience Modification value. When Experience Modification equals 1 (no modification), this field is disabled and not required (asterisk removed from label). When Experience Modification is greater than 1, this field becomes enabled and required (asterisk added to label). Date format is MM/dd/yyyy. Business logic: When Experience Modification is 0 or 1, any previously entered date is cleared during save operation.

**Source Code Details:**
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (lines 33-39)
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx.vb (lines 306-319 Populate method - enablement logic, lines 420-426 and 443-449 Save method - date clearing logic, lines 561-567 ValidateControl method, lines 648-659 txtExpMod_TextChanged method - label and enablement changes)

---

## 2.0 ENDORSEMENT COVERAGES

### 2.1 Inclusion of Sole Proprietors, Partners, and LLC Members

**Field Specifications:**
- **Control Type:** Checkbox (chkInclusionOfSoleProp)
- **Form Code:** WC 00 03 10
- **State Availability:** IN/IL (pre-KY effective date), IN/IL/KY (post-KY effective date)
- **Progressive Field:** No - Standalone checkbox
- **Label Variability:** Label text changes based on Kentucky WCP effective date

**Conditional Visibility:**
Always visible. Label changes:
- Pre-KY effective date: "Inclusion of Sole Proprietors, Partners, and LLC Members (WC 00 03 10)(IN/IL)"
- Post-KY effective date: "Inclusion of Sole Proprietors, Partners, and LLC Members (WC 00 03 10)(IN/IL/KY)"

**User Selections/User Interactions:**
User checks or unchecks checkbox to include/exclude sole proprietors, partners, and LLC members from workers compensation coverage. Client-side JavaScript function Wcp.CoverageCheckboxChanged('INCLSOLE', ...) fires on change. No progressive disclosure - standalone endorsement.

**UI Alert Messages:**
No specific validation alerts for checkbox itself.

**Application Page Requirements:**
When checked, requires Named Individual application data entry. Application page ctl_WCP_NamedIndividual collects:
- **Name** (TextBox) - Required - **"Missing Name"** if blank
- **Type** (DropDownList) - Required - **"Missing Type"** if not selected
  - Type Options: Partner (Value 6), Sole Proprietor (Value 7), Other (Value 8)
  - Default Type: Sole Proprietor (Value 7)
- Informational message: "Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter."

**Source Code Details:**
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (lines 107-114)
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx.vb (lines 239-245 label change logic, lines 352-354 Populate method, lines 415 Save method)
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx (lines 19-47)
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx.vb (lines 189-191 LoadStaticData method, lines 381-393 ValidateControl method)
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/DiamondStaticData.xml (lines 3730-3744 PositionTitleTypeId options for WCP LOB)

---

### 2.2 Blanket Waiver of Subrogation

**Field Specifications:**
- **Control Type:** Checkbox (chkBlanketWaiverOfSubro)
- **Form Code:** WCP 1001
- **State Availability:** IN/IL only
- **Progressive Field:** No - Standalone checkbox
- **Row ID:** trBlanketWaiverOfSubroRow

**Conditional Visibility:**
- Visible when IN or IL states are on the quote
- Hidden when KY is governing state and neither IN nor IL subquotes exist

**User Selections/User Interactions:**
User checks or unchecks checkbox to add/remove blanket waiver of subrogation endorsement. Client-side JavaScript function Wcp.CoverageCheckboxChanged('BLNKTW', ...) fires on change. No progressive disclosure - standalone endorsement.

**UI Alert Messages:**
No specific validation alerts for checkbox itself.

**Application Page Requirements:**
No application page requirements - checkbox only endorsement.

**Source Code Details:**
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (lines 115-122)
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx.vb (lines 235-237 and 248-254 visibility logic, lines 355-360 Populate method, lines 418-422 Save method)

---

### 2.3 Waiver of Subrogation

**Field Specifications:**
- **Control Type:** Checkbox (chkWaiverofSubro)
- **Form Code:** WC 00 03 13
- **State Availability:** IN/IL only
- **Progressive Field:** YES - Reveals Number of Waivers field when checked
- **Row ID:** trWaiverOfSubroRow

**Conditional Visibility:**
- Visible when IN or IL states are on the quote
- Hidden when KY is governing state and neither IN nor IL subquotes exist

**User Selections/User Interactions:**
User checks or unchecks checkbox to add/remove waiver of subrogation endorsement. When checked, reveals "Number of Waivers" text field for user to specify count. When unchecked, hides "Number of Waivers" field. Client-side JavaScript function Wcp.CoverageCheckboxChanged('WAIVERSUBRO', checkbox_id, number_of_waivers_row_id, ...) fires on change to control progressive disclosure visibility.

**UI Alert Messages:**
No specific validation alerts for checkbox itself (see Number of Waivers field for related alerts).

**Application Page Requirements:**
When checked, requires Named Individual application data entry for each waiver. Application page ctl_WCP_NamedIndividual collects:
- **Name** (TextBox) - Required - **"Missing Name"** if blank
- No Type dropdown for Waiver of Subrogation (Type row hidden)

**Source Code Details:**
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (lines 123-130)
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx.vb (lines 248-254 visibility logic, lines 361-368 Populate method, lines 424-435 Save method, lines 497-505 CheckWaiverOfSubro method controls progressive disclosure)

---

### 2.3.01 Number of Waivers

**Field Specifications:**
- **Control Type:** TextBox (txtNumberOfWaivers)
- **Required Status:** CONDITIONAL - Required only when Waiver of Subrogation checkbox is checked
- **Parent Control:** Waiver of Subrogation (2.3)
- **Row ID:** trNumberOfWaiversRow
- **Input Validation:** Numeric only (client-side), must be > 0

**Conditional Visibility:**
- Hidden by default (style="display:none")
- Revealed when Waiver of Subrogation checkbox checked
- Hidden again when Waiver of Subrogation checkbox unchecked

**User Selections/User Interactions:**
User enters numeric value representing the count of waivers needed. Field only appears when parent "Waiver of Subrogation" checkbox is checked. Client-side validation restricts input to numeric characters only (event.charCode >= 48 && event.charCode <= 57). Progressive disclosure controlled by parent checkbox via CheckWaiverOfSubro() method and client-side Wcp.CoverageCheckboxChanged() function.

**UI Alert Messages:**
- **"Missing Number of Waivers"** - Required when Waiver of Subrogation checked
- **"Invalid Number of Waivers"** - Must be numeric and greater than 0

**Application Page Requirements:**
Same as parent Waiver of Subrogation (2.3) - Named Individual application page collects Name for each waiver.

**Source Code Details:**
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (lines 131-140)
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx.vb (lines 365-368 Populate method, lines 428-435 Save method, lines 568-577 ValidateControl method, lines 497-505 CheckWaiverOfSubro visibility control)

---

### 2.4 Exclusion of Amish Workers

**Field Specifications:**
- **Control Type:** Checkbox (chkExclusionOfAmishWorkers)
- **Form Code:** WC 00 03 08
- **State Availability:** IN only
- **Progressive Field:** No - Standalone checkbox
- **Row ID:** trExclusionOfAmishWorkers_row
- **Default Visibility:** style="display:none"

**Conditional Visibility:**
- Hidden by default
- Shown only when Indiana (IN) state is on the quote

**User Selections/User Interactions:**
User checks or unchecks checkbox to exclude Amish workers from workers compensation coverage. Only available for Indiana quotes. Client-side JavaScript function Wcp.CoverageCheckboxChanged('AMISH', ...) fires on change. No progressive disclosure - standalone endorsement.

**UI Alert Messages:**
No specific validation alerts for checkbox itself.

**Application Page Requirements:**
When checked, requires Named Individual application data entry. Application page ctl_WCP_NamedIndividual collects:
- **Name** (TextBox) - Required - **"Missing Name"** if blank
- No Type dropdown for Exclusion of Amish Workers (Type row hidden)

**Source Code Details:**
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (lines 141-149)
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx.vb (lines 390-398 visibility and populate logic, lines 453-457 Save method)

---

### 2.5 Exclusion of Executive Officer

**Field Specifications:**
- **Control Type:** Checkbox (chkExclusionOfExecutiveOfficer)
- **Form Code:** WC 00 03 08
- **State Availability:** IN/KY (post-KY effective date) or IN only (pre-KY effective date)
- **Progressive Field:** No - Standalone checkbox (but triggers informational guidance visibility)
- **Row ID:** trExclusionOfExecutiveOfficer_row
- **Default Visibility:** style="display:none"
- **Label Variability:** Label text changes based on Kentucky WCP effective date

**Conditional Visibility:**
- Hidden by default
- Shown when Indiana (IN) or Kentucky (KY) state is on the quote
- Label changes:
  - Pre-KY effective date: "Exclusion of Executive Officer (WC 00 03 08)(IN)"
  - Post-KY effective date: "Exclusion of Executive Officer (WC 00 03 08)(IN/KY)"

**User Selections/User Interactions:**
User checks or unchecks checkbox to exclude executive officers from workers compensation coverage. When checked and Indiana is on the quote, displays informational guidance row (trInfo1) about required Indiana form 36097. Client-side JavaScript function Wcp.CoverageCheckboxChanged('EXCLEXEC', ...) fires on change, with info row parameter passed only when IN state on quote.

**UI Alert Messages:**
No specific validation alerts for checkbox itself.

**Informational Guidance:**
When checkbox checked AND Indiana state on quote, displays: "The State of Indiana requires that you complete and submit form 36097 (Notice For Workers Compensation And Occupational Diseases Coverage) when excluding officers from workers compensation coverage. For your convenience this form can be found [link]. Please mail the form to the WC board as instructed, also submit a copy to your underwriter."

**Application Page Requirements:**
When checked, requires Named Individual application data entry. Application page ctl_WCP_NamedIndividual collects:
- **Name** (TextBox) - Required - **"Missing Name"** if blank
- No Type dropdown for Exclusion of Executive Officer (Type row hidden)

**Source Code Details:**
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (lines 150-158)
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx.vb (lines 240-245 label change logic, lines 150-159 info row visibility logic in AddScriptWhenRendered, lines 373-387 visibility and populate logic, lines 399-411 info row visibility logic in Populate, lines 437-451 Save method)

---

### 2.5.01 Indiana Form 36097 Informational Guidance

**Field Specifications:**
- **Control Type:** Informational text row
- **Row ID:** trInfo1
- **Parent Control:** Exclusion of Executive Officer (2.5)
- **Default Visibility:** style="display:none"

**Conditional Visibility:**
- Hidden by default
- Shown when: Exclusion of Executive Officer checkbox is checked AND Indiana state is on the quote
- Also shown for pre-multistate effective dates when checkbox checked
- Always hidden when Indiana not on quote, regardless of checkbox state

**Text Content:**
"The State of Indiana requires that you complete and submit form 36097 (Notice For Workers Compensation And Occupational Diseases Coverage) when excluding officers from workers compensation coverage. For your convenience this form can be found [here](config link: WCP_Help_WorkCompINStateForm). Please mail the form to the WC board as instructed, also submit a copy to your underwriter."

**Source Code Details:**
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (lines 159-165)
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx.vb (lines 399-411 visibility logic in Populate method)

---

### 2.6 Exclusion of Sole Proprietors, Partners, Officers, LLC Members & others (IL)

**Field Specifications:**
- **Control Type:** Checkbox (chkExclusionOfSoleProprietorsEtc_IL)
- **Form Code:** WC 12 03 07
- **State Availability:** IL only
- **Progressive Field:** No - Standalone checkbox
- **Row ID:** trExclusionOfSoleProprietorsEtc_IL_row
- **Default Visibility:** style="display:none"

**Conditional Visibility:**
- Hidden by default
- Shown only when Illinois (IL) state is on the quote AND effective date is multistate-capable

**User Selections/User Interactions:**
User checks or unchecks checkbox to exclude sole proprietors, partners, officers, LLC members and others from workers compensation coverage. Illinois-specific endorsement. Client-side JavaScript function Wcp.CoverageCheckboxChanged('EXCLSOLE_IL', ...) fires on change. No progressive disclosure - standalone endorsement.

**UI Alert Messages:**
No specific validation alerts for checkbox itself.

**Application Page Requirements:**
When checked, requires Named Individual application data entry. Application page ctl_WCP_NamedIndividual collects:
- **Name** (TextBox) - Required - **"Missing Name"** if blank
- No Type dropdown for Exclusion of Sole Proprietors IL (Type row hidden)

**Source Code Details:**
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (lines 166-173)
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx.vb (lines 146 client-side script attachment, lines 466-475 visibility and populate logic, lines 460-464 Save method)

---

### 2.7 Rejection of Coverage Endorsement

**Field Specifications:**
- **Control Type:** Checkbox (chkRejectionOfCoverageEndorsement)
- **Form Code:** WC 16 03 01
- **State Availability:** KY only
- **Progressive Field:** No - Standalone checkbox
- **Row ID:** trRejectionOfCoverageEndorsementRow
- **Default Visibility:** style="display:none"

**Conditional Visibility:**
- Hidden by default
- Shown only when Kentucky (KY) state is on the quote AND effective date is on or after Kentucky WCP effective date
- Also shown when KY is governing state

**User Selections/User Interactions:**
User checks or unchecks checkbox to add/remove Kentucky rejection of coverage endorsement. Kentucky-specific endorsement available only after KY WCP effective date. No client-side JavaScript function attached - checkbox only. No progressive disclosure - standalone endorsement.

**UI Alert Messages:**
No specific validation alerts for checkbox itself.

**Application Page Requirements:**
When checked, requires Named Individual application data entry. Application page ctl_WCP_NamedIndividual collects:
- **Name** (TextBox) - Required - **"Missing Name"** if blank
- No Type dropdown for Rejection of Coverage Endorsement (Type row hidden)

**Source Code Details:**
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (lines 174-181)
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx.vb (lines 230 and 257 visibility for KY gov state, lines 255 visibility for KY effective date check, lines 477-486 visibility and populate logic, lines 468-473 Save method)

---

## 3.0 INTEGRATED COMPONENTS

### 3.1 Named Individual Type Dropdown

**Component Purpose:**
Shared dropdown used by "Inclusion of Sole Proprietors..." endorsement application page to specify the type/title of the named individual being included.

**Field Specifications:**
- **Control Name:** ddlType
- **Used By:** Inclusion of Sole Proprietors, Partners, and LLC Members (2.1) application page only
- **Default Value:** "Sole Proprietor" (Value 7)
- **Sort Order:** Text Descending

**Complete Option Set:**
| Display Text | Value ID | LOB Filter | Notes |
|--------------|----------|------------|-------|
| Partner | 6 | WCP | |
| Sole Proprietor | 7 | WCP | Default |
| Other | 8 | WCP | |

**Usage Context:**
This dropdown appears on the ctl_WCP_NamedIndividual application page ONLY when the NIType is InclusionOfSoleProprietersEtc. For all other endorsement types (Waiver of Subrogation, Exclusion of Amish Workers, Exclusion of Executive Officer, Exclusion IL, Rejection KY), the Type row is hidden and not applicable.

**Validation:**
- **"Missing Type"** - Required when visible

**Source Code Details:**
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx (lines 28-34)
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx.vb (lines 189-191 LoadStaticData method, lines 200-203 SetControlType method controls visibility, lines 385-388 ValidateControl method)
//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/DiamondStaticData.xml (lines 3730-3744 PositionTitleTypeId options with lobs="WCP" filter)

---

## 4.0 EVIDENCE AUDIT TRAIL

### Analysis Methodology

**Primary Analysis Approach:**
Direct source code examination of WCP policy level coverage page (.ascx markup and .ascx.vb code-behind) combined with configuration file analysis (DiamondStaticData.xml) for dropdown options. UI Validation Discovery Guide methodology applied to systematically identify validation requirements, including conditional validations and LOB-specific overrides.

**Files Analyzed:**
1. ctl_WCP_Coverages.ascx - UI markup, field layout, default visibility
2. ctl_WCP_Coverages.ascx.vb - Validation logic, state-dependent visibility, progressive disclosure, save logic
3. ctl_WCP_NamedIndividual.ascx/.ascx.vb - Application page requirements for endorsements
4. ctl_WCP_Workplace.ascx - Workplace Safety application page (reviewed but not applicable to policy level coverages)
5. DiamondStaticData.xml - Complete dropdown option sets with value codes

**Validation Discovery Techniques Applied:**
- Systematic review of ValidateControl method for all validation rules and alert messages
- Analysis of Populate method for conditional field enablement and state-dependent visibility
- Review of Save method for data persistence and business rule enforcement
- Client-side script attachment analysis (AddScriptWhenRendered) for progressive disclosure patterns
- Configuration file extraction for complete option sets (no DATABASE-DEPENDENT flags used)
- State-specific logic examination (SubQuotesContainsState, IsMultistateCapableEffectiveDate)

### Cross-System Integration Verification Summary

**Multi-State Quote Support:**
WCP supports multi-state quotes across Indiana (IN), Illinois (IL), Ohio (OH), and Kentucky (KY). State-specific endorsements show/hide based on SubQuotesContainsState() logic. Kentucky WCP support was added with a specific effective date check (KentuckyWCPEffectiveDate configuration value). Some endorsements are stored on the GoverningStateQuote, others on state-specific subquotes.

**Application Module Integration:**
Seven endorsement checkboxes trigger downstream application data entry requirements via ctl_WCP_NamedIndividual control. The control uses NIType enumeration to determine which endorsement type is being edited. Type dropdown visibility is conditional based on endorsement type.

**Configuration File Dependencies:**
Employer's Liability dropdown options loaded from DiamondStaticData.xml. Named Individual Type options also loaded from DiamondStaticData.xml with LOB filter (lobs="WCP"). Some options marked with ignoreForLists="Yes" indicating higher limit tiers.

**Client-Side JavaScript Integration:**
Progressive disclosure for "Number of Waivers" field controlled by Wcp.CoverageCheckboxChanged() JavaScript function. Experience Modification field enablement controlled by Wcp.ExperienceModificationValueChanged() JavaScript function. Employer's Liability change detection via Wcp.EmployersLiabilityLimitsChanged() function.

### Source Evidence Locations

**Primary Coverage Page:**
- UI Markup: //IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx
- Code-Behind: //IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx.vb

**Application Pages:**
- Named Individual UI: //IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx
- Named Individual Code: //IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx.vb

**Configuration:**
- Static Data: //IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/DiamondStaticData.xml

### Analysis Completeness Status

**COMPLETE** - All policy level coverage fields and endorsements documented with:
- ✅ Field specifications including control type, required status, defaults
- ✅ Complete dropdown option sets with display text and value codes
- ✅ All validation rules with exact alert message text
- ✅ State-dependent visibility logic for all endorsements
- ✅ Progressive disclosure patterns identified and documented
- ✅ Application page requirements for all applicable endorsements
- ✅ Conditional validation logic (Experience Mod Eff Date, Number of Waivers)
- ✅ Source code line references for all statements

**Areas Not Included (Per Scope):**
- Location and Classification fields (separate from policy level coverages)
- Kill questions in workflow manager (separate validation analysis)
- Rating logic and premium calculations
- Workflow state transitions
- Class code definitions and payroll entry

---

**Document Prepared By:** Rita the Requirements Reverse Engineer  
**Analysis Completion Date:** November 13, 2025  
**Total Requirements Documented:** 3 general information fields, 7 endorsements (1 with progressive disclosure), 1 integrated component
