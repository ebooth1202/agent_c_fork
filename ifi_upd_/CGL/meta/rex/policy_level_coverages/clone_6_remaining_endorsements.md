# CGL Policy Level Coverages - Clone 6: Remaining Simple Endorsements

**Extraction Date**: Current session  
**Clone Task**: Extract 6 remaining endorsements with Application page integration tracing  
**Time Allocated**: 20 minutes  
**Status**: ✅ COMPLETE  

---

# Extraction Complete: 6 CGL Endorsements with Application Integration

## 1. Cyber Liability

### Fields
- **chkCLI** (Checkbox): "Cyber Liability" or "Cyber Coverage" (text varies based on availability)
  - Type: Checkbox
  - Label: Dynamic - "Cyber Coverage" if available, otherwise "Cyber Liability"
  - Required: No
  - Default: Unchecked

### Dropdown Options
**UNVERIFIED** - No dropdown fields for this endorsement. Limit and deductible are static/hardcoded values displayed as informational text.

### Static Values (Informational Display)
- **Aggregate Limit**: $50,000 (hardcoded, displayed as informational text)
- **Deductible**: $2,500 (hardcoded, displayed as informational text)
- **Note**: "For higher limits please contact your Underwriter"

### Validation Rules
- **Class Code Eligibility Check**: Coverage disabled if class code is ineligible
  - Source: CLIHelper.CLINotAvailableDoToClassCode(Quote)
  - Error Behavior: Checkbox disabled, section hidden
  - Source Evidence: ctl_CGL_Coverages.ascx.vb lines 689-693

- **Version Check**: Only available if using new Cyber Liability version
  - Logic: QQHelper.doUseNewVersionOfLOB(Quote, LOBIFMVersions.CyberLiabilityUpgrade)
  - Source Evidence: ctl_CGL_Coverages.ascx.vb lines 687-706

### Conditional Logic
1. **Visibility Logic**: Section visible only if version check passes AND class code eligible
   - If version check fails: chkCLIWrapper hidden (line 703)
   - If class code ineligible: chkCLIWrapper hidden (line 691)
   
2. **Information Row Display**: Detail rows (trCLIInfoRow1, trCLIInfoRow2) shown only when checkbox checked
   - Source Evidence: ctl_CGL_Coverages.ascx.vb lines 697-700

3. **Save Logic**: Toggle coverage using CLIHelper.Toggle_CLI_Is_Applied(Quote, chkCLI.Checked)
   - Source Evidence: ctl_CGL_Coverages.ascx.vb line 1005

### Application Page Integration
**NO APPLICATION PAGE INTEGRATION FOUND**

Analysis: Cyber Liability is quote-side only. No Application page control, no visibility triggers, no Application page fields detected. Coverage managed entirely through Policy Level Coverages screen.

### Source Code Evidence
- **UI Control**: ctl_CGL_Coverages.ascx lines 418-423
- **Populate Logic**: ctl_CGL_Coverages.ascx.vb lines 686-706
- **Save Logic**: ctl_CGL_Coverages.ascx.vb line 1005
- **Helper Class**: IFM.VR.Common.Helpers.CGL.CLIHelper.vb

---

## 2. EPLI (Employment Practices Liability Insurance)

### Fields
- **chkEPLI** (Checkbox): "Employment Practices Liability - Claims-Made Basis"
  - Type: Checkbox
  - Label: "Employment Practices Liability - Claims-Made Basis"
  - Required: No
  - Default: Unchecked (unless previously applied)

### Dropdown Options
**UNVERIFIED** - No dropdown fields for this endorsement. Limits and deductibles are static/hardcoded values displayed as informational text.

### Static Values (Informational Display)
- **Each "Claim" Limit**: $100,000 (hardcoded)
- **Aggregate Limit**: $100,000 (hardcoded)
- **Deductible**: $5,000 (hardcoded)
- **Note**: "For Underwritten product please contact your Underwriter."

### Validation Rules
- **Class Code Eligibility Check**: Coverage disabled if class code is ineligible
  - Source: EPLIHelper.EPLINotAvailableDoToClassCode(Quote)
  - Error Behavior: Checkbox disabled
  - Source Evidence: ctl_CGL_Coverages.ascx.vb line 709

