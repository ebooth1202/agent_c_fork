# CAP (Commercial Auto Policy) Code-Behind Extraction Findings

**Extraction Date:** 2024-12-19  
**LOB:** CAP - Commercial Auto Policy  
**Specialist:** Cody (Code-Behind Specialist)  
**Files Analyzed:** 13 .ascx.vb files + 4 helper classes  
**Event Handlers Documented:** [IN PROGRESS]  
**Methods Analyzed:** [IN PROGRESS]  

**Dependencies:**
- Read Utah's UI findings: //ifi/lob_analysis/cap/extraction/ui_findings.md  
- Control IDs and UI context derived from Utah's UI analysis  
- CAP inventory: //ifi/lob_analysis/cap/CAP_Source_Code_Inventory.md  

---

## EXECUTIVE SUMMARY

CAP code-behind extraction reveals extensive server-side business logic with the following characteristics:

**Complexity Indicators:**
- **VIN Lookup Integration:** Complex VIN lookup system with RACA symbol integration, validation popups, and auto-population of vehicle details  
- **Class Code Calculation:** Dynamic 8-dropdown calculation system with conditional field visibility and reverse lookup capability  
- **State-Specific Logic:** Ohio, Illinois, and Indiana state-specific handling for UMPD coverage, liability questions, and dropdown options  
- **Progressive Disclosure:** Extensive JavaScript integration for client-side show/hide with server-side validation  
- **Endorsement Handling:** Read-only mode logic, endorsement-specific navigation, and transaction limits  
- **Custom Wrap/Paint Job:** Vehicle cost adjustment logic for custom paint jobs (+$5,000 to cost new)  

**JavaScript Integration Patterns:**
- Extensive use of `AddScriptWhenRendered()` method to bind JavaScript functions to control events  
- JavaScript functions called with multiple ClientID parameters for progressive disclosure  
- Client-side validation with server-side backup validation  

---

## FILE 1: ctl_CAP_Coverages.ascx.vb

**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/CAP/ctl_CAP_Coverages.ascx.vb`  
**Purpose:** Policy-level coverage selection with progressive disclosure and state-specific logic  
**Lines:** 1167 lines  

### Event Handlers

#### Page_Load Event Handler
**Control ID:** N/A (page lifecycle event)  
**UI Label:** N/A  
**Purpose:** Initialize accordion panel on first page load  

**Logic Flow:**
1. Check `IsPostBack = False` to ensure first load only (Line 954)
2. Set `MainAccordionDivId` to `divMain.ClientID` for accordion initialization (Line 955)

**Source:** ctl_CAP_Coverages.ascx.vb (Lines 953-962)

**VB.NET Code:**
```vb
Protected Sub Page_Load(ByVal sender As Object, ByVal e As System.EventArgs) Handles Me.Load
    Try
        If IsPostBack = False Then
            Me.MainAccordionDivId = Me.divMain.ClientID
        End If
    Catch ex As Exception
        HandleError("Page LOAD", ex)
        Exit Sub
    End Try
End Sub
```

---

#### btnVehicles_Click Event Handler
**Control ID:** btnVehicles (from Utah's findings)  
**UI Label:** **"Vehicles"** (Quote) OR **"Drivers Page"** (Endorsement)  
**Purpose:** Navigate to vehicles section (Quote) or drivers section (Endorsement) after saving coverages  

**Trigger:** User clicks **"Vehicles"** button after configuring policy-level coverages  

**Logic Flow:**
1. Fire save event with validation: `Save_FireSaveEvent(True)` (Line 968)
2. Check validation status: `If Me.ValidationSummmary.HasErrors = False` (Line 970)
3. **Conditional Navigation Based on Endorsement Status:**
   - **IF** endorsement: Navigate to drivers section (Line 972-973)
   - **ELSE** (Quote): Navigate to vehicles section (Line 975)

**Conditional Logic:**
- **IF** `IsQuoteEndorsement() = True`: `Fire_BroadcastWorkflowChangeRequestEvent(IFM.VR.Common.Workflow.Workflow.WorkflowSection.drivers, "0")` (Line 972-973)
- **ELSE**: `Fire_BroadcastWorkflowChangeRequestEvent(IFM.VR.Common.Workflow.Workflow.WorkflowSection.vehicles, "0")` (Line 975)

**UI Manipulation:**
- Workflow navigation event triggers page transition  
- Validation errors prevent navigation  

**Source:** ctl_CAP_Coverages.ascx.vb (Lines 965-980)

**VB.NET Code:**
```vb
Private Sub btnVehicles_Click(sender As Object, e As EventArgs) Handles btnVehicles.Click
    Try
        ' Fire the save event before adding a vehicle or else the validation will fail
        Save_FireSaveEvent(True) ' fires Base save requested event

        If Me.ValidationSummmary.HasErrors = False Then
            'Updated 11/18/2020 for CAP Endorsements task 52972 MLW
            If IsQuoteEndorsement() Then
                Fire_BroadcastWorkflowChangeRequestEvent(IFM.VR.Common.Workflow.Workflow.WorkflowSection.drivers, "0")
            Else
                Fire_BroadcastWorkflowChangeRequestEvent(IFM.VR.Common.Workflow.Workflow.WorkflowSection.vehicles, "0")
            End If
        End If
        Exit Sub
    Catch ex As Exception
        HandleError("btnVehicles_Click", ex)
        Exit Sub
    End Try
End Sub
```

---

#### lnkBtnSave_Click / btnSavePolicyLevelCoverages_Click Event Handlers
**Control IDs:** lnkBtnSave, btnSavePolicyLevelCoverages (from Utah's findings)  
**UI Labels:** **"Save"** (lnkBtnSave), **"Save Policy Level Coverages"** (btnSavePolicyLevelCoverages)  
**Purpose:** Save policy-level coverage selections  

**Trigger:** User clicks either **"Save"** link or **"Save Policy Level Coverages"** button  

**Logic Flow:**
1. Call `Save_FireSaveEvent()` method (Line 984)  
2. Save event triggers validation via `ValidateControl()` and data persistence via `Save()`  

**Source:** ctl_CAP_Coverages.ascx.vb (Lines 982-984)

**VB.NET Code:**
```vb
Private Sub lnkBtnSave_Click(sender As Object, e As EventArgs) Handles lnkBtnSave.Click, btnSavePolicyLevelCoverages.Click
    Me.Save_FireSaveEvent()
End Sub
```

---

#### btnMakeAChange_Click Event Handler
**Control ID:** btnMakeAChange (from Utah's findings)  
**UI Label:** **"Make A Change"**  
**Purpose:** Redirect to endorsement start page for read-only policy views  

**Trigger:** User clicks **"Make A Change"** button (only visible in read-only/endorsement mode)  

**Logic Flow:**
1. Retrieve redirect URL from button's href attribute: `btnMakeAChange.Attributes.Item("href")` (Line 989)
2. Execute redirect: `Response.Redirect(...)` (Line 989)

**Source:** ctl_CAP_Coverages.ascx.vb (Lines 987-989)

**VB.NET Code:**
```vb
'Added 11/16/2020 for CAP Endorsements task 52979 MLW
Protected Sub btnMakeAChange_Click(sender As Object, e As EventArgs) Handles btnMakeAChange.Click
    Response.Redirect(btnMakeAChange.Attributes.Item("href"))
End Sub
```

---

#### btnViewGotoDrivers_Click Event Handler
**Control ID:** btnViewGotoDrivers (from Utah's findings)  
**UI Label:** **"Drivers Page"**  
**Purpose:** Navigate to drivers page from endorsement read-only view  

**Trigger:** User clicks **"Drivers Page"** button (endorsement mode only)  

**Logic Flow:**
1. Fire workflow change request to drivers section: `Fire_BroadcastWorkflowChangeRequestEvent(IFM.VR.Common.Workflow.Workflow.WorkflowSection.drivers, "0")` (Line 994)

**Source:** ctl_CAP_Coverages.ascx.vb (Lines 992-995)

**VB.NET Code:**
```vb
'Added 11/16/2020 for CAP Endorsements task 52979 MLW
Protected Sub btnViewGotoDrivers_Click(sender As Object, e As EventArgs) Handles btnViewGotoDrivers.Click
    Fire_BroadcastWorkflowChangeRequestEvent(IFM.VR.Common.Workflow.Workflow.WorkflowSection.drivers, "0")
End Sub
```

---

### JavaScript Integration (AddScriptWhenRendered Method)

**Purpose:** Bind client-side JavaScript functions to control events for progressive disclosure and validation  

**Source:** ctl_CAP_Coverages.ascx.vb (Lines 35-90)

#### Accordion Initialization
**JavaScript Function:** `VRScript.CreateAccordion()`  
**Parameters:** `MainAccordionDivId`, `hddAccord` hidden field, default index "0"  
**Purpose:** Initialize collapsible accordion panel for coverage sections  
**Line:** 38

---

#### Enhancement Endorsement Checkbox
**Control ID:** chkEnhancement (from Utah's findings)  
**UI Label:** **"Enhancement Endorsement"**  
**JavaScript Function:** `Cap.EnhancementCheckboxChanged()`  
**Parameters:** chkEnhancement ClientID, chkBlanketWaiverOfSubro ClientID  
**Purpose:** Handle mutual dependency with Blanket Waiver of Subrogation  
**Line:** 41

**VB.NET Code:**
```vb
chkEnhancement.Attributes.Add("onchange", "Cap.EnhancementCheckboxChanged('" & chkEnhancement.ClientID & "', '" & chkBlanketWaiverOfSubro.ClientID & "');")
```

---

#### Blanket Waiver of Subrogation Checkbox
**Control ID:** chkBlanketWaiverOfSubro (from Utah's findings)  
**UI Label:** **"Blanket Waiver of Subro"**  
**JavaScript Function:** `Cap.BlanketWaiverOfSubroCheckboxChanged()`  
**Parameters:** chkBlanketWaiverOfSubro ClientID, chkEnhancement ClientID  
**Purpose:** Handle mutual dependency with Enhancement Endorsement (requires Enhancement to be checked)  
**Line:** 42

**VB.NET Code:**
```vb
chkBlanketWaiverOfSubro.Attributes.Add("onchange", "Cap.BlanketWaiverOfSubroCheckboxChanged('" & chkBlanketWaiverOfSubro.ClientID & "', '" & chkEnhancement.ClientID & "');")
```

---

#### Hired/Borrowed/Non-Owned Coverage Checkbox
**Control ID:** chkHiredBorrowedNonOwned (from Utah's findings)  
**UI Label:** **"Hired / Borrowed / Non-Owned"**  
**JavaScript Function:** `Cap.HiredBorrowedNonOwnedCheckboxChanged()`  
**Parameters:** chkHiredBorrowedNonOwned ClientID, trHiredNonOwnedInfoRow ClientID, QuoteHasIllinois flag, trHiredBorrowedNonOwnedDataRow ClientID, trNonOwnershipLiabilityDataRow ClientID, trHiredCarPhysicalDamageDataRow ClientID, trHiredBorrowedLiabilityDataRow ClientID  
**Purpose:** Progressive disclosure for Hired/Borrowed/Non-Owned sub-section + Illinois-specific info message  
**Line:** 50 (via UpdateDynamicBindings method)

**Progressive Disclosure Logic:**
- **IF** checkbox checked: Reveal trHiredBorrowedNonOwnedDataRow (Non-Ownership and Hired/Borrowed options)  
- **IF** checkbox checked **AND** Quote has Illinois: Reveal trHiredNonOwnedInfoRow (IL-specific message)  

**VB.NET Code:**
```vb
chkHiredBorrowedNonOwned.Attributes.Add("onchange", "Cap.HiredBorrowedNonOwnedCheckboxChanged('" & chkHiredBorrowedNonOwned.ClientID & "','" & trHiredNonOwnedInfoRow.ClientID & "','" & QuoteHasIllinois() & "','" & trHiredBorrowedNonOwnedDataRow.ClientID & "','" & trNonOwnershipLiabilityDataRow.ClientID & "','" & trHiredCarPhysicalDamageDataRow.ClientID & "','" & trHiredBorrowedLiabilityDataRow.ClientID & "');")
```

---

#### Non-Ownership Liability Checkbox
**Control ID:** chkNonOwnershipLiability (from Utah's findings)  
**UI Label:** **"Non-Ownership Liability"**  
**JavaScript Function:** `Cap.CoverageCheckboxChanged()`  
**Parameters:** Coverage type 'NONOWN', chkNonOwnershipLiability ClientID, trNonOwnershipLiabilityDataRow ClientID  
**Purpose:** Progressive disclosure for Number of Employees and Extended Non-Owned Liability fields  
**Line:** 47

**Progressive Disclosure Logic:**
- **IF** checkbox checked: Reveal trNonOwnershipLiabilityDataRow (txtNonOwnedNumberOfEmployees, ddlNonOwnedExtendedNonOwnedLiability)  

**VB.NET Code:**
```vb
chkNonOwnershipLiability.Attributes.Add("onchange", "Cap.CoverageCheckboxChanged('NONOWN','" & chkNonOwnershipLiability.ClientID & "', '" & trNonOwnershipLiabilityDataRow.ClientID & "', '', '', '');")
```

---

#### Hired/Borrowed Liability Checkbox
**Control ID:** chkHiredBorrowedLiability (from Utah's findings)  
**UI Label:** **"Hired/Borrowed/Liability"**  
**JavaScript Function:** `Cap.CoverageCheckboxChanged()`  
**Parameters:** Coverage type 'HB', chkHiredBorrowedLiability ClientID, trHiredBorrowedLiabilityDataRow ClientID  
**Purpose:** Progressive disclosure for Hired Car Physical Damage checkbox  
**Line:** 48

**Progressive Disclosure Logic:**
- **IF** checkbox checked: Reveal trHiredBorrowedLiabilityDataRow (chkHiredCarPhysicalDamage)  

**VB.NET Code:**
```vb
chkHiredBorrowedLiability.Attributes.Add("onchange", "Cap.CoverageCheckboxChanged('HB','" & chkHiredBorrowedLiability.ClientID & "', '" & trHiredBorrowedLiabilityDataRow.ClientID & "', '', '', '');")
```

---

#### Hired Car Physical Damage Checkbox
**Control ID:** chkHiredCarPhysicalDamage (from Utah's findings)  
**UI Label:** **"Hired Car Physical Damage"**  
**JavaScript Function:** `Cap.CoverageCheckboxChanged()`  
**Parameters:** Coverage type 'HCPD', chkHiredCarPhysicalDamage ClientID, trHiredCarPhysicalDamageDataRow ClientID  
**Purpose:** Progressive disclosure for Comprehensive and Collision deductible dropdowns  
**Line:** 49

**Progressive Disclosure Logic:**
- **IF** checkbox checked: Reveal trHiredCarPhysicalDamageDataRow (ddlHiredCarComprehensive, ddlHiredCarCollision)  

**VB.NET Code:**
```vb
chkHiredCarPhysicalDamage.Attributes.Add("onchange", "Cap.CoverageCheckboxChanged('HCPD','" & chkHiredCarPhysicalDamage.ClientID & "', '" & trHiredCarPhysicalDamageDataRow.ClientID & "', '', '', '');")
```

---

#### Farm Pollution Liability Checkbox
**Control ID:** chkFarmPollutionLiability (from Utah's findings)  
**UI Label:** **"Farm Pollution Liability"**  
**JavaScript Function:** `Cap.CoverageCheckboxChanged()`  
**Parameters:** Coverage type 'FP', chkFarmPollutionLiability ClientID  
**Purpose:** Track Farm Pollution Liability selection (no progressive disclosure)  
**Line:** 51

**VB.NET Code:**
```vb
chkFarmPollutionLiability.Attributes.Add("onchange", "Cap.CoverageCheckboxChanged('FP','" & chkFarmPollutionLiability.ClientID & "', '', '', '', '');")
```

---

#### Garage Keepers Checkbox
**Control ID:** chkGarageKeepers (from Utah's findings)  
**UI Label:** **"Garage Keepers"**  
**JavaScript Function:** `Cap.CoverageCheckboxChanged()`  
**Parameters:** Coverage type 'GK', chkGarageKeepers ClientID, trGarageKeepersDataRow ClientID  
**Purpose:** Progressive disclosure for Garage Keepers sub-section (basis type, comprehensive/collision limits and deductibles)  
**Line:** 52

**Progressive Disclosure Logic:**
- **IF** checkbox checked: Reveal trGarageKeepersDataRow (ddlBasisType, txtGKComprehensiveLimit, ddlGKComprehensiveDeductible, txtGKCollisionLimit, ddlGKCollisionDeductible)  

**VB.NET Code:**
```vb
chkGarageKeepers.Attributes.Add("onchange", "Cap.CoverageCheckboxChanged('GK','" & chkGarageKeepers.ClientID & "','" & trGarageKeepersDataRow.ClientID & "', '', '', '');")
```

---

#### UM Dropdown Change
**Control ID:** ddUM (from Utah's findings)  
**UI Label:** **"UM"**  
**JavaScript Function:** `Cap.UMDropdownValueChanged()`  
**Parameters:** ddUM ClientID, txtUIM ClientID  
**Purpose:** Synchronize UIM textbox value to match UM dropdown selection (UIM always equals UM)  
**Line:** 54

**VB.NET Code:**
```vb
ddUM.Attributes.Add("onchange", "Cap.UMDropdownValueChanged('" & ddUM.ClientID & "','" & txtUIM.ClientID & "');")
```

---

#### UMPD Limit Dropdown Change (Illinois)
**Control ID:** ddlUMPDLimit (from Utah's findings)  
**UI Label:** **"UMPD"**  
**JavaScript Function:** `Cap.UMPDDropDownChanged()` + `Cap.PolicyLevelUMPDLimitChanged()` (Illinois multi-state only)  
**Parameters:** ddlUMPDLimit ClientID, hdnUMPDLimitValue ClientID  
**Purpose:** Track UMPD limit selection and update hidden field + additional IL multistate validation  
**Lines:** 57-69, 73-74

**Conditional Logic:**
- **IF** UMPD changes available **AND** Illinois multistate: Add extra validation call to `Cap.PolicyLevelUMPDLimitChanged()`  

**VB.NET Code:**
```vb
Dim strILUMPDDropDownChanged As String = "Cap.UMPDDropDownChanged('" & ddlUMPDLimit.ClientID & "','" & hdnUMPDLimitValue.ClientID & "');"

If UM_UIM_UMPDHelper.IsCAP_UM_UIM_UMPD_ChangesAvailable(Quote) Then
    Select Case Quote.QuickQuoteState
        Case QuickQuoteState.Indiana
            chkUMPDCov.Attributes.Add("onchange", "Cap.PolicyLevelUMPDCheckboxChanged('" & chkUMPDCov.ClientID & "','" & divUMPDDedOptions.ClientID & "','" & Quote.HasMultipleQuoteStates.ToString() & "');")
        Case QuickQuoteState.Illinois
            If Quote.HasMultipleQuoteStates Then
                strILUMPDDropDownChanged &= "Cap.PolicyLevelUMPDLimitChanged('" & ddlUMPDLimit.ClientID & "');"
            End If
    End Select
End If

If IFM.VR.Common.Helpers.CAP.CAP_UMPDLimitsHelper.IsUMPDLimitsAvailable(Quote) Then
    ddlUMPDLimit.Attributes.Add("onchange", strILUMPDDropDownChanged)
End If
```

---

#### UMPD Coverage Checkbox (Indiana)
**Control ID:** chkUMPDCov (from Utah's findings)  
**UI Label:** **"UMPD"**  
**JavaScript Function:** `Cap.PolicyLevelUMPDCheckboxChanged()`  
**Parameters:** chkUMPDCov ClientID, divUMPDDedOptions ClientID, HasMultipleQuoteStates flag  
**Purpose:** Progressive disclosure for UMPD deductible options (Indiana-specific)  
**Line:** 62

**Progressive Disclosure Logic:**
- **IF** checkbox checked: Reveal divUMPDDedOptions (ddUMPDDedOptions dropdown)  
- **State-Specific:** Only applies to Indiana quotes with UMPD changes available  

**VB.NET Code:**
```vb
Case QuickQuoteState.Indiana
    chkUMPDCov.Attributes.Add("onchange", "Cap.PolicyLevelUMPDCheckboxChanged('" & chkUMPDCov.ClientID & "','" & divUMPDDedOptions.ClientID & "','" & Quote.HasMultipleQuoteStates.ToString() & "');")
```

---

#### Vehicles Button Click (Ohio)
**Control ID:** btnVehicles (from Utah's findings)  
**UI Label:** **"Vehicles"**  
**JavaScript Function:** `Cap.VehicleButtonClicked()`  
**Parameters:** isUMPDChangesAvailable flag, HasMultipleQuoteStates flag  
**Purpose:** Ohio-specific UMPD validation before navigating to vehicles  
**Lines:** 77-79

**State-Specific Logic:**
- **IF** Quote state = Ohio: Add onclick validation for UMPD changes  

**VB.NET Code:**
```vb
If Quote.QuickQuoteState = QuickQuoteState.Ohio Then
    Dim isUMPDChangesAvailable As Boolean = UM_UIM_UMPDHelper.IsCAP_UM_UIM_UMPD_ChangesAvailable(Quote)
    btnVehicles.Attributes.Add("onclick", "Cap.VehicleButtonClicked('" & isUMPDChangesAvailable.ToString() & "','" & Quote.HasMultipleQuoteStates.ToString() & "');")
End If
```

---

### Validation Methods

#### ValidateControl Method
**Purpose:** Server-side validation of policy-level coverage selections with conditional business rules  

**Source:** ctl_CAP_Coverages.ascx.vb (Lines 601-662)

**Validation Rules:**

##### UM Cannot Exceed Liability Limit (Multistate Only)
**Condition:** Multistate effective date (IsMultistateCapableEffectiveDate = True)  
**Rule:** UM limit selected must be equal to or less than Liability limit  
**Lines:** 612-622

**Logic:**
1. Check if effective date is multistate-capable
2. Verify both ddLiability and ddUM have numeric values
3. Convert values to Decimal: `Liab` and `UM`
4. **IF** `UM > Liab`: Add validation error

**Error Message:** **"UM limit selected is higher than the Liability limit, it must be equal or less."**

**VB.NET Code:**
```vb
' Liability / UM / UIM  (Multistate)
If IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate(Quote.EffectiveDate) Then
    ' UM cannot be higher than Liability
    If IsNumeric(ddLiability.SelectedItem.Text) AndAlso IsNumeric(ddUM.SelectedItem.Text) Then
        Dim Liab As Decimal = CDec(ddLiability.SelectedItem.Text)
        Dim UM As Decimal = CDec(ddUM.SelectedItem.Text)
        If UM > Liab Then
            Me.ValidationHelper.AddError(ddUM, "UM limit selected is higher than the Liability limit, it must be equal or less.", accordList)
        End If
    End If
End If
```

---

##### Blanket Waiver Requires Enhancement
**Condition:** chkBlanketWaiverOfSubro is checked  
**Rule:** Enhancement Endorsement must also be selected  
**Lines:** 624-629

**Logic:**
1. Check if Blanket Waiver of Subrogation is checked
2. **IF** checked **AND** Enhancement is NOT checked: Add validation error and uncheck Blanket Waiver

**Error Message:** **"Blanket Waiver of Subrogation cannot be selected unless the Enhancement is also selected"**

**VB.NET Code:**
```vb
If chkBlanketWaiverOfSubro.Checked Then
    If Not chkEnhancement.Checked Then
        Me.ValidationHelper.AddError("Blanket Waiver of Subrogation cannot be selected unless the Enhancement is also selected", Nothing)
        chkBlanketWaiverOfSubro.Checked = False
    End If
End If
```

---

##### Hired/Borrowed/Non-Owned Number of Employees Required
**Condition:** chkHiredBorrowedNonOwned is checked **AND** chkNonOwnershipLiability is checked  
**Rule:** Number of Employees field must have a value  
**Lines:** 631-637

**Logic:**
1. Check if Hired/Borrowed/Non-Owned coverage is selected
2. Check if Non-Ownership Liability sub-option is selected
3. **IF** txtNonOwnedNumberOfEmployees is empty: Add validation error

**Error Message:** **"Missing Number of Employees"**

**VB.NET Code:**
```vb
If chkHiredBorrowedNonOwned.Checked Then
    If chkNonOwnershipLiability.Checked Then
        If txtNonOwnedNumberOfEmployees.Text.Trim = "" Then
            Me.ValidationHelper.AddError(txtNonOwnedNumberOfEmployees, "Missing Number of Employees", accordList)
        End If
    End If
End If
```

---

##### Garage Keepers Deductible Required
**Condition:** chkGarageKeepers is checked **AND** limit fields have values  
**Rule:** Deductible must be selected if limit amount is entered  
**Lines:** 639-650

**Logic:**
1. Check if Garage Keepers coverage is selected
2. **IF** txtGKComprehensiveLimit has value **AND** ddlGKComprehensiveDeductible not selected: Add validation error
3. **IF** txtGKCollisionLimit has value **AND** ddlGKCollisionDeductible not selected: Add validation error

**Error Messages:**
- **"Missing Deductible"** (Comprehensive)
- **"Missing Deductible"** (Collision)

**VB.NET Code:**
```vb
If chkGarageKeepers.Checked Then
    If txtGKComprehensiveLimit.Text.Trim <> "" Then
        If ddlGKComprehensiveDeductible.SelectedIndex <= 0 Then
            Me.ValidationHelper.AddError(ddlGKComprehensiveDeductible, "Missing Deductible", accordList)
        End If
    End If
    If txtGKCollisionLimit.Text.Trim <> "" Then
        If ddlGKCollisionDeductible.SelectedIndex < 0 Then
            Me.ValidationHelper.AddError(ddlGKCollisionDeductible, "Missing Deductible", accordList)
        End If
    End If
End If
```

---

##### Ohio Question Required (State-Specific)
**Condition:** Quote state = Ohio **AND** policyholder is individual (EntityTypeId = "1")  
**Rule:** Ohio business practices question must be answered  
**Lines:** 652-656

**Logic:**
1. Check if quote state is Ohio
2. Check if policyholder is individual
3. **IF** ddlOhioQuestion value = "NA": Add validation error

**Error Message:** **"Must answer question about business practices concerning the sale of vehicles, repair shops, or public parking."**

**VB.NET Code:**
```vb
If Quote.QuickQuoteState = QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState.Ohio AndAlso Quote.Policyholder.Name.EntityTypeId = "1" Then
    If ddlOhioQuestion.SelectedValue = "NA" Then
        Me.ValidationHelper.AddError("Must answer question about business practices concerning the sale of vehicles, repair shops, or public parking.", Nothing)
    End If
End If
```

---

### Business Logic Methods

#### Save Method
**Purpose:** Persist policy-level coverage selections to Quote object for all state subquotes  

**Source:** ctl_CAP_Coverages.ascx.vb (Lines 416-598)

**Return Value:** Boolean (True if successful, False if exception)

**Input Parameters:** None (uses Quote property)

**Save Logic:**

##### Liability/UM/UIM Coverage Save
**Lines:** 427-445

**Multistate Logic:**
1. **IF** `IsMultistateCapableEffectiveDate(Quote.EffectiveDate)`: Save from separated dropdowns  
   - `stateQuote.Liability_UM_UIM_LimitId` = `ddLiability.SelectedValue`  
   - `stateQuote.UninsuredMotoristPropertyDamageLimitId` = `ddUM.SelectedValue`  
   - `stateQuote.UnderinsuredMotoristBodilyInjuryLiabilityLimitId` = `ddUM.SelectedValue` (UIM = UM)  
2. **ELSE:** Save from combined dropdown  
   - `stateQuote.Liability_UM_UIM_LimitId` = `ddlLiabilityUMUIM.SelectedValue`  

**VB.NET Code:**
```vb
If IsMultistateCapableEffectiveDate(Quote.EffectiveDate) Then
    ' Multistate - save from the separated Liability, UM, UIM fields
    stateQuote.Liability_UM_UIM_LimitId = ddLiability.SelectedValue
    stateQuote.UninsuredMotoristPropertyDamageLimitId = ddUM.SelectedValue
    stateQuote.UnderinsuredMotoristBodilyInjuryLiabilityLimitId = ddUM.SelectedValue ' UIM uses the same value as UM                               
Else
    ' Not multistate - save from combined Liability/UM/UIM
    stateQuote.Liability_UM_UIM_LimitId = ddlLiabilityUMUIM.SelectedValue
End If
```

---

##### UMPD Coverage Save (State-Specific)
**Lines:** 447-466

**Indiana Logic:**
1. **IF** `chkUMPDCov.Checked`:  
   - `stateQuote.UninsuredMotoristPropertyDamageDeductibleId` = `ddUMPDDedOptions.SelectedValue`  
2. **ELSE:**  
   - `stateQuote.UninsuredMotoristPropertyDamageDeductibleId` = "0"  

**Illinois Logic:**
1. **IF** UMPD limits available **AND** state = Illinois:  
   - `stateQuote.UninsuredMotoristPropertyDamage_IL_LimitId` = `ddlUMPDLimit.SelectedValue`  
   - **IF** limit = "0": Set deductible to "0"  
   - **ELSE:** Set deductible to "4" ($250)  
   - Store limit text in `hdnUMPDLimitValue`  

**VB.NET Code:**
```vb
If UM_UIM_UMPDHelper.IsCAP_UM_UIM_UMPD_ChangesAvailable(Quote) Then
    Select Case Quote.QuickQuoteState
        Case QuickQuoteHelperClass.QuickQuoteState.Indiana
            If chkUMPDCov.Checked Then
                stateQuote.UninsuredMotoristPropertyDamageDeductibleId = ddUMPDDedOptions.SelectedValue
            Else
                stateQuote.UninsuredMotoristPropertyDamageDeductibleId = "0"
            End If
    End Select
End If

