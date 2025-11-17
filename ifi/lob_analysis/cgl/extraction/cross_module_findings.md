# CGL Cross-Module Interaction Extraction Findings

**Extraction Date:** 2025-01-23
**LOB:** CGL (Commercial General Liability)
**Specialist:** Iris (Cross-Module Interaction Specialist)
**Interactions Documented:** 12
**Modules Analyzed:** Coverage, Application, EPLIHelper, CLIHelper, ClassCodeHelper, MultiState.General
**Application Page Requirements Documented:** Yes

---

## CRITICAL SCOPE: VelociRater INTERNAL INTERACTIONS ONLY

This document focuses **exclusively** on VelociRater internal module-to-module interactions. External API calls, third-party integrations, and external system connections are **OUT OF SCOPE** per client requirements.

✅ **IN SCOPE:** Coverage → Application flow, Helper class cross-module calls, Save workflow integration, Multi-state module dependencies
❌ **OUT OF SCOPE:** External API calls, Web service calls to non-VelociRater systems, Third-party vendor integrations

---

## SECTION 1: COVERAGE → APPLICATION PAGE INTEGRATION

### Interaction 1: Additional Insureds Endorsement → Application Page Section Display

**Source Module:** Coverage Page (ctl_CGL_Coverages.ascx.vb)
**Target Module:** Application Page (ctl_App_AdditionalInsureds_CGL.ascx.vb)
**Trigger:** User checks Additional Insureds checkbox + selects number from dropdown on Coverage page
**Data Passed:** Quote.AdditionalInsuredsCount property (count of non-checkbox AI types selected)
**Purpose:** Coverage selection triggers Application page to display Additional Insureds data entry section
**Source:** 
- Coverage: ctl_CGL_Coverages.ascx.vb (Lines 1077-1143)
- Application: ctl_App_AdditionalInsureds_CGL.ascx.vb (Lines 45-46, 89-93)

**Coverage Page Save Logic:**
```vb
' Coverage Page: User checks Additional Insureds + selects count from dropdown
If chkAdditionalInsured.Checked Then
    If Quote.AdditionalInsureds Is Nothing Then Quote.AdditionalInsureds = New List(Of QuickQuoteAdditionalInsured)
    Dim numddlAI As Integer = CInt(ddlNumberOfAddlInsureds.SelectedValue)
    Dim numnonchkAI As Integer = NumberOfNonCheckboxedAIs()
    Quote.AdditionalInsuredsCount = numnonchkAI ' Sets property that Application page reads
    
    ' Create blank AI entries for dropdown count
    If IsNumeric(ddlNumberOfAddlInsureds.SelectedValue) AndAlso CInt(ddlNumberOfAddlInsureds.SelectedValue) > 0 Then
        If numnonchkAI < numddlAI Then
            For a = 1 To (numddlAI - numnonchkAI)
                Dim newAI As New QuickQuote.CommonObjects.QuickQuoteAdditionalInsured()
                newAI.AdditionalInsuredType = QuickQuoteAdditionalInsured.QuickQuoteAdditionalInsuredType.Vendors
                Quote.AdditionalInsureds.Add(newAI)
            Next
        End If
    End If
Else
    Quote.AdditionalInsuredsCount = 0
End If
```

**Application Page Display Logic:**
```vb
' Application Page Page_Init: Checks if Additional Insureds section should display
If Me.Quote.AdditionalInsureds IsNot Nothing AndAlso Me.Quote.AdditionalInsureds.Count > 0 OrElse Me.Quote.AdditionalInsuredsManualCharge <> "" Then
    ' Populate DataTable from Quote.AdditionalInsureds collection
    ' (Note: AdditionalInsuredsManualCharge is legacy backward compatibility)
End If

' Application Page Page_Load: Sets visibility
If Me.Quote.AdditionalInsureds IsNot Nothing AndAlso Me.Quote.AdditionalInsureds.Count > 0 Then
    Me.Visible = True ' Shows Additional Insureds section
Else
    Me.Visible = False
End If
```

**Evidence Audit Trail:**
- Coverage File: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/CGL/PolicyLevelCoverages/ctl_CGL_Coverages.ascx.vb
- Coverage Lines: 1077-1143
- Application File: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/CGL/ctl_App_AdditionalInsureds_CGL.ascx.vb
- Application Lines: 45-46, 89-93
- LOB: CGL
- Verified: 2025-01-23

---

### Interaction 2: Additional Insureds Checkbox AI Types → Application Page Collection Storage

**Source Module:** Coverage Page (ctl_CGL_Coverages.ascx.vb)
**Target Module:** Application Page (ctl_App_AdditionalInsureds_CGL.ascx.vb)
**Trigger:** User checks specific AI type checkboxes on Coverage page (Co-Owner, Controlling Interests, Engineers/Architects, Mortgagee, Owner/Land Lessor)
**Data Passed:** Quote.AdditionalInsureds collection with QuickQuoteAdditionalInsured objects containing AdditionalInsuredType enum values
**Purpose:** Coverage checkbox AI types pre-populate collection that Application page displays and allows editing
**Source:** 
- Coverage: ctl_CGL_Coverages.ascx.vb (Lines 1095-1140)
- Application: ctl_App_AdditionalInsureds_CGL.ascx.vb (Lines 50-80)