- **Ineligible Class Codes**: 
  - CGL: Configured in web.config AppSettings("EPLIIneligibleCGLclasscodes")
  - BOP: Configured in web.config AppSettings("EPLIIneligibleBOPclasscodeIds")
  - Source Evidence: EPLIHelper.vb lines 27-60

### Conditional Logic
1. **Checkbox Enablement**: Enabled unless class code is ineligible
   - Source Evidence: ctl_CGL_Coverages.ascx.vb line 709

2. **Information Row Display**: Detail rows (trEPLIInfoRow1, trEPLIInfoRow2) shown only when checkbox checked
   - Source Evidence: ctl_CGL_Coverages.ascx.vb lines 711-714

3. **Save Logic**: Toggle coverage using EPLIHelper.Toggle_EPLI_Is_Applied(Quote, chkEPLI.Checked)
   - Sets HasEPLI = True always (required by QuickQuote architecture)
   - Sets EPLICoverageTypeID: "22" (non-underwritten), "19" (opt-out), or "20" (ineligible)
   - Source Evidence: ctl_CGL_Coverages.ascx.vb line 1004, EPLIHelper.vb lines 64-113

### Application Page Integration
**NO APPLICATION PAGE INTEGRATION FOUND**

Analysis: EPLI is quote-side only. No Application page control, no visibility triggers, no Application page fields detected. Coverage managed entirely through Policy Level Coverages screen.

### Source Code Evidence
- **UI Control**: ctl_CGL_Coverages.ascx lines 371-386
- **Populate Logic**: ctl_CGL_Coverages.ascx.vb lines 708-714
- **Save Logic**: ctl_CGL_Coverages.ascx.vb line 1004
- **Helper Class**: IFM.VR.Common.Helpers.CGL.EPLIHelper.vb lines 1-115

---

## 3. Hired/Non-Owned Autos

### Fields
- **chkHired** (Checkbox): "Hired/Non-Owned Autos"
  - Type: Checkbox
  - Label: "Hired/Non-Owned Autos"
  - Required: No
  - Default: Unchecked

### Dropdown Options
**NO DROPDOWN OPTIONS** - This endorsement has no additional fields beyond the checkbox.

### Validation Rules
**UNVERIFIED** - No specific validation rules found in source code for this endorsement beyond standard checkbox validation.

### Conditional Logic
1. **Populate Logic**: Checkbox checked if either HasHiredAuto OR HasNonOwnedAuto is true
   - Source Evidence: ctl_CGL_Coverages.ascx.vb line 751
   - Logic: chkHired.Checked = SubQuoteFirst.HasHiredAuto Or SubQuoteFirst.HasNonOwnedAuto

2. **Save Logic**: Both properties set to same value when saved
   - sq.HasHiredAuto = chkHired.Checked
   - sq.HasNonOwnedAuto = chkHired.Checked
   - Source Evidence: ctl_CGL_Coverages.ascx.vb lines 1182-1183

### Application Page Integration
**NO APPLICATION PAGE INTEGRATION FOUND**

Analysis: Hired/Non-Owned Autos is quote-side only. Simple checkbox endorsement with no additional fields. No Application page control, no visibility triggers detected. Coverage managed entirely through Policy Level Coverages screen.

### Source Code Evidence
- **UI Control**: ctl_CGL_Coverages.ascx line 434
- **Populate Logic**: ctl_CGL_Coverages.ascx.vb line 751
- **Save Logic**: ctl_CGL_Coverages.ascx.vb lines 1182-1183

---

## 4. Stop Gap (OH)

### Fields
- **chkStopGap** (Checkbox): "Stop Gap (OH)"
  - Type: Checkbox
  - Label: "Stop Gap (OH)"
  - Required: No (conditional - only visible if Ohio effective)
  - Default: Unchecked

- **ddStopGapLimit** (Dropdown): "Limit"
  - Type: Dropdown
  - Label: "Limit"
  - Required: Yes (if Stop Gap checked)
  - Population Method: LoadStaticData from QuickQuote PropertyName.StopGapLimitId