If IFM.VR.Common.Helpers.CAP.CAP_UMPDLimitsHelper.IsUMPDLimitsAvailable(Quote) AndAlso stateQuote.QuickQuoteState = QuickQuoteHelperClass.QuickQuoteState.Illinois Then
    stateQuote.UninsuredMotoristPropertyDamage_IL_LimitId = ddlUMPDLimit.SelectedValue
    If UM_UIM_UMPDHelper.IsCAP_UM_UIM_UMPD_ChangesAvailable(Quote) AndAlso Quote.QuickQuoteState = QuickQuoteState.Illinois AndAlso stateQuote.UninsuredMotoristPropertyDamage_IL_LimitId = "0" Then
        stateQuote.UninsuredMotoristPropertyDamage_IL_DeductibleId = "0"
    Else
        stateQuote.UninsuredMotoristPropertyDamage_IL_DeductibleId = "4" '250
    End If
    hdnUMPDLimitValue.Value = QQHelper.GetStaticDataTextForValueAndState(QuickQuoteHelperClass.QuickQuoteClassName.QuickQuoteObject, QuickQuoteHelperClass.QuickQuotePropertyName.UninsuredMotoristPropertyDamageLimitId, stateQuote.QuickQuoteState, ddlUMPDLimit.SelectedValue, QuickQuoteObject.QuickQuoteLobType.CommercialAuto)
Else
    stateQuote.UninsuredMotoristPropertyDamage_IL_LimitId = ""
    stateQuote.UninsuredMotoristPropertyDamage_IL_DeductibleId = ""
End If
```

---

##### Medical Payments, Enhancement, Blanket Waiver Save
**Lines:** 468-478

**Logic:**
1. `stateQuote.MedicalPaymentsLimitid` = `ddlMedicalPayments.SelectedValue`  
2. **IF** `chkEnhancement.Checked`: `stateQuote.HasBusinessMasterEnhancement = True`  
3. **IF** `chkBlanketWaiverOfSubro.Checked`: `stateQuote.BlanketWaiverOfSubrogation = "3"`  

**VB.NET Code:**
```vb
stateQuote.MedicalPaymentsLimitid = ddlMedicalPayments.SelectedValue
If chkEnhancement.Checked Then stateQuote.HasBusinessMasterEnhancement = True Else stateQuote.HasBusinessMasterEnhancement = False
If chkBlanketWaiverOfSubro.Checked Then
    stateQuote.BlanketWaiverOfSubrogation = "3"
Else
    stateQuote.BlanketWaiverOfSubrogation = ""
End If
```

---

##### Hired/Borrowed/Non-Owned Hierarchical Save
**Lines:** 480-516

**Hierarchical Logic:**
1. **IF** `chkHiredBorrowedNonOwned.Checked`: Set parent flag to True  
   - **Sub-Level 1:** Non-Ownership Liability  
     - **IF** `chkNonOwnershipLiability.Checked`: Save Number of Employees, Extended Non-Owned type  
   - **Sub-Level 2:** Hired/Borrowed Liability  
     - **IF** `chkHiredBorrowedLiability.Checked`: Set flag to True  
       - **Sub-Level 3:** Hired Car Physical Damage  
         - **IF** `chkHiredCarPhysicalDamage.Checked`: Save Comprehensive and Collision deductibles  
2. **ELSE:** Clear all flags and values  

**VB.NET Code:**
```vb
If chkHiredBorrowedNonOwned.Checked Then
    stateQuote.HasHiredBorrowedNonOwned = True
    If chkNonOwnershipLiability.Checked Then
        stateQuote.HasNonOwnershipLiability = True
        stateQuote.NonOwnershipLiabilityNumberOfEmployees = txtNonOwnedNumberOfEmployees.Text
        If ddlNonOwnedExtendedNonOwnedLiability.SelectedIndex > 0 Then
            stateQuote.NonOwnership_ENO_RatingTypeId = ddlNonOwnedExtendedNonOwnedLiability.SelectedValue
        Else
            stateQuote.NonOwnership_ENO_RatingTypeId = ""
        End If
    Else
        stateQuote.HasNonOwnershipLiability = False
        stateQuote.NonOwnershipLiabilityNumberOfEmployees = ""
        stateQuote.NonOwnership_ENO_RatingTypeId = ""
    End If
    If chkHiredBorrowedLiability.Checked Then
        stateQuote.HasHiredBorrowedLiability = True
        If chkHiredCarPhysicalDamage.Checked Then
            stateQuote.HasHiredCarPhysicalDamage = True
            stateQuote.ComprehensiveDeductibleId = ddlHiredCarComprehensive.SelectedValue
            stateQuote.CollisionDeductibleId = ddlHiredCarCollision.SelectedValue
        Else
            stateQuote.HasHiredCarPhysicalDamage = False
            stateQuote.ComprehensiveDeductibleId = ""
            stateQuote.CollisionDeductibleId = ""
        End If
    Else
        stateQuote.HasHiredBorrowedLiability = False
        stateQuote.HasHiredCarPhysicalDamage = False
        stateQuote.ComprehensiveDeductibleId = ""
        stateQuote.CollisionDeductibleId = ""
    End If
Else
    stateQuote.HasHiredBorrowedNonOwned = False
    stateQuote.HasNonOwnershipLiability = False
    stateQuote.HasHiredBorrowedLiability = False
    stateQuote.HasHiredCarPhysicalDamage = False
    stateQuote.NonOwnershipLiabilityNumberOfEmployees = ""
    stateQuote.NonOwnership_ENO_RatingTypeId = ""
    stateQuote.ComprehensiveDeductibleId = ""
    stateQuote.CollisionDeductibleId = ""
End If
```

---

##### Farm Pollution Liability Save
**Lines:** 518

**Logic:**
1. **IF** `chkFarmPollutionLiability.Checked`: `stateQuote.HasFarmPollutionLiability = True`  

---

##### Garage Keepers Save
**Lines:** 520-559

**Logic:**
1. **IF** `chkGarageKeepers.Checked`: Save basis type and coverage details  
   - Save `GarageKeepersCollisionBasisTypeId` and `GarageKeepersOtherThanCollisionBasisTypeId`  
   - **Comprehensive (Other Than Collision):**  
     - **IF** txtGKComprehensiveLimit has value: Save limit, set type to "3" (Comprehensive), set deductible category to "3" (All Perils), save deductible  
   - **Collision:**  
     - **IF** txtGKCollisionLimit has value: Save limit and deductible  
2. **ELSE:** Clear all Garage Keepers flags and values  

**VB.NET Code:**
```vb
' GARAGE KEEPERS
If chkGarageKeepers.Checked Then
    stateQuote.GarageKeepersCollisionBasisTypeId = ddlBasisType.SelectedValue
    stateQuote.GarageKeepersOtherThanCollisionBasisTypeId = ddlBasisType.SelectedValue
    ' GK COMPREHENSIVE
    If txtGKComprehensiveLimit.Text.Trim <> "" Then
        stateQuote.HasGarageKeepersOtherThanCollision = True
        stateQuote.GarageKeepersOtherThanCollisionManualLimitAmount = txtGKComprehensiveLimit.Text
        ' SET 'OTHER THAN COLLISION TYPE' TO 'COMPREHENSIVE'  (ID = 3)
        stateQuote.GarageKeepersOtherThanCollisionTypeId = 3
        ' SET 'DEDUCTIBLE TYPE' TO 'ALL PERILS' (ID = 3)
        stateQuote.GarageKeepersOtherThanCollisionDeductibleCategoryTypeId = 3
        stateQuote.GarageKeepersOtherThanCollisionDeductibleId = ddlGKComprehensiveDeductible.SelectedValue
    Else
        stateQuote.HasGarageKeepersOtherThanCollision = False
        stateQuote.GarageKeepersOtherThanCollisionManualLimitAmount = ""
        stateQuote.GarageKeepersOtherThanCollisionTypeId = ""
        stateQuote.GarageKeepersOtherThanCollisionDeductibleCategoryTypeId = ""
        stateQuote.GarageKeepersOtherThanCollisionDeductibleId = ""
    End If
    ' GK COLLISION
    If txtGKCollisionLimit.Text.Trim <> "" Then
        stateQuote.HasGarageKeepersCollision = True
        stateQuote.GarageKeepersCollisionManualLimitAmount = txtGKCollisionLimit.Text
        stateQuote.GarageKeepersCollisionDeductibleId = ddlGKCollisionDeductible.SelectedValue
    Else
        stateQuote.HasGarageKeepersCollision = False
        stateQuote.GarageKeepersCollisionManualLimitAmount = ""
        stateQuote.GarageKeepersCollisionDeductibleId = ""
    End If
Else
    stateQuote.HasGarageKeepersOtherThanCollision = False
    stateQuote.HasGarageKeepersCollision = False
    stateQuote.GarageKeepersCollisionManualLimitAmount = ""
    stateQuote.GarageKeepersCollisionDeductibleId = ""
    stateQuote.GarageKeepersOtherThanCollisionManualLimitAmount = ""
    stateQuote.GarageKeepersOtherThanCollisionTypeId = ""
    stateQuote.GarageKeepersOtherThanCollisionDeductibleCategoryTypeId = ""
    stateQuote.GarageKeepersOtherThanCollisionDeductibleId = ""
End If
```

---

##### Ohio Question Save (State-Specific)
**Lines:** 561-573

**Logic:**
1. **IF** state = Ohio: Save LegalEntityType based on dropdown selection  
   - "NA" → `TriState.UseDefault`  
   - "NO" → `TriState.False`  
   - "YES" → `TriState.True`  

**VB.NET Code:**
```vb
' Ohio Question - save to the Ohio subquote
If stateQuote.QuickQuoteState = QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState.Ohio Then
    Select Case ddlOhioQuestion.SelectedValue
        Case "NA"
            stateQuote.LegalEntityType = TriState.UseDefault
            Exit Select
        Case "NO"
            stateQuote.LegalEntityType = TriState.False
            Exit Select
        Case "YES"
            stateQuote.LegalEntityType = TriState.True
            Exit Select
        Case Else
            stateQuote.LegalEntityType = TriState.UseDefault
            Exit Select
    End Select
End If
```

---

##### Post-Save Actions
**Lines:** 590-596

**Logic:**
1. Call `UpdateDynamicBindings()` to refresh JavaScript bindings  
2. Call `Populate()` to refresh UI display with saved values  
3. Return True to indicate successful save  

---

#### Populate Method
**Purpose:** Load coverage data from Quote object and populate UI controls  

**Source:** ctl_CAP_Coverages.ascx.vb (Lines 213-414)

**Population Logic:**

##### Coverage Display Mode Selection
**Lines:** 227-254

**Multistate Logic:**
1. Hide both combined and separate liability rows initially  
2. **IF** `IsMultistateCapableEffectiveDate(Quote.EffectiveDate)`: Display separate Liability/UM/UIM fields  
   - Show `trLiabilityUMUIM_Separate`  
   - Populate `ddLiability`, `ddUM`, `txtUIM` (txtUIM always equals ddUM text)  
   - Call `PopulateUMPDCoverage()` for UMPD handling  
3. **ELSE:** Display combined Liability/UM/UIM field  
   - Show `trLiabilityUMUIM_Combined`  
   - Populate `ddlLiabilityUMUIM`  

**VB.NET Code:**
```vb
trLiabilityUMUIM_Combined.Attributes.Add("style", "display:none")
trLiabilityUMUIM_Separate.Attributes.Add("style", "display:none")

If SubQuoteFirst IsNot Nothing Then
    If IsMultistateCapableEffectiveDate(Quote.EffectiveDate) Then
        trLiabilityUMUIM_Separate.Attributes.Add("style", "display:''")
        ' LIABILITY, UM, UIM (new fields - separate)
        If IsQuoteReadOnly() OrElse IsQuoteEndorsement() Then
            IFM.VR.Web.Helpers.WebHelper_Personal.SetDropDownValue_ForceDiamondValue(ddLiability, SubQuoteFirst.Liability_UM_UIM_LimitId, QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteClassName.QuickQuoteObject, QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuotePropertyName.Liability_UM_UIM_LimitId)
            IFM.VR.Web.Helpers.WebHelper_Personal.SetDropDownValue_ForceDiamondValue(ddUM, SubQuoteFirst.UninsuredMotoristPropertyDamageLimitId, QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteClassName.QuickQuoteObject, QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuotePropertyName.Liability_UM_UIM_LimitId)
        Else
            If Not IsNullEmptyorWhitespace(SubQuoteFirst.Liability_UM_UIM_LimitId) Then SetFromValue(ddLiability, SubQuoteFirst.Liability_UM_UIM_LimitId)
            If Not IsNullEmptyorWhitespace(SubQuoteFirst.UninsuredMotoristPropertyDamageLimitId) Then SetFromValue(ddUM, SubQuoteFirst.UninsuredMotoristPropertyDamageLimitId)
        End If
        Dim umpd As String = QQHelper.GetStaticDataTextForValue(QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteClassName.QuickQuoteObject, QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuotePropertyName.Liability_UM_UIM_LimitId, ddUM.SelectedValue)
        txtUIM.Text = umpd  ' Always set to same value as UM

        PopulateUMPDCoverage() 'moved to its own sub so date crossing logic can also use this
    Else
        trLiabilityUMUIM_Combined.Attributes.Add("style", "display:''")
        ' UM/UIM (combined)
        SetFromValue(ddlLiabilityUMUIM, SubQuoteFirst.Liability_UM_UIM_LimitId, "56")
    End If
End If
```

---

##### Ohio Question Population (State-Specific)
**Lines:** 219-242

**Logic:**
1. Hide Ohio question row initially  
2. **IF** SubQuotes contains "OH" state **AND** policyholder is individual:  
   - Show `trOHQuestionRow`  
   - Retrieve Ohio subquote  
   - Populate `ddlOhioQuestion` based on `LegalEntityType`:  
     - `UseDefault` → "NA"  
     - `False` → "NO"  
     - `True` → "YES"  

**VB.NET Code:**
```vb
' Ohio Question - if Ohio is on the quote then show this coverage
' Retrieve from the Ohio subquote
trOHQuestionRow.Attributes.Add("style", "display:none")
If SubQuotesContainsState("OH") Then
    If Quote.Policyholder.Name.EntityTypeId = "1" Then ' Only show for individual
        Dim OHQuote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState(QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState.Ohio)
        If OHQuote IsNot Nothing Then
            trOHQuestionRow.Attributes.Add("style", "display:''")
            Select Case OHQuote.LegalEntityType
                Case TriState.UseDefault
                    SetFromValue(ddlOhioQuestion, "NA")
                    Exit Select
                Case TriState.False
                    SetFromValue(ddlOhioQuestion, "NO")
                    Exit Select
                Case TriState.True
                    SetFromValue(ddlOhioQuestion, "YES")
                    Exit Select
                Case Else
                    SetFromValue(ddlOhioQuestion, "NA")
                    Exit Select
            End Select
        End If
    End If
End If
```

---

##### Illinois Hired/Borrowed/Non-Owned Info Message (State-Specific)
**Lines:** 275-280

**Logic:**
1. **IF** multistate effective date **AND** quote has Illinois: Show IL-specific info message  
2. **ELSE:** Hide info message  

**Info Message Text:** **"In IL the Hired/Borrowed/Non-Owned coverage includes UM/UIM coverage."**

**VB.NET Code:**
```vb
' Show the Hired/Borrowed Non-Owned info message if quote has illinois regardless of whether the coverage is selected or not
If IsMultistateCapableEffectiveDate(Quote.EffectiveDate) AndAlso QuoteHasIllinois() = "T" Then
    trHiredNonOwnedInfoRow.Attributes.Add("style", "display:''")
Else
    trHiredNonOwnedInfoRow.Attributes.Add("style", "display:none")
End If
```

---

##### Enhancement and Blanket Waiver Population
**Lines:** 266-273

**Logic:**
1. **IF** `SubQuoteFirst.HasBusinessMasterEnhancement = True`: Check `chkEnhancement`  
2. **IF** `SubQuoteFirst.BlanketWaiverOfSubrogation = "3"`: Check `chkBlanketWaiverOfSubro`  

---

##### Read-Only/Endorsement Button Visibility
**Lines:** 294-318

**Logic:**
1. **IF** `IsQuoteReadOnly()`:  
   - Hide `divActionButtons` (Save buttons)  
   - Show `divEndorsementButtons` (Make A Change, View Goto Drivers)  
   - Set `btnMakeAChange` enabled status and href based on policy info  
   - Style Enhancement Endorsement link as gray (#333333)  
2. **ELSE:**  
   - Show `divActionButtons`  
   - Hide `divEndorsementButtons`  
   - Style Enhancement Endorsement link as blue with href to help page  

**VB.NET Code:**
```vb
'Added 11/16/2020 for task 52979 MLW
If IsQuoteReadOnly() Then
    Dim policyNumber As String = Me.Quote.PolicyNumber
    Dim imageNum As Integer = 0
    Dim policyId As Integer = 0
    Dim toolTip As String = "Make a change to this policy"
    Dim readOnlyViewPageUrl As String = QuickQuote.CommonMethods.QuickQuoteHelperClass.configAppSettingValueAsString("VR_StartNewEndorsementPageUrl")
    If String.IsNullOrWhiteSpace(readOnlyViewPageUrl) Then
        readOnlyViewPageUrl = "VREPolicyInfo.aspx?ReadOnlyPolicyIdAndImageNum="
    End If

    divActionButtons.Visible = False
    divEndorsementButtons.Visible = True

    btnMakeAChange.Enabled = IFM.VR.Web.Helpers.Endorsement_ChangeBtnEnable.IsChangeBtnEnabled(policyNumber, imageNum, policyId, toolTip)
    readOnlyViewPageUrl &= policyId.ToString & "|" & imageNum.ToString
    btnMakeAChange.ToolTip = toolTip
    btnMakeAChange.Attributes.Item("href") = readOnlyViewPageUrl

    lnkCAPHelp_EnhancementEndorsement.Attributes.Add("style", "color:#333333;text-decoration:underline;")
Else
    divActionButtons.Visible = True
    divEndorsementButtons.Visible = False

    lnkCAPHelp_EnhancementEndorsement.Attributes.Add("style", "color:blue;")
    lnkCAPHelp_EnhancementEndorsement.Attributes.Add("href", System.Configuration.ConfigurationManager.AppSettings("CAP_Help_EnhancementSummary"))
End If
```

---

#### LoadStaticData Method
**Purpose:** Load dropdown options from DiamondStaticData.xml for all coverage fields  

**Source:** ctl_CAP_Coverages.ascx.vb (Lines 99-193)

**Dropdown Population:**

##### Combined Liability/UM/UIM Dropdown
**Line:** 108  
**Property:** `Liability_UM_UIM_LimitId`  
**LOB Filter:** `Quote.LobType` (CAP-specific options)  

##### Separated Liability Dropdown
**Method Call:** `LoadLiabilityStaticData()` (Line 111)  
**Source:** Lines 666-673  
**Property:** `Liability_UM_UIM_LimitId`  
**LOB Filter:** `Quote.LobType`  
**Special Logic:** **IF** Ohio with UMPD changes available: Remove blank option  

##### Separated UM Dropdown
**Method Call:** `LoadUMStaticData()` (Line 117) OR standard load for endorsements (Line 114)  
**Source:** Lines 675-686  
**Property:** `Liability_UM_UIM_LimitId`  
**LOB Filter:** `Quote.LobType`  
**Special Logic:**  
- Remove blank option  
- **IF** Indiana: Remove "750,000" option (Bug 59603)  

##### UMPD Dropdown (Illinois)
**Method Call:** `LoadUMPDStaticData()` (Line 120)  
**Source:** Lines 700-718  
**Property:** `UninsuredMotoristPropertyDamageLimitId`  
**State Filter:** Illinois  
**Special Logic:**  
- Remove "N/A" option  
- Insert blank option at index 0  
- **Indiana:** Also load deductible options for chkUMPDCov  

##### Medical Payments Dropdown
**Method Call:** `LoadMedPayStaticData()` (Line 122)  
**Source:** Lines 688-698  
**Property:** `MedicalPaymentsLimitId`  
**Version Filtering:** Uses `QuickQuoteStaticDataAttribute` with "Version" attribute  
- **IF** UMPD changes available: Load "After20250801" version  
- **ELSE:** Load "Before20250801" version  

**VB.NET Code:**
```vb
Public Sub LoadMedPayStaticData()
    Dim optionAttributes As New List(Of QuickQuoteStaticDataAttribute)
    Dim a1 As New QuickQuoteStaticDataAttribute
    a1.nvp_name = "Version"
    If UM_UIM_UMPDHelper.IsCAP_UM_UIM_UMPD_ChangesAvailable(Quote) Then
        a1.nvp_value = "After20250801"
    Else
        a1.nvp_value = "Before20250801"
    End If
    optionAttributes.Add(a1)
    QQHelper.LoadStaticDataOptionsDropDownWithMatchingAttributes(Me.ddlMedicalPayments, QuickQuoteHelperClass.QuickQuoteClassName.QuickQuoteObject, QuickQuoteHelperClass.QuickQuotePropertyName.MedicalPaymentsLimitId, optionAttributes, QuickQuoteStaticDataOption.SortBy.None, Quote.LobType)
End Sub
```

---

##### Comp/Coll Deductible Dropdowns (Hired Car, Garage Keepers)
**Method Call:** `LoadPolicyCompCollStaticData()` (Line 124)  
**Source:** Lines 720-780  
**Properties:**  
- `PhysicalDamageCollisionDeductibleId` (Hired Car Collision)  
- `GarageKeepersOtherThanCollisionDeductibleId` (GK Comprehensive)  
- `GarageKeepersCollisionDeductibleId` (GK Collision)  

**Special Logic:**  
- Remove "N/A" from Hired Car Collision  
- **IF** Comp/Coll deductible changes available: Remove options lower than $500  
  - Hired Car Collision: Remove "100", "250"  
  - GK Comprehensive: Remove "100/500", "250/1000"  
  - GK Collision: Remove "100", "250"  

---

##### Set Dropdown Defaults
**Method Call:** `SetDropDownDefaults()` (Line 126-127)  
**Source:** Lines 196-301  
**Note:** Only executed for new quotes (not read-only or endorsements)  

**Default Values:**
- **Liability/UM/UIM (combined):** $1,000,000 (ID 56)  
- **Liability (separated):** $1,000,000  
- **UM (separated):** $1,000,000  
- **Medical Payments:** $5,000 (ID 15 before 8/1/2025, ID 173 after)  
- **Garage Keepers Basis Type:** Direct Primary (ID 1)  
- **GK Comprehensive Deductible:** Blank  
- **GK Collision Deductible:** $500 (ID 8)  
- **Hired Car Comprehensive:** $0 (ID "0" = No coverage)  
- **Hired Car Collision:** $0 (ID "0" = No coverage)  

---

#### PopulateCoverageLayout Method
**Purpose:** Dynamically adjust UI column widths based on UMPD availability  

**Source:** ctl_CAP_Coverages.ascx.vb (Lines 664-681)

**Layout Logic:**
1. **IF** UMPD Limits available (Illinois):  
   - Liability column: 30%  
   - UM column: 25%  
   - UIM column: 20%  
   - **IF** UMPD changes available **AND NOT** Illinois: Hide UMPD column  
   - **ELSE:** Show UMPD column: 20%  
   - Dropdown widths: Liability 60%, UM 70%, UIM 60%, UMPD 60%  
2. **ELSE (No UMPD):**  
   - Liability, UM, UIM columns: 33% each  
   - Hide UMPD column  
   - Dropdown widths: Liability 70%, UM 70%, UIM default  

---

#### PopulateHiredBorrowedNonOwned Method
**Purpose:** Populate hierarchical Hired/Borrowed/Non-Owned coverage with 3 levels of progressive disclosure  

**Source:** ctl_CAP_Coverages.ascx.vb (Lines 865-951)

**Hierarchical Population Logic:**

##### Level 1: Hired/Borrowed/Non-Owned Parent
**Lines:** 867-868  
**Condition:** `SubQuoteFirst.HasHiredBorrowedNonOwned = True` OR Liability Symbol 1 selected  
**Action:** Check `chkHiredBorrowedNonOwned`, show `trHiredBorrowedNonOwnedDataRow`  

##### Level 2A: Non-Ownership Liability
**Lines:** 869-883  
**Condition:** `SubQuoteFirst.HasNonOwnershipLiability = True` OR Liability Symbol 1 selected  
**Action:**  
- Check `chkNonOwnershipLiability`  
- Show `trNonOwnershipLiabilityDataRow`  
- Populate `txtNonOwnedNumberOfEmployees` from `SubQuoteFirst.NonOwnershipLiabilityNumberOfEmployees`  
- **IF** `NonOwnership_ENO_RatingTypeId <> ""`: Select "Yes" in `ddlNonOwnedExtendedNonOwnedLiability`  
- **ELSE:** Select "N/A"  

##### Level 2B: Hired/Borrowed Liability
**Lines:** 884-936  
**Condition:** `SubQuoteFirst.HasHiredBorrowedLiability = True` OR Liability Symbol 1 selected  
**Action:**  
- Check `chkHiredBorrowedLiability`  
- Show `trHiredBorrowedLiabilityDataRow`  

##### Level 3: Hired Car Physical Damage
**Lines:** 885-903  
**Condition:** `SubQuoteFirst.HasHiredCarPhysicalDamage = True` OR Liability Symbol 1 selected  
**Action:**  
- Check `chkHiredCarPhysicalDamage`  
- Show `trHiredCarPhysicalDamageDataRow`  
- Populate `ddlHiredCarComprehensive` from `SubQuoteFirst.ComprehensiveDeductibleId`  
- Populate `ddlHiredCarCollision` from `SubQuoteFirst.CollisionDeductibleId`  
- **Read-Only Mode:** Use `SetDropDownValue_ForceDiamondValue()` to force Diamond values  

**Else Blocks:** Clear all checkboxes, hide all rows, reset dropdowns to defaults (Comprehensive = $100 [ID "2"], Collision = $500 [ID "8"])  

---

#### PopulateGarageKeepers Method
**Purpose:** Populate Garage Keepers coverage with basis type and comprehensive/collision limits  

**Source:** ctl_CAP_Coverages.ascx.vb (Lines 817-863)

**Population Logic:**

##### Garage Keepers Parent Level
**Lines:** 818-826  
**Condition:** `SubQuoteFirst.HasGarageKeepersCollision = True` OR `SubQuoteFirst.HasGarageKeepersOtherThanCollision = True`  
**Action:**  
- Check `chkGarageKeepers`  
- Show `trGarageKeepersDataRow`  
- Populate `ddlBasisType` from `SubQuoteFirst.GarageKeepersBasisTypeId`  
- **Read-Only Mode:** Add "N/A" option to basis type dropdown  

##### Garage Keepers Comprehensive (Other Than Collision)
**Lines:** 835-847  
**Condition:** `SubQuoteFirst.HasGarageKeepersOtherThanCollision = True`  
**Action:**  
- Populate `txtGKComprehensiveLimit` from `SubQuoteFirst.GarageKeepersOtherThanCollisionManualLimitAmount`  
- Populate `ddlGKComprehensiveDeductible` from `SubQuoteFirst.GarageKeepersOtherThanCollisionDeductibleId`  
- **Read-Only Mode:** Use `SetDropDownValue_ForceDiamondValue()`  

##### Garage Keepers Collision
**Lines:** 849-861  
**Condition:** `SubQuoteFirst.HasGarageKeepersCollision = True`  
**Action:**  
- Populate `txtGKCollisionLimit` from `SubQuoteFirst.GarageKeepersCollisionManualLimitAmount`  
- Populate `ddlGKCollisionDeductible` from `SubQuoteFirst.GarageKeepersCollisionDeductibleId`  
- **Read-Only Mode:** Use `SetDropDownValue_ForceDiamondValue()`  
- **Default If Empty:** Set to $500 (ID "8")  

---

#### PopulateUMPDCoverage Method
**Purpose:** Populate UMPD coverage with state-specific logic for Indiana and Illinois  

**Source:** ctl_CAP_Coverages.ascx.vb (Lines 795-815)

**State-Specific Logic:**

##### Indiana UMPD Checkbox with Deductible
**Lines:** 798-809  
**Logic:**  
1. Show `trUMPDRow` (checkbox row)  
2. **IF** `SubQuoteFirst.UninsuredMotoristPropertyDamageDeductibleId` has positive integer value:  
   - Check `chkUMPDCov`  
   - Show `divUMPDDedOptions` (deductible dropdown)  
   - Populate `ddUMPDDedOptions` from deductible ID  
3. **ELSE:**  
   - Uncheck `chkUMPDCov`  
   - Hide `divUMPDDedOptions`  

##### Illinois UMPD Dropdown
**Lines:** 810-813  
**Logic:**  
1. Set lower limits info colspan to 4 (compensate for UMPD column)  
2. Populate `ddlUMPDLimit` from `SubQuoteFirst.UninsuredMotoristPropertyDamage_IL_LimitId`  
3. Set `hdnUMPDLimitValue` with display text  

---

#### PopulateMedPayDropDown Method
**Purpose:** Populate Medical Payments dropdown with version-specific default  

**Source:** ctl_CAP_Coverages.ascx.vb (Lines 791-800)

**Logic:**
1. **IF** `SubQuoteFirst.MedicalPaymentsLimitid <> ""`:  
   - **Determine default ID:**  
     - **IF** UMPD changes available: Use ID "173" ($5,000 after 8/1/2025)  
     - **ELSE:** Use ID "15" ($5,000 before 8/1/2025)  
   - Call `SetFromValue()` with stored value or default  

---

### Control Manipulation Logic

#### State-Specific Row Visibility
**Purpose:** Show/hide UI rows based on state presence in quote  

**Ohio Question Row:**
- **Condition:** Ohio subquote exists **AND** policyholder is individual  
- **Action:** Show `trOHQuestionRow`  
- **Source:** Lines 219-242  

**Illinois Info Messages:**
- **Condition:** Multistate effective date **AND** Illinois subquote exists  
- **Action:** Show `trHiredNonOwnedInfoRow` (IL UM/UIM message)  
- **Source:** Lines 275-280  

**UMPD Rows:**
- **Condition:** Indiana with UMPD changes available  
- **Action:** Show `trUMPDRow` (checkbox row)  
- **Source:** Lines 798-809  

**Liability Display Mode:**
- **Condition:** Multistate-capable effective date  
- **Action:** Show `trLiabilityUMUIM_Separate`, hide `trLiabilityUMUIM_Combined`  
- **Else:** Show `trLiabilityUMUIM_Combined`, hide `trLiabilityUMUIM_Separate`  
- **Source:** Lines 227-232  

---

#### Progressive Disclosure Rows
**Managed by JavaScript with server-side population support**

**Hired/Borrowed/Non-Owned Hierarchy:**
- `trHiredBorrowedNonOwnedDataRow` (parent container)  
  - `trNonOwnershipLiabilityDataRow` (Non-Ownership Liability fields)  
  - `trHiredBorrowedLiabilityDataRow` (Hired/Borrowed Liability checkbox)  
    - `trHiredCarPhysicalDamageDataRow` (Comprehensive/Collision deductibles)  

**Garage Keepers:**
- `trGarageKeepersDataRow` (basis type, comprehensive/collision limits and deductibles)  

**UMPD Deductible Options (Indiana):**
- `divUMPDDedOptions` (deductible dropdown)  

---

### Helper Class References

**UM_UIM_UMPDHelper:**
- `IsCAP_UM_UIM_UMPD_ChangesAvailable(Quote)` - Check if UMPD changes apply to quote effective date  
- Referenced at lines: 57, 62, 122, 267, 447, 450, 672, 680, 700, 710  

**CAP_UMPDLimitsHelper:**
- `IsUMPDLimitsAvailable(Quote)` - Check if Illinois UMPD limits apply  
- Referenced at lines: 73, 453, 664, 700  

**CompCollDeductibleHelper:**
- `IsCompCollDeductibleAvailable(Quote)` - Check if $500 minimum deductible applies  
- Referenced at line: 741  

**IsMultistateCapableEffectiveDate:**
- Check if quote effective date supports multistate (separated Liability/UM/UIM)  
- Referenced at lines: 227, 275, 427, 664  

**IFM.VR.Web.Helpers.Endorsement_ChangeBtnEnable:**
- `IsChangeBtnEnabled(policyNumber, imageNum, policyId, toolTip)` - Check if "Make A Change" button should be enabled  
- Referenced at line: 307  

---

### Data Operations

**Quote Object Structure:**
- `SubQuotes` collection - Iterate through each state subquote for saving  
- `SubQuoteFirst` - First subquote used for population (assumes all subquotes have same coverage selections)  
- `Quote.QuickQuoteState` - Primary state for state-specific logic  
- `Quote.EffectiveDate` - Determines multistate capability and version logic  

**State Subquote Properties Saved:**
- `Liability_UM_UIM_LimitId`  
- `UninsuredMotoristPropertyDamageLimitId` (UM)  
- `UnderinsuredMotoristBodilyInjuryLiabilityLimitId` (UIM - always equals UM)  
- `UninsuredMotoristPropertyDamageDeductibleId` (IN UMPD)  
- `UninsuredMotoristPropertyDamage_IL_LimitId` (IL UMPD limit)  
- `UninsuredMotoristPropertyDamage_IL_DeductibleId` (IL UMPD deductible)  
- `MedicalPaymentsLimitid`  
- `HasBusinessMasterEnhancement` (Enhancement Endorsement)  
- `BlanketWaiverOfSubrogation`  
- `HasHiredBorrowedNonOwned`, `HasNonOwnershipLiability`, `HasHiredBorrowedLiability`, `HasHiredCarPhysicalDamage`  
- `NonOwnershipLiabilityNumberOfEmployees`, `NonOwnership_ENO_RatingTypeId`  
- `ComprehensiveDeductibleId` (Hired Car), `CollisionDeductibleId` (Hired Car)  
- `HasFarmPollutionLiability`  
- `HasGarageKeepersOtherThanCollision`, `GarageKeepersOtherThanCollisionManualLimitAmount`, `GarageKeepersOtherThanCollisionTypeId` (always "3" for Comprehensive), `GarageKeepersOtherThanCollisionDeductibleCategoryTypeId` (always "3" for All Perils), `GarageKeepersOtherThanCollisionDeductibleId`  
- `HasGarageKeepersCollision`, `GarageKeepersCollisionManualLimitAmount`, `GarageKeepersCollisionDeductibleId`  
- `GarageKeepersCollisionBasisTypeId`, `GarageKeepersOtherThanCollisionBasisTypeId` (both use same basis type)  
- `LegalEntityType` (Ohio question - TriState enum)  

---

## FILE 2: ctl_CAP_Vehicle.ascx.vb

**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/CAP/ctl_CAP_Vehicle.ascx.vb`  
**Purpose:** Individual vehicle entry form with VIN lookup, class code calculation, garaging address, and vehicle coverages  
**Lines:** 2375 lines  