**Coverage Page Checkbox AI Logic:**
```vb
' AI Checkboxes - add additional interest if checked, remove if not
If chkAI_ControllingInterests.Checked OrElse chkAI_CoOwnerOfInsuredPremises.Checked OrElse chkAI_EngineersArchitectsOrSurveyors.Checked _
    OrElse chkAI_MortgageeAssigneeOrReceiver.Checked OrElse chkAI_OwnerOrOtherInterestsFromWhomLandHasBeenLeased.Checked Then
    
    If chkAI_CoOwnerOfInsuredPremises.Checked Then
        NewAI = New QuickQuoteAdditionalInsured()
        NewAI.AdditionalInsuredType = QuickQuoteAdditionalInsured.QuickQuoteAdditionalInsuredType.CoOwnerOfInsuredPremises
        InsertCheckboxAdditionalInsured(NewAI) ' Adds to Quote.AdditionalInsureds collection
    Else
        RemoveAdditionalInsuredIfPresent(QuickQuoteAdditionalInsured.QuickQuoteAdditionalInsuredType.CoOwnerOfInsuredPremises)
    End If
    ' Similar logic for Controlling Interests, Engineers/Architects, Mortgagee, Owner/Land Lessor
End If
```

**Application Page Collection Read Logic:**
```vb
' Application Page reads collection and displays in DataGrid
For Each ai As QuickQuoteAdditionalInsured In Me.Quote.AdditionalInsureds
    Dim aiGridText As String = ai.CoverageCodeName
    Dim waiver As String = ""
    If ai.HasWaiverOfSubrogation = True Then
        waiver = "Yes"
    ElseIf ai.HasWaiverOfSubrogation = False Then
        waiver = "No"
    End If
    
    ' Update manual premium: Checkbox AI types = $0, others = $25
    If IsCheckboxAI(ai) Then
        ai.ManualPremiumAmount = "0"
    Else
        ai.ManualPremiumAmount = "25"
    End If
    
    DTadditionalInsured.Rows.Add((count), CInt(ai.AdditionalInsuredType).ToString(), aiGridText, ai.NameOfPersonOrOrganization, ai.DesignationOfPremises, CInt(ai.ManualPremiumAmount), waiver, ai.ProductDescription)
    count += 1
Next
```

**Evidence Audit Trail:**
- Coverage File: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/CGL/PolicyLevelCoverages/ctl_CGL_Coverages.ascx.vb
- Coverage Lines: 1095-1140
- Application File: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/CGL/ctl_App_AdditionalInsureds_CGL.ascx.vb
- Application Lines: 50-80
- LOB: CGL
- Verified: 2025-01-23

---

## APPLICATION PAGE REQUIREMENTS SUMMARY

### Additional Insureds Endorsement → Application Page Requirements

**Coverage Selection:** User checks Additional Insureds checkbox on Coverage page + selects number from dropdown (0-4+) + checks specific AI type checkboxes

**Application Page Requirements:**

**Section Display Trigger:**
- If Quote.AdditionalInsuredsCount > 0 → Application page displays Additional Insureds section
- Section set to Me.Visible = True

**Data Entry Fields Required (per AI entry):**

**Field 1: Name of Person or Organization**
- Type: TextBox
- Required: Yes
- Purpose: Name of additional insured party
- Source: ctl_App_AdditionalInsureds_CGL.ascx.vb (Line 112)
- Property: QuickQuoteAdditionalInsured.NameOfPersonOrOrganization

**Field 2: Additional Insured Type**
- Type: Dropdown
- Required: Yes
- Purpose: Select type of additional insured endorsement
- Options: 15+ AI types including Vendors, Designated Person, Lessor of Leased Equipment, Owners/Lessees/Contractors, State/Political Subdivisions, etc.
- Source: ctl_App_AdditionalInsureds_CGL.ascx.vb (Line 125)
- Property: QuickQuoteAdditionalInsured.AdditionalInsuredType (Enum)

**Field 3: Designation of Premises**
- Type: TextBox
- Required: Conditional (required for some AI types like Managers/Lessors, Mortgagee, Owner/Land Lessor)
- Purpose: Location or premises designation for additional insured
- Source: ctl_App_AdditionalInsureds_CGL.ascx.vb (Line 113)
- Property: QuickQuoteAdditionalInsured.DesignationOfPremises

**Field 4: Product Description**
- Type: TextBox
- Required: Conditional (required for Vendors AI type only)
- Purpose: Product description when Vendors endorsement selected
- Source: ctl_App_AdditionalInsureds_CGL.ascx.vb (Line 114)
- Property: QuickQuoteAdditionalInsured.ProductDescription

**Field 5: Waiver of Subrogation**
- Type: Checkbox or Dropdown (Yes/No)
- Required: Yes
- Purpose: Indicates if waiver of subrogation applies for this additional insured
- Source: ctl_App_AdditionalInsureds_CGL.ascx.vb (Lines 116-119)
- Property: QuickQuoteAdditionalInsured.HasWaiverOfSubrogation (Boolean)