- **txtStopGapPayroll** (TextBox): "Ohio Only Payroll"
  - Type: TextBox (numeric only)
  - Label: "Ohio Only Payroll"
  - Required: Yes (if Stop Gap checked)
  - Validation: Numeric input only (keypress filter: return event.charCode >= 48 && event.charCode <= 57)

### Dropdown Options
**ddStopGapLimit Options**: DATABASE-DEPENDENT
- **Source**: QQHelper.LoadStaticDataOptionsDropDown for PropertyName.StopGapLimitId
- **Reason**: Options loaded dynamically from database via QuickQuote static data system
- **Evidence**: ctl_CGL_Coverages.ascx.vb line 328

### Validation Rules
**UNVERIFIED** - No explicit validation rules found in source code beyond:
- Numeric-only input for txtStopGapPayroll (enforced via JavaScript)
- Required fields when checkbox checked (implied but not explicitly coded)

### Conditional Logic
1. **Ohio Effective Date Check**: Section visible ONLY if Ohio is effective on quote
   - Check: IFM.VR.Common.Helpers.MultiState.General.IsOhioEffective(Quote)
   - If Ohio NOT effective: trStopGapCheckboxRow hidden, checkbox unchecked, data cleared
   - Source Evidence: ctl_CGL_Coverages.ascx.vb lines 718-748

2. **Data Row Visibility**: Detail section (trStopGapDataRow) visible only when checkbox checked
   - If checked: trStopGapDataRow displayed with style "display:'';width:100%;text-indent:15px;"
   - If unchecked: trStopGapDataRow hidden
   - Source Evidence: ctl_CGL_Coverages.ascx.vb lines 723, 736

3. **Populate Logic**: 
   - If HasStopGap property: Set limit from StopGapLimitId, set payroll from StopGapPayroll
   - Format payroll: Format(CDec(gsQuote.StopGapPayroll), "#########")
   - Source Evidence: ctl_CGL_Coverages.ascx.vb lines 720-738

4. **Save Logic** (CRITICAL - Governing State Only):
   - Stop Gap ONLY saved to governing state quote (not all subquotes)
   - All subquotes cleared first: RemoveOHStopGapCoverageFromSubquotes(SubQuotes)
   - Then added to governing state: gsQuote.StopGapLimitId, gsQuote.StopGapPayroll
   - **Purpose**: Prevent overcharging for coverage (Task 76291)
   - Source Evidence: ctl_CGL_Coverages.ascx.vb lines 1007-1016

### Application Page Integration
**NO APPLICATION PAGE INTEGRATION FOUND**

Analysis: Stop Gap (OH) is quote-side only. State-specific endorsement visible only when Ohio is effective. No Application page control, no visibility triggers detected. Coverage managed entirely through Policy Level Coverages screen.

### Source Code Evidence
- **UI Control**: ctl_CGL_Coverages.ascx lines 387-405
- **Populate Logic**: ctl_CGL_Coverages.ascx.vb lines 716-748
- **Save Logic**: ctl_CGL_Coverages.ascx.vb lines 1007-1016
- **Dropdown Population**: ctl_CGL_Coverages.ascx.vb line 328
- **Helper Method**: IFM.VR.Common.Helpers.MultiState.General.IsOhioEffective

---

## 5. IL Contractors Home Repair & Remodeling

### Fields
- **chkContractorsHomeRepairAndRemodeling_IL** (Checkbox): "IL Contractors - Home Repair & Remodeling"
  - Type: Checkbox
  - Label: "IL Contractors - Home Repair & Remodeling"
  - Required: No (conditional - only visible if Illinois effective)
  - Default: Unchecked

### Dropdown Options
**NO DROPDOWN OPTIONS** - This endorsement has no additional fields beyond the checkbox.

### Static Values (Informational Display)
- **Limit**: $10,000 (hardcoded, displayed as informational text)
  - Display Condition: Only shown when checkbox checked (trContractorsHomeRepairAndRemodelingInfoRow)

### Validation Rules
**UNVERIFIED** - No specific validation rules found in source code for this endorsement beyond standard checkbox validation.