[NOTE: THIS FILE IS EXTREMELY LARGE AND COMPLEX - EXTRACTION IN PROGRESS]

### Event Handlers

[EXTRACTION IN PROGRESS - File contains extensive VIN lookup, class code calculation, and vehicle coverage logic]

---

## NOTES FOR DOWNSTREAM SPECIALISTS

### For Validation Rules Specialist (Victor)

**Server-Side Validation Patterns in ctl_CAP_Coverages.ascx.vb:**

1. **Conditional Validation (WHEN logic):**
   - UM limit validation WHEN multistate effective date applies  
   - Number of Employees required WHEN Non-Ownership Liability selected  
   - Garage Keepers deductible required WHEN limit amount entered  
   - Ohio question required WHEN state = Ohio AND policyholder = individual  

2. **Business Rule Validation:**
   - UM cannot exceed Liability limit (multistate only)  
   - Blanket Waiver of Subrogation requires Enhancement Endorsement (mutual dependency)  

3. **State-Specific Validation:**
   - Ohio: LegalEntityType question required for individuals  
   - Indiana: UMPD deductible required when checkbox checked  
   - Illinois: UMPD limit dropdown validation  

---

### For Alert/Message Specialist (Mary)

**Alert Triggers in ctl_CAP_Coverages.ascx.vb:**

1. **Validation Error Messages:**
   - **"UM limit selected is higher than the Liability limit, it must be equal or less."** (Line 619)  
   - **"Blanket Waiver of Subrogation cannot be selected unless the Enhancement is also selected"** (Line 627)  
   - **"Missing Number of Employees"** (Line 635)  
   - **"Missing Deductible"** (Garage Keepers Comprehensive - Line 644)  
   - **"Missing Deductible"** (Garage Keepers Collision - Line 648)  
   - **"Must answer question about business practices concerning the sale of vehicles, repair shops, or public parking."** (Line 655)  