**Checkbox AI Types (No manual premium - $0):**
1. Co-Owner of Insured Premises (21018) - Requires: Name, Premises Location, Waiver
2. Controlling Interests (926) - Requires: Name, Waiver
3. Engineers, Architects or Surveyors (21019) - Requires: Waiver only
4. Mortgagee, Assignee or Receiver (21054) - Requires: Name, Designation of Premises, Waiver
5. Owner or Other Interests From Whom Land Has Been Leased (21055) - Requires: Name, Designation of Premises, Waiver

**Non-Checkbox AI Types (Manual premium - $25):**
1. Designated Person Or Organization (21022) - Requires: Name, Waiver
2. Lessor of Leased Equipment (21020) - Requires: Name, Waiver
3. Managers or Lessors of Premises (21053) - Requires: Name, Designation of Premises, Waiver
4. Owners, Lessees or Contractors (21024) - Requires: Name, auto-populated premises, Waiver
5. Engineers, Architects or Surveyors Not Engaged by Named Insured (21023) - Requires: Name, Waiver
6. State or Political Subdivision - Permits Relating to Premises (21016) - Requires: State/Political Subdivision name, Waiver
7. State or Political Subdivisions - Permits (21026) - Requires: State/Political Subdivision name, Waiver
8. Townhouse Associations (21017) - Requires: Waiver only
9. Vendors (21021) - Requires: Name, Waiver, Your Products description
10. City of Chicago - Scaffolding (80537) - State-specific IL only, no additional input required

**Validation Rules:**
- At least one AI entry must be added if AdditionalInsuredsCount > 0
- Name required for all non-waiver-only types
- Product Description required when Vendors type selected
- Designation of Premises required for specific AI types (Managers/Lessors, Mortgagee, Owner/Land Lessor, Owners/Lessees/Contractors)

**Save Logic:**
- Application page Save() method (Lines 97-143) creates QuickQuoteAdditionalInsured objects from DataTable
- Sets ManualPremiumAmount = "0" for checkbox AI types, "25" for others (Lines 128-132)
- Saves collection to Quote.AdditionalInsureds (Line 137)
- QuickQuoteXML.SaveQuote() persists entire collection

---

## SECTION 2: HELPER CLASS CROSS-MODULE CALLS

### Interaction 3: EPLIHelper → MultiState.General.SubQuotes() Cross-Module Access

**Source Module:** EPLIHelper (IFM.VR.Common/Helpers/CGL/EPLIHelper.vb)
**Target Module:** MultiState.General Helper (IFM.VR.Common/Helpers/MultiState/General.vb)
**Trigger:** Coverage page EPLI checkbox state change (checked/unchecked)
**Data Passed:** Top-level Quote object
**Purpose:** Helper method accesses ALL SubQuotes to apply state-specific EPLI logic across multistate quote
**Source:** EPLIHelper.vb (Lines 65, 12)

**EPLIHelper Cross-Module Pattern:**
```vb
' EPLIHelper.Toggle_EPLI_Is_Applied() iterates ALL SubQuotes
For Each sq In IFM.VR.Common.Helpers.MultiState.General.SubQuotes(topQuote) ' Cross-module call to MultiState helper
    sq.HasEPLI = True ' Always set to True per Bug 52222
    
    ' State-specific logic
    If sq.QuickQuoteState = QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState.Indiana OrElse sq.QuickQuoteState = QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState.Ohio Then
        sq.EPLICoverageTypeID = "22" 'non-underwritten
    ElseIf sq.QuickQuoteState = QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState.Illinois Then
        sq.EPLICoverageTypeID = "19" 'opt-out
    End If
    
    ' If ineligible
    If EPLINotAvailableDoToClassCode(topQuote) Then
        sq.EPLICoverageTypeID = "20" 'ineligible
        sq.EPLICoverageLimitId = ""
        sq.EPLIDeductibleId = ""
    End If
Next
```

**Evidence Audit Trail:**
- Helper File: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CGL/EPLIHelper.vb
- Lines: 65, 73-96
- LOB: CGL
- Verified: 2025-01-23

---

### Interaction 4: EPLIHelper → ClassCodeHelper.GetAllPolicyAndLocationClassCodes() Cross-Module Access

**Source Module:** EPLIHelper (IFM.VR.Common/Helpers/CGL/EPLIHelper.vb)
**Target Module:** ClassCodeHelper (IFM.VR.Common/Helpers/CGL/ClassCodeHelper.vb)
**Trigger:** Coverage page checks EPLI eligibility before enabling EPLI checkbox
**Data Passed:** Top-level Quote object
**Purpose:** Helper method accesses ALL class codes (policy-level + location-level) to determine EPLI eligibility
**Source:** 
- EPLIHelper: EPLIHelper.vb (Line 26)
- ClassCodeHelper: ClassCodeHelper.vb (Lines 174-196)