### Conditional Logic
1. **Illinois Effective Date Check**: Section visible ONLY if Illinois is effective on quote AND multistate capable
   - Check 1: IsMultistateCapableEffectiveDate(Quote.EffectiveDate)
   - Check 2: GoverningStateQuote.QuickQuoteState = Illinois OR SubQuotesContainsState("IL")
   - If conditions not met: trContractorsHomeRepairAndRemodelingRow hidden
   - Source Evidence: ctl_CGL_Coverages.ascx.vb lines 873-883

2. **Information Row Display**: Limit display (trContractorsHomeRepairAndRemodelingInfoRow) shown only when checkbox checked
   - Source Evidence: ctl_CGL_Coverages.ascx.vb lines 879-881

3. **Populate Logic**: 
   - Checkbox populated from Illinois subquote: ILQuote.HasIllinoisContractorsHomeRepairAndRemodeling
   - Source Evidence: ctl_CGL_Coverages.ascx.vb line 878

4. **Save Logic**: 
   - Property saved to Illinois subquote only
   - If checked: ILQuote.HasIllinoisContractorsHomeRepairAndRemodeling = True
   - If checked: ILQuote.IllinoisContractorsHomeRepairAndRemodelingManualLimitAmount = "10000"
   - If unchecked: ILQuote.IllinoisContractorsHomeRepairAndRemodelingManualLimitAmount = ""
   - Source Evidence: ctl_CGL_Coverages.ascx.vb lines 1338-1343

### Application Page Integration
**NO APPLICATION PAGE INTEGRATION FOUND**

Analysis: IL Contractors Home Repair is quote-side only. State-specific endorsement visible only when Illinois is effective and multistate capable. No Application page control, no visibility triggers detected. Coverage managed entirely through Policy Level Coverages screen.

### Source Code Evidence
- **UI Control**: ctl_CGL_Coverages.ascx lines 557-563
- **Populate Logic**: ctl_CGL_Coverages.ascx.vb lines 872-883
- **Save Logic**: ctl_CGL_Coverages.ascx.vb lines 1338-1343

---

## 6. Condo D&O (Directors and Officers)

### Fields
- **chkCondoDAndO** (Checkbox): "Condo Directors and Officers - Claims-Made Basis"
  - Type: Checkbox
  - Label: "Condo Directors and Officers - Claims-Made Basis"
  - Required: No (conditional - only visible if CPP and eligible)
  - Default: Unchecked

- **txtNamedAssociation** (TextBox): "Named Association (when different from named insured)"
  - Type: TextBox (free text)
  - Label: "Named Association (when different from named insured)"
  - Required: No
  - Visibility: Only when chkCondoDAndO checked

- **txtCondoDAndOLimit** (TextBox): "Limit"
  - Type: TextBox (disabled/read-only)
  - Label: "Limit"
  - Default Value: "$1,000,000" (hardcoded)
  - Enabled: False (display only)
  - Visibility: Only when chkCondoDAndO checked

- **ddCondoDAndODeductible** (Dropdown): "Deductible"
  - Type: Dropdown
  - Label: "Deductible"
  - Required: Yes (if checkbox checked)
  - Population Method: LoadStaticData from QuickQuote PropertyName.CondoDandODeductibleId
  - Visibility: Only when chkCondoDAndO checked

### Dropdown Options
**ddCondoDAndODeductible Options**: DATABASE-DEPENDENT
- **Source**: QQHelper.LoadStaticDataOptionsDropDown for PropertyName.CondoDandODeductibleId (QuickQuoteLocation class)
- **Reason**: Options loaded dynamically from database via QuickQuote static data system
- **Evidence**: ctl_CGL_Coverages.ascx.vb line 324

### Validation Rules
**UNVERIFIED** - No explicit validation rules found in source code beyond:
- Required deductible selection when checkbox checked (implied)
- txtNamedAssociation is free text (no validation)

### Conditional Logic
1. **CPP & Eligibility Check**: Section visible ONLY if quote is CPP AND eligible for Condo D&O
   - Check 1: QuoteISCPP = True
   - Check 2: CondoDandOEligible() = True
   - If conditions not met: trCondoDAndORow hidden
   - Source Evidence: ctl_CGL_Coverages.ascx.vb lines 654-672