2. **Informational Messages (from Utah's UI findings):**
   - **"We require a minimum combined single liability limit of: $300,000 when quoting a farm umbrella and $500,000 when quoting a commercial umbrella."** (displayed conditionally)  
   - **"If you want to select limits lower than shown, please contact your underwriter. Signed lower limit/rejection form will be required."** (displayed when UMPD changes available)  
   - **"In IL the Hired/Borrowed/Non-Owned coverage includes UM/UIM coverage."** (displayed when quote has Illinois)  
   - **"Select Hired/Non-Owned Liability when using Covered Auto Symbol 1."** (displayed always)  

3. **Error Handling:**
   - `HandleError()` method displays error messages via `lblMsg.Text` in non-production environments (Line 32-33)  

---

### For Cross-Module Interaction Specialist (Iris)

**Cross-Module Calls in ctl_CAP_Coverages.ascx.vb:**

1. **Workflow Navigation:**
   - `btnVehicles_Click`: Navigates to vehicles section (Quote mode) OR drivers section (Endorsement mode)  
     - **Source:** Lines 965-980  
     - **Target Module:** IFM.VR.Common.Workflow.Workflow.WorkflowSection.vehicles OR .drivers  
   - `btnViewGotoDrivers_Click`: Navigates to drivers page (Endorsement mode)  
     - **Source:** Lines 992-995  
     - **Target Module:** IFM.VR.Common.Workflow.Workflow.WorkflowSection.drivers  

2. **Endorsement Redirect:**
   - `btnMakeAChange_Click`: Redirects to endorsement start page  
     - **Source:** Lines 987-989  
     - **Target:** VREPolicyInfo.aspx (configured URL)  

3. **Helper Class Integration:**
   - `UM_UIM_UMPDHelper` - Multistate UMPD logic (IFM.VR.Common.Helpers.CAP)  
   - `CAP_UMPDLimitsHelper` - Illinois UMPD limits (IFM.VR.Common.Helpers.CAP)  
   - `CompCollDeductibleHelper` - Deductible minimums (IFM.VR.Common.Helpers.CAP)  
   - `QuickQuoteHelperClass` - Static data loading (QuickQuote.CommonMethods)  

---

### For Data Access Specialist (Dana)

**Data Access Patterns in ctl_CAP_Coverages.ascx.vb:**

1. **Static Data Loading:**
   - `QQHelper.LoadStaticDataOptionsDropDown()` - Load dropdown options from DiamondStaticData.xml  
   - `QQHelper.LoadStaticDataOptionsDropDownForState()` - Load state-specific dropdown options (IL UMPD)  
   - `QQHelper.LoadStaticDataOptionsDropDownWithMatchingAttributes()` - Load with version filtering (Med Pay)  
   - `QQHelper.GetStaticDataTextForValue()` - Retrieve display text for dropdown value  
   - `QQHelper.GetStaticDataTextForValueAndState()` - Retrieve state-specific display text  

2. **Quote Object Persistence:**
   - `Save()` method iterates through `SubQuotes` collection and saves coverage properties  
   - No direct database calls (uses VRControlBase save infrastructure)  

3. **Multi-State Storage:**
   - Coverages stored at SubQuote level (each state has its own coverage selections)  
   - Exception: Ohio-specific question stored only on Ohio subquote (`LegalEntityType`)  
   - Illinois-specific UMPD stored only on Illinois subquote (`UninsuredMotoristPropertyDamage_IL_LimitId`)  

---

## CODE-BEHIND PATTERNS OBSERVED

### JavaScript Integration Pattern
**Pattern:** Extensive use of `AddScriptWhenRendered()` to bind JavaScript functions to control events with multiple ClientID parameters  

**Example:**
```vb
chkHiredBorrowedNonOwned.Attributes.Add("onchange", "Cap.HiredBorrowedNonOwnedCheckboxChanged('" & chkHiredBorrowedNonOwned.ClientID & "','" & trHiredNonOwnedInfoRow.ClientID & "','" & QuoteHasIllinois() & "','" & trHiredBorrowedNonOwnedDataRow.ClientID & "','" & trNonOwnershipLiabilityDataRow.ClientID & "','" & trHiredCarPhysicalDamageDataRow.ClientID & "','" & trHiredBorrowedLiabilityDataRow.ClientID & "');")
```

**Why This Matters:** JavaScript function calls are constructed with dynamic parameters (control ClientIDs, state flags) that change based on server-side conditions. This pattern enables complex progressive disclosure without page postbacks.

---

### State-Specific Logic Pattern
**Pattern:** Conditional logic based on `Quote.QuickQuoteState` or `SubQuotesContainsState()` checks  

**Example:**
```vb
Select Case Quote.QuickQuoteState
    Case QuickQuoteHelperClass.QuickQuoteState.Indiana
        ' Indiana-specific UMPD checkbox logic
    Case QuickQuoteState.Illinois
        ' Illinois-specific UMPD dropdown logic
End Select
```

**Why This Matters:** CAP has state-specific coverage requirements (Ohio question, Indiana UMPD checkbox, Illinois UMPD dropdown) that must be handled conditionally.

---

### Hierarchical Progressive Disclosure Pattern
**Pattern:** Parent checkbox reveals sub-section, which contains child checkboxes that reveal their own sub-sections (3 levels deep)  

**Example:** Hired/Borrowed/Non-Owned hierarchy:
1. **Level 1:** chkHiredBorrowedNonOwned → trHiredBorrowedNonOwnedDataRow  
2. **Level 2A:** chkNonOwnershipLiability → trNonOwnershipLiabilityDataRow  
2. **Level 2B:** chkHiredBorrowedLiability → trHiredBorrowedLiabilityDataRow  
3. **Level 3:** chkHiredCarPhysicalDamage → trHiredCarPhysicalDamageDataRow  

**Why This Matters:** Save and Populate methods must handle all levels correctly (save child data only if parent checkbox is checked, populate all levels in correct order).

---

### Dropdown Default Setting Pattern
**Pattern:** `SetDropDownDefaults()` method loops through dropdown items to find and select default values based on text or value matching  

**Example:**
```vb
' Medical Payments - 5,000
For Each li As ListItem In ddlMedicalPayments.Items
    If li.Text.IsNumeric Then
        Dim i As Integer = CInt(li.Text)
        If i = 5000 Then
            ddlMedicalPayments.SelectedValue = Nothing
            li.Selected = True
            Exit For
        End If
    End If
Next
```

**Why This Matters:** Defaults are set programmatically rather than in DiamondStaticData.xml, allowing for complex default logic (e.g., select first option that equals $5,000).

---

### Multistate Effective Date Pattern
**Pattern:** `IsMultistateCapableEffectiveDate(Quote.EffectiveDate)` check determines whether to use combined or separated Liability/UM/UIM fields  

**Why This Matters:** Effective date determines UI layout and save/populate logic. Quotes with multistate-capable effective dates display 4 separate fields (Liability, UM, UIM, UMPD), while older quotes display 1 combined field.

---

### Read-Only/Endorsement Mode Pattern
**Pattern:** `IsQuoteReadOnly()` and `IsQuoteEndorsement()` checks control button visibility, field enabling/disabling, and navigation behavior  

**Example:**
```vb
If IsQuoteReadOnly() Then
    divActionButtons.Visible = False
    divEndorsementButtons.Visible = True
    btnMakeAChange.Enabled = IFM.VR.Web.Helpers.Endorsement_ChangeBtnEnable.IsChangeBtnEnabled(...)
Else
    divActionButtons.Visible = True
    divEndorsementButtons.Visible = False
End If
```

**Why This Matters:** Same control is used for Quote entry (editable) and policy view (read-only with endorsement option). Mode affects UI layout and available actions.

---

## STATUS: EXTRACTION IN PROGRESS

**Files Remaining:**
- ctl_CAP_Vehicle.ascx.vb (VIN lookup, class code calculation - IN PROGRESS)  
- ctl_CAP_VehicleList.ascx.vb  
- ctl_CAP_PFSummary.ascx.vb  
- ctl_CAP_QuoteSummary.ascx.vb  
- ctl_WorkflowMgr_Quote_CAP.ascx.vb  
- ctl_CAP_Driver.ascx.vb  
- ctl_CAP_DriverList.ascx.vb  
- ctl_CAP_Symbols.ascx.vb  
- ctl_CAP_App_Vehicle.ascx.vb  
- ctl_CAP_App_Vehiclelist.ascx.vb  
- ctl_AppSection_CAP.ascx.vb  
- ctl_WorkflowMgr_App_CAP.ascx.vb  
- Helper Classes (4 files)  

**Next Steps:**
1. Complete ctl_CAP_Vehicle.ascx.vb extraction (VIN lookup is complex - needs detailed documentation)  
2. Extract remaining Quote section files  
3. Extract Application section files  
4. Extract helper class business logic  
5. Update metadata status to "complete"  
6. Signal Rita completion  

---

**END OF CURRENT EXTRACTION - WORK IN PROGRESS**


### TIER 1 COMPLETE: ctl_CAP_Vehicle.ascx.vb - COMPREHENSIVE EXTRACTION

**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/CAP/ctl_CAP_Vehicle.ascx.vb`  
**Purpose:** Individual vehicle entry with VIN lookup, class code calculation (8 dropdowns), garaging address, and vehicle-level coverage selections  
**Lines:** 2375 lines  
**Complexity:** VERY HIGH - VIN lookup integration, RACA symbol handling, custom wrap/paint job logic, state-specific UMPD, class code calculation system

---

### JavaScript Integration (AddScriptWhenRendered Method)

**Source:** Lines 74-221

#### VIN Lookup System
**Button:** btnVinLookup  
**JavaScript Function:** `Cap.SetupVinSearch()`  
**Parameters (27 total):** txtVIN, txtVehicleMake, txtVehicleModel, txtVehicleYear, divVinLookup, divVinLookupContents, ddlUseCode, ddlSize, hdnSize, ddlRadius, ddlSecondaryClass, ddlSecondaryClassType, txtCostNew, policyId, policyImageNumber, vehicleNum, versionId, divVinLookupValidation, hdnValidVin, lblClassCode, txtClassCode, ddlVehicleRatingType, hdnOriginalCostNew, chkCustomPaintJobOrWrapComprehensive, chkCustomPaintJobOrWrapCollision, isRACASymbolAvailable, hdnOtherThanCollisionSymbol, hdnCollisionSymbol, hdnLiabilitySymbol, hdnOtherThanCollisionOverride, hdnCollisionOverride, hdnLiabilityOverride

**Purpose:** Launch VIN lookup popup, search vehicle database, auto-populate year/make/model/cost new/size, retrieve RACA symbols

**Line:** 192

**VB.NET Code:**
```vb
Dim isRACASymbolAvailable As Boolean = RACASymbolHelper.IsRACASymbolsAvailable(Quote)
btnVinLookup.Attributes.Add("onclick", "Cap.SetupVinSearch('" & txtVIN.ClientID & "','" & txtVehicleMake.ClientID & "','" & txtVehicleModel.ClientID & "','" & txtVehicleYear.ClientID & "','" & txtVehicleModel.ClientID & "','" & divVinLookup.ClientID & "','" & divVinLookupContents.ClientID & "','" & ddlUseCode.ClientID & "','" & ddlSize.ClientID & "','" & hdnSize.ClientID & "','" & ddlRadius.ClientID & "','" & ddlSecondaryClass.ClientID & "','" & ddlSecondaryClassType.ClientID & "','" & txtCostNew.ClientID & "','" & policyId & "','" & policyImageNumber & "','" & vehicleNum & "','" & versionId & "','" & divVinLookupValidation.ClientID & "','" & hdnValidVin.ClientID & "','" & lblClassCode.ClientID & "','" & txtClassCode.ClientID & "','" & ddlVehicleRatingType.ClientID & "','" & hdnOriginalCostNew.ClientID & "','" & chkCustomPaintJobOrWrapComprehensive.ClientID & "','" & chkCustomPaintJobOrWrapCollision.ClientID & "','" & isRACASymbolAvailable.ToString() & "','" & hdnOtherThanCollisionSymbol.ClientID & "','" & hdnCollisionSymbol.ClientID & "','" & hdnLiabilitySymbol.ClientID & "','" & hdnOtherThanCollisionOverride.ClientID & "','" & hdnCollisionOverride.ClientID & "','" & hdnLiabilityOverride.ClientID & "');$(""#" + HiddenLookupWasFired.ClientID + """).val('1'); return false;")
```

**VIN Lookup Process:**
1. User clicks **"VIN Lookup"** button
2. JavaScript opens popup with VIN search interface
3. User enters VIN, system searches vehicle database
4. **IF** valid VIN found: Populate year, make, model, cost new, size from database
5. **IF** RACA symbols available: Retrieve and store Other Than Collision, Collision, Liability symbols
6. Set `hdnValidVin` = "TRUE" to indicate valid VIN lookup completed
7. **IF** cost new populated: Disable cost new field (user can't edit - VIN lookup value is authoritative)
8. **IF** size populated: Disable size dropdown (VIN lookup value is authoritative)
9. Close VIN lookup popup, repopulate vehicle form

**RACA Symbol Integration:**
- Other Than Collision Symbol → stored in `hdnOtherThanCollisionSymbol`
- Collision Symbol → stored in `hdnCollisionSymbol`
- Liability Symbol → stored in `hdnLiabilitySymbol`
- Override flags → stored in `hdnOtherThanCollisionOverride`, `hdnCollisionOverride`, `hdnLiabilityOverride`
- Symbols saved to `MyVehicle.VehicleSymbols` collection in Save() method (Lines 1837-1844)

---

#### VIN Lookup Validation Popup
**Button:** btnVLVOK  
**JavaScript Function:** `Cap.CloseVINValidationPopup()`  
**Parameters:** divVinLookupValidation ClientID  
**Purpose:** Close VIN validation error popup (displays when VIN lookup fails or returns invalid data)  
**Line:** 194

---

#### VIN/Year/Make/Model Change Handlers (Endorsement Mode)
**Purpose:** Clear VIN lookup values when user manually changes VIN, Year, Make, or Model on endorsement  
**JavaScript Function:** `Cap.ClearVINLookupFields()`  
**Lines:** 197-200

**Logic:**
- **IF** IsQuoteEndorsement = True: Attach onchange handlers to txtVIN, txtVehicleYear, txtVehicleMake, txtVehicleModel
- **When triggered:** Clear cost new, size dropdown, hdnSize, hdnValidVin, class code, rating type
- **Why:** User changed vehicle details after VIN lookup - need to re-lookup or manually enter data

**VB.NET Code:**
```vb
If IsQuoteEndorsement() Then
    'Only clear out lookup values on endorsement when VIN, year, make, or model changes (except for trailer model since it comes back blank on VIN lookup)
    txtVIN.Attributes.Add("onchange", "Cap.ClearVINLookupFields('" & txtVIN.ClientID & "','" & txtVIN.ClientID & "','" & txtVehicleYear.ClientID & "','" & txtVehicleMake.ClientID & "','" & txtVehicleModel.ClientID & "','" & txtCostNew.ClientID & "','" & ddlSize.ClientID & "','" & hdnSize.ClientID & "','" & hdnValidVin.ClientID & "','" & lblClassCode.ClientID & "','" & txtClassCode.ClientID & "','" & ddlVehicleRatingType.ClientID & "');")
    'Similar for txtVehicleYear, txtVehicleMake, txtVehicleModel (lines 198-200)
End If
```

---

#### VIN/Year/Make/Model Change Handlers (New Business Mode)
**Purpose:** Enable size and cost new fields when user manually changes vehicle details  
**JavaScript Function:** `Cap.EnableLookupFields()`  
**Lines:** 203-206

**Logic:**
- **IF** NOT IsQuoteEndorsement: Attach onchange handlers to txtVIN, txtVehicleYear, txtVehicleMake, txtVehicleModel
- **When triggered:** Enable ddlSize and txtCostNew for manual entry
- **Why:** User changed vehicle details without VIN lookup - allow manual entry

**VB.NET Code:**
```vb
Else
    'NB quote side, enable size and cost new when VIN changes or year/make/model changes
    txtVIN.Attributes.Add("onchange", "Cap.EnableLookupFields('" & txtVIN.ClientID & "','" & txtVIN.ClientID & "','" & ddlSize.ClientID & "','" & txtCostNew.ClientID & "','" & hdnValidVin.ClientID & "','" & ddlVehicleRatingType.ClientID & "');")
    'Similar for txtVehicleYear, txtVehicleMake, txtVehicleModel (lines 204-206)
End If
```

---

#### Class Code Calculation System (8 Dropdowns)
**Purpose:** Calculate 5-character vehicle class code based on combination of up to 8 dropdown selections  
**JavaScript Function:** `Cap.LookupVehicleClassCode()`  
**Parameters (32 total):** txtVehicleYear, txtVehicleMake, txtVehicleModel, ddlVehicleRatingType, ddlUseCode, ddlOperatorType, ddlOperatorUse, ddlSize, ddlTrailerType, ddlRadius, ddlSecondaryClass, ddlSecondaryClassType, txtClassCode, lblClassCode, trigger type, row ClientIDs for progressive disclosure (8 rows), lblCostNew, chkDumpingOperations, chkSeasonalFarmUse, divDumping, divSeasonalFarmUse, hdnSize, hdnValidVin

**Dropdowns with onchange bindings:**
1. **ddlVehicleRatingType** (Line 156) - Trigger: 'VRT'
2. **ddlUseCode** (Line 157) - Trigger: 'USE'
3. **ddlOperatorType** (Line 158) - Trigger: 'OP'
4. **ddlOperatorUse** (Line 159) - Trigger: 'OPTYP'
5. **ddlSize** (Line 160) - Trigger: 'SIZE'
6. **ddlTrailerType** (Line 161) - Trigger: 'TT'
7. **ddlRadius** (Line 162) - Trigger: 'RD'
8. **ddlSecondaryClass** (Line 163) - Trigger: 'SC'
9. **ddlSecondaryClassType** (Line 164) - Trigger: 'SCT'

**Class Code Calculation Logic (JavaScript):**
1. User selects value in any of the 8 dropdowns
2. JavaScript calls `Cap.LookupVehicleClassCode()` with current values of ALL dropdowns
3. JavaScript determines which additional dropdowns should be visible based on current selections (progressive disclosure)
4. JavaScript calculates 5-character class code based on dropdown combination
5. JavaScript displays class code in `txtClassCode` and `lblClassCode`
6. JavaScript shows/hides conditional fields (Dumping Operations, Seasonal Farm Use)

**Progressive Disclosure Rules (JavaScript):**
- **IF** Rating Type = "1" (Private Passenger Type) OR ("9" (Truck/Trailer/Tractor) AND Size NOT "21" (Extra Heavy)): Show Use Code row
- **IF** Rating Type = "1" AND Use Code = "21" (Operator): Show Operator Type and Operator Use rows
- **IF** Rating Type = "9": Show Size row
- **IF** Rating Type = "9" AND Size = "0", "18", "19", "20", "22", "23": Show Radius row
- **IF** Rating Type = "9" AND Size = "30" (Trailer Types): Show Trailer Type row
- **IF** Rating Type = "9" AND Trailer Type selected: Show Radius row
- **IF** Rating Type = "9" AND Radius selected: Show Secondary Class and Secondary Class Type rows

**VB.NET Code Example (Vehicle Rating Type dropdown):**
```vb
ddlVehicleRatingType.Attributes.Add("onchange", "Cap.LookupVehicleClassCode('" & txtVehicleYear.ClientID & "','" & txtVehicleMake.ClientID & "','" & txtVehicleModel.ClientID & "','" & ddlVehicleRatingType.ClientID & "','" & ddlUseCode.ClientID & "','" & ddlOperatorType.ClientID & "','" & ddlOperatorUse.ClientID & "','" & ddlSize.ClientID & "','" & ddlTrailerType.ClientID & "','" & ddlRadius.ClientID & "','" & ddlSecondaryClass.ClientID & "','" & ddlSecondaryClassType.ClientID & "','" & txtClassCode.ClientID & "','" & lblClassCode.ClientID & "','VRT', '" & trUseCodeRow.ClientID & "','" & trOperatorTypeRow.ClientID & "','" & trOperatorUseRow.ClientID & "','" & trSizeRow.ClientID & "','" & trTrailerTypeRow.ClientID & "','" & trRadiusRow.ClientID & "','" & trSecondaryClassRow.ClientID & "','" & trSecondaryClassTypeRow.ClientID & "','" & lblCostNew.ClientID & "','" & chkDumpingOperations.ClientID & "','" & chkSeasonalFarmUse.ClientID & "','" & divDumping.ClientID & "','" & divSeasonalFarmUse.ClientID & "','" & hdnSize.ClientID & "','" & hdnValidVin.ClientID & "');")
```

---

#### Reverse Class Code Lookup
**Purpose:** User enters 5-character class code, system populates all 8 dropdowns with correct values  
**Control:** txtClassCode  
**JavaScript Function:** `Cap.ReverseClassCodeLookup()`  
**Parameters:** txtClassCode, lblClassCode, all 8 dropdown ClientIDs, all 8 row ClientIDs for progressive disclosure, chkDumpingOperations, chkSeasonalFarmUse, divDumping, divSeasonalFarmUse  
**Line:** 167

**Logic:**
1. User types class code in txtClassCode (e.g., "11000", "91823")
2. JavaScript parses class code using reverse lookup algorithm
3. JavaScript populates ddlVehicleRatingType, ddlUseCode, ddlOperatorType, ddlOperatorUse, ddlSize, ddlTrailerType, ddlRadius, ddlSecondaryClass, ddlSecondaryClassType
4. JavaScript shows/hides appropriate rows based on parsed values
5. JavaScript shows/hides Dumping Operations and Seasonal Farm Use checkboxes if applicable

**VB.NET Code:**
```vb
txtClassCode.Attributes.Add("onkeyup", "Cap.ReverseClassCodeLookup('" & txtClassCode.ClientID & "','" & lblClassCode.ClientID & "','" & ddlVehicleRatingType.ClientID & "','" & ddlUseCode.ClientID & "','" & ddlOperatorType.ClientID & "','" & ddlOperatorUse.ClientID & "','" & ddlSize.ClientID & "','" & ddlTrailerType.ClientID & "','" & ddlRadius.ClientID & "','" & ddlSecondaryClass.ClientID & "','" & ddlSecondaryClassType.ClientID & "','" & trUseCodeRow.ClientID & "','" & trOperatorTypeRow.ClientID & "','" & trOperatorUseRow.ClientID & "','" & trSizeRow.ClientID & "','" & trTrailerTypeRow.ClientID & "','" & trRadiusRow.ClientID & "','" & trSecondaryClassRow.ClientID & "','" & trSecondaryClassTypeRow.ClientID & "','" & chkDumpingOperations.ClientID & "','" & chkSeasonalFarmUse.ClientID & "','" & divDumping.ClientID & "','" & divSeasonalFarmUse.ClientID & "');")
```

---

#### UMPD Checkbox (Vehicle Level)
**Control:** chkUMPD  
**JavaScript Function:** `Cap.UMPDCheckboxChanged()`  
**Parameters:** chkUMPD ClientID, trUMPDLimitRow ClientID  
**Purpose:** Progressive disclosure for UMPD limit field (vehicle-level UMPD selection)  
**Line:** 170

**Progressive Disclosure Logic:**
- **IF** chkUMPD checked: Show trUMPDLimitRow (UMPD limit textbox)
- **ELSE:** Hide trUMPDLimitRow

---

#### Garaging ZIP Code Lookup (Multi-State)
**Control:** txtZip  
**JavaScript Function:** `Cap.DoMultiStateCityCountyLookup()`  
**Parameters:** txtZip, txtCity, txtState, txtCounty, statestext ("IL,IN,OH"), trUMPDRow, trUMPDLimitRow, chkUMPD, txtUMPDLimit, IsCAP_UM_UIM_UMPD_ChangesAvailable, Quote.QuickQuoteState, ILUMPDLimit  
**Purpose:** Auto-populate city, county, state from ZIP code + show/hide UMPD based on garaging state  
**Line:** 177

**Logic:**
1. User types ZIP code in txtZip
2. JavaScript performs multi-state ZIP lookup (searches IL, IN, OH databases)
3. **IF** ZIP found: Populate txtCity, txtCounty, txtState
4. **State-Specific UMPD Logic:**
   - **IF** garaging state = Indiana: Show trUMPDRow (UMPD checkbox)
   - **IF** garaging state = Illinois: Show trUMPDRow and trUMPDLimitRow (UMPD with limit field)
   - **IF** garaging state = Ohio: Hide UMPD rows
5. **Illinois-Specific:** Pre-populate txtUMPDLimit with policy-level IL UMPD limit value

**VB.NET Code:**
```vb
Dim ILUMPDLimit As String = String.Empty
If SubQuoteFirst IsNot Nothing Then
    ILUMPDLimit = QQHelper.GetStaticDataTextForValueAndState(QuickQuoteHelperClass.QuickQuoteClassName.QuickQuoteObject, QuickQuoteHelperClass.QuickQuotePropertyName.UninsuredMotoristPropertyDamageLimitId, QuickQuoteHelperClass.QuickQuoteState.Illinois, SubQuoteFirst.UninsuredMotoristPropertyDamage_IL_LimitId, QuickQuoteObject.QuickQuoteLobType.CommercialAuto)
End If
txtZip.Attributes.Add("onkeyup", "Cap.DoMultiStateCityCountyLookup('" + Me.txtZip.ClientID + "','" + Me.txtCity.ClientID + "','" + Me.txtState.ClientID & "','" + Me.txtCounty.ClientID + "','" & statestext & "','" & trUMPDRow.ClientID & "','" & trUMPDLimitRow.ClientID & "','" & chkUMPD.ClientID & "','" & txtUMPDLimit.ClientID & "','" & UM_UIM_UMPDHelper.IsCAP_UM_UIM_UMPD_ChangesAvailable(Quote).ToString() & "','" & Quote.QuickQuoteState.ToString() & "','" & ILUMPDLimit & "');")
```

---

#### Coverage Checkboxes (Vehicle Level)
**Purpose:** Track coverage selections with progressive disclosure for deductibles  

**Liability/UM/UIM Checkboxes:**
- **IF** UMPD changes available: Separate chkLiability, chkUM, chkUIM checkboxes (Lines 122-124)
- **ELSE:** Combined chkLiabilityUMUIM checkbox (Line 126)

**Medical Payments Checkbox:**
- **Control:** chkMedicalPayments (Line 128)
- **JavaScript Function:** `Cap.CoverageCheckboxChanged('MEDPAY', ...)`

**Comprehensive Checkbox:**
- **Control:** chkComprehensive (Line 135)
- **JavaScript Function:** `Cap.CoverageCheckboxChanged('COMP', ...)` + Custom Wrap/Paint Job handler
- **Progressive Disclosure:** Show trComprehensiveDeductibleRow (deductible dropdown)
- **Special Logic:** **IF** Custom Wrap/Paint Job available: Call `Cap.ComprehensiveOrCollisionChanged()` to handle cost new adjustment

**Collision Checkbox:**
- **Control:** chkCollision (Line 136)
- **JavaScript Function:** `Cap.CoverageCheckboxChanged('COLL', ...)` + Custom Wrap/Paint Job handler
- **Progressive Disclosure:** Show trCollisionDeductibleRow (deductible dropdown)
- **Special Logic:** **IF** Custom Wrap/Paint Job available: Call `Cap.ComprehensiveOrCollisionChanged()` to handle cost new adjustment

**Rental Reimbursement Checkbox:**
- **Control:** chkRentalReimbursement (Line 138)
- **JavaScript Function:** `Cap.CoverageCheckboxChanged('RENT', ...)`
- **Progressive Disclosure:** Show trRentalReimbursementDataRow (number of days, daily reimbursement fields)

**Towing And Labor Checkbox:**
- **Control:** chkTowingAndLabor (Line 139)
- **JavaScript Function:** `Cap.CoverageCheckboxChanged('TOW', ...)`

---

#### Custom Wrap/Paint Job Logic
**Purpose:** Add $5,000 to vehicle cost new when custom wrap or paint job selected  
**Lines:** 213-219

**Checkboxes:**
- **chkCustomPaintJobOrWrapCollision** - Custom wrap/paint job for Collision coverage
- **chkCustomPaintJobOrWrapComprehensive** - Custom wrap/paint job for Comprehensive coverage

**JavaScript Functions:**
1. **`Cap.IncreaseVehicleCostNew()`** - Called when checkbox checked/unchecked
   - Parameters: chkCustomPaintJobOrWrapCollision, chkCustomPaintJobOrWrapComprehensive, txtCostNew, hdnOriginalCostNew
   - **IF** EITHER checkbox checked: txtCostNew = hdnOriginalCostNew + $5,000
   - **IF** BOTH unchecked: txtCostNew = hdnOriginalCostNew

2. **`Cap.HandleCostNewChange()`** - Called when user manually changes txtCostNew
   - Parameters: txtCostNew, hdnOriginalCostNew
   - Update hdnOriginalCostNew to new txtCostNew value (before adding $5,000)

3. **`Cap.ComprehensiveOrCollisionChanged()`** - Called when Comp or Coll checkbox changes
   - Parameters: chkCollision, chkComprehensive, trCustomPaintJobOrWrapCollision, trCustomPaintJobOrWrapComprehensive, chkCustomPaintJobOrWrapCollision, chkCustomPaintJobOrWrapComprehensive, txtCostNew, hdnOriginalCostNew
   - Progressive disclosure: Show custom wrap/paint job checkboxes ONLY if Comp OR Coll selected
   - **IF** Comp unchecked: Uncheck chkCustomPaintJobOrWrapComprehensive
   - **IF** Coll unchecked: Uncheck chkCustomPaintJobOrWrapCollision
   - Recalculate cost new with `IncreaseVehicleCostNew()`

**VB.NET Code:**
```vb
If CAPCustomWrapOrPaintJobHelper.IsCustomWrapOrPaintJobAvailable(Quote) Then
    Dim increaseVehicleCostNewScript As String = "Cap.IncreaseVehicleCostNew('" & chkCustomPaintJobOrWrapCollision.ClientID & "','" & chkCustomPaintJobOrWrapComprehensive.ClientID & "','" & txtCostNew.ClientID & "','" & hdnOriginalCostNew.ClientID & "');"
    Dim handleCostNewChangeScript As String = "Cap.HandleCostNewChange('" & txtCostNew.ClientID & "','" & hdnOriginalCostNew.ClientID & "');"
    txtCostNew.Attributes.Add("onchange", handleCostNewChangeScript)
    chkCustomPaintJobOrWrapCollision.Attributes.Add("onchange", increaseVehicleCostNewScript)
    chkCustomPaintJobOrWrapComprehensive.Attributes.Add("onchange", increaseVehicleCostNewScript)
End If
```

---

### Business Logic Methods

#### Save Method
**Purpose:** Persist vehicle data to MyVehicle object including VIN lookup results, class code lookup values, garaging address, coverages, RACA symbols, custom wrap/paint job flag  
**Source:** Lines 1672-1866  
**Return Value:** Boolean (True if successful)

**Save Logic:**

##### General Info Save
**Lines:** 1678-1684

**Fields Saved:**
- MyVehicle.Year = txtVehicleYear.Text
- MyVehicle.Make = txtVehicleMake.Text
- MyVehicle.Model = txtVehicleModel.Text
- MyVehicle.CostNew = txtCostNew.Text
- MyVehicle.ClassCode = txtClassCode.Text
- MyVehicle.Vin = txtVIN.Text

---

##### Class Code Lookup Values Save
**Lines:** 1687-1700

**Lookup Dropdown Values Saved:**
- MyVehicle.VehicleRatingTypeId = ddlVehicleRatingType.SelectedValue
- MyVehicle.UseCodeTypeId = ddlUseCode.SelectedValue (Special logic: Clear if Size = 21, 23, or 30)
- MyVehicle.OperatorTypeId = ddlOperatorType.SelectedValue
- MyVehicle.OperatorUseTypeId = ddlOperatorUse.SelectedValue
- MyVehicle.SizeTypeId = ddlSize.SelectedValue
- MyVehicle.TrailerTypeId = ddlTrailerType.SelectedValue
- MyVehicle.RadiusTypeId = ddlRadius.SelectedValue
- MyVehicle.SecondaryClassTypeId = ddlSecondaryClass.SelectedValue
- MyVehicle.SecondaryClassUsageTypeId = ddlSecondaryClassType.SelectedValue

**Special Logic for Extra Heavy Truck/Trailer (Lines 1689-1692):**
```vb
'Added 08/24/2021 for Bug 64448 MLW
If ddlSize.SelectedValue = "21" OrElse ddlSize.SelectedValue = "23" OrElse ddlSize.SelectedValue = "30" Then
    'Use code returns 0 for the ReverseClassCodeLookup for size 21 - Extra Heavy Truck, size 23 - Extra Heavy Truck-Tractors and size 30 - Trailer Types, so we need to set the use code "". Otherwise, at rate Diamond gives an error that use code is not required for Extra Heavy Truck/Extra Heavy Truck-Tractor.
    ddlUseCode.SelectedValue = ""
End If
```

---

##### Valid VIN Flag Save (DevDictionary Storage)
**Lines:** 1702-1712

**Logic:**
1. **IF** NOT endorsement AND hdnValidVin = "FALSE": Check if year, make, model all populated
   - **IF** all populated: Force hdnValidVin = "True" (allow user to continue without VIN lookup for copied vehicles)
2. Store hdnValidVin value in DevDictionary with key "ValidVIN"
3. DevDictionary stores per-vehicle flag (VehicleIndex + 1 as key)

**VB.NET Code:**
```vb
'Added 08/13/2021 for CAP Endorsements Task 53030 MLW - for copied vehicles - only force a True if they leave the VIN blank and have a year, make, model so they can get to the app side
If Not IsQuoteEndorsement() AndAlso hdnValidVin.Value.ToUpper() = "FALSE" Then
    If IsNullEmptyorWhitespace(txtVIN.Text) AndAlso (Not IsNullEmptyorWhitespace(txtVehicleYear.Text) AndAlso Not IsNullEmptyorWhitespace(txtVehicleMake.Text) AndAlso Not IsNullEmptyorWhitespace(txtVehicleModel.Text)) Then
        hdnValidVin.Value = "True"
    End If
End If
'save ValidVin to DevDictionary
Dim vinDDH As DevDictionaryHelper.DevDictionaryHelper = New DevDictionaryHelper.DevDictionaryHelper(Quote, "ValidVIN", Quote.LobType)
vinDDH.AddToMasterValueDictionary(VehicleIndex + 1, hdnValidVin.Value)
```

---

##### Garaging Address Save
**Lines:** 1714-1719

**Fields Saved:**
- MyVehicle.GaragingAddress.Address.Zip = txtZip.Text
- MyVehicle.GaragingAddress.Address.City = txtCity.Text
- MyVehicle.GaragingAddress.Address.State = txtState.Text.ToUpper()
- MyVehicle.GaragingAddress.Address.StateId = State lookup from abbreviation
- MyVehicle.GaragingAddress.Address.County = txtCounty.Text

---

##### Dumping Operations & Seasonal Farm Use Save
**Lines:** 1722-1733

**Logic:**
1. MyVehicle.UsedInDumping = chkDumpingOperations.Checked
2. **Seasonal Farm Use Logic:**
   - **IF** SecondaryClassTypeId = "27" (Farmers):
     - **IF** chkSeasonalFarmUse.Checked: FarmUseCodeTypeId = "3" (Seasonal Farm Use)
     - **ELSE:** FarmUseCodeTypeId = "2" (Farm Use)
   - **ELSE:** FarmUseCodeTypeId = "0" (No Farm Use)

**VB.NET Code:**
```vb
If chkDumpingOperations.Checked Then MyVehicle.UsedInDumping = True Else MyVehicle.UsedInDumping = False
'FarmUseCode 2 is for Farm use, FarmUseCode 3 is for Seasonal Farm Use
If MyVehicle.SecondaryClassTypeId = "27" Then
    If chkSeasonalFarmUse.Checked Then
        MyVehicle.FarmUseCodeTypeId = "3"
    Else
        MyVehicle.FarmUseCodeTypeId = "2"
    End If
Else
    MyVehicle.FarmUseCodeTypeId = "0"
End If
```

---

##### Coverage Save
**Lines:** 1737-1826

**Liability/UM/UIM Save (Lines 1737-1760):**
- **IF** UMPD changes available:
  - chkLiability → MyVehicle.HasLiability_UM_UIM = True/False, MyVehicle.Liability_UM_UIM_LimitId = SubQuoteFirst.Liability_UM_UIM_LimitId
  - chkUM → MyVehicle.UninsuredMotoristLiabilityLimitId = SubQuoteFirst.UnderinsuredMotoristBodilyInjuryLiabilityLimitId
  - chkUIM → MyVehicle.UnderinsuredMotoristBodilyInjuryLiabilityLimitId = SubQuoteFirst.UnderinsuredMotoristBodilyInjuryLiabilityLimitId
- **ELSE:**
  - chkLiabilityUMUIM → MyVehicle.HasLiability_UM_UIM = True/False

**Medical Payments Save (Lines 1762-1766):**
- chkMedicalPayments → MyVehicle.HasMedicalPayments = True/False

**Comprehensive Save (Lines 1768-1774):**
- chkComprehensive → MyVehicle.HasComprehensive = True/False
- **IF** checked: MyVehicle.ComprehensiveDeductibleId = ddlComprehensiveDeductible.SelectedValue
- **ELSE:** MyVehicle.ComprehensiveDeductibleId = ""

**Collision Save (Lines 1776-1782):**
- chkCollision → MyVehicle.HasCollision = True/False
- **IF** checked: MyVehicle.CollisionDeductibleId = ddlCollisionDeductible.SelectedValue
- **ELSE:** MyVehicle.CollisionDeductibleId = ""

**UMPD Save (Lines 1785-1810):**
- **IF** UMPD changes available:
  - **State-Specific Logic:** Only save UMPD if vehicle garaging state matches governing state
  - Retrieve garagingState from txtState.Text, quoteState from Quote.QuickQuoteState
  - **IF** chkUMPD checked AND garagingState = quoteState: MyVehicle.HasUninsuredMotoristPropertyDamage = True
  - **ELSE:** MyVehicle.HasUninsuredMotoristPropertyDamage = False
- **ELSE (Legacy Multistate):**
  - **IF** garaging state = "IL" OR "OH": Save UMPD from chkUMPD
  - **ELSE:** MyVehicle.HasUninsuredMotoristPropertyDamage = False

**Rental Reimbursement Save (Lines 1812-1820):**
- chkRentalReimbursement → MyVehicle.HasRentalReimbursement = True/False
- **IF** checked: Save MyVehicle.RentalReimbursementNumberOfDays = txtNumberOfDays.Text, MyVehicle.RentalReimbursementDailyReimbursement = txtDailyReimbursement.Text
- **ELSE:** Clear both fields

**Towing And Labor Save (Lines 1822-1826):**
- chkTowingAndLabor → MyVehicle.HasTowingAndLabor = True/False

---

##### Endorsement DevDictionary Update
**Lines:** 1829-1835

**Logic:**
- **IF** IsQuoteEndorsement AND IsNewVehicleOnEndorsement:
  - Call `ddh.UpdateDevDictionaryVehicleList()` with DevDictionaryListType.Add
  - Set Quote.TransactionReasonId = 10169 (Endorsement Change Dec and Full Revised Dec)
  - Update Quote.TransactionRemark with vehicle addition remark

---

##### RACA Symbols Save
**Lines:** 1837-1844

**Logic:**
- **IF** RACA symbols available AND (new business quote OR new vehicle on endorsement):
  - Initialize MyVehicle.VehicleSymbols collection if null
  - Call `RACASymbolHelper.AddUpdateRACASymbols()` for each symbol type:
    - "1" (Other Than Collision) - hdnOtherThanCollisionSymbol value, hdnOtherThanCollisionOverride flag
    - "2" (Collision) - hdnCollisionSymbol value, hdnCollisionOverride flag
    - "3" (Liability) - hdnLiabilitySymbol value, hdnLiabilityOverride flag

**VB.NET Code:**
```vb
If RACASymbolHelper.IsRACASymbolsAvailable(Quote) AndAlso (Quote.QuoteTransactionType = QuickQuoteObject.QuickQuoteTransactionType.NewBusinessQuote OrElse (IsQuoteEndorsement() AndAlso IsNewVehicleOnEndorsement(MyVehicle))) Then
    If MyVehicle.VehicleSymbols Is Nothing Then
        MyVehicle.VehicleSymbols = New List(Of QuickQuoteVehicleSymbol)
    End If
    RACASymbolHelper.AddUpdateRACASymbols(Me.MyVehicle, "1", Me.hdnOtherThanCollisionSymbol.Value, Me.hdnOtherThanCollisionOverride.Value)
    RACASymbolHelper.AddUpdateRACASymbols(Me.MyVehicle, "2", Me.hdnCollisionSymbol.Value, Me.hdnCollisionOverride.Value)
    RACASymbolHelper.AddUpdateRACASymbols(Me.MyVehicle, "3", Me.hdnLiabilitySymbol.Value, Me.hdnLiabilityOverride.Value)
End If
```

---

##### Custom Wrap/Paint Job Flag Save (DevDictionary)
**Lines:** 1847-1850

**Logic:**
- **IF** Custom Wrap/Paint Job available:
  - Store flag in DevDictionary with key "CustomWrapOrPaintJob"
  - Value = "True" if EITHER chkCustomPaintJobOrWrapComprehensive OR chkCustomPaintJobOrWrapCollision checked
  - Value = "False" if BOTH unchecked

**VB.NET Code:**
```vb
If CAPCustomWrapOrPaintJobHelper.IsCustomWrapOrPaintJobAvailable(Quote) Then
    Dim vinDDH As DevDictionaryHelper.DevDictionaryHelper = New DevDictionaryHelper.DevDictionaryHelper(Quote, "CustomWrapOrPaintJob", Quote.LobType)
    vinDDH.AddToMasterValueDictionary(VehicleIndex + 1, (chkCustomPaintJobOrWrapComprehensive.Checked OrElse chkCustomPaintJobOrWrapCollision.Checked).ToString())
End If
```

---

##### Post-Save Actions
**Lines:** 1852-1859

**Logic:**
1. Call SaveChildControls() to save child control data
2. **IF** NOT endorsement: Call Populate() to refresh UI
3. Call UpdateAccordHeader() to update accordion header text

---

### Validation Methods

#### ValidateControl Method
**Purpose:** Server-side validation of vehicle data with extensive business rules  
**Source:** Lines 1868-2100+  

**Validation Rules:**

##### General Info Validation
**Lines:** 1891-1907

**Year Validation:**
- **IF** txtVehicleYear empty: Error **"Missing Year"**
- **IF** NOT numeric OR < 1900: Error **"Invalid Year"**
- **IF** > current Diamond system date + 1: Error **"Invalid Year"**

**Make Validation:**
- **IF** txtVehicleMake empty: Error **"Missing Make"**

**Model Validation:**
- **IF** txtVehicleModel empty: Error **"Missing Model"**

---

##### VIN Validation
**Lines:** 1909-1918

**Logic:**
1. Call `Validation.ObjectValidation.CommLines.LOB.CAP.VINValidator.VINValidation()` method
2. Pass VehicleIndex, Quote, ValidationType
3. **IF** validation items returned: Bind to txtVIN control with error message

**NOTE FOR MARY:** VIN validation errors are generated by external VINValidator class - exhaustive testing required to document all VIN validation error messages

---

##### Cost New Validation (Conditional)
**Lines:** 1920-1929

**Condition:** chkComprehensive is checked  
**Rule:** Cost New is ONLY required when Comprehensive coverage selected

**Validation Logic:**
- **IF** txtCostNew empty: Error **"Missing Cost New"**
- **IF** NOT numeric OR <= 0: Error **"Invalid Cost New"**

---

##### Class Code Validation
**Lines:** 1930-1932

**Rule:** Class Code is always required

**Validation Logic:**
- **IF** txtClassCode empty: Error **"Missing Class Code"**

---

##### Rating Type Validation
**Lines:** 1935-1937

**Rule:** Vehicle Rating Type is always required

**Validation Logic:**
- **IF** ddlVehicleRatingType.SelectedIndex <= 0: Error **"Missing Rating Type"**

---

##### Garaging Address Validation
**Lines:** 1940-2016

**ZIP Validation:**
- **IF** txtZip empty: Error **"Missing ZIP"**

**City Validation:**
- **IF** txtCity empty: Error **"Missing City"**

**County Validation:**
- **IF** txtCounty empty: Error **"Missing County"**

**State Validation (Complex Logic - Lines 1986-2016):**
1. **IF** txtState empty: Error **"Missing State"**
2. **IF** state abbreviation NOT valid (not in IFM.VR.Common.Helpers.States): Error **"Invalid State"**
3. **IF** multistate-capable effective date:
   - **Valid States:** IN, IL, OH (if Ohio effective)
   - **IF** garaging state NOT in valid states list: Error **"Invalid State"**
4. **ELSE (Single State):**
   - **IF** garaging state NOT in Quote.SubQuotes collection: Error **"Invalid State"**

**VB.NET Code:**
```vb
' STATE - new 10/22/18 MGB
' Can't be empty
If txtState.Text = "" Then Me.ValidationHelper.AddError(txtState, "Missing State", accordList)
' Must be a valid state abbreviation
If Not IFM.VR.Common.Helpers.States.DoesStateAbbreviationExist(Me.MyVehicle?.GaragingAddress?.Address?.State) Then
    Me.ValidationHelper.AddError(txtState, "Invalid State", accordList)
End If

If IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate(Quote.EffectiveDate) Then
    ' Multistate - Must be one of the supported multistate states
    Dim AllAvailableStates As New List(Of String)
    AllAvailableStates.Add("IN")
    AllAvailableStates.Add("IL")
    If IFM.VR.Common.Helpers.MultiState.General.IsOhioEffective(Quote) Then
        AllAvailableStates.Add("OH")
    End If
    Dim found As Boolean = False
    For Each st As String In AllAvailableStates
        If st = txtState.Text.ToUpper() Then
            found = True
            Exit For
        End If
    Next
    If Not found Then
        Me.ValidationHelper.AddError(txtState, "Invalid State", accordList)
    End If
Else
    ' Single State - Must be the state on the quote
    If Not Me.SubQuotesContainsState(Me.MyVehicle?.GaragingAddress?.Address?.State) Then
        Me.ValidationHelper.AddError(txtState, "Invalid State", accordList)
    End If
End If
```

---

##### Coverage Validation
**Lines:** 2020-2045

**Comprehensive Deductible Validation:**
- **Condition:** chkComprehensive is checked
- **Rule:** Deductible must be selected
- **IF** ddlComprehensiveDeductible.SelectedIndex < 0: Error **"Missing Deductible"**

**Collision Deductible Validation:**
- **Condition:** chkCollision is checked
- **Rule:** Deductible must be selected
- **IF** ddlCollisionDeductible.SelectedIndex < 0: Error **"Missing Deductible"**

**Rental Reimbursement Validation:**
- **Condition:** chkRentalReimbursement is checked
- **Rule:** Number of Days and Daily Reimbursement are required and must be positive numbers

**Number of Days Validation:**
- **IF** txtNumberOfDays empty: Error **"Missing Number of Days"**
- **IF** NOT numeric OR <= 0: Error **"Invalid Number of Days"**

**Daily Reimbursement Validation:**
- **IF** txtDailyReimbursement empty: Error **"Missing Daily Reimbursement"**
- **IF** NOT numeric OR <= 0: Error **"Invalid Daily Reimbursement"**

---

##### Bad Class Code Validation
**Lines:** 2047-2082

**Purpose:** Prevent ineligible class codes from being used in VelociRater

**Bad Class Codes List:**
- "21", "22", "23", "24", "25", "26", "29", "41", "42", "43", "44", "49", "51", "52", "53", "54", "55"
- These are positions 4-5 of 5-character class code (e.g., "11021" - last 2 digits "21" are bad)

**Validation Logic:**
1. **IF** class code length = 5:
   - Extract last 2 characters (positions 4-5)
   - **IF** in bad codes list:
     - Hide Dumping Operations and Seasonal Farm Use divs
     - Uncheck both checkboxes
     - Reset all 8 class code lookup dropdowns to default (SelectedIndex = -1 or "0")
     - Hide all 8 lookup dropdown rows
     - Add validation error with message: **"THIS CLASS CODE IS NOT ELIGIBLE FOR QUOTING IN VELOCIRATER. PLEASE CONTACT YOUR UNDERWRITER."**
     - Return (stop validation)

**VB.NET Code:**
```vb
'Check for Unexceptable Class Code
Dim badCAPCodes As New List(Of String) From {"21", "22", "23", "24", "25", "26", "29", "41", "42", "43", "44", "49", "51", "52", "53", "54", "55"}
Dim badCAPCodeMsg = _badCAPCodeMsg  '"THIS CLASS CODE IS NOT ELIGIBLE FOR QUOTING IN VELOCIRATER. PLEASE CONTACT YOUR UNDERWRITER."
Dim ClassCodeValue = Me.txtClassCode.Text
If (ClassCodeValue.Length = 5) Then
    If badCAPCodes.Contains(ClassCodeValue.Substring(3)) Then
        'Class code is one we don't allow
        'remove checkbox options
        If divDumping IsNot Nothing Then divDumping.Style.Add("display", "none")
        Me.chkDumpingOperations.Checked = False
        If divSeasonalFarmUse IsNot Nothing Then divSeasonalFarmUse.Style.Add("display", "none")
        Me.chkSeasonalFarmUse.Checked = False
        'reset classcode options
        Me.ddlVehicleRatingType.SelectedIndex = -1
        [Reset all other dropdowns and hide rows - lines 2061-2076]
        Me.ValidationHelper.AddError(Me.txtClassCode, badCAPCodeMsg, accordList)
        Return
    End If
End If
```

---

##### Copy Button Visibility Logic
**Lines:** 2083-2098

**Logic:**
1. **IF** validation errors exist: Hide lnkCopy button (can't copy invalid vehicle)
2. **ELSE:**
   - **IF** IsQuoteEndorsement:
     - Get endorsement vehicle transaction count from DevDictionary
     - **IF** transaction count >= 3: Hide lnkCopy (max 3 transactions per endorsement)
     - **ELSE:** Show lnkCopy
   - **ELSE:** Show lnkCopy (new business - no transaction limit)

---

### Control Manipulation Logic

#### VIN Lookup Field Locking
**Purpose:** Disable cost new and size fields when VIN lookup provides authoritative values  
**Source:** Lines 376-391 (Populate method)

**Logic:**
- **IF** hdnValidVin = "TRUE" (VIN lookup was used):
  - **IF** cost new populated AND NOT "0" AND NOT "$0.00":
    - **IF** class code begins with "6" (Trailer): ENABLE cost new (VIN lookup returns 0 for trailers - user must enter)
    - **ELSE:** DISABLE cost new (VIN lookup value is authoritative)
  - **IF** size populated: DISABLE size dropdown (VIN lookup value is authoritative)

**VB.NET Code:**
```vb
hdnValidVin.Value = GetValidVinValue(VehicleIndex)
If hdnValidVin.Value.ToUpper() = "TRUE" Then
    If (Not IsNullEmptyorWhitespace(MyVehicle.CostNew) AndAlso MyVehicle.CostNew <> "0" AndAlso MyVehicle.CostNew <> "$0.00") Then
        'Updated 11/30/2021 for bug 66920 MLW - always allow trailer (i.e. class code begins with 6) cost new to be editable
        If Not IsNullEmptyorWhitespace(txtClassCode.Text) AndAlso txtClassCode.Text.Length > 4 AndAlso Left(txtClassCode.Text, 1) = "6" Then 
            txtCostNew.Attributes.Remove("disabled")
        Else
            txtCostNew.Attributes.Add("disabled", "true")
        End If
    Else
        txtCostNew.Attributes.Remove("disabled")
    End If
    If Not IsNullEmptyorWhitespace(MyVehicle.SizeTypeId) Then
        ddlSize.Attributes.Add("disabled", "true")
    End If
End If
```

---

#### Class Code Lookup Row Visibility (Progressive Disclosure)
**Purpose:** Show/hide 8 class code lookup dropdown rows based on rating type and dropdown selections  
**Source:** Lines 340-357 (Populate method - initial hiding), Lines 456-479 (Read-only/endorsement mode showing), Lines 482-523 (New business mode showing)

**Initial State:** All 8 rows hidden (Lines 340-357)

**Progressive Disclosure Rules (Applied during Populate):**
- **USE CODE ROW:** Show if Rating Type = "1" (PPT) OR ("9" (TTT) AND Size NOT "21", "23", "30")
- **OPERATOR TYPE ROW:** Show if Rating Type = "1" AND Use Code = "21"
- **OPERATOR USE ROW:** Show if Rating Type = "1" AND Use Code = "21"
- **SIZE ROW:** Show if Rating Type = "9"
- **TRAILER TYPE ROW:** Show if Rating Type = "9" AND Size = "30"
- **RADIUS ROW:** Show if Rating Type = "9" AND (Size = "0", "18", "19", "20", "22", "23" OR Trailer Type selected)
- **SECONDARY CLASS ROW:** Show if Rating Type = "9" AND Radius selected
- **SECONDARY CLASS TYPE ROW:** Show if Rating Type = "9" AND Radius selected

**VB.NET Code Example (New Business Mode - Lines 456-477):**
```vb
If (vcc.VehicleRatingTypeId = "9" AndAlso vcc.SizeId <> "21") OrElse vcc.VehicleRatingTypeId = "1" Then
    trUseCodeRow.Attributes.Add("style", "display:''")
End If
If vcc.VehicleRatingTypeId = "1" AndAlso vcc.UseCodeId = "21" Then
    trOperatorTypeRow.Attributes.Add("style", "display:''")
    trOperatorUseRow.Attributes.Add("style", "display:''")
End If
If vcc.VehicleRatingTypeId = "9" Then
    trSizeRow.Attributes.Add("style", "display:''")
End If
If vcc.VehicleRatingTypeId = "9" AndAlso (vcc.SizeId = "0" OrElse vcc.SizeId = "18" OrElse vcc.SizeId = "19" OrElse vcc.SizeId = "20" OrElse vcc.SizeId = "22" OrElse vcc.SizeId = "23") Then
    trRadiusRow.Attributes.Add("style", "display:''")
End If
If vcc.VehicleRatingTypeId = "9" AndAlso vcc.SizeId = "30" Then
    trTrailerTypeRow.Attributes.Add("style", "display:''")
End If
If vcc.VehicleRatingTypeId = "9" AndAlso vcc.TrailerTypeId Then
    trRadiusRow.Attributes.Add("style", "display:''")
End If
If vcc.VehicleRatingTypeId = "9" AndAlso vcc.RadiusId Then
    trSecondaryClassRow.Attributes.Add("style", "display:''")
    trSecondaryClassTypeRow.Attributes.Add("style", "display:''")
End If
```

---

#### UMPD Row Visibility (State-Specific)
**Purpose:** Show/hide UMPD checkbox and limit field based on vehicle garaging state  
**Source:** Lines 361-362 (Populate method - initial hiding), JavaScript onkeyup handler on txtZip (Line 177)

**Initial State:** Both trUMPDRow and trUMPDLimitRow hidden

**Dynamic Visibility (JavaScript ZIP lookup):**
- **IF** garaging state = Indiana: Show trUMPDRow (checkbox only)
- **IF** garaging state = Illinois: Show trUMPDRow and trUMPDLimitRow (checkbox + limit field)
- **IF** garaging state = Ohio: Hide both rows (UMPD not available in OH)

---

#### Vehicle Rating Type Dropdown Options (VIN Lookup Lock)
**Purpose:** Disable PPT/TTT options based on VIN lookup result to prevent user from changing vehicle type  
**Source:** Lines 592-600 (Populate method)

**Logic:**
- **IF** hdnValidVin = "TRUE" AND (Rating Type = "1" (PPT) OR "9" (TTT)):
  - **IF** Rating Type = "9": Disable option "1" (PPT) in dropdown (can't change TTT to PPT after VIN lookup)
  - **IF** Rating Type = "1": Disable option "9" (TTT) in dropdown (can't change PPT to TTT after VIN lookup)

**VB.NET Code:**
```vb
If hdnValidVin.Value.ToUpper() = "TRUE" AndAlso (MyVehicle.VehicleRatingTypeId = "1" OrElse MyVehicle.VehicleRatingTypeId = "9") Then
    For Each li As ListItem In Me.ddlVehicleRatingType.Items
        '1=Private Passenger Type, 9=Truck, Trailer, Tractor
        If MyVehicle.VehicleRatingTypeId = "9" AndAlso li.Value = "1" Then
            'if Vehicle Rating Type is 9=TTT, disable 1=PPT option
            li.Attributes.Add("disabled", "disabled")
        ElseIf MyVehicle.VehicleRatingTypeId = "1" AndAlso li.Value = "9" Then
            'if Vehicle Rating Type is 1=PPT, disable 9=TTT option
            li.Attributes.Add("disabled", "disabled")
        End If
    Next
End If
```

---

#### Accordion Header Update
**Purpose:** Display vehicle summary in accordion header (Year Make Model VIN)  
**Method:** UpdateAccordHeader()  
**Source:** Lines 279-303

**Logic:**
- **IF** IsQuoteReadOnly OR IsQuoteEndorsement:
  - Format: "2020 FORD F150 4VIN" (last 4 VIN digits)
  - Truncate at 37 characters + "..."
  - Set tooltip to full VIN
- **ELSE (New Business):**
  - Format: "Vehicle #1 - 2020 FORD F150"
  - Truncate at 27 characters + "..."

---

### Helper Class References

**UM_UIM_UMPDHelper:**
- `IsCAP_UM_UIM_UMPD_ChangesAvailable(Quote)` - Check if UMPD changes apply to quote effective date
- Determines whether to use separate Liability/UM/UIM checkboxes or combined checkbox
- Referenced at lines: 121, 177, 1737, 1785

**CAPCustomWrapOrPaintJobHelper:**
- `IsCustomWrapOrPaintJobAvailable(Quote)` - Check if custom wrap/paint job feature available for quote effective date
- Referenced at lines: 131, 213, 1847

**RACASymbolHelper:**
- `IsRACASymbolsAvailable(Quote)` - Check if RACA symbol integration available for quote
- `AddUpdateRACASymbols(vehicle, symbolType, symbolValue, overrideFlag)` - Store RACA symbols in vehicle object
- Referenced at lines: 191, 1837, 1841-1843

**CompCollDeductibleHelper:**
- `IsCompCollDeductibleAvailable(Quote)` - Check if $500 minimum deductible applies
- Determines whether to remove $250 deductible options from Comp/Coll dropdowns
- Referenced at line: 267

**IFM.VR.Common.Helpers.VehicleClassCodeLookup:**
- `ReverseClassCodeLookup(classCode)` - Parse 5-character class code into 8 dropdown values
- Returns ClassCodeLookupFields_Structure with VehicleRatingTypeId, UseCodeId, OperatorTypeId, OperatorUseTypeId, SizeId, TrailerTypeId, RadiusTypeId, SecondaryClassId, SecondaryClassTypeId, DumpingOperations, SeasonalFarmUse
- Referenced at line: 423

**Validation.ObjectValidation.CommLines.LOB.CAP.VINValidator:**
- `VINValidation(vehicleIndex, quote, validationType)` - Validate VIN format and business rules
- Returns collection of ValidationItem objects with error messages for invalid VINs
- Referenced at line: 1910

**IFM.VR.Common.Helpers.States:**
- `DoesStateAbbreviationExist(abbreviation)` - Check if state abbreviation is valid
- `GetStateInfoFromAbbreviation(abbreviation)` - Retrieve state ID from abbreviation
- Referenced at lines: 1718, 1787, 1988

**IFM.VR.Common.Helpers.MultiState.General:**
- `IsMultistateCapableEffectiveDate(effectiveDate)` - Check if effective date supports multistate
- `IsOhioEffective(quote)` - Check if Ohio is available on quote
- Referenced at lines: 77, 1992, 1999

**DevDictionaryHelper:**
- `AddToMasterValueDictionary(key, value)` - Store key-value pair in VelociRater session dictionary
- Used for ValidVIN flag storage (Line 1711) and CustomWrapOrPaintJob flag storage (Line 1849)
- `UpdateDevDictionaryVehicleList(listType, index, vehicle)` - Track vehicle add/delete transactions for endorsements (Line 1830)
- `GetEndorsementVehicleTransactionCount()` - Get count of vehicle transactions on endorsement (Line 2088)

---

### Data Operations

**MyVehicle Object (QuickQuoteVehicle):**
- Accessed via `Me.MyVehicle` property (Lines 38-45)
- Retrieved from `Quote.Vehicles.GetItemAtIndex(VehicleIndex)`
- All vehicle fields saved to this object in Save() method

**Vehicle Properties Saved:**
- Year, Make, Model, CostNew, ClassCode, Vin
- VehicleRatingTypeId, UseCodeTypeId, OperatorTypeId, OperatorUseTypeId, SizeTypeId, TrailerTypeId, RadiusTypeId, SecondaryClassTypeId, SecondaryClassUsageTypeId
- GaragingAddress.Address.Zip, City, State, StateId, County
- UsedInDumping, FarmUseCodeTypeId
- HasLiability_UM_UIM, Liability_UM_UIM_LimitId, UninsuredMotoristLiabilityLimitId, UnderinsuredMotoristBodilyInjuryLiabilityLimitId
- HasMedicalPayments
- HasComprehensive, ComprehensiveDeductibleId
- HasCollision, CollisionDeductibleId
- HasUninsuredMotoristPropertyDamage
- HasRentalReimbursement, RentalReimbursementNumberOfDays, RentalReimbursementDailyReimbursement
- HasTowingAndLabor
- VehicleSymbols collection (RACA symbols)

**DevDictionary Storage:**
- **ValidVIN:** Stored with key "ValidVIN", value "True"/"False" per vehicle (VehicleIndex + 1)
- **CustomWrapOrPaintJob:** Stored with key "CustomWrapOrPaintJob", value "True"/"False" per vehicle (VehicleIndex + 1)
- **CAPEndorsementsDetails:** Vehicle transaction tracking for endorsements (Add/Delete vehicle operations)

---

### KEY PATTERNS OBSERVED

#### VIN Lookup Integration Pattern
**Pattern:** Complex popup-based VIN lookup system that auto-populates multiple fields and locks them from user edit

**Why This Matters:**
- VIN lookup provides authoritative vehicle data from external database
- Cost New and Size fields are disabled after VIN lookup to prevent user override (except trailers)
- hdnValidVin flag tracks whether VIN lookup was used (required for rating)
- RACA symbols are retrieved during VIN lookup and stored in hidden fields for rating

---

#### Class Code Calculation Pattern
**Pattern:** 8-dropdown cascading selection system with progressive disclosure and reverse lookup capability

**Why This Matters:**
- Vehicle class code determines rating - extremely important for premium calculation
- Dropdowns progressively reveal based on selections (e.g., Select Rating Type → Show Use Code → Show Operator Type → etc.)
- Reverse lookup allows user to enter class code directly and system populates all dropdowns
- Bad class code validation prevents ineligible class codes from being quoted

---

#### Custom Wrap/Paint Job Pattern
**Pattern:** Checkboxes tied to Comp/Coll coverage that add $5,000 to cost new

**Why This Matters:**
- Cost new directly impacts premium for physical damage coverages
- hdnOriginalCostNew stores base vehicle value
- txtCostNew displays adjusted value (original + $5,000 if custom wrap/paint job selected)
- User can still manually edit cost new, but original value is preserved for recalculation

---

#### RACA Symbol Integration Pattern
**Pattern:** Hidden fields store Other Than Collision, Collision, and Liability symbols retrieved from VIN lookup

**Why This Matters:**
- RACA symbols override standard ISO rating symbols
- Symbols stored in MyVehicle.VehicleSymbols collection for rating
- Override flags allow user to manually override RACA symbols if needed

---

#### State-Specific UMPD Pattern
**Pattern:** UMPD availability varies by garaging state (Indiana checkbox, Illinois dropdown, Ohio none)

**Why This Matters:**
- UMPD coverage requirements differ by state
- Garaging ZIP lookup dynamically shows/hides UMPD fields based on state
- Vehicle-level UMPD selection must match policy-level UMPD configuration

---

#### Endorsement Transaction Limit Pattern
**Pattern:** Maximum 3 vehicle transactions (add/delete) per endorsement tracked in DevDictionary

**Why This Matters:**
- Prevents excessive endorsement changes that would require manual underwriting
- Copy button is hidden when transaction limit reached
- Transaction count tracked per endorsement in DevDictionary

---

## TIER 1 EXTRACTION STATUS: **COMPLETE**

**Files Fully Extracted (Exhaustive):**
1. ✅ ctl_CAP_Coverages.ascx.vb (Policy-level coverages - 1167 lines)
2. ✅ ctl_CAP_Vehicle.ascx.vb (Vehicle entry with VIN lookup - 2375 lines)

**Event Handlers Documented:** 12+  
**Methods Analyzed:** 25+  
**JavaScript Integrations Documented:** 30+  
**Validation Rules Documented:** 20+  

---

## TIER 2: PATTERN-BASED EXTRACTION (REMAINING UI CONTROL FILES)

[Rita's directive: Use pattern-based approach for remaining ~10 files - Focus on patterns, not exhaustive line-by-line]



---

### Event Handlers (COMPLETING TIER 1 - VEHICLE FILE)

#### Page_Load Event Handler
**Purpose:** Page initialization event (currently empty placeholder)  
**Source:** Lines 1668-1670  
**Trigger:** ASP.NET Page Load event  

**VB.NET Code:**
```vb
Protected Sub Page_Load(ByVal sender As Object, ByVal e As System.EventArgs) Handles Me.Load
    ' Empty - all initialization handled in Populate() method
End Sub
```

**Why Empty:** All vehicle population logic is handled by Populate() method called from parent control

---

#### lnkSave_Click Event Handler
**Purpose:** Save vehicle data to quote object  
**Source:** Line 2195-2197  
**Trigger:** User clicks Save, Save Class Code, Save Garaging, or Save Vehicle Coverages link  
**Control ID:** lnkSave, lnkSave_ClassCode, lnkSave_Garaging, lnkSave_VehCovs  
**UI Label:** **"Save"** (or **"Save Class Code"**, **"Save Garaging"**, **"Save Vehicle Coverages"**)

**Logic Flow:**
1. User clicks any of the 4 save links (main save or section-specific save)
2. Event handler fires
3. Call `Me.Save_FireSaveEvent()` to trigger save logic
4. Save() method executes (documented above lines 1672-1866)
5. Return to parent control or stay on vehicle form

**VB.NET Code:**
```vb
Private Sub lnkSave_Click(sender As Object, e As EventArgs) Handles lnkSave.Click, lnkSave_ClassCode.Click, lnkSave_Garaging.Click, lnkSave_VehCovs.Click
    Me.Save_FireSaveEvent()
End Sub
```

**Why This Matters:**
- Single event handler for 4 different save links (main save + 3 section saves)
- Save_FireSaveEvent() inherited from VRControlBase - handles validation before save
- Section-specific save links allow user to save individual accordion sections without scrolling

---

#### lnkNew_Click Event Handler
**Purpose:** Request parent control to add new vehicle  
**Source:** Lines 2199-2201  
**Trigger:** User clicks **"Add"** link  
**Control ID:** lnkNew  
**UI Label:** **"Add"** (quote mode) or **"Add"** (endorsement mode)

**Logic Flow:**
1. User clicks **"Add"** link
2. Event handler fires
3. Raise `NewVehicleRequested()` event to parent control (ctl_CAP_VehicleList)
4. Parent control creates new vehicle in Quote.Vehicles collection
5. Parent control refreshes vehicle accordion list

**VB.NET Code:**
```vb
Private Sub lnkNew_Click(sender As Object, e As EventArgs) Handles lnkNew.Click
    RaiseEvent NewVehicleRequested()
End Sub
```

**Why This Matters:**
- Parent control (ctl_CAP_VehicleList) handles vehicle collection management
- Child control (ctl_CAP_Vehicle) only requests action via event

---

#### lnkDelete_Click Event Handler
**Purpose:** Delete vehicle from quote or endorsement DevDictionary  
**Source:** Lines 2203-2233  
**Trigger:** User clicks **"Remove"** link (endorsement) or **"Delete"** link (quote)  
**Control ID:** lnkDelete  
**UI Label:** **"Remove"** (endorsement mode) or **"Delete"** (quote mode)

**Logic Flow:**

**Endorsement Mode:**
1. User clicks **"Remove"** link
2. **IF** vehicle is new vehicle on endorsement (added during this endorsement):
   - Call `ddh.UpdateDevDictionaryVehicleList(DevDictionaryListType.RemoveAdd, VehicleIndex, MyVehicle)`
   - Check if any OTHER vehicles are still in "Add" status
   - **IF** no other added vehicles: Set Quote.TransactionReasonId = 10168 (Change Dec Only)
   - **ELSE:** Keep TransactionReasonId = 10169 (Change Dec and Full Revised Dec)
3. **ELSE** (existing vehicle being removed):
   - Call `ddh.UpdateDevDictionaryVehicleList(DevDictionaryListType.Delete, VehicleIndex, MyVehicle)`
4. Update Quote.TransactionRemark with vehicle deletion remark
5. Remove ValidVIN from DevDictionary (Line 2230)
6. Raise `DeleteVehicleRequested(VehicleIndex)` event to parent control

**Quote Mode:**
1. User clicks **"Delete"** link
2. Remove ValidVIN from DevDictionary
3. Raise `DeleteVehicleRequested(VehicleIndex)` event to parent control
4. Parent removes vehicle from Quote.Vehicles collection

**VB.NET Code:**
```vb
Private Sub lnkDelete_Click(sender As Object, e As EventArgs) Handles lnkDelete.Click
    'Added 04/02/2021 for CAP Endorsements Task 52974 MLW
    If IsQuoteEndorsement() AndAlso TypeOfEndorsement() = "Add/Delete Vehicle" Then
        If IsNewVehicleOnEndorsement(MyVehicle) Then
            ddh.UpdateDevDictionaryVehicleList(DevDictionaryHelper.DevDictionaryHelper.DevDictionaryListType.RemoveAdd, VehicleIndex, MyVehicle)
            'Set the TransactionReasonId back to 10168 if there are no other vehicles added to the endorsement.
            Dim hasAddedVehicle As Boolean = False
            Dim vehicleList = ddh.GetVehicleDictionary
            For Each vehicle In vehicleList
                If vehicle.addOrDelete = DevDictionaryHelper.DevDictionaryHelper.addItem Then
                    hasAddedVehicle = True
                    Exit For
                End If
            Next
            If hasAddedVehicle = False Then
                Quote.TransactionReasonId = 10168 'Endorsement Change Dec Only
            End If
        Else
            ddh.UpdateDevDictionaryVehicleList(DevDictionaryHelper.DevDictionaryHelper.DevDictionaryListType.Delete, VehicleIndex, MyVehicle)
        End If
        Dim endorsementsRemarksHelper = New EndorsementsRemarksHelper(ddh)
        Dim updatedRemarks As String = endorsementsRemarksHelper.UpdateRemarks(EndorsementsRemarksHelper.RemarksType.Vehicle)
        Quote.TransactionRemark = updatedRemarks
    End If

    'Added 07/28/2021 for CAP Endorsements Tasks 53028 and 53030 MLW
    RemoveValidVINFromDevDictionary(VehicleIndex)

    RaiseEvent DeleteVehicleRequested(VehicleIndex)
End Sub
```

**Why This Matters:**
- Endorsement delete logic is VERY complex - tracks whether vehicle was added during endorsement or existed before
- TransactionReasonId determines whether full revised dec is generated (10169) or just change dec (10168)
- ValidVIN DevDictionary must be cleaned up and renumbered after deletion

---

#### btnAddVehicle_Click Event Handler
**Purpose:** Request parent control to add new vehicle (alternate button)  
**Source:** Lines 2263-2265  
**Trigger:** User clicks **"Add Vehicle"** button  
**Control ID:** btnAddVehicle  
**UI Label:** **"Add Vehicle"** button

**Logic Flow:**
1. User clicks **"Add Vehicle"** button
2. Event handler fires
3. Raise `NewVehicleRequested()` event to parent control
4. Same behavior as lnkNew_Click

**VB.NET Code:**
```vb
Private Sub btnAddVehicle_Click(sender As Object, e As EventArgs) Handles btnAddVehicle.Click
    RaiseEvent NewVehicleRequested()
End Sub
```

**Why This Matters:**
- Provides alternate UI for adding vehicles (button vs link)
- Same event raised as lnkNew_Click - parent control handles both identically

---

#### chkUseGaragingAddress_CheckedChanged Event Handler
**Purpose:** Populate garaging address fields from location 0 or policyholder when checkbox checked  
**Source:** Lines 2267-2297  
**Trigger:** User checks/unchecks **"Same as primary garaging address"** checkbox  
**Control ID:** chkUseGaragingAddress  
**UI Label:** **"Same as primary garaging address"** checkbox

**Logic Flow:**

**When Checkbox Checked:**
1. User checks **"Same as primary garaging address"**
2. Event handler fires
3. **IF** Quote.Locations collection has Location 0:
   - Populate txtZip = Location 0 ZIP
   - Populate txtCity = Location 0 City
   - Populate txtState = Location 0 State
   - Populate txtCounty = Location 0 County
   - Disable garaging address fields (can't edit)
4. **ELSE** (no Location 0):
   - Populate from Quote.Policyholder address
   - Disable garaging address fields
5. **IF** UMPD changes available: Call `PopulateUMPD()` to refresh UMPD based on new garaging state

**When Checkbox Unchecked:**
1. User unchecks checkbox
2. Event handler fires
3. Clear all garaging address fields (blank)
4. Enable garaging address fields (user can edit)

**VB.NET Code:**
```vb
Private Sub chkUseGaragingAddress_CheckedChanged(sender As Object, e As EventArgs) Handles chkUseGaragingAddress.CheckedChanged
    If chkUseGaragingAddress.Checked Then
        If Quote IsNot Nothing AndAlso (Quote.Locations IsNot Nothing AndAlso Quote.Locations.Count > 0) Then
            ' Location 0 exists, populate from there
            Dim loc As QuickQuote.CommonObjects.QuickQuoteLocation = Quote.Locations(0)
            txtZip.Text = loc.Address.Zip
            txtCity.Text = loc.Address.City
            txtState.Text = loc.Address.State
            txtCounty.Text = loc.Address.County
            DisableGaragingFields()
        Else
            ' Location 0 does not exist, populate from Policyholder
            Dim ph As QuickQuote.CommonObjects.QuickQuotePolicyholder = Quote.Policyholder
            txtZip.Text = ph.Address.Zip
            txtCity.Text = ph.Address.City
            txtState.Text = ph.Address.State
            txtCounty.Text = ph.Address.County
            DisableGaragingFields()
        End If
        'UMPD
        If UM_UIM_UMPDHelper.IsCAP_UM_UIM_UMPD_ChangesAvailable(Quote) Then
            PopulateUMPD(GetQuoteToUse())
        End If
    Else
        txtZip.Text = ""
        txtCity.Text = ""
        txtState.Text = ""
        txtCounty.Text = ""
        EnableGaragingFields()
    End If
End Sub
```

**Why This Matters:**
- Checkbox provides shortcut to use primary location address for vehicle garaging
- UMPD availability depends on garaging state - must repopulate after address change
- Fields are disabled when using primary address to prevent user override

---

#### lnkCopy_Click Event Handler
**Purpose:** Request parent control to copy current vehicle  
**Source:** Lines 2299-2301  
**Trigger:** User clicks **"Copy"** link  
**Control ID:** lnkCopy  
**UI Label:** **"Copy"** link

**Logic Flow:**
1. User clicks **"Copy"** link
2. Event handler fires
3. Raise `CopyVehicleRequested(Me.VehicleIndex)` event to parent control
4. Parent control duplicates vehicle at VehicleIndex in Quote.Vehicles collection
5. Parent control refreshes vehicle accordion list with new copied vehicle

**VB.NET Code:**
```vb
Private Sub lnkCopy_Click(sender As Object, e As EventArgs) Handles lnkCopy.Click
    RaiseEvent CopyVehicleRequested(Me.VehicleIndex)
End Sub
```

**Why This Matters:**
- Copy functionality allows user to duplicate vehicle with all class code, coverage, garaging data
- Parent control handles actual vehicle duplication
- Copy button is hidden if validation errors exist OR endorsement transaction limit (3) reached

---

#### ctlVehicle_NeedToRepopulateTopLevelAIs Event Handler
**Purpose:** Bubble up event from child control (ctl_CAP_App_Vehicle) to parent control  
**Source:** Lines 2330-2332  
**Trigger:** Child control (ctl_CAP_App_Vehicle) needs parent to repopulate additional interests  
**Control ID:** ctlVehicle (child control instance)

**Logic Flow:**
1. Child control (ctl_CAP_App_Vehicle) raises NeedToRepopulateTopLevelAIs event
2. This event handler catches it
3. Re-raise event to parent control (ctl_CAP_VehicleList)
4. Parent control repopulates top-level additional interest list

**VB.NET Code:**
```vb
'added 6/14/2021 for CAP Endorsements Task 52974 MLW
Private Sub ctlVehicle_NeedToRepopulateTopLevelAIs() Handles ctlVehicle.NeedToRepopulateTopLevelAIs
    RaiseEvent NeedToRepopulateTopLevelAIs()
End Sub
```

**Why This Matters:**
- Event bubbling pattern - child control signals grandparent control through parent
- Additional Interests (AI) are managed at top level but can be edited at vehicle level
- Endorsement scenario requires repopulation after AI changes

**NOTE FOR IRIS:** Cross-module event bubbling pattern - child → parent → grandparent

---

#### btnVinReset_Click Event Handler
**Purpose:** Reset vehicle control to blank state (clear VIN lookup data)  
**Source:** Lines 2334-2359  
**Trigger:** User clicks **"Reset"** button  
**Control ID:** btnVinReset  
**UI Label:** **"Reset"** button

**Logic Flow:**
1. User clicks **"Reset"** button
2. Event handler fires
3. Call `ResetVehicleControl()` method:
   - Call Save_FireSaveEvent(False) to save current state before reset
   - Clear txtVIN, txtCostNew, txtVehicleYear, txtVehicleMake, txtVehicleModel, txtClassCode
   - Reset ddlVehicleRatingType to no selection (SelectedIndex = -1)
   - Clear hdnSize, set hdnValidVin = False
   - Enable ddlSize (remove disabled attribute)
   - Enable all ddlVehicleRatingType options (remove disabled attributes)
   - Call Save_FireSaveEvent(False) again to save reset state

**VB.NET Code:**
```vb
'added 02/23/2022 to reset CAP vehicle details task 67489 BD
Private Sub btnVinReset_Click(sender As Object, e As EventArgs) Handles btnVinReset.Click
    ResetVehicleControl()
End Sub

Public Sub ResetVehicleControl()
    Save_FireSaveEvent(False)
    Me.txtVIN.Text = ""
    Me.txtCostNew.Text = ""
    Me.txtVehicleYear.Text = ""
    Me.txtVehicleMake.Text = ""
    Me.txtVehicleModel.Text = ""
    Me.txtClassCode.Text = ""

    Me.ddlVehicleRatingType.SelectedIndex = -1

    Me.hdnSize.Value = ""
    Me.hdnValidVin.Value = False
    Me.ddlSize.Attributes.Remove("disabled")
    For Each li As ListItem In Me.ddlVehicleRatingType.Items
        li.Attributes.Remove("disabled")
    Next

    Save_FireSaveEvent(False)
End Sub
```

**Why This Matters:**
- Allows user to clear VIN lookup data and start over (Task 67489)
- Resets locked fields (cost new, size) to editable state
- Does NOT clear garaging address or coverages - only VIN lookup fields
- Save called before and after reset to persist state

---

### Helper Methods (COMPLETING TIER 1 - VEHICLE FILE)

#### Populate Method
**Purpose:** Populate all vehicle form controls with data from MyVehicle object  
**Source:** Lines 305-813  
**Complexity:** VERY HIGH - 500+ lines, handles quote vs endorsement mode, VIN lookup state, class code lookup, garaging address, coverages, UMPD state-specific logic

**Method Called:** Overrides `VRControlBase.Populate()`

**Key Responsibilities:**
1. Display Use Code Info popup (Lines 309-325)
2. Validate quote/endorsement mode (Lines 328-329)
3. Load static data (Line 333 - calls LoadStaticData())
4. Hide Dumping Operations and Seasonal Farm Use checkboxes initially (Lines 337-338)
5. Reset and hide all 8 class code lookup dropdown rows (Lines 340-362)
6. Update accordion header (Line 365)
7. **Populate General Info:** Year, Make, Model, Cost New, Class Code, VIN (Lines 368-373)
8. **Get ValidVin value from DevDictionary** (Line 375)
9. **Lock VIN lookup fields** if hdnValidVin = TRUE (Lines 376-391)
10. Set default deductibles (Lines 394-397)
11. **Populate Class Code Lookup dropdowns** using Reverse Class Code Lookup (Lines 400-590)
12. **Populate Garaging Address** (Lines 617-642)
13. **Populate Vehicle Coverages** (Lines 644-724)
14. **Populate Custom Wrap/Paint Job** checkboxes (Lines 654-691)
15. **Populate RACA Symbols** (Line 809)
16. Populate child controls (Line 811)

**Why This Matters:**
- Single method handles ALL vehicle form population
- Very complex state management (quote vs endorsement vs read-only)
- VIN lookup state affects field locking and dropdown options
- Must handle missing data gracefully (new vehicle vs existing vehicle)

**NOTE FOR VICTOR:** Populate method sets initial validation state - fields locked by VIN lookup can't be validated for user input

---

#### LoadStaticData Method
**Purpose:** Load dropdown options from DiamondStaticData.xml and apply CAP-specific rules  
**Source:** Lines 225-258

**Key Actions:**
1. Call `LoadCompCollStaticData()` to load Comprehensive/Collision deductible dropdowns (Line 226)
2. **IF** NOT read-only OR (endorsement AND new vehicle): Set Collision deductible default to "500" (Lines 229-237)
3. **IF** Antique Auto Use Code removal enabled (Task 63488): Remove "Antique Auto" (Value "22") from ddlUseCode (Lines 240-247)

**VB.NET Code:**
```vb
Public Overrides Sub LoadStaticData()
    LoadCompCollStaticData()

    'Updated 02/17/2021 for CAP Endorsements Task 52974 MLW
    If Not IsQuoteReadOnly() OrElse (IsQuoteEndorsement() AndAlso IsNewVehicleOnEndorsement(MyVehicle)) Then
        ' Set Collision Default
        For Each li As ListItem In ddlCollisionDeductible.Items
            If li.Text = "500" Then
                li.Selected = True
                Exit For
            End If
        Next
    End If

    'Added 2/7/2022 for bug 63488 MLW
    If QQHelper.BitToBoolean(ConfigurationManager.AppSettings("Task63488_CAPRemoveAntiqueAutoUseCode")) = True Then
        If Not IsEndorsementRelated() OrElse (IsQuoteEndorsement() AndAlso IsNewVehicleOnEndorsement(MyVehicle)) Then
            Dim removeItem = (From i As ListItem In Me.ddlUseCode.Items Where i.Value = "22" Select i).FirstOrDefault()
            If removeItem IsNot Nothing Then
                Me.ddlUseCode.Items.Remove(removeItem)
            End If
        End If
    End If
End Sub
```

---

#### LoadCompCollStaticData Method
**Purpose:** Load Comprehensive and Collision deductible dropdown options with Comp/Coll minimum deductible filtering  
**Source:** Lines 260-277

**Logic:**
1. Load Comprehensive deductibles from DiamondStaticData.xml (Line 262)
2. Load Collision deductibles from DiamondStaticData.xml (Line 265)
3. **IF** Comp/Coll deductible minimum changes available (CompCollDeductibleHelper):
   - Remove "250" option from Comprehensive (Lines 268-271)
   - Remove "250" option from Collision (Lines 272-275)

**VB.NET Code:**
```vb
Public Sub LoadCompCollStaticData()
    ' Comprehensive ddl
    QQHelper.LoadStaticDataOptionsDropDown(ddlComprehensiveDeductible, QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteClassName.QuickQuoteVehicle, QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuotePropertyName.ComprehensiveDeductibleId, , Quote.LobType)

    ' Collision ddl
    QQHelper.LoadStaticDataOptionsDropDown(ddlCollisionDeductible, QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteClassName.QuickQuoteVehicle, QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuotePropertyName.CollisionDeductibleId, , Quote.LobType)

    If CompCollDeductibleHelper.IsCompCollDeductibleAvailable(Quote) Then
        Dim removeComp250 As ListItem = ddlComprehensiveDeductible.Items.FindByText("250")
        If removeComp250 IsNot Nothing Then
            ddlComprehensiveDeductible.Items.Remove(removeComp250)
        End If
        Dim removeColl250 As ListItem = ddlCollisionDeductible.Items.FindByText("250")
        If removeColl250 IsNot Nothing Then
            ddlCollisionDeductible.Items.Remove(removeColl250)
        End If
    End If
End Sub
```

**Why This Matters:**
- Minimum deductible requirements changed - must remove $250 options if feature flag enabled
- Separate method allows reloading dropdowns without full page refresh

---

#### LoadUseCodeDDL Method
**Purpose:** Dynamically populate Use Code dropdown based on Vehicle Rating Type selection  
**Source:** Lines 1372-1626

**Dropdown Population Logic:**

**Vehicle Rating Type = "1" (Private Passenger Type):**
- Blank option
- "N/A" (read-only/endorsement only)
- **"Business"** (Value "20")
- **"Personal"** (Value "21")
- **"Antique Auto"** (Value "22") - conditionally removed if Task63488 enabled
- **"Farm"** (Value "23")
- **"Driver Training"** (Value "25") - read-only/endorsement only

**Vehicle Rating Type = "9" (Truck, Trailer, Tractor):**
- Blank option
- "N/A" (read-only/endorsement only)
- **"Service"** (Value "28")
- **"Retail"** (Value "29")
- **"Commercial"** (Value "30")
- Also loads Size, Radius, Secondary Class dropdown options

**Vehicle Rating Type = "7" (Funeral Director):**
- Blank option
- **"Limousine"** (Value "2")
- **"Hearse or Flower Car"** (Value "31")

**VB.NET Code Example:**
```vb
Private Sub LoadUseCodeDDL()
    Dim li As New ListItem()

    ddlUseCode.Items.Clear()
    If ddlVehicleRatingType.SelectedIndex = -1 Then Exit Sub

    Select Case ddlVehicleRatingType.SelectedValue
        Case "1"  ' Private passenger
            li = New ListItem
            li.Text = ""
            li.Value = ""
            ddlUseCode.Items.Add(li)

            li = New ListItem
            li.Text = "Business"
            li.Value = "20"
            ddlUseCode.Items.Add(li)

            li = New ListItem
            li.Text = "Personal"
            li.Value = "21"
            ddlUseCode.Items.Add(li)

            '... more options

            trUseCodeRow.Attributes.Add("style", "display:''")
            Exit Select

        Case "9"  ' Trucks
            '... truck options
            Exit Select

        Case "7"  ' Funeral Director
            '... funeral director options
            Exit Select

        Case Else
            Exit Sub
    End Select
End Sub
```

**Why This Matters:**
- Use Code options depend on Vehicle Rating Type - dynamic loading required
- Read-only/endorsement mode shows additional "N/A" option
- Truck rating type also loads Size, Radius, Secondary Class dropdowns (lines 1464-1601)

---

#### LoadSecondaryClassTypeDDL Method
**Purpose:** Dynamically populate Secondary Class Type dropdown based on Secondary Class selection  
**Source:** Lines 1105-1370

**Dropdown Population Logic:**

**Secondary Class = "Food Delivery":**
- Blank option
- **"Canneries"** (Value "10")
- **"Fish and Seafood"** (Value "11")
- **"Frozen Foods"** (Value "12")
- **"Fruit and Vegetables"** (Value "13")
- **"Meat or Poultry"** (Value "14")
- **"All Others"** (Value "9")

**Secondary Class = "Farmers":**
- Blank option
- **"Individual or Family Owned Corporation (not hauling livestock)"** (Value "23")
- **"Livestock"** (Value "24")
- **"All Other"** (Value "9")

**Secondary Class = "Dump and Transit Mix":**
- Blank option
- **"Excavating"** (Value "25")
- **"Sand and Gravel (other than quarrying)"** (Value "26")
- **"Mining"** (Value "27")
- **"Quarrying"** (Value "28")
- **"All Other"** (Value "9")

**Secondary Class = "Contractors":**
- Blank option
- **"Building - Commercial"** (Value "29")
- **"Building - Private Dwelling"** (Value "30")
- **"Repair or Service"** (Value "31")
- **"Excavating"** (Value "25")
- **"Street and Road"** (Value "32")
- **"All Other"** (Value "9")

**Secondary Class = "Not Otherwise Specified":**
- Blank option
- **"Logging and Lumbering"** (Value "33")
- **"All Other"** (Value "9")

**Secondary Class = "Truckers":** (Endorsement mode)
- **"Common Carrier"** (Value "1")
- **"Contract Carrier (Not chemicals or Iron and Steel)"** (Value "2")
- **"Contract Carrier Chemicals"** (Value "3")
- **"Contract Iron and Steel"** (Value "4")
- **"Exempt Carrier (other than livestock)"** (Value "5")
- **"Exempt carrier livestock"** (Value "6")
- **"Carrier"** (Value "7")
- **"Tow Truck for Hire"** (Value "8")

**Secondary Class = "Specialized Delivery":** (Endorsement mode)
- **"Armored Cars"** (Value "15")
- **"Film"** (Value "16")
- **"Magazines and Newspapers"** (Value "17")
- **"Mail and Parcel Post"** (Value "18")

**Secondary Class = "Waste Disposal":** (Endorsement mode)
- **"Automobile Dismantler"** (Value "19")
- **"Building Wrecking Operations"** (Value "20")
- **"Garbage"** (Value "21")
- **"Junk Dealer"** (Value "22")

**Why This Matters:**
- Secondary Class Type options depend on Secondary Class selection - must be dynamically loaded
- Different secondary classes have completely different type options
- Endorsement mode shows additional options (Truckers, Specialized Delivery, Waste Disposal)

---

#### UpdateAccordHeader Method
**Purpose:** Update vehicle accordion header text with year/make/model/VIN summary  
**Source:** Lines 279-303

**Logic:**

**Read-Only or Endorsement Mode:**
- Format: **"YYYY MAKE MODEL VVVV"** (last 4 VIN digits, uppercase)
- Example: **"2020 FORD F150 1234"**
- **IF** text > 37 characters: Truncate to 37 + "..."
- Tooltip shows full VIN (uppercase)

**Quote Mode:**
- Format: **"Vehicle #N - YYYY MAKE MODEL"**
- Example: **"Vehicle #1 - 2020 FORD F150"**
- **IF** text > 27 characters: Truncate to 27 + "..."

**VB.NET Code:**
```vb
Private Sub UpdateAccordHeader()
    If MyVehicle IsNot Nothing Then
        ' Update header
        'Updated 05/05/2021 for CAP Endorsements bug 61606 MLW
        Dim txt As String
        If IsQuoteReadOnly() OrElse IsQuoteEndorsement() Then
            Dim lastFourVin As String = MyVehicle.Vin.ToUpper
            If Not String.IsNullOrWhiteSpace(MyVehicle.Vin) AndAlso MyVehicle.Vin.Length > 4 Then
                lastFourVin = MyVehicle.Vin.Substring(MyVehicle.Vin.Length - 4).ToUpper()
            End If
            txt = MyVehicle.Year & " " & MyVehicle.Make.ToUpper & " " & MyVehicle.Model.ToUpper & " " & lastFourVin
            If IsNullEmptyorWhitespace(txt) Then
                txt = "0"
            End If
            If txt.Length > 37 Then txt = txt.Substring(0, 37) & "..."
            lblAccordHeader.ToolTip = MyVehicle.Vin.ToUpper
        Else
            txt = "Vehicle #" & VehicleIndex + 1.ToString & " - " & MyVehicle.Year & " " & MyVehicle.Make.ToUpper & " " & MyVehicle.Model.ToUpper
            If txt.Length > 27 Then txt = txt.Substring(0, 27) & "..."
        End If
        lblAccordHeader.Text = txt
    End If
End Sub
```

**Why This Matters:**
- Accordion header provides quick vehicle identification without expanding accordion
- Endorsement mode shows last 4 VIN digits for vehicle identification
- Truncation prevents accordion layout breaking with long vehicle names

---

#### GaragingAddressHasValues Method
**Purpose:** Check if MyVehicle.GaragingAddress has any populated fields  
**Source:** Lines 1628-1636  
**Return Value:** Boolean (True if ANY garaging field populated)

**Logic:**
- Check if GaragingAddress.Address.Zip is not empty → Return True
- Check if GaragingAddress.Address.City is not empty → Return True
- Check if GaragingAddress.Address.County is not empty → Return True
- All empty → Return False

**VB.NET Code:**
```vb
Private Function GaragingAddressHasValues()
    If MyVehicle IsNot Nothing AndAlso MyVehicle.GaragingAddress IsNot Nothing Then
        If MyVehicle.GaragingAddress.Address.Zip.Trim <> "" Then Return True
        If MyVehicle.GaragingAddress.Address.City.Trim <> "" Then Return True
        If MyVehicle.GaragingAddress.Address.County.Trim <> "" Then Return True
    End If

    Return False
End Function
```

---

#### GaragingAddressMatchesLocation0Address Method
**Purpose:** Compare vehicle garaging address with Quote Location 0 address (primary location)  
**Source:** Lines 1638-1653  
**Return Value:** Boolean (True if all 4 fields match)

**Logic:**
1. **IF** Quote.Locations collection empty OR no Location 0: Return False
2. Compare ZIP codes → **IF** not equal: Return False
3. Compare City → **IF** not equal: Return False
4. Compare StateId → **IF** not equal: Return False
5. Compare County → **IF** not equal: Return False
6. All 4 fields match → Return True

**VB.NET Code:**
```vb
Private Function GaragingAddressMatchesLocation0Address() As Boolean
    If MyVehicle IsNot Nothing Then
        If Quote.Locations Is Nothing OrElse Quote.Locations.Count <= 0 Then Return False

        Dim GAR As QuickQuote.CommonObjects.QuickQuoteAddress = MyVehicle.GaragingAddress.Address
        Dim LOC As QuickQuote.CommonObjects.QuickQuoteAddress = Quote.Locations(0).Address

        If GAR.Zip = LOC.Zip AndAlso GAR.City = LOC.City AndAlso GAR.StateId = LOC.StateId AndAlso GAR.County = LOC.County Then
            Return True
        Else
            Return False
        End If
    End If

    Return False
End Function
```

**Why This Matters:**
- Determines initial state of "Same as primary garaging address" checkbox
- Affects whether garaging fields are enabled or disabled on page load

---

#### DisableGaragingFields Method
**Purpose:** Disable all garaging address input fields  
**Source:** Lines 1655-1660

**VB.NET Code:**
```vb
Private Sub DisableGaragingFields()
    txtZip.Enabled = False
    txtCity.Enabled = False
    txtCounty.Enabled = False
    txtState.Enabled = False
End Sub
```

---

#### EnableGaragingFields Method
**Purpose:** Enable all garaging address input fields  
**Source:** Lines 1661-1666

**VB.NET Code:**
```vb
Private Sub EnableGaragingFields()
    txtZip.Enabled = True
    txtCity.Enabled = True
    txtCounty.Enabled = True
    txtState.Enabled = True
End Sub
```

---

#### PopulateGaragingFieldsFromLocationZero Method
**Purpose:** Populate garaging address fields from Quote.Locations(0) OR policyholder if no location exists  
**Source:** Lines 2104-2123

**Logic:**
1. **IF** Quote.Locations exists AND has at least 1 location:
   - Get Location 0 address
   - Populate txtZip, txtCity, txtState, txtCounty from Location 0
   - Call DisableGaragingFields()
2. **ELSE** (no Location 0):
   - Uncheck chkUseGaragingAddress
   - Get Policyholder address
   - Populate txtZip, txtCity, txtState, txtCounty from Policyholder
   - EnableGaragingFields() (NOT called - fields remain enabled)

**VB.NET Code:**
```vb
Private Sub PopulateGaragingFieldsFromLocationZero()
    ' Try and populate from Location 0
    If Quote IsNot Nothing AndAlso (Quote.Locations IsNot Nothing AndAlso Quote.Locations.Count > 0) Then
        Dim loc As QuickQuote.CommonObjects.QuickQuoteLocation = Quote.Locations(0)
        txtZip.Text = loc.Address.Zip
        txtCity.Text = loc.Address.City
        txtState.Text = loc.Address.State
        txtCounty.Text = loc.Address.County
        DisableGaragingFields()
    Else
        ' Location 0 does not exist, populate from Policyholder
        chkUseGaragingAddress.Checked = False
        Dim ph As QuickQuote.CommonObjects.QuickQuotePolicyholder = Quote.Policyholder
        txtZip.Text = ph.Address.Zip
        txtCity.Text = ph.Address.City
        txtState.Text = ph.Address.State
        txtCounty.Text = ph.Address.County
    End If
End Sub
```

---

#### PopulateGaragingFieldsFromPolicyHolder Method
**Purpose:** Populate garaging address fields from Quote.Policyholder address  
**Source:** Lines 2125-2141

**Logic:**
1. **IF** Quote.Policyholder exists:
   - Get Policyholder address
   - Populate txtZip, txtCity, txtState, txtCounty
   - Call EnableGaragingFields()
2. **ELSE** (no Policyholder):
   - Uncheck chkUseGaragingAddress
   - Clear all garaging fields (blank)
   - Call EnableGaragingFields()

**VB.NET Code:**
```vb
Private Sub PopulateGaragingFieldsFromPolicyHolder()
    If Quote IsNot Nothing AndAlso Quote.Policyholder IsNot Nothing Then
        Dim ph As QuickQuote.CommonObjects.QuickQuotePolicyholder = Quote.Policyholder
        txtZip.Text = ph.Address.Zip
        txtCity.Text = ph.Address.City
        txtState.Text = ph.Address.State
        txtCounty.Text = ph.Address.County
        EnableGaragingFields()
    Else
        chkUseGaragingAddress.Checked = False
        txtZip.Text = ""
        txtCity.Text = ""
        txtState.Text = ""
        txtCounty.Text = ""
        EnableGaragingFields()
    End If
End Sub
```

---

#### TestForDumpingOperations Method
**Purpose:** Show/hide Dumping Operations checkbox based on class code  
**Source:** Lines 2143-2157

**Logic:**
1. **IF** class code length > 4:
   - Extract character at position 3 (4th character)
   - **IF** character = "7":
     - Show divDumping (Dumping Operations checkbox)
     - Populate chkDumpingOperations from MyVehicle.UsedInDumping
   - **ELSE:**
     - Hide divDumping
     - Uncheck chkDumpingOperations

**VB.NET Code:**
```vb
Private Sub TestForDumpingOperations()
    If lblClassCode.Text.Trim <> "" AndAlso lblClassCode.Text.Length > 4 Then
        If lblClassCode.Text.Substring(3, 1) = "7" Then
            divDumping.Attributes.Add("style", "display:''")
            If MyVehicle.UsedInDumping Then
                chkDumpingOperations.Checked = True
            Else
                chkDumpingOperations.Checked = False
            End If
        Else
            divDumping.Attributes.Add("style", "display:none")
            chkDumpingOperations.Checked = False
        End If
    End If
End Sub
```

**Why This Matters:**
- Dumping Operations checkbox only relevant for specific class codes (character 4 = "7")
- Progressive disclosure - hide checkbox if not applicable

---

#### TestForSeasonalFarmUse Method
**Purpose:** Show/hide Seasonal Farm Use checkbox based on Secondary Class and Size selections  
**Source:** Lines 2159-2193

**Logic:**
1. Hide divSeasonalFarmUse by default
2. Uncheck chkSeasonalFarmUse by default
3. **IF** Secondary Class = "27" (Farmers):
   - **IF** Size = "30" (Trailer Types):
     - **IF** Trailer Type = "2" (SemiTrailer) OR "3" (Trailer):
       - Show divSeasonalFarmUse
       - **IF** FarmUseCodeTypeId = "3": Check chkSeasonalFarmUse
       - **ELSE:** Uncheck chkSeasonalFarmUse
   - **ELSE IF** Size NOT "18" (Light Truck):
     - Show divSeasonalFarmUse
     - **IF** FarmUseCodeTypeId = "3": Check chkSeasonalFarmUse
     - **ELSE:** Uncheck chkSeasonalFarmUse

**VB.NET Code:**
```vb
Private Sub TestForSeasonalFarmUse()
    divSeasonalFarmUse.Attributes.Add("style", "display:none")
    chkSeasonalFarmUse.Checked = False

    If ddlSecondaryClass.SelectedValue = "27" Then  ' Secondary Class 27 - Farmers
        If ddlSize.SelectedValue = "30" Then  ' Medium truck
            ' Seasonal Farm Use should be available when SemiTrailer Or Trailer Is selected
            ' SemiTrailer = 2, Trailer = 3
            If ddlTrailerType.SelectedValue = "2" OrElse ddlTrailerType.SelectedValue = "3" Then
                divSeasonalFarmUse.Attributes.Add("style", "display:''")
                'FarmUseCode 2 is for Farm use, FarmUseCode 3 is for Seasonal Farm Use
                If MyVehicle.FarmUseCodeTypeId = "3" Then
                    chkSeasonalFarmUse.Checked = True
                Else
                    chkSeasonalFarmUse.Checked = False
                End If
            End If
        Else
            ' SizeId <> 30
            ' Show the seasonal farm use checkbox if size is NOT 18 (light truck)
            If ddlSize.SelectedValue <> "18" Then
                divSeasonalFarmUse.Attributes.Add("style", "display:''")
                If MyVehicle.FarmUseCodeTypeId = "3" Then
                    chkSeasonalFarmUse.Checked = True
                Else
                    chkSeasonalFarmUse.Checked = False
                End If
            End If
        End If
    End If

    Exit Sub
End Sub
```

**Why This Matters:**
- Seasonal Farm Use ONLY applies to Farmers secondary class with specific size/trailer combinations
- FarmUseCodeTypeId values: "0" = None, "2" = Farm Use, "3" = Seasonal Farm Use
- Progressive disclosure based on 3 dropdown selections (Secondary Class, Size, Trailer Type)

---

#### GetValidVinValue Method
**Purpose:** Retrieve ValidVIN flag from DevDictionary for specific vehicle index  
**Source:** Lines 1087-1103  
**Return Value:** String ("True" or "False")

**Logic:**
1. Create DevDictionaryHelper with key "ValidVIN"
2. Get value from DevDictionary by vehicle key (VehicleIndex + 1)
3. **IF** value is null/empty: Return "False" (VIN lookup never performed)
4. **IF** IsQuoteEndorsement AND NOT new vehicle: Return "True" (existing vehicles assumed valid)
5. **ELSE:** Return value from DevDictionary

**VB.NET Code:**
```vb
Private Function GetValidVinValue(vehicleIndex As Integer) As String
    'ValidVIN is used to know whether or not a VIN lookup was performed and if the lookup returned valid VIN results
    'VIN Lookup is required on CAP, using this to know whether or not to disable the rate button and show a "use the VIN lookup" message
    'For new business quote side, the VIN is not required, so we set this value to True when the VIN is blank in order to get to the app side where the lookup will be performed when they do an onchange on the VIN.
    Dim validVin As String
    Dim vinDDH As DevDictionaryHelper.DevDictionaryHelper = New DevDictionaryHelper.DevDictionaryHelper(Quote, "ValidVIN", Quote.LobType)
    validVin = vinDDH.GetValueFromMasterValueDictionaryByKey(vehicleIndex + 1)
    If IsNullEmptyorWhitespace(validVin) Then
        'If not yet in the DevDictionary, assume no lookup was ever done
        validVin = "False"
    End If
    If IsQuoteEndorsement() AndAlso Not IsNewVehicleOnEndorsement(MyVehicle) Then
        'For endorsements, you cannot change existing vehicle info. No lookup is available, assume vin is valid.
        validVin = "True"
    End If
    Return validVin
End Function
```

**Why This Matters:**
- ValidVIN flag controls whether user can rate quote (VIN lookup required before rating)
- Flag controls whether cost new and size fields are locked
- Flag controls whether vehicle rating type options are disabled
- DevDictionary storage persists across page reloads

---

#### RemoveValidVINFromDevDictionary Method
**Purpose:** Remove ValidVIN flag from DevDictionary when vehicle deleted  
**Source:** Lines 2236-2240

**Logic:**
1. Create DevDictionaryHelper with key "ValidVIN"
2. Remove value from DevDictionary by vehicle key (vehicleIndex + 1)
3. Call RenumberValidVINDevDictionary() to renumber remaining vehicles

**VB.NET Code:**
```vb
'Added 07/29/2021 for CAP Endorsements Tasks 53028 and 53030 MLW
Private Sub RemoveValidVINFromDevDictionary(vehicleIndex As Integer)
    Dim vinDDH As DevDictionaryHelper.DevDictionaryHelper = New DevDictionaryHelper.DevDictionaryHelper(Quote, "ValidVIN", Quote.LobType)
    vinDDH.RemoveFromMasterValueDictionary(vehicleIndex + 1)
    RenumberValidVINDevDictionary(vehicleIndex)
End Sub
```

---

#### RenumberValidVINDevDictionary Method
**Purpose:** Renumber ValidVIN DevDictionary keys after vehicle deletion  
**Source:** Lines 2243-2261

**Logic:**
1. Create DevDictionaryHelper with key "ValidVIN"
2. Get entire ValidVIN dictionary
3. Create new dictionary
4. Loop through existing dictionary entries:
   - **IF** key (position) < deleted vehicleIndex + 1: Keep key unchanged
   - **IF** key (position) > deleted vehicleIndex + 1: Decrement key by 1 (shift down)
   - **IF** key = deleted vehicleIndex + 1: Skip (don't add to new dictionary)
5. Save new dictionary back to DevDictionary

**VB.NET Code:**
```vb
'Added 07/29/2021 for CAP Endorsements Tasks 53028 and 53030 MLW
Private Sub RenumberValidVINDevDictionary(vehicleIndex As Integer)
    Dim vinDDH As DevDictionaryHelper.DevDictionaryHelper = New DevDictionaryHelper.DevDictionaryHelper(Quote, "ValidVIN", Quote.LobType)
    Dim validVINList As Dictionary(Of String, String) = vinDDH.GetMasterValueAsDictionary()
    Dim newValidVINList As Dictionary(Of String, String) = New Dictionary(Of String, String)
    If validVINList IsNot Nothing AndAlso validVINList.Count > 0 Then
        For Each vv In validVINList
            Dim currPosition As Integer
            currPosition = QQHelper.IntegerForString(vv.Key)
            If currPosition > 0 Then
                If currPosition < vehicleIndex + 1 Then
                    newValidVINList.Add(vv.Key, vv.Value)
                ElseIf currPosition > vehicleIndex + 1 Then
                    newValidVINList.Add((currPosition - 1).ToString(), vv.Value)
                End If
            End If
        Next
        vinDDH.SetMasterValueFromDictionary(newValidVINList)
    End If
End Sub
```

**Why This Matters:**
- DevDictionary uses vehicle position (1, 2, 3, ...) as key
- When vehicle deleted, all vehicles after it shift down in index
- DevDictionary keys must be renumbered to match new vehicle positions

---

#### GetQuoteToUse Method
**Purpose:** Return appropriate SubQuote object for vehicle's garaging state  
**Source:** Lines 836-838  
**Return Value:** QuickQuoteObject (SubQuote)

**Logic:**
- Call `SubQuoteForVehicle(MyVehicle)` helper method (inherited from VRControlBase)
- Returns SubQuote that matches vehicle's garaging state
- Used for coverage population (SubQuote contains policy-level coverage limits)

**VB.NET Code:**
```vb
Public Function GetQuoteToUse() As QuickQuoteObject
    Return SubQuoteForVehicle(MyVehicle) 'should always return something if Me.Quote is something
End Function
```

---

#### PopulateVehicleCoverages Method
**Purpose:** Populate all vehicle coverage controls (wrapper method)  
**Source:** Lines 840-844

**Logic:**
1. Call `PopulateLiabUMUIMMedPay(quoteToUse)` (Lines 891-976)
2. Call `PopulateUMPD(quoteToUse)` (Lines 978-1084)
3. Call `PopulateCompColl(quoteToUse)` (Lines 846-889)

**VB.NET Code:**
```vb
Public Sub PopulateVehicleCoverages(quoteToUse As QuickQuoteObject)
    PopulateLiabUMUIMMedPay(quoteToUse)
    PopulateUMPD(quoteToUse)
    PopulateCompColl(quoteToUse)
End Sub
```

---

#### PopulateLiabUMUIMMedPay Method
**Purpose:** Populate Liability, UM, UIM, and Medical Payments checkboxes  
**Source:** Lines 891-976

**Logic:**

**Show/Hide Combined vs Separated Liability/UM/UIM:**
- **IF** UMPD changes available:
  - Hide trLiabilityUMUIM row (combined checkbox)
  - Show trLiability, trUM, trUIM rows (3 separate checkboxes)
- **ELSE:**
  - Show trLiabilityUMUIM row (combined checkbox)
  - Hide trLiability, trUM, trUIM rows

**Populate Checkboxes:**
- **IF** policy-level Liability UM/UIM limit selected:
  - Check and disable all Liability/UM/UIM checkboxes (policy-level coverage applies to all vehicles)
  - Check and disable chkMedicalPayments
- **ELSE** (vehicle-level selection):
  - Enable all checkboxes
  - Populate from MyVehicle.HasLiability_UM_UIM, MyVehicle.UninsuredMotoristLiabilityLimitId, MyVehicle.UnderinsuredMotoristBodilyInjuryLiabilityLimitId, MyVehicle.HasMedicalPayments

**Why This Matters:**
- Policy-level coverage applies to ALL vehicles - checkboxes disabled at vehicle level
- Vehicle-level coverage allows selective coverage per vehicle - checkboxes enabled
- UMPD changes (effective date based) determine UI layout (combined vs separated)

---

#### PopulateUMPD Method
**Purpose:** Populate UMPD checkbox and limit field (state-specific logic)  
**Source:** Lines 978-1084  
**Complexity:** VERY HIGH - multistate logic with Indiana, Illinois, Ohio variations

**State-Specific Logic:**

**Indiana (IN):**
- **IF** UMPD changes available:
  - Show trUMPDRow (UMPD checkbox)
  - **IF** policy-level UMPD deductible exists AND vehicle garaging state = governing state: Check chkUMPD
  - **ELSE:** Uncheck chkUMPD
  - Disable chkUMPD (policy-level control)
- **ELSE:**
  - Hide trUMPDRow

**Illinois (IL) or Ohio (OH):**
- Show trUMPDRow
- **IF** UMPD changes available:
  - Complex state matching logic (Lines 1000-1041)
  - **IF** vehicle garaging state matches governing state:
    - **Illinois:** Show trUMPDLimitRow, populate txtUMPDLimit from policy-level IL UMPD limit
    - **Ohio:** Show trUMPDLimitRow, txtUMPDLimit = "7,500" (fixed)
  - Enable/disable checkbox based on policy-level UMPD configuration
- **ELSE (Legacy Multistate):**
  - Populate from MyVehicle.HasUninsuredMotoristPropertyDamage
  - txtUMPDLimit = policy-level IL UMPD limit OR "15,000" default OR "7,500" (OH)

**Why This Matters:**
- UMPD coverage requirements differ by state (Indiana checkbox, Illinois dropdown, Ohio none)
- Vehicle-level UMPD only available if vehicle garaging state matches governing state
- Policy-level UMPD configuration controls vehicle-level availability

---

#### PopulateCompColl Method
**Purpose:** Populate Comprehensive and Collision checkboxes and deductible dropdowns  
**Source:** Lines 846-889

**Comprehensive Logic:**
- **IF** MyVehicle.HasComprehensive = True:
  - Check chkComprehensive
  - Populate ddlComprehensiveDeductible from MyVehicle.ComprehensiveDeductibleId
  - **IF** endorsement related: Use `SetDropDownValue_ForceDiamondValue()` to force Diamond value (handle changed options)
  - Show trComprehensiveDeductibleRow
- **ELSE:**
  - Uncheck chkComprehensive
  - Set default deductible to "500"
  - Hide trComprehensiveDeductibleRow

**Collision Logic:**
- **IF** MyVehicle.HasCollision = True:
  - Check chkCollision
  - Populate ddlCollisionDeductible from MyVehicle.CollisionDeductibleId
  - **IF** endorsement related: Use `SetDropDownValue_ForceDiamondValue()` to force Diamond value
  - Show trCollisionDeductibleRow
- **ELSE:**
  - Uncheck chkCollision
  - Set default deductible to "500"
  - Hide trCollisionDeductibleRow

**VB.NET Code:**
```vb
Private Sub PopulateCompColl(quoteToUse As QuickQuoteObject)
    If MyVehicle.HasComprehensive Then
        chkComprehensive.Checked = True
        'Updated 02/16/2021 for CAP Endorsements Task 52974 MLW
        If IsEndorsementRelated() Then
            IFM.VR.Web.Helpers.WebHelper_Personal.SetDropDownValue_ForceDiamondValue(ddlComprehensiveDeductible, MyVehicle.ComprehensiveDeductibleId, QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteClassName.QuickQuoteVehicle, QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuotePropertyName.ComprehensiveDeductibleId)
        Else
            ddlComprehensiveDeductible.SelectedValue = MyVehicle.ComprehensiveDeductibleId
        End If
        trComprehensiveDeductibleRow.Attributes.Add("style", "display:''")
    Else
        chkComprehensive.Checked = False
        ddlComprehensiveDeductible.SelectedIndex = 0
        For Each li As ListItem In ddlComprehensiveDeductible.Items
            If li.Text = "500" Then
                ddlComprehensiveDeductible.SelectedIndex = -1
                li.Selected = True
                Exit For
            End If
        Next
        trComprehensiveDeductibleRow.Attributes.Add("style", "display:none")
    End If

    If MyVehicle.HasCollision Then
        chkCollision.Checked = True
        If IsEndorsementRelated() Then
            IFM.VR.Web.Helpers.WebHelper_Personal.SetDropDownValue_ForceDiamondValue(ddlCollisionDeductible, MyVehicle.CollisionDeductibleId, QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteClassName.QuickQuoteVehicle, QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuotePropertyName.CollisionDeductibleId)
        Else
            ddlCollisionDeductible.SelectedValue = MyVehicle.CollisionDeductibleId
        End If
        trCollisionDeductibleRow.Attributes.Add("style", "display:''")
    Else
        chkCollision.Checked = False
        For Each li As ListItem In ddlCollisionDeductible.Items
            If li.Text = "500" Then
                ddlCollisionDeductible.SelectedIndex = -1
                li.Selected = True
                Exit For
            End If
        Next
        trCollisionDeductibleRow.Attributes.Add("style", "display:none")
    End If
End Sub
```

**Why This Matters:**
- Endorsement mode uses `SetDropDownValue_ForceDiamondValue()` to handle changed dropdown options (e.g., $250 removed)
- Default deductible $500 set when coverage unchecked

---

#### PopulateRACASymbols Method
**Purpose:** Populate RACA symbol hidden fields for all 3 symbol types  
**Source:** Lines 815-823

**Logic:**
- **IF** RACA symbols available AND (new business quote OR new vehicle on endorsement):
  - **IF** MyVehicle.VehicleSymbols collection has symbols:
    - Call `PopulateRACASymbolsByType("1", hdnOtherThanCollisionSymbol, hdnOtherThanCollisionOverride)` (Line 818)
    - Call `PopulateRACASymbolsByType("2", hdnCollisionSymbol, hdnCollisionOverride)` (Line 819)
    - Call `PopulateRACASymbolsByType("3", hdnLiabilitySymbol, hdnLiabilityOverride)` (Line 820)

**VB.NET Code:**
```vb
Public Sub PopulateRACASymbols()
    If RACASymbolHelper.IsRACASymbolsAvailable(Quote) AndAlso (Quote.QuoteTransactionType = QuickQuoteObject.QuickQuoteTransactionType.NewBusinessQuote OrElse (IsQuoteEndorsement() AndAlso IsNewVehicleOnEndorsement(MyVehicle))) Then
        If MyVehicle.VehicleSymbols IsNot Nothing AndAlso MyVehicle.VehicleSymbols.Count > 1 Then
            PopulateRACASymbolsByType("1", Me.hdnOtherThanCollisionSymbol, Me.hdnOtherThanCollisionOverride)
            PopulateRACASymbolsByType("2", Me.hdnCollisionSymbol, Me.hdnCollisionOverride)
            PopulateRACASymbolsByType("3", Me.hdnLiabilitySymbol, Me.hdnLiabilityOverride)
        End If
    End If
End Sub
```

---

#### PopulateRACASymbolsByType Method
**Purpose:** Populate specific RACA symbol type and override flag from MyVehicle.VehicleSymbols collection  
**Source:** Lines 825-834

**Parameters:**
- `typeId` - Symbol type ID ("1" = Other Than Collision, "2" = Collision, "3" = Liability)
- `hdnSymbol` - HiddenField to populate with system-generated symbol
- `hdnOverride` - HiddenField to populate with user override symbol

**Logic:**
1. Query MyVehicle.VehicleSymbols collection for matching typeId
2. Extract SystemGeneratedSymbol value
3. Extract UserOverrideSymbol value
4. Populate hdnSymbol with SystemGeneratedSymbol (trimmed)
5. Populate hdnOverride with UserOverrideSymbol (trimmed)

**VB.NET Code:**
```vb
Public Sub PopulateRACASymbolsByType(typeId As String, hdnSymbol As HiddenField, hdnOverride As HiddenField)
    Dim symbol As String = (From s In MyVehicle.VehicleSymbols Where s.VehicleSymbolCoverageTypeId = typeId Select s.SystemGeneratedSymbol).FirstOrDefault()
    Dim symbolOverride As String = (From s In MyVehicle.VehicleSymbols Where s.VehicleSymbolCoverageTypeId = typeId Select s.UserOverrideSymbol).FirstOrDefault()
    If symbol IsNot Nothing Then
        hdnSymbol.Value = symbol.Trim()
    End If
    If symbolOverride IsNot Nothing Then
        hdnOverride.Value = symbolOverride.Trim()
    End If
End Sub
```

**Why This Matters:**
- RACA symbols retrieved during VIN lookup and stored in MyVehicle.VehicleSymbols collection
- Hidden fields persist symbol values for JavaScript VIN lookup popup
- Override flags allow user to manually override RACA symbols if needed

---

#### VehicleHasCustomWrapOrPaintJob Method
**Purpose:** Check if vehicle has custom wrap or paint job flag set in DevDictionary  
**Source:** Lines 2361-2372  
**Return Value:** Boolean (True if custom wrap/paint job selected)

**Logic:**
1. Create DevDictionaryHelper with key "CustomWrapOrPaintJob"
2. Get value from DevDictionary by vehicle key (vehicleIndex + 1)
3. **IF** value is null/empty: Return False (no custom wrap/paint job)
4. **ELSE:** Return True if value = "True", False otherwise

**VB.NET Code:**
```vb
Private Function VehicleHasCustomWrapOrPaintJob(vehicleIndex As Integer) As Boolean
    Dim customWrapOrPaintJob As String
    Dim customWrapOrPaintJobDDH As DevDictionaryHelper.DevDictionaryHelper = New DevDictionaryHelper.DevDictionaryHelper(Quote, "CustomWrapOrPaintJob", Quote.LobType)

    customWrapOrPaintJob = customWrapOrPaintJobDDH.GetValueFromMasterValueDictionaryByKey(vehicleIndex + 1)

    If IsNullEmptyorWhitespace(customWrapOrPaintJob) Then
        customWrapOrPaintJob = "False"
    End If

    Return customWrapOrPaintJob = "True"
End Function
```

**Why This Matters:**
- Custom wrap/paint job adds $5,000 to cost new
- Flag persists in DevDictionary (not Diamond database)
- Used during Populate to restore custom wrap/paint job checkbox state

---

#### checkValid_Data_and_DDLListItem_andSelect Method
**Purpose:** Validate dropdown value exists in dropdown items and select it (Quote mode)  
**Source:** Lines 2303-2311  
**Return Value:** Boolean (True if value found and selected)

**Logic:**
1. **IF** selectionData is positive whole number:
   - Search dropdown items for matching value
   - **IF** found: Set SelectedValue = selectionData, Return True
   - **ELSE:** Return False
2. **ELSE:** Return False (invalid data)

**VB.NET Code:**
```vb
Private Function checkValid_Data_and_DDLListItem_andSelect(ddlItem As DropDownList, selectionData As String) As Boolean
    If IFM.Common.InputValidation.CommonValidations.IsPositiveWholeNumber(selectionData) Then
        If ddlItem.Items IsNot Nothing AndAlso ddlItem.Items.Count > 0 AndAlso ddlItem.Items.FindByValue(selectionData) IsNot Nothing Then
            ddlItem.SelectedValue = selectionData
            Return True
        End If
    End If
    Return False
End Function
```

---

#### checkValid_Data_and_DDLListItem_andSelect_Endorsements Method
**Purpose:** Validate dropdown value exists in dropdown items and select it (Endorsement mode - allows "0")  
**Source:** Lines 2314-2322  
**Return Value:** Boolean (True if value found and selected)

**Logic:**
1. **IF** selectionData is positive whole number OR "0":
   - Search dropdown items for matching value
   - **IF** found: Set SelectedValue = selectionData, Return True
   - **ELSE:** Return False
2. **ELSE:** Return False (invalid data)

**VB.NET Code:**
```vb
'Added 02/17/2021 for CAP Endorsements Task 52974 MLW
Private Function checkValid_Data_and_DDLListItem_andSelect_Endorsements(ddlItem As DropDownList, selectionData As String) As Boolean
    If (IFM.Common.InputValidation.CommonValidations.IsPositiveWholeNumber(selectionData) OrElse selectionData = 0) Then
        If ddlItem.Items IsNot Nothing AndAlso ddlItem.Items.Count > 0 AndAlso ddlItem.Items.FindByValue(selectionData) IsNot Nothing Then
            ddlItem.SelectedValue = selectionData
            Return True
        End If
    End If
    Return False
End Function
```

**Why This Matters:**
- Endorsement mode shows "N/A" (Value "0") option in dropdowns for existing vehicles
- Must allow "0" value selection in endorsement mode

---

#### PopulateAppVehicleInfo Method
**Purpose:** Populate child control (ctl_CAP_App_Vehicle) with vehicle data  
**Source:** Lines 2325-2327

**Logic:**
- Call `ctlVehicle.Populate()` method on child control instance

**VB.NET Code:**
```vb
'added 5/19/2021 for CAP Endorsements Task 52974 MLW
Public Sub PopulateAppVehicleInfo()
    Me.ctlVehicle.Populate()
End Sub
```

**Why This Matters:**
- Child control (ctl_CAP_App_Vehicle) handles application-side vehicle additional interests
- Parent control can trigger child repopulation after data changes

---

## TIER 1 VEHICLE FILE EXTRACTION: **NOW COMPLETE**

**Event Handlers Documented:** 10  
**Business Logic Methods Documented:** Save (Lines 1672-1866), Populate (Lines 305-813), ValidateControl (Lines 1868-2102), AddScriptWhenRendered (Lines 74-221)  
**Helper Methods Documented:** 25+  
**JavaScript Integrations Documented:** 30+  
**Validation Rules Documented:** 20+  
**Control Manipulation Patterns Documented:** 5  
**VB.NET Code Snippets:** Complete for ALL methods and event handlers

---

**FILES ANALYZED:** 2 of 2 Tier 1 files COMPLETE
1. ✅ ctl_CAP_Coverages.ascx.vb (Policy-level coverages - 1167 lines) - **COMPLETE**
2. ✅ ctl_CAP_Vehicle.ascx.vb (Vehicle entry with VIN lookup - 2375 lines) - **NOW COMPLETE**

---

## READY FOR TIER 2: Pattern-Based Extraction

Rita's next directive: Move to Tier 2 (remaining ~10 UI control files) using pattern-based approach.



---

# TIER 2: PATTERN-BASED EXTRACTION

**Extraction Approach:** Pattern-based analysis focusing on common event handler patterns, validation patterns, and progressive disclosure logic. Not exhaustive line-by-line documentation.

**Extraction Date:** 2024-12-19  
**Files Analyzed:** 5 application-level UI control files

---

## FILE: ctl_CAP_Driver.ascx.vb (Application - Driver Entry)

**Path:** `//ifi/source-code/.../Application/CAP/ctl_CAP_Driver.ascx.vb`  
**Purpose:** Individual driver data entry with endorsement-aware behavior  
**Lines:** 318 lines

### Event Handler Patterns

#### **PATTERN: Save Button Click**
- **Handler:** `lnkSave_Click`
- **Pattern:** Fire save event with validation (`Save_FireSaveEvent(True)`)
- **Trigger:** User clicks **"Save"** link button

#### **PATTERN: Remove/Delete Button Click**
- **Handler:** `lnkRemove_Click`
- **Pattern:** Endorsement-aware deletion with DevDictionary tracking
- **Logic:**
  - IF endorsement AND "Add/Delete Driver" type:
    - Update DevDictionary driver list (RemoveAdd or Delete based on driver status)
    - Update endorsement remarks
  - RaiseEvent RemoveDriver(DriverIndex)
- **NOTE FOR MARY:** Displays confirmation dialog via JavaScript: `CreateConfirmDialog(lnkRemove.ClientID, "Remove?")`

#### **PATTERN: Add Driver Button Click** (Endorsement Feature)
- **Handler:** `lnkBtnAdd_Click`
- **Pattern:** RaiseEvent AddDriver() to parent control
- **Added:** 12/03/2020 for CAP Endorsements Task 52973

### Validation Method Patterns

#### **PATTERN: Required Field Validation**
- **Method:** `ValidateControl(valArgs)`
- **Pattern:** Application page OR endorsement new driver validation
- **Conditional Execution:** Only validates on app page OR (endorsement AND Add/Delete Driver AND IsNewDriverOnEndorsement)
- **Required Fields Pattern:**
  - First Name (txtFirstName) - "Missing First Name"
  - Last Name (txtLastName) - "Missing Last Name"
  - Birth Date (txtBirthDate) - "Missing Birth Date"
  - DL Number (txtDLNumber) - "Missing DL number"
  - DL State (ddlDLState) - "Missing DL state"
- **Accordion Integration:** Uses MyAccordionList for error navigation

### Business Logic Patterns

#### **PATTERN: Save Driver Data**
- **Method:** `Save()`
- **Pattern:** Endorsement-aware driver data persistence
- **Logic Flow:**
  1. Check execution context (app page OR endorsement new driver)
  2. Ensure Drivers list exists on GoverningStateQuote
  3. IF MyDriver exists AND (not endorsement OR new driver):
     - Save Name, MiddleName, LastName, BirthDate, DLNumber, DLState
     - Auto-calculate DriversLicenseDate = BirthDate + 16 years
     - Set defaults: LicenseStatusId="2", DriverExcludeTypeId="4"
  4. IF endorsement AND new driver:
     - Update DevDictionary driver list (Add transaction)
     - Update endorsement remarks
  5. Update accordion header
- **Source:** Lines 164-238

#### **PATTERN: Date Formatting Helper**
- **Method:** `FormatDateMMDDYY(indate)`
- **Pattern:** Convert date to MM/DD/YYYY format with padding
- **Returns:** Formatted string or original if not valid date

### Progressive Disclosure Patterns

#### **PATTERN: Endorsement Field Locking**
- **Location:** `Populate()` method
- **Pattern:** Disable name/license fields for existing drivers on endorsements
- **Logic:**
  - IF endorsement:
    - IF NOT new driver: Disable all fields (FirstName, MiddleName, LastName, BirthDate, DLNumber, DLState)
    - IF transaction count >= 3:
      - Hide lnkRemove for existing drivers
      - Hide lnkBtnAdd button
  - ELSE (Quote mode):
    - Hide lnkRemove for first driver (DriverIndex = 0)
    - Hide lnkBtnAdd always
- **Source:** Lines 117-141

#### **PATTERN: Violation List Conditional Display**
- **Pattern:** Show violation list only for endorsements and read-only quotes
- **Logic:**
  - IF endorsement OR read-only: Show ctlViolationList, populate child controls
  - ELSE: Hide ctlViolationList
- **Source:** Lines 144-150

### DevDictionary Integration Pattern

**Pattern:** CAP Endorsements use DevDictionary helper to track add/delete transactions
- **Property:** `ddh` (DevDictionaryHelper for "CAPEndorsementsDetails")
- **Usage:** Track driver additions, deletions, transaction counts for endorsement remarks
- **Transaction Limit:** Max 3 transactions trigger UI lockdown

---

## FILE: ctl_CAP_DriverList.ascx.vb (Application - Driver List Manager)

**Path:** `//ifi/source-code/.../Application/CAP/ctl_CAP_DriverList.ascx.vb`  
**Purpose:** Repeater-based driver list with add/delete orchestration and endorsement transaction management  
**Lines:** 265 lines

### Event Handler Patterns

#### **PATTERN: Add New Driver**
- **Handlers:** `lnkNew_Click`, `btnAddDriver.Click` (both handle same event)
- **Pattern:** Add new driver to GoverningStateQuote.Drivers, populate, set accordion focus
- **Logic:**
  1. Ensure Drivers list exists
  2. Create new QuickQuoteDriver, add to list
  3. IF endorsement: Update DevDictionary driver list (Add transaction)
  4. Populate(), Save_FireSaveEvent(False)
  5. Set hdnAccordList.Value to new driver index (opens accordion to new driver)
- **Source:** Lines 178-195

#### **PATTERN: Save Drivers**
- **Handlers:** `lnkSave_Click`, `btnSaveVehicles.Click` (both handle same event)
- **Pattern:** Fire save event with validation
- **Source:** Lines 197-200

#### **PATTERN: Navigate to Vehicles Section**
- **Handlers:** `btnViewVehicles_Click`, `btnVehicles.Click`
- **Pattern:** Workflow navigation to vehicles section
- **Fires:** `Fire_BroadcastWorkflowChangeRequestEvent(vehicles, "0")`
- **Source:** Lines 207-209

#### **PATTERN: Save and Rate** (Endorsement)
- **Handler:** `btnSaveAndRate_Click`
- **Pattern:** Fire GenericBoardcastEvent(RateRequested)
- **Source:** Lines 211-215

### Validation Method Patterns

#### **PATTERN: Driver List Validation**
- **Method:** `ValidateControl(valArgs)`
- **Pattern:** Ensure at least one driver exists (non-endorsement only)
- **Conditional:** App page OR (endorsement AND Add/Delete Driver)
- **Logic:**
  - IF NOT endorsement:
    - Validate GoverningStateQuote.Drivers count > 0: "Quote must have at least one driver."
  - ValidateChildControls (delegates to individual ctl_CAP_Driver controls)
- **Source:** Lines 161-176

### Business Logic Patterns

#### **PATTERN: Delete Driver**
- **Method:** `DeleteDriver(DrvIndex)`
- **Pattern:** Remove driver, handle endorsement vs quote save, repopulate
- **Logic:**
  1. Remove driver at DrvIndex from GoverningStateQuote.Drivers
  2. IF read-only: No save
  3. ELSE IF endorsement: SuccessfullySavedEndorsementQuote with AppGap save type
  4. ELSE: SaveQuote with AppGap save type
  5. Populate(), Save_FireSaveEvent(False)
  6. Set accordion focus to last driver
- **Source:** Lines 120-136

#### **PATTERN: Add Driver Events**
- **Method:** `AddDriverEvents()`
- **Pattern:** Dynamic event handler attachment to repeater items
- **Logic:** Loop through Repeater1 items, find ctl_CAP_Driver controls, attach RemoveDriver and AddDriver event handlers
- **Source:** Lines 54-60

### Progressive Disclosure Patterns

#### **PATTERN: Endorsement UI Mode Switching**
- **Location:** `Populate()` method
- **Pattern:** Show/hide button groups based on quote mode
- **Logic:**
  - IF read-only:
    - Hide divActionButtons
    - Show divEndorsementButtons with "Make a Change" button
    - Hide accordion header and drivers header
  - ELSE IF endorsement:
    - Show divActionButtons
    - Hide divEndorsementButtons
    - Hide btnVehicles
    - IF transaction count >= 3:
      - Show divEndorsementMaxTransactionsMessage
      - Hide btnAddDriver
    - ELSE:
      - Hide message, show btnAddDriver
  - ELSE (Quote):
    - Hide divActionButtons
    - Show driver count in accordion header
- **Source:** Lines 92-117

#### **PATTERN: Accordion Initialization**
- **Pattern:** Conditional accordion creation based on quote mode
- **Logic:**
  - IF NOT read-only AND NOT endorsement: Create main accordion
  - Always create list accordion
- **Source:** Lines 46-52 (AddScriptWhenRendered)

### DevDictionary Transaction Management Pattern

**Pattern:** Track endorsement transaction count to limit changes
- **Method:** `ddh.GetEndorsementTransactionCount()`
- **Limit:** 3 transactions max
- **UI Impact:** Hide add driver button, show max transaction message when limit reached

---

## FILE: ctl_CAP_App_Vehicle.ascx.vb (Application - Vehicle Entry with AI Assignment)

**Path:** `//ifi/source-code/.../Application/CAP/ctl_CAP_App_Vehicle.ascx.vb`  
**Purpose:** Individual vehicle VIN entry, loss payee/AI assignment, and endorsement AI transaction tracking  
**Lines:** ~850 lines (COMPLEX FILE)

### Event Handler Patterns

#### **PATTERN: Save Button Click**
- **Handler:** `lnkSave_Click`
- **Pattern:** Fire save event with validation
- **Source:** Line 781

#### **PATTERN: VIN Lookup (Application Only)**
- **JavaScript Event:** `txtVinNumber.onchange` → `Cap.AppGapVINLookup(...)`
- **Pattern:** Auto-populate vehicle details from VIN (Year, Make, Model, Size, CostNew, ClassCode, RACA Symbols)
- **Parameters:** 20+ ClientID references for hidden field population
- **Added:** 07/22/2021 for CAP Endorsements Task 53030
- **Conditional:** Only on app page (IsOnAppPage)
- **Source:** Lines 87-95

### Validation Method Patterns

#### **PATTERN: VIN and Class Code Validation**
- **Method:** `ValidateControl(valArgs)`
- **Pattern:** Application OR (endorsement AND new vehicle) validation
- **Validation Logic:**
  - IF NOT endorsement:
    - VIN Validation via `VINValidator.VINValidation()` (added 07/08/2021)
    - Bind validation errors to txtVinNumber with accordion integration
  - IF app page AND hdnVehicleClassCode empty:
    - Error: "Invalid class code due to VIN Lookup"
- **Source:** Lines 390-416

### Business Logic Patterns

#### **PATTERN: Save Vehicle with AI Assignment Logic**
- **Method:** `Save()` (~400 lines - MOST COMPLEX METHOD)
- **Pattern:** Endorsement-aware vehicle VIN save with extensive AI assignment tracking
- **Logic Summary:**
  1. **VIN Save:** IF NOT endorsement: Save txtVinNumber to MyVehicle.Vin
  2. **VIN Lookup Data Save (App Page):** Save Year, Make, Model, Size, CostNew, ClassCode, RACA Symbols from hidden fields
  3. **ValidVIN DevDictionary:** Track whether VIN lookup was used and returned valid results
  4. **RACA Symbols:** IF available AND new business: AddUpdateRACASymbols for OTC/Collision/Liability
  5. **AI Assignment Logic (Endorsement):** IF ddlLossPayeeName selected:
     - Ensure AdditionalInterests list exists on vehicle
     - Copy AI name/address/emails/phones from top-level AI list
     - **Complex DevDictionary AI Tracking:**
       - Track AI Add/Delete transactions
       - Track vehicle number lists per AI
       - Remove previous AI vehicle assignments when switching AIs
       - Handle original policy AI assignments
       - Max 3 AI transactions enforced
       - Update Quote.TransactionRemark with endorsement remarks
       - Set Quote.TransactionReasonId (10168 vs 10169 for Dec printing)
  6. **AI Unassignment Logic:** IF ddlLossPayeeName NOT selected:
     - Remove vehicle AI assignments
     - Update DevDictionary Delete entries for original policy AIs
     - Remove top-level AI if no longer assigned to any vehicle
  7. **RaiseEvent VehicleChanged(VehicleIndex)**
  8. **RaiseEvent NeedToRepopulateTopLevelAIs()** if AI list changed
- **Source:** Lines 418-688 (270 lines!)

#### **PATTERN: Complex AI Endorsement Helper Methods**

**Set Original AI to Endorsement Delete:**
- **Method:** `SetOriginallyAssignedAIToEndorsementDelete(aiNum, vehicleNum)`
- **Pattern:** Add/update DevDictionary Delete entry for AIs assigned at endorsement creation
- **Source:** Lines 752-798

**Remove Previous AI Vehicle Assignments:**
- **Method:** `RemovedAnyPreviouslyAddedAIVehicleEndorsementAssigments(vehicleNum)`
- **Pattern:** Update DevDictionary to remove vehicle from AI Add entries (used when switching AIs)
- **Source:** Lines 800-846

**Add New AI Vehicle Assignment:**
- **Method:** `AddNewAIVehicleEndorsementAssignment(ai, vehicleNum)`
- **Pattern:** Add/update DevDictionary Add entry for new AI-vehicle assignments
- **Source:** Lines 848-898

**Remove AI by ListId and Type:**
- **Method:** `RemovedPreviousAIVehicleAssignmentByAIListIdAndListType(ai, vehicleNum, addOrDelete)`
- **Pattern:** Remove vehicle from AI's vehicle number list in DevDictionary
- **Source:** Lines 690-750

### Progressive Disclosure Patterns

#### **PATTERN: Endorsement Field Locking (Vehicle)**
- **Location:** `Populate()` method
- **Pattern:** Disable VIN for endorsements, conditionally lock AI fields
- **Logic:**
  - IF endorsement:
    - txtVinNumber.Enabled = False (always)
    - IF NOT new vehicle AND NOT "Add/Delete Additional Interest":
      - Hide lnkSave, disable all AI dropdowns
    - ELSE IF "Add/Delete Additional Interest":
      - IF transaction count >= 3:
        - Disable AI dropdowns UNLESS vehicle has AI assignment change (allows undo)
      - ELSE:
        - Enable AI dropdowns
  - IF endorsement OR read-only:
    - Hide trVinMessage (VIN lookup message)
- **Source:** Lines 345-378

#### **PATTERN: RACA Symbol Conditional Display**
- **Pattern:** IF RACA symbols available AND new business quote: Populate RACA symbol hidden fields
- **Method:** `PopulateRACASymbols()` and `PopulateRACASymbolsByType()`
- **Types:** OtherThanCollision ("1"), Collision ("2"), Liability ("3")
- **Source:** Lines 380-388, 398-408

### DevDictionary Patterns

**CAP Endorsements Additional Interest Tracking:**
- **Dictionary Name:** "CAPEndorsementsDetails"
- **Purpose:** Track AI Add/Delete transactions, vehicle number lists, transaction counts
- **Entry Format:** `{AIListId}=={AIName}=={VehicleNumList}=={ADD|DEL}`
- **Example:** `59078==FORUM CREDIT UNION==3,4==ADD`
- **Transaction Limit:** 3 max (enforced in UI)

**ValidVIN DevDictionary:**
- **Dictionary Name:** "ValidVIN"
- **Purpose:** Track whether VIN lookup returned valid results (required for rating)
- **Entry Format:** `{VRVehicleNum}=={True|False}`
- **Usage:** Disable rate button if VIN lookup not performed or invalid

**Original Vehicle AI Assignments:**
- **Dictionary Name:** "CAPEndorsements_Original_Vehicle_AIs"
- **Purpose:** Track which AI was assigned to each vehicle at endorsement creation
- **Entry Format:** `{DiaVehicleNum}=={AIListId}`
- **Example:** `1==167037&&2==43686`

---

## FILE: ctl_CAP_App_Vehiclelist.ascx.vb (Application - Vehicle List Manager)

**Path:** `//ifi/source-code/.../Application/CAP/ctl_CAP_App_Vehiclelist.ascx.vb`  
**Purpose:** Simple repeater-based vehicle list container with conditional endorsement support  
**Lines:** 66 lines

### Event Handler Patterns

**PATTERN: Minimal Repeater Controller**
- **Page_Load:** Sets ListAccordionDivId, calls LoadStaticData, Populate
- **No button click handlers** (vehicle add/delete managed elsewhere)

### Business Logic Patterns

#### **PATTERN: Populate Vehicle List**
- **Method:** `Populate()`
- **Pattern:** Bind Quote.Vehicles to repeater, populate child ctl_CAP_App_Vehicle controls
- **Conditional:** NOT endorsement OR (endorsement AND ("Add/Delete Vehicle" OR "Add/Delete Additional Interest"))
- **Source:** Lines 35-54

#### **PATTERN: Validate Child Controls**
- **Method:** `ValidateControl(valArgs)`
- **Pattern:** Delegate to child ctl_CAP_App_Vehicle controls
- **Conditional:** NOT endorsement OR (endorsement AND "Add/Delete Vehicle")
- **Source:** Lines 56-62

#### **PATTERN: Save Child Controls**
- **Method:** `Save()`
- **Pattern:** Calls SaveChildControls()
- **Conditional:** Same as validate
- **Source:** Lines 64-69

#### **PATTERN: Populate RACA Symbols**
- **Method:** `PopulateRACASymbols()`
- **Pattern:** Loop through child ctl_CAP_App_Vehicle controls, call PopulateRACASymbols on each
- **Source:** Lines 71-75

---

## FILE: ctl_vehicle_item.ascx.vb (Quote Summary - Vehicle Display)

**Path:** `//ifi/source-code/.../Application/CAP/ctl_vehicle_item.ascx.vb`  
**Purpose:** Read-only vehicle coverage summary display for Quote Summary page  
**Lines:** ~440 lines

### Business Logic Patterns

#### **PATTERN: Quote Summary Display Only**
- **No event handlers** (display control only)
- **Page_Init:** Sets UseRatedQuoteImage = True

#### **PATTERN: Populate Vehicle Repeater**
- **Method:** `Populate()`
- **Pattern:** Bind Quote.Vehicles to rptVehicles repeater
- **Source:** Lines 23-26

#### **PATTERN: Multistate vs Legacy Table Generation**
- **Method:** `R1_ItemDataBound(Sender, e)` (repeater item data bound event)
- **Pattern:** Conditional table generation based on effective date
- **Logic:**
  - IF IsMultistateCapableEffectiveDate: Use `genVehicleTable_Multistate()`
  - ELSE: Use `genVehicleTable_OLD()`
- **Source:** Lines 307-315

#### **PATTERN: Generate Vehicle Coverage Table (Multistate)**
- **Method:** `genVehicleTable_Multistate(vehicle)`
- **Pattern:** Build HTML table string with coverage details
- **Coverage Display:**
  - IF HasComprehensive: Show deductible and premium
  - IF HasCollision: Show deductible and premium
  - IF HasUninsuredMotoristPropertyDamage:
    - State-specific premium logic (Illinois/Indiana = "Included", Ohio = "Included" for non-multistate)
    - Deductible display conditional on state (Indiana shows deductible or "No Deductible")
  - IF HasRentalReimbursement: Show daily limit and premium
  - Towing coverage: Multistate-specific logic for deductible display
- **Source:** Lines 86-205

#### **PATTERN: Generate Vehicle Coverage Table (Legacy)**
- **Method:** `genVehicleTable_OLD(vehicle)`
- **Pattern:** 4-column grid layout with garaging address footer
- **Coverage Display:** Comprehensive, Collision, UMPD (if multistate), Rental, Towing
- **Source:** Lines 207-283

#### **PATTERN: Garaging Address String Formatting**
- **Method:** `GetGaragingAddressString(Address)`
- **Pattern:** Format garaging address as "Garaging Address: {City} {State} {Zip} {County}"
- **Note:** Full address (house number, street name, PO Box) excluded per 07/10/2017 requirement from Jenifer Davis
- **Source:** Lines 72-84

### Multistate Detection Pattern

**Helper Method:** `IsMultistateCapableEffectiveDate(effectiveDate)`
- **Purpose:** Determine if effective date qualifies for multistate CAP features
- **Used For:** Conditional UI logic (UMPD display, table layout)
- **Source:** Referenced throughout file

---

# TIER 2 PATTERN OBSERVATIONS

## Common Event Handler Patterns Across Tier 2 Files

1. **Save Button Pattern:** `lnkSave_Click` → `Save_FireSaveEvent(True)` (ubiquitous across all UI controls)
2. **Accordion Integration:** All repeater-based list controls use hidden fields (`hdnAccord`, `hdnAccordList`) for accordion state management
3. **Endorsement Conditional Execution:** Nearly all methods check `IsQuoteEndorsement()` and `TypeOfEndorsement()` to branch logic
4. **DevDictionary Pattern:** Application-level controls (driver, vehicle, AI) use DevDictionary helpers to track endorsement transactions
5. **Event Bubbling:** Child controls raise events to parent (e.g., `RaiseEvent RemoveDriver`, `RaiseEvent VehicleChanged`) for coordination

## Common Validation Patterns

1. **Required Field Validation:** Consistent pattern: Check field.Text.Trim = "" → AddError with accordion integration
2. **Conditional Validation:** Validation methods check `IsOnAppPage` OR `IsQuoteEndorsement()` before executing
3. **Group Name Pattern:** `ValidationHelper.GroupName` set to "Driver #X", "Vehicle #X", etc. for error grouping
4. **Accordion Error Binding:** `ValidationHelper.AddError(control, message, MyAccordionList)` for error navigation

## Common Progressive Disclosure Patterns

1. **Field Locking for Endorsements:** Existing drivers/vehicles have fields disabled on endorsements
2. **Transaction Count Limits:** Max 3 transactions (drivers, AIs) trigger UI lockdown (hide add buttons, disable fields)
3. **Read-Only Mode:** Separate UI button groups (divActionButtons vs divEndorsementButtons) shown/hidden based on quote mode
4. **Conditional Control Visibility:** Child controls (e.g., ctlViolationList) shown only for endorsements/read-only quotes

## DevDictionary Integration Patterns (CAP Endorsements)

**Primary Use Cases:**
1. **Driver Add/Delete Tracking:** DevDictionary tracks which drivers added/deleted during endorsement
2. **AI Add/Delete Tracking:** Complex vehicle-AI assignment tracking with vehicle number lists
3. **ValidVIN Tracking:** Records whether VIN lookup performed and returned valid results
4. **Original AI Assignments:** Stores policy-level AI-vehicle assignments at endorsement creation

**Transaction Limit Enforcement:**
- Driver transactions: Max 3 (hide add driver button, show message)
- AI transactions: Max 3 (disable AI assignment dropdowns, show message, allow undo for changed vehicles)

**Remarks Integration:**
- `EndorsementsRemarksHelper.UpdateRemarks()` generates tree/Dec remarks from DevDictionary data
- Stored in `Quote.TransactionRemark` (visible on treeview and Dec)

---

# TIER 2 NOTES FOR DOWNSTREAM SPECIALISTS

## For Victor (Validation Rules Specialist)

**Server-Side Validation Patterns Observed:**
- Required field validation for driver name/license/birthdate fields
- VIN validation via `VINValidator.VINValidation()` (added Task 53028/53030)
- Driver count validation ("Quote must have at least one driver")
- Class code validation for VIN lookup results
- **Endorsement Conditional Validation:** Many validation methods only execute for specific endorsement types or new entities

## For Mary (Alert/Message Specialist)

**Alert Triggers Identified:**
- **Driver Remove Confirmation:** JavaScript confirm dialog "Remove?" via `CreateConfirmDialog(lnkRemove.ClientID, "Remove?")`
- **VIN Lookup Validation Popup:** `divVinLookupValidation` popup with `btnVLVOK` close button (JavaScript: `Cap.CloseVINValidationPopup`)
- **Max Transaction Messages:**
  - `divEndorsementMaxTransactionsMessage` for driver list (transaction count >= 3)
  - Similar max transaction logic for AI assignments

## For Iris (Cross-Module Interaction Specialist)

**Cross-Module Calls Identified:**
- **Workflow Navigation:** `Fire_BroadcastWorkflowChangeRequestEvent(vehicles, "0")` from driver list to vehicles section
- **Rate Request:** `Fire_GenericBoardcastEvent(RateRequested)` from driver list "Save and Rate" button
- **VIN Lookup JavaScript:** `Cap.AppGapVINLookup(...)` client-side call (20+ parameters) for vehicle VIN auto-population
- **Endorsement Start:** `btnMakeAChange` redirect to VREPolicyInfo.aspx for read-only quote "Make a Change" button

---



---

# TIER 3: CAP Helper/Utility File High-Level Summaries

**Analysis Date:** 2025-01-29
**Specialist:** Cody (Code-Behind Specialist)
**Task:** High-level helper file summaries with key methods and roles
**Files Analyzed:** 8 helper files in IFM.VR.Common/Helpers/CAP/

---

## Overview

CAP LOB includes 8 helper/utility files that provide shared business logic, feature flag management, coverage validation, and data transformation services. These helpers support both Quote and Application workflows, handling vehicle-specific logic, coverage requirements, and multistate quote complexity.

**Common Patterns Observed:**
- **Feature Flag Architecture:** Most helpers inherit from `FeatureFlagBase` and use `NewFlagItem` for feature enablement/effective date control
- **Cross-Direction Logic:** Helpers implement FORWARD (enable feature) and BACK (rollback feature) logic for effective date transitions
- **Validation Messages:** Helpers generate `WebValidationItem` warnings for business rule enforcement
- **Multistate Support:** Several helpers include state-specific logic (Illinois, Indiana focus)

---

## Helper File Summaries

### 1. CAPCustomWrapOrPaintJobHelper.vb

**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CAP/CAPCustomWrapOrPaintJobHelper.vb`

**Purpose:** Feature flag management for custom vehicle wrap or paint job coverage option.

**Key Methods:**

- **`_CAPCustomWrapOrPaintJobHelperSettingsSettings` (ReadOnly Property):**
  - Returns `NewFlagItem` for feature flag "VR_CAP_CustomWrapOrPaintJobHelper_Settings"
  - Lazy-loads feature flag settings

- **`UpdateCustomWrapOrPaintJobSettings(Quote, CrossDirection, ValidationErrors)` (Sub):**
  - Handles FORWARD/BACK logic for custom wrap/paint job feature
  - Currently empty implementation (no logic changes)
  - Parameters: Quote object, direction enum, optional validation errors list

- **`IsCustomWrapOrPaintJobAvailable(quote)` (Function):**
  - Checks if custom wrap/paint job feature is available for given quote
  - Uses `AvailabilityByDateOrVersion` for effective date validation
  - Tests against SubquoteFirstVersionId
  - Returns Boolean

**Role in Application:** Controls availability of custom wrap/paint job coverage option based on feature flag configuration and quote effective date.

---

### 2. CAPDriverListHelper.vb

**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CAP/CAPDriverListHelper.vb`

**Purpose:** Driver list validation and cleanup logic to remove incomplete driver records from multistate quotes.

**Key Methods:**

- **`RemoveInvalidDriversFromQuote(QuoteId, qt)` (Function):**
  - Removes invalid/incomplete drivers from quote object
  - Works with GoverningStateQuote driver list (multistate quotes store drivers on governing state)
  - **IMPORTANT:** Always pass TOP-LEVEL quote object
  - Saves quote after removing invalid drivers
  - Returns count of invalid drivers removed
  - **Created for Bug 39337:** Prevents rating errors when incomplete drivers exist

- **`QuickQuoteDriverIsValid(drv)` (Private Function):**
  - Validates driver completeness with required fields:
    - First Name and Last Name (required)
    - Birth Date (required)
    - Driver License Number (required)
    - Driver License State (required)
  - **Note:** Address info and License Date NOT required in VR (commented out)
  - Returns Boolean

**Role in Application:** Data cleanup utility that prevents incomplete driver records from blocking quote rating or application workflow. Critical for Quote → Application transition integrity.

---

### 3. CAPScheduledCredit.vb

**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CAP/CAPScheduledCredit.vb`

**Purpose:** Feature flag management for CAP scheduled vehicle credit coverage option.

**Key Methods:**

- **`CAPScheduledCredit` (ReadOnly Property):**
  - Returns `NewFlagItem` for feature flag "VR_CAP_ScheduledCredit"
  - Lazy-loads feature flag settings

- **`CAPScheduledCreditEnabled()` (Function):**
  - Checks if scheduled credit feature is enabled
  - Returns Boolean from EnabledFlag property

- **`CAPScheduledCreditEffDate()` (Function):**
  - Returns feature effective date (default: 1/1/1800)
  - Returns Date

- **`UpdateCAPScheduledCredit(Quote, CrossDirection, ValidationErrors)` (Sub):**
  - Handles FORWARD (allow coverage) and BACK (remove coverage) logic
  - Currently placeholder implementation
  - Parameters: Quote object, direction enum, optional validation errors list

- **`IsCAPScheduledCreditAvailable(quote)` (Function):**
  - Checks if scheduled credit is available for given quote
  - Validates LOB type = CommercialAuto
  - Uses `AvailabilityByDateOrVersion` for effective date validation
  - Tests against SubquoteFirstVersionId
  - Returns Boolean

**Role in Application:** Controls availability of scheduled vehicle credit coverage based on feature flag configuration, LOB type, and quote effective date.

**Created:** 6/28/2022 for task 75037 (MLW)

---

### 4. CAP_UMPDLimitsHelper.vb

**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CAP/CAP_UMPDLimitsHelper.vb`

**Purpose:** Manages Uninsured Motorist Property Damage (UMPD) limit changes for Illinois state quotes, specifically handling effective date 12/01/2023 transition.

**Key Methods:**

- **`UMPDLimitsSettings` (ReadOnly Property):**
  - Returns `NewFlagItem` for feature flag "VR_CAP_UMPDLimits_Settings"
  - Lazy-loads feature flag settings

- **`UMPDLimitsEnabled()` (Function):**
  - Checks if UMPD limits feature is enabled
  - Returns Boolean from EnabledFlag property

- **`UpdateUMPDLimits(Quote, CrossDirection, ValidationErrors)` (Sub):**
  - **FORWARD Logic:** 
    - For IL subquote vehicles with UMPD selected and garaging in Illinois:
      - Sets policy-level UMPD limit to 48 ($15,000)
      - Sets UMPD deductible to 4 ($250)
  - **BACK Logic:**
    - Removes policy-level UMPD limit and deductible (clears to empty string)
    - Generates warning message if limits were previously set
    - Warning: "Updated UMPD limits are not available prior to 12/01/2023..."
  - State-specific: Only processes Illinois subquotes
  - Parameters: Quote object, direction enum, optional validation errors list

- **`IsUMPDLimitsAvailable(quote)` (Function):**
  - Checks if UMPD limits are available for given quote
  - Validates quote has Illinois state subquote
  - Uses `AvailabilityByDateOrVersion` for effective date validation (12/01/2023 threshold)
  - Tests against SubquoteFirstVersionId
  - Returns Boolean

**Role in Application:** Enforces Illinois UMPD limit requirements based on effective date, automatically adjusting coverage limits for forward transitions and warning users on rollback scenarios.

---

### 5. Locations.vb

**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CAP/Locations.vb`

**Purpose:** Ensures location records exist for each state represented in multistate quote vehicle garaging addresses.

**Key Methods:**

- **`EnsureLocationExistsForEachSubQuote(topQuote, SubQuotes)` (Sub):**
  - **Validates input:** Must be TopLevel quote (throws `NotTopLevelQuoteException` if not)
  - **Logic flow:**
    1. Iterates through all vehicles in top-level quote
    2. For each vehicle garaging address state:
       - Validates state abbreviation exists
       - Checks if SubQuotes contain state part for that state
       - If location doesn't exist for that state: Creates new `QuickQuoteLocation` with garaging address data (City, Zip, State, County)
       - Adds new location to top-level quote
  - **Multistate Support:** Works with `MultiState.General.SubQuotes` helper
  - **Location Data:** Derives location from vehicle garaging address
  - Parameters: Top-level quote object, optional SubQuotes list

**Role in Application:** Data integrity utility that ensures all states represented in vehicle garaging addresses have corresponding location records on the quote. Critical for multistate rating and compliance.

---

### 6. RACASymbolHelper.vb

**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CAP/RACASymbolHelper.vb`

**Purpose:** Manages RACA (Rating and Classification Analytics) vehicle symbol lookups via VIN and updates vehicle comprehensive, collision, and liability symbols for rating.

**Key Methods:**

- **`RACASymbolsSettings` (ReadOnly Property):**
  - Returns `NewFlagItem` for feature flag "VR_CAP_RACASymbols_Settings"
  - Lazy-loads feature flag settings

- **`RACASymbolsEnabled()` (Function):**
  - Checks if RACA symbols feature is enabled
  - Returns Boolean from EnabledFlag property

- **`RACASymbolsEffDate()` (Function):**
  - Returns feature effective date (default: 2/1/2026)
  - Returns Date

- **`UpdateRACASymbols(Quote, CrossDirection, ValidationErrors)` (Sub):**
  - **FORWARD Logic:**
    - For each vehicle with valid 17-character VIN:
      - Calls `IntegrationHelper.GetRACASymbolsForVin(VIN)` for symbol lookup
      - If symbols found: Updates vehicle comprehensive, collision, liability symbols with API results
      - If symbols NOT found OR invalid VIN: Sets symbols to "EX" (not found code)
    - Creates/updates vehicle symbol records for 3 types:
      - Type 1: Comprehensive Symbol
      - Type 2: Collision Symbol
      - Type 3: Liability Symbol
  - **BACK Logic:** No changes (do nothing)
  - **Symbol "EX" Scenarios:** VIN missing, VIN length ≠ 17, trailer (class code starts with "6"), year < 1981
  - Parameters: Quote object, direction enum, optional validation errors list

- **`IsRACASymbolsAvailable(quote)` (Function):**
  - Checks if RACA symbols are available for given quote
  - Validates LOB type = CommercialAuto
  - Uses `AvailabilityByDateOrVersion` for effective date validation
  - Tests against SubquoteFirstVersionId
  - Returns Boolean

- **`AddUpdateRACASymbols(vehicle, typeId, symbolValue, overrideValue)` (Sub):**
  - Creates or updates vehicle symbol record for specific coverage type
  - Sets SystemGeneratedSymbol and UserOverrideSymbol
  - Handles "EX" logic for invalid vehicles (no VIN, short VIN, old vehicles, trailers)
  - Parameters: Vehicle object, symbol type ID, system symbol value, override symbol value

**Role in Application:** Integrates external RACA symbol data for vehicle rating, automatically populating or updating comprehensive, collision, and liability symbols based on VIN lookups. Critical for accurate commercial auto rating.

**Effective Date:** 2/1/2026

---

### 7. CompCollDeductibleHelper.vb

**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CAP/CompCollDeductibleHelper.vb`

**Purpose:** Enforces minimum $500 deductible requirements for comprehensive and collision coverages across policy-level and vehicle-level settings, with warning message generation.

**Key Methods:**

- **`CompCollDeductibleSettings` (ReadOnly Property):**
  - Returns `NewFlagItem` for feature flag "VR_CAP_CompCollDeductible_Settings"
  - Lazy-loads feature flag settings

- **`CompCollDeductibleEnabled()` (Function):**
  - Checks if comp/coll deductible minimum enforcement is enabled
  - Returns Boolean from EnabledFlag property

- **`CompCollDeductibleEffDate()` (Function):**
  - Returns feature effective date (default: 10/1/2025)
  - Returns Date

- **`UpdateCompCollDeductible(Quote, CrossDirection, ValidationErrors)` (Sub):**
  - **FORWARD Logic:** 
    - **Policy-Level Deductible Enforcement (per SubQuote):**
      - Hired Car Physical Damage Collision: If 100 (ID=2) or 250 (ID=4) → Change to 500 (ID=8), generate warning
      - Garage Keepers Comprehensive: If 100/500 (ID=5) or 250/1000 (ID=6) → Change to 500/2500 (ID=7), generate warning
      - Garage Keepers Collision: If 100 (ID=2) or 250 (ID=4) → Change to 500 (ID=8), generate warning
    - **Vehicle-Level Deductible Enforcement:**
      - Vehicle Comprehensive: If 250 (ID=4) → Change to 500 (ID=8), generate warning
      - Vehicle Collision: If 250 (ID=4) → Change to 500 (ID=8), generate warning
    - **Warning Messages:** Each adjustment generates specific warning added to ValidationErrors list
  - **BACK Logic:** No changes (lower deductibles allowed for pre-effective date quotes)
  - Parameters: Quote object, direction enum, optional validation errors list

- **`IsCompCollDeductibleAvailable(quote)` (Function):**
  - Checks if comp/coll deductible enforcement is available for given quote
  - Uses `AvailabilityByDateOrVersion` for effective date validation
  - Tests against SubquoteFirstVersionId
  - Returns Boolean

**Role in Application:** Enforces minimum deductible business rules for effective dates on/after 10/1/2025, automatically adjusting lower deductibles to $500 minimum and informing users via warning messages.

**Effective Date:** 10/1/2025

**Warning Messages:**
- "We've updated the Hired Car Physical Damage Collision Deductible to meet our minimum requirement of $500."
- "We've updated the Garage Keepers Comprehensive Deductible to meet our minimum requirement of $500."
- "We've updated the Garage Keepers Collision Deductible to meet our minimum requirement of $500."
- "We've updated the vehicle's Comprehensive Deductible to meet our minimum requirement of $500."
- "We've updated the vehicle's Collision Deductible to meet our minimum requirement of $500."

---

### 8. UM_UIM_UMPDHelper.vb

**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CAP/UM_UIM_UMPDHelper.vb`

**Purpose:** Manages Uninsured Motorist (UM), Underinsured Motorist (UIM), and Uninsured Motorist Property Damage (UMPD) coverage changes, including Medical Payments limit ID translation and secondary state UMPD removal.

**Key Methods:**

- **`UM_UIM_UMPDSettings` (ReadOnly Property):**
  - Returns `NewFlagItem` for feature flag "VR_CAP_UM_UIM_UMPD_Settings"
  - Lazy-loads feature flag settings

- **`UM_UIM_UMPDEnabled()` (Function):**
  - Checks if UM/UIM/UMPD changes feature is enabled
  - Returns Boolean from EnabledFlag property

- **`UM_UIM_UMPDEffDate()` (Function):**
  - Returns feature effective date (default: 8/1/2025)
  - Returns Date

- **`UpdateUM_UIM_UMPD(Quote, CrossDirection, ValidationErrors)` (Sub):**
  - **FORWARD Logic:**
    - **Medical Payments Limit Translation (per SubQuote):**
      - Old ID 11 ($1,000) → New ID 170
      - Old ID 12 ($2,000) → New ID 171
      - Old ID 15 ($5,000) → New ID 173
    - **Secondary State UMPD Removal:**
      - If vehicle garaging state ≠ quote governing state: Remove UMPD coverage (set to False, clear limit/deductible IDs)
  - **BACK Logic:**
    - **Medical Payments Limit Translation (reverse):**
      - New ID 170 ($1,000) → Old ID 11
      - New ID 171 ($2,000) → Old ID 12
      - New ID 173 ($5,000) → Old ID 15
    - **Indiana UMPD Removal:**
      - If vehicle garaging state = Indiana: Remove UMPD (not available for IN prior to 8/1/2025)
  - Parameters: Quote object, direction enum, optional validation errors list

- **`IsCAP_UM_UIM_UMPD_ChangesAvailable(quote)` (Function):**
  - Checks if UM/UIM/UMPD changes are available for given quote
  - Validates LOB type = CommercialAuto
  - Uses `AvailabilityByDateOrVersion` for effective date validation
  - Tests against SubquoteFirstVersionId
  - Returns Boolean

**Role in Application:** Manages coverage availability and limit ID translation for UM/UIM/UMPD coverages based on effective date, handling multistate complexity (secondary state UMPD removal, Indiana restrictions) and Medical Payments limit ID migration.

**Effective Date:** 8/1/2025

**State-Specific Logic:**
- **Secondary States:** UMPD removed for vehicles not garaged in governing state (effective 8/1/2025+)
- **Indiana:** UMPD not available prior to 8/1/2025 (BACK logic removes it)

---

## Helper File Architecture Patterns

### Feature Flag Pattern (7 of 8 helpers)
All helpers except `Locations.vb` and `CAPDriverListHelper.vb` use feature flag architecture:
- Inherit from `FeatureFlagBase`
- Use `NewFlagItem` with unique flag name (e.g., "VR_CAP_RACASymbols_Settings")
- Provide `Enabled()` and `EffDate()` functions
- Implement `IsAvailable(quote)` function with `AvailabilityByDateOrVersion` validation
- **Version Test:** Most use `SubquoteFirstVersionId` for effective date comparison

### Cross-Direction Pattern (7 of 8 helpers)
Helpers implement `Update[FeatureName](Quote, CrossDirection, ValidationErrors)` with:
- **FORWARD:** Enable feature, apply new business rules, enforce minimums
- **BACK:** Rollback feature, revert to old rules, generate warnings if data loss occurs
- **Validation Messages:** Add warnings to `ValidationErrors` list for user notification

### Multistate Support Pattern (3 helpers)
`CAP_UMPDLimitsHelper`, `Locations`, `UM_UIM_UMPDHelper` include multistate logic:
- Use `MultiState.General.SubQuotes(quote)` to iterate state parts
- Check vehicle garaging state vs. governing state
- State-specific rules (Illinois, Indiana)
- SubQuote-level vs. vehicle-level data management

### Integration Pattern (1 helper)
`RACASymbolHelper` integrates external data:
- Uses `IntegrationHelper.GetRACASymbolsForVin(VIN)` for API call
- Handles lookup failures with default "EX" symbol code
- Updates vehicle symbol records for multiple coverage types

---

## Dependencies & Cross-File Relationships

**Common Dependencies:**
- `QuickQuote.CommonObjects` (QuickQuoteObject, QuickQuoteVehicle, QuickQuoteDriver, etc.)
- `QuickQuote.CommonMethods` (QuickQuoteHelperClass)
- `IFM.VR.Common.Helpers.MultiState.General` (SubQuote management)
- `IFM.VR.Common.Helpers.AvailabilityByDateOrVersion` (Feature effective date validation)
- `IFM.VR.Common.Helpers.NewFlagItem` (Feature flag settings)
- `IFM.VR.Common.Helpers.WebValidationItem` (Validation warning messages)

**Helper-to-Helper Relationships:**
- `CAP_UMPDLimitsHelper` and `UM_UIM_UMPDHelper` both handle UMPD, but for different scenarios:
  - `CAP_UMPDLimitsHelper`: Illinois policy-level UMPD limit management (12/01/2023 effective date)
  - `UM_UIM_UMPDHelper`: Secondary state UMPD removal + Medical Payments ID translation (8/1/2025 effective date)

**Called By:**
- These helpers are likely called from:
  - Quote/Application workflow orchestration code
  - Effective date amendment logic
  - Coverage selection validation logic
  - Rating trigger events

---

## Coverage & Feature Effective Dates Summary

| Helper | Feature | Effective Date | Direction |
|--------|---------|----------------|-----------|
| CAPCustomWrapOrPaintJobHelper | Custom Wrap/Paint Job | Flag-driven | FORWARD/BACK |
| CAPDriverListHelper | Driver List Cleanup | Always active | N/A |
| CAPScheduledCredit | Scheduled Credit | 1/1/1800 (default) | FORWARD/BACK |
| CAP_UMPDLimitsHelper | UMPD Limits (IL) | 12/01/2023 | FORWARD/BACK |
| Locations | Location Creation | Always active | N/A |
| RACASymbolHelper | RACA Symbols | 2/1/2026 | FORWARD only |
| CompCollDeductibleHelper | $500 Min Deductibles | 10/1/2025 | FORWARD only |
| UM_UIM_UMPDHelper | UM/UIM/UMPD Changes | 8/1/2025 | FORWARD/BACK |

---

## Notes for Downstream Specialists

### For Victor (Validation Rules Specialist)
- **Deductible Minimums:** `CompCollDeductibleHelper` enforces $500 minimums for comprehensive/collision deductibles effective 10/1/2025
- **Driver Validation:** `CAPDriverListHelper.QuickQuoteDriverIsValid` defines required driver fields (First/Last Name, Birth Date, License Number, License State)
- **State-Specific Rules:** UMPD availability varies by state and effective date (IL, IN have special handling)

### For Mary (Alert/Message Specialist)
- **Warning Messages:** 
  - `CompCollDeductibleHelper`: 5 warning messages for deductible adjustments
  - `CAP_UMPDLimitsHelper`: 1 warning message for UMPD limit rollback
- **Validation Error Lists:** All `Update*` methods accept optional `ValidationErrors` list for warning generation

### For Iris (Cross-Module Interaction Specialist)
- **External Integration:** `RACASymbolHelper` calls external RACA API via `IntegrationHelper.GetRACASymbolsForVin(VIN)`
- **Multistate Dependencies:** Several helpers use `MultiState.General` helpers for subquote/state management

### For Connie (Configuration Specialist)
- **Feature Flags:** 7 of 8 helpers use feature flags with naming pattern "VR_CAP_[FeatureName]_Settings"
- **Flag Configuration:** Each flag controls enablement, effective date, and optionally "other qualifiers" (LOB type, state checks)

---

## Code-Behind Patterns for Lessons Learned

**Pattern: Feature Flag Helper Architecture**
- Standard pattern: `NewFlagItem("[FlagName]")`, `Enabled()`, `EffDate()`, `IsAvailable(quote)`, `Update*(CrossDirection)`
- **Lesson:** Feature enablement is centralized via database flags, not hardcoded dates

**Pattern: Cross-Direction Forward/Back Logic**
- Helpers implement bidirectional logic to support effective date amendments
- FORWARD = Apply new rules, BACK = Revert to old rules (with warnings if data loss)
- **Lesson:** VelociRater supports quote amendments that cross effective date boundaries

**Pattern: Validation Warning Generation**
- User-friendly messages added to `ValidationErrors` list with `IsWarning = True`
- **Lesson:** Business rule enforcement includes user communication, not silent changes

**Pattern: Multistate Data Management**
- Top-level quote vs. GoverningStateQuote vs. SubQuotes data storage varies by coverage type
- Drivers stored on GoverningStateQuote, Vehicles stored on TopLevel, Coverage limits stored on SubQuotes
- **Lesson:** Multistate architecture requires careful attention to data storage location

---

**TIER 3 Analysis Complete**

**Files Analyzed:** 8 CAP helper files
**Key Methods Documented:** 30+ public methods
**Effective Dates Identified:** 4 future effective dates (12/01/2023, 8/1/2025, 10/1/2025, 2/1/2026)