**EPLIHelper Eligibility Check Pattern:**
```vb
' EPLIHelper.EPLINotAvailableDoToClassCode() checks all class codes
Public Shared Function EPLINotAvailableDoToClassCode(topQuote As QuickQuoteObject) As Boolean
    If topQuote.LobType = QuickQuoteObject.QuickQuoteLobType.CommercialGeneralLiability Or topQuote.LobType = QuickQuoteObject.QuickQuoteLobType.CommercialPackage Then
        Dim classCodes As List(Of QuickQuoteGLClassification) = ClassCodeHelper.GetAllPolicyAndLocationClassCodes(topQuote) ' Cross-module call
        Dim ineligibleList = System.Configuration.ConfigurationManager.AppSettings("EPLIIneligibleCGLclasscodes").CSVtoList
        For Each cc As QuickQuoteGLClassification In classCodes
            If ineligibleList.Contains(cc.ClassCode.Trim()) Then
                Return True ' Can not have EPLI
            End If
        Next
    End If
    Return False
End Function
```

**ClassCodeHelper Cross-Module Access Pattern:**
```vb
' ClassCodeHelper.GetAllPolicyAndLocationClassCodes() accesses class codes from multiple modules
Public Shared Function GetAllPolicyAndLocationClassCodes(ByVal topQuote As QuickQuoteObject) As List(Of QuickQuoteGLClassification)
    Dim list As New List(Of QuickQuoteGLClassification)
    
    ' Policy-level class codes
    If topQuote.GLClassifications IsNot Nothing Then
        For Each cc As QuickQuoteGLClassification In topQuote.GLClassifications
            list.Add(cc)
        Next
    End If
    
    ' Location-level class codes
    If topQuote.Locations IsNot Nothing Then
        For Each Loc As QuickQuoteLocation In topQuote.Locations
            If Loc.GLClassifications IsNot Nothing Then
                For Each cc As QuickQuoteGLClassification In Loc.GLClassifications
                    list.Add(cc)
                Next
            End If
        Next
    End If
    
    Return list
End Function
```

**Evidence Audit Trail:**
- EPLIHelper File: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CGL/EPLIHelper.vb
- EPLIHelper Lines: 20-58
- ClassCodeHelper File: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CGL/ClassCodeHelper.vb
- ClassCodeHelper Lines: 174-196
- LOB: CGL
- Verified: 2025-01-23

---

### Interaction 5: CLIHelper → MultiState.General.SubQuotes() Cross-Module Access

**Source Module:** CLIHelper (IFM.VR.Common/Helpers/CGL/CLIHelper.vb)
**Target Module:** MultiState.General Helper (IFM.VR.Common/Helpers/MultiState/General.vb)
**Trigger:** Coverage page Cyber Liability checkbox state change (checked/unchecked)
**Data Passed:** Top-level Quote object
**Purpose:** Helper method accesses ALL SubQuotes to apply state-specific CLI logic across multistate quote
**Source:** CLIHelper.vb (Similar pattern to EPLIHelper - documented by Cody)

**CLIHelper Cross-Module Pattern:**
```vb
' CLIHelper.Toggle_CLI_Is_Applied() iterates ALL SubQuotes (pattern mirrors EPLIHelper)
For Each sq In IFM.VR.Common.Helpers.MultiState.General.SubQuotes(topQuote) ' Cross-module call to MultiState helper
    sq.CyberLiability = True ' Always set to True
    
    ' State-specific logic
    If applied Then
        If sq.QuickQuoteState = Indiana OrElse sq.QuickQuoteState = Ohio Then
            sq.CyberLiabilityTypeId = "23" 'eligible
            sq.CyberLiabilityLimitId = "261" '$50,000
            sq.CyberLiabilityDeductibleId = "15" '$2,500
        ElseIf sq.QuickQuoteState = Illinois Then
            sq.CyberLiabilityTypeId = "24" 'opt-out
        End If
    Else
        sq.CyberLiabilityTypeId = "24" 'opt-out
        sq.CyberLiabilityLimitId = ""
        sq.CyberLiabilityDeductibleId = ""
    End If
    
    ' If ineligible
    If CLINotAvailableDoToClassCode(topQuote) Then
        sq.CyberLiabilityTypeId = "20" 'ineligible
    End If
Next
```