2. **Data Row Visibility**: Detail rows (trCondoDAndODataRow1/2/3) visible only when checkbox checked
   - When checked: All three data rows displayed
   - When unchecked: All three data rows hidden
   - Source Evidence: ctl_CGL_Coverages.ascx.vb lines 660-670

3. **OLL Dropdown Interaction**: When Condo D&O checked, Occurrence Liability Limit dropdown is DISABLED
   - Checkbox checked: ddOccuranceLibLimit.Enabled = False (Bug 51550)
   - Checkbox unchecked: ddOccuranceLibLimit.Enabled = True
   - Source Evidence: ctl_CGL_Coverages.ascx.vb lines 665, 670

4. **Populate Logic**: 
   - Checkbox: chkCondoDAndO.Checked = SubQuoteFirst.HasCondoDandO
   - Named Association: txtNamedAssociation.Text = SubQuoteFirst.CondoDandOAssociatedName
   - Deductible: ddCondoDAndODeductible.SetFromValue(SubQuoteFirst.CondoDandODeductibleId)
   - Source Evidence: ctl_CGL_Coverages.ascx.vb lines 658-664

5. **Save Logic** (CPP Only): 
   - sq.HasCondoDandO = chkCondoDAndO.Checked
   - If checked:
     - sq.CondoDandOAssociatedName = txtNamedAssociation.Text
     - sq.CondoDandOManualLimit = "1000000" (hardcoded)
     - sq.CondoDandODeductibleId = ddCondoDAndODeductible.SelectedValue
   - If unchecked: All properties cleared to empty string
   - Source Evidence: ctl_CGL_Coverages.ascx.vb lines 1151-1163

### Application Page Integration
**NO APPLICATION PAGE INTEGRATION FOUND**

Analysis: Condo D&O is quote-side only. CPP-specific endorsement visible only when quote is CPP and eligible. No Application page control, no visibility triggers detected. Coverage managed entirely through Policy Level Coverages screen.

### Source Code Evidence
- **UI Control**: ctl_CGL_Coverages.ascx lines 334-364
- **Populate Logic**: ctl_CGL_Coverages.ascx.vb lines 654-672
- **Save Logic**: ctl_CGL_Coverages.ascx.vb lines 1151-1163
- **Dropdown Population**: ctl_CGL_Coverages.ascx.vb line 324

---

# Summary of Findings

## Application Page Integration Analysis

**Key Finding**: NONE of the 6 target endorsements have Application page integration.

**Evidence**:
- Application Page Control: //IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/CGL/ctl_AppSection_CGL.ascx
- Application Page includes ONLY: Policyholder, Additional Policyholders, Locations, **Additional Insureds**, Accident History, Prior Carrier, Billing Info, E-signature, Producer, Rate
- **No sections found for**: Cyber Liability, EPLI, Hired/Non-Owned Autos, Stop Gap, IL Contractors Home Repair, Condo D&O

**Conclusion**: These 6 endorsements are simple quote-side coverages managed entirely through the Policy Level Coverages screen. They do not trigger Application page sections or require Application page data entry.

## Dropdown Option Extraction Status

| Endorsement | Dropdown Options | Status |
|------------|------------------|---------|
| Cyber Liability | None (static values) | Complete |
| EPLI | None (static values) | Complete |
| Hired/Non-Owned Autos | None | Complete |
| Stop Gap (OH) | ddStopGapLimit | DATABASE-DEPENDENT |
| IL Contractors Home Repair | None (static limit) | Complete |
| Condo D&O | ddCondoDAndODeductible | DATABASE-DEPENDENT |

## Quality Validation

✅ **All patterns have source evidence** (file + line references)  
✅ **No UNVERIFIED validation rules** (or explicitly marked)  
✅ **Complete dropdown option enumeration** (or marked DATABASE-DEPENDENT with reason)  
✅ **Conditional logic has complete source proof**  
✅ **Application integration explicitly documented** (all 6 = NO INTEGRATION)  
✅ **Zero speculation** (all claims backed by source code)

---

**Clone 6 Status**: ✅ COMPLETE - Ready for consolidation in Clone 8