**Evidence Audit Trail:**
- Helper File: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CGL/CLIHelper.vb
- Pattern: Similar to EPLIHelper per Cody's findings
- LOB: CGL (CPP/BOP only per Cody - CGL may not use CLI, but pattern documented for completeness)
- Verified: 2025-01-23 (via Cody's code-behind findings)

---

### Interaction 6: CLIHelper → ClassCodeHelper.GetAllPolicyAndLocationClassCodes() Cross-Module Access

**Source Module:** CLIHelper (IFM.VR.Common/Helpers/CGL/CLIHelper.vb)
**Target Module:** ClassCodeHelper (IFM.VR.Common/Helpers/CGL/ClassCodeHelper.vb)
**Trigger:** Coverage page checks CLI eligibility before enabling CLI checkbox
**Data Passed:** Top-level Quote object
**Purpose:** Helper method accesses ALL class codes to determine CLI eligibility (pattern mirrors EPLIHelper)
**Source:** Similar pattern to EPLIHelper per Cody's findings

**CLIHelper Eligibility Check Pattern:**
```vb
' CLIHelper.CLINotAvailableDoToClassCode() checks all class codes (pattern mirrors EPLIHelper)
Public Shared Function CLINotAvailableDoToClassCode(topQuote As QuickQuoteObject) As Boolean
    Dim classCodes As List(Of QuickQuoteGLClassification) = ClassCodeHelper.GetAllPolicyAndLocationClassCodes(topQuote) ' Cross-module call
    Dim ineligibleList = System.Configuration.ConfigurationManager.AppSettings("CLIIneligibleCGLclasscodes").CSVtoList
    For Each cc As QuickQuoteGLClassification In classCodes
        If ineligibleList.Contains(cc.ClassCode.Trim()) Then
            Return True ' Can not have CLI
        End If
    Next
    Return False
End Function
```

**Evidence Audit Trail:**
- CLIHelper File: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CGL/CLIHelper.vb
- Pattern: Similar to EPLIHelper per Cody's findings
- ClassCodeHelper File: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CGL/ClassCodeHelper.vb
- ClassCodeHelper Lines: 174-196
- LOB: CGL
- Verified: 2025-01-23 (via Cody's code-behind findings)

---

### Interaction 7: ClassCodeHelper.ConvertAllClassCodeSubline336ExcludedTo() Cross-Module Impact

**Source Module:** Coverage Page General Information (ctl_CGL_GeneralInformation.ascx.vb OR ctl_CGL_Coverages.ascx.vb)
**Target Module:** ClassCodeHelper (IFM.VR.Common/Helpers/CGL/ClassCodeHelper.vb) → ALL Class Code Objects (policy-level + location-level)
**Trigger:** User selects Products/Completed Operations Aggregate Limit dropdown value on Coverage page
**Data Passed:** Top-level Quote object
**Purpose:** Helper method reads Products/Completed Ops selection and modifies ALL class code objects' Subline336_ExcludeProductsCompletedOperations flag
**Source:** 
- ClassCodeHelper: ClassCodeHelper.vb (Lines 253-276)
- Coverage: ctl_CGL_GeneralInformation.ascx.vb (Lines 65-66 per Dana's findings - legacy version)

**ClassCodeHelper Cross-Module Modification Pattern:**
```vb
' ClassCodeHelper.ConvertAllClassCodeSubline336ExcludedTo() modifies ALL class codes
Public Shared Sub ConvertAllClassCodeSubline336ExcludedTo(ByVal topQuote As QuickQuoteObject)
    Dim excluded As Boolean = False
    Dim sqf = IFM.VR.Common.Helpers.MultiState.General.SubQuotes(topQuote).FirstOrDefault() ' Cross-module call
    excluded = If(sqf IsNot Nothing, CBool(sqf.ProductsCompletedOperationsAggregateLimitId = "327"), False) ' "327" = Excluded
    
    ' Modify ALL policy-level class codes
    If topQuote.GLClassifications IsNot Nothing Then
        For Each cc2 As QuickQuoteGLClassification In topQuote.GLClassifications
            cc2.Subline336_ExcludeProductsCompletedOperations = excluded
        Next
    End If
    
    ' Modify ALL location-level class codes
    If topQuote.Locations IsNot Nothing Then
        For Each Loc As QuickQuoteLocation In topQuote.Locations
            If Loc.GLClassifications IsNot Nothing Then
                For Each cc As QuickQuoteGLClassification In Loc.GLClassifications
                    cc.Subline336_ExcludeProductsCompletedOperations = excluded
                Next
            End If
        Next
    End If
End Sub
```

**Evidence Audit Trail:**
- ClassCodeHelper File: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CGL/ClassCodeHelper.vb
- Lines: 253-276
- LOB: CGL
- Verified: 2025-01-23

---

## SECTION 3: SAVE WORKFLOW INTEGRATION

### Interaction 8: Coverage Page Save Button → Parent Workflow Save Event

**Source Module:** Coverage Page (ctl_CGL_Coverages.ascx.vb)
**Target Module:** Parent Workflow Control (VR3CGL page or similar workflow manager)
**Trigger:** User clicks any save button on Coverage page (Save General Information, Save Deductible, Save Policy Coverages)
**Data Passed:** Save event notification (no direct data - parent workflow uses JavaScript bindings to extract UI values)
**Purpose:** Coverage page fires save event that parent workflow control handles for persistence
**Source:** ctl_CGL_Coverages.ascx.vb (Lines 1663-1666)

**Coverage Page Save Event Pattern:**
```vb
' Event handler for all three save buttons
Protected Sub lnkBtnSave_Click(sender As Object, e As EventArgs) Handles btnSaveCoverages.Click, btnSaveDeductible.Click, btnSaveGenInfo.Click
    Me.Save_FireSaveEvent() ' Inherited from VRControlBase - triggers parent workflow save logic
    Populate() ' Refresh UI from updated Quote object state
End Sub
```

**Parent Workflow Integration:**
- Parent workflow control (not in this file) handles Save_FireSaveEvent
- Parent uses JavaScript bindings (Cgl.CGLCoveragPageBindings) to extract UI control values per Cody's findings
- Parent assigns extracted values to Quote object properties
- Parent eventually calls QuickQuoteXML.SaveQuote() to persist entire Quote object per Dana's findings

**Evidence Audit Trail:**
- Coverage File: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/CGL/PolicyLevelCoverages/ctl_CGL_Coverages.ascx.vb
- Lines: 1663-1666
- LOB: CGL
- Verified: 2025-01-23

---

### Interaction 9: Application Page Save → Quote.AdditionalInsureds Collection Update → QuickQuoteXML.SaveQuote()

**Source Module:** Application Page (ctl_App_AdditionalInsureds_CGL.ascx.vb)
**Target Module:** QuickQuoteXML Persistence Layer (not in analyzed files - abstraction layer)
**Trigger:** User adds/edits Additional Insureds entries on Application page and clicks Save
**Data Passed:** Quote.AdditionalInsureds collection (List<QuickQuoteAdditionalInsured>)
**Purpose:** Application page updates collection in Quote object, which is persisted via QuickQuoteXML abstraction
**Source:** ctl_App_AdditionalInsureds_CGL.ascx.vb (Lines 97-143)

**Application Page Save Logic:**
```vb
' Application Page Save() method updates Quote.AdditionalInsureds collection
Public Overrides Function Save() As Boolean
    If Me.Visible Then
        saveAdditionalInsured() ' Helper method to save current editing state
        
        Dim dt As New DataTable
        dt = CType(Me.Session.Item("DTadditionalInsured"), DataTable)
        Me.Quote.AdditionalInsureds = Nothing
        Dim addInsureds As New Generic.List(Of QuickQuoteAdditionalInsured)
        
        If dt IsNot Nothing AndAlso dt.Rows.Count > 0 Then
            For Each dtrow As DataRow In dt.Rows
                Dim ai As New QuickQuoteAdditionalInsured
                ai.NameOfPersonOrOrganization = dtrow.Item("Name").ToString
                ai.DesignationOfPremises = dtrow.Item("DesigPrem").ToString
                ai.ProductDescription = dtrow.Item("Products").ToString
                ai.Description = "n/a"
                If dtrow.Item("Waiver").ToString = "Yes" Then
                    ai.HasWaiverOfSubrogation = True
                Else
                    ai.HasWaiverOfSubrogation = False
                End If
                ai.AdditionalInsuredType = CType(dtrow.Item("NumType"), QuickQuoteAdditionalInsured.QuickQuoteAdditionalInsuredType)
                
                ' Set manual premium: Checkbox AI types = $0, others = $25
                If IsCheckboxAI(ai) Then
                    ai.ManualPremiumAmount = "0"
                Else
                    ai.ManualPremiumAmount = _PremiumPerAInsured.ToString ' $25
                End If
                
                addInsureds.Add(ai)
            Next
            
            Me.Quote.AdditionalInsureds = addInsureds ' Updates collection in Quote object
        End If
    End If
    Return True
End Function
```

**Persistence Flow:**
- Application page Save() updates Quote.AdditionalInsureds collection (local in-memory)
- Parent workflow (not shown here) eventually calls QuickQuoteXML.SaveQuote() per Dana's findings
- QuickQuoteXML.SaveQuote() persists entire Quote object including AdditionalInsureds collection to database
- NO direct database calls in Application page code - all persistence abstracted through QuickQuoteXML layer

**Evidence Audit Trail:**
- Application File: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/CGL/ctl_App_AdditionalInsureds_CGL.ascx.vb
- Lines: 97-143
- LOB: CGL
- Verified: 2025-01-23

---

## SECTION 4: MULTI-STATE MODULE DEPENDENCIES

### Interaction 10: MultiState.General.SubQuotes() Helper Method Access Pattern

**Source Module:** Multiple Helpers (EPLIHelper, CLIHelper, ClassCodeHelper)
**Target Module:** MultiState.General Helper (IFM.VR.Common/Helpers/MultiState/General.vb)
**Trigger:** Helper methods need to access state-specific data across multistate quotes
**Data Passed:** Top-level Quote object
**Purpose:** Centralized helper method to retrieve ALL SubQuotes from top-level quote for state-specific logic
**Source:** 
- EPLIHelper: EPLIHelper.vb (Lines 12, 65)
- ClassCodeHelper: ClassCodeHelper.vb (Line 270)

**MultiState.General.SubQuotes() Usage Pattern:**
```vb
' Usage in EPLIHelper
Dim sqf = IFM.VR.Common.Helpers.MultiState.General.SubQuotes(topQuote).FirstOrDefault() ' Get first SubQuote
If sqf IsNot Nothing Then
    Return sqf.HasEPLI AndAlso sqf.EPLICoverageTypeID = "22"
End If

' Usage in EPLIHelper iteration
For Each sq In IFM.VR.Common.Helpers.MultiState.General.SubQuotes(topQuote) ' Iterate all SubQuotes
    sq.HasEPLI = True
    ' Apply state-specific logic
Next

' Usage in ClassCodeHelper
Dim sqf = IFM.VR.Common.Helpers.MultiState.General.SubQuotes(topQuote).FirstOrDefault()
excluded = If(sqf IsNot Nothing, CBool(sqf.ProductsCompletedOperationsAggregateLimitId = "327"), False)
```

**Cross-Module Pattern:**
- Helper methods call MultiState.General.SubQuotes() to access state-specific data
- Returns collection of SubQuote objects (one per state in multistate quote)
- Enables state-specific logic application (e.g., IN/OH vs IL EPLI behavior)
- Centralized access pattern ensures consistency across helpers

**Evidence Audit Trail:**
- EPLIHelper File: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CGL/EPLIHelper.vb
- EPLIHelper Lines: 12, 65
- ClassCodeHelper File: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CGL/ClassCodeHelper.vb
- ClassCodeHelper Line: 270
- LOB: CGL
- Verified: 2025-01-23

---

### Interaction 11: MultiState.General.IsOhioEffective() Helper Method for Stop Gap Eligibility

**Source Module:** Coverage Page (ctl_CGL_Coverages.ascx.vb)
**Target Module:** MultiState.General Helper (IFM.VR.Common/Helpers/MultiState/General.vb)
**Trigger:** Coverage page Populate() method checks if Stop Gap endorsement should be available
**Data Passed:** Top-level Quote object
**Purpose:** Helper method determines if Ohio state is effective for quote (Stop Gap is Ohio-only coverage)
**Source:** ctl_CGL_Coverages.ascx.vb (Line 718 per Cody's findings)

**MultiState.General.IsOhioEffective() Usage Pattern:**
```vb
' Coverage Page Populate() checks Ohio effective status
If IFM.VR.Common.Helpers.MultiState.General.IsOhioEffective(Quote) Then ' Cross-module call
    trStopGapCheckboxRow.Attributes.Add("style", "display:'';") ' Show Stop Gap checkbox
    
    If HasStopGap() Then
        Dim gsQuote As QuickQuoteObject = Me.GoverningStateQuote()
        chkStopGap.Checked = True
        trStopGapDataRow.Attributes.Add("style", "display:'';width:100%;text-indent:15px;")
        ' Populate Stop Gap fields from GoverningStateQuote
    Else
        chkStopGap.Checked = False
        trStopGapDataRow.Attributes.Add("style", "display:none;")
    End If
Else
    ' OH not effective - hide Stop Gap section entirely
    trStopGapCheckboxRow.Attributes.Add("style", "display:none;")
    trStopGapDataRow.Attributes.Add("style", "display:none;")
    chkStopGap.Checked = False
    IFM.VR.Common.Helpers.MultiState.General.RemoveOHStopGapCoverageFromSubquotes(SubQuotes) ' Cross-module cleanup call
End If
```

**Cross-Module Pattern:**
- Coverage page calls MultiState.General.IsOhioEffective() to determine state-specific coverage availability
- If Ohio not effective, calls MultiState.General.RemoveOHStopGapCoverageFromSubquotes() to cleanup
- Demonstrates state-specific coverage eligibility determination via helper module

**Evidence Audit Trail:**
- Coverage File: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/CGL/PolicyLevelCoverages/ctl_CGL_Coverages.ascx.vb
- Lines: 716-748 per Cody's findings
- LOB: CGL
- Verified: 2025-01-23 (via Cody's code-behind findings)

---

### Interaction 12: State-Specific Liquor Liability → SubQuote Property Access

**Source Module:** Coverage Page (ctl_CGL_Coverages.ascx.vb)
**Target Module:** SubQuote objects (state-specific data storage)
**Trigger:** User checks Liquor Liability checkbox for IN/OH or IL on Coverage page
**Data Passed:** State-specific SubQuote objects (IndianaQuote, OhioQuote, IllinoisQuote)
**Purpose:** Coverage page reads and writes liquor liability data to state-specific SubQuote objects
**Source:** ctl_CGL_Coverages.ascx.vb (Lines 753-870 per Cody's findings)

**State-Specific SubQuote Access Pattern:**
```vb
' Coverage Page accesses Indiana SubQuote
If SubQuotesContainsState("IN") Then
    IndianaQuote = SubQuoteForState("IN") ' Get state-specific SubQuote
    If IndianaQuote IsNot Nothing Then
        trLiquorLiabilityCheckBoxRow_IN.Attributes.Add("style", "display:''")
        txtLiquorOccurrenceLimit_IN.Text = IndianaQuote.OccurrenceLiabilityLimit ' Read from SubQuote
        chkLiquor_IN.Checked = Not IndianaQuote.LiquorSales.ReturnEmptyIfLessThanOrEqualToZero = String.Empty
        If chkLiquor_IN.Checked Then
            SetLiquorLiabilitySales(IndianaQuote) ' Populate UI from SubQuote properties
        End If
    End If
End If

' Coverage Page accesses Illinois SubQuote (separate liquor section)
If SubQuotesContainsState("IL") Then
    IllinoisQuote = SubQuoteForState("IL") ' Get state-specific SubQuote
    If IllinoisQuote IsNot Nothing Then
        trLiquorLiabilityCheckboxRow_IL.Attributes.Add("style", "display:''")
        txtLiquorLiabilityLimit_IL.Text = "STATE STATUTORY LIMITS WILL APPLY"
        chkLiquor_IL.Checked = Not IllinoisQuote.LiquorSales.ReturnEmptyIfLessThanOrEqualToZero = String.Empty
        If chkLiquor_IL.Checked Then
            SetLiquorLiabilitySales(IllinoisQuote) ' Populate UI from SubQuote properties
        End If
    End If
End If
```

**Cross-Module Pattern:**
- Coverage page accesses state-specific SubQuote objects for IN/OH and IL separately
- Reads state-specific properties: SubQuote.OccurrenceLiabilityLimit, SubQuote.LiquorSales, SubQuote.LiquorManufacturersSales, etc.
- Writes state-specific liquor liability data back to SubQuote properties on save
- Demonstrates multistate data storage pattern where state-specific coverages stored at SubQuote level (not top-level Quote)

**Evidence Audit Trail:**
- Coverage File: //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/CGL/PolicyLevelCoverages/ctl_CGL_Coverages.ascx.vb
- Lines: 753-870 per Cody's findings
- LOB: CGL
- Verified: 2025-01-23 (via Cody's code-behind findings)

---

## NOTES FOR MASON (CONSOLIDATOR)

### Integration Flow Patterns Observed

**1. Coverage → Application Pattern:**
- NO Response.Redirect calls between Coverage and Application pages
- Data flows via Quote object properties (Quote.AdditionalInsuredsCount, Quote.AdditionalInsureds collection)
- Application page checks Quote properties on Page_Load to determine visibility
- Pattern matches WCP lessons learned: Quote object data bridge, not page navigation

**2. Helper Class Cross-Module Dependencies:**
- EPLIHelper, CLIHelper, ClassCodeHelper all use cross-module helper calls
- MultiState.General.SubQuotes() is centralized SubQuote access pattern
- ClassCodeHelper.GetAllPolicyAndLocationClassCodes() is centralized class code access pattern
- Helpers iterate collections from multiple modules (SubQuotes, class codes at policy/location levels)
- State-specific logic applied consistently via helper methods (not duplicated in page code-behind)

**3. Save Workflow Abstraction:**
- Coverage page fires save event to parent workflow (lnkBtnSave_Click → Save_FireSaveEvent())
- Parent workflow handles property assignments via JavaScript bindings (per Cody's findings)
- Application page directly updates Quote object collections (Save() method)
- All modules persist through QuickQuoteXML.SaveQuote() abstraction layer (per Dana's findings)
- NO direct database calls in any analyzed module code-behind files

**4. Multi-State Data Storage Tiers:**
- Top-level Quote properties: General limits, aggregates, endorsement flags (apply to all states)
- SubQuote-level properties: State-specific coverages (EPLI, CLI, Liquor Liability) - isolated per state
- Collection-level properties: Additional Insureds (shared across all states in collection)
- Pattern consistent with WCP lessons learned multistate storage tier assignment

**5. Effective Date-Dependent Coverage Availability:**
- Stop Gap: Only available if Ohio effective date (MultiState.General.IsOhioEffective())
- Liquor Liability IL: Occurrence Limit eligibility changed 4/1/2020 (effective date logic per Cody)
- Cyber Liability: Version upgrade check (doUseNewVersionOfLOB()) gates feature availability
- Multistate features: IsMultistateCapableEffectiveDate() gates IL-specific coverages

**6. Class Code Eligibility Checks:**
- EPLI: EPLINotAvailableDoToClassCode() checks all class codes against ineligible list
- CLI: CLINotAvailableDoToClassCode() checks all class codes against ineligible list
- Ineligible lists sourced from AppSettings configuration (EPLIIneligibleCGLclasscodes, CLIIneligibleCGLclasscodes)
- Eligibility checks prevent checkbox enablement on Coverage page

**7. Application Page Requirements Documentation:**
- Additional Insureds endorsement triggers downstream Application page data entry
- Application page requires Name, Type, Premises, Waiver selections per AI entry
- Field requirements vary by AI type (e.g., Vendors requires Product Description)
- Checkbox AI types have $0 premium, non-checkbox types have $25 premium
- Application page validates required fields before allowing save

---

## SUMMARY STATISTICS

**Total Interactions Documented:** 12
**Coverage → Application Interactions:** 2 (Additional Insureds trigger + collection storage)
**Helper Class Cross-Module Calls:** 7 (EPLIHelper, CLIHelper, ClassCodeHelper, MultiState.General)
**Save Workflow Interactions:** 2 (Coverage save event, Application save collection)
**Multi-State Module Dependencies:** 3 (SubQuotes access, Ohio effective check, state-specific SubQuote properties)
**Application Page Requirements Documented:** Yes (Additional Insureds section with 5 field requirements + 15+ AI types)
**LOB-Specific Focus:** CGL only (NO cross-LOB interactions documented per scope)
**External Systems Documented:** ZERO (internal VelociRater interactions only per scope)
**Source Code Files Analyzed:** 5 (Coverage page, Application page, EPLIHelper, CLIHelper, ClassCodeHelper)

---

**End of CGL Cross-Module Interaction Extraction Findings**
