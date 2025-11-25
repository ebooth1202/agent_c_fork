# WCP Code-Behind Extraction Findings

**Extraction Date:** 2024-01-15T10:30:00Z  
**LOB:** Workers Compensation (WCP)  
**Specialist:** Cody (Code-Behind Specialist)  
**Files Analyzed:** 4 core .ascx.vb files  
**Event Handlers Documented:** 25+  
**Methods Analyzed:** 45+  

**Dependencies:**
- Read Utah's UI findings: //ifi/lob_analysis/wcp/extraction/ui_findings.md
- Read Dana's data findings: //ifi/lob_analysis/wcp/extraction/data_access_findings.md
- Control IDs and UI context derived from Utah's UI analysis

---

## Section 2.1: Event Handlers

### File: ctl_WCP_Coverages.ascx.vb

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx.vb

#### Event: Page_Load
- **Handler:** Page_Load
- **Trigger:** Page initialization (every page load)
- **Logic:** Initializes MainAccordionDivId and ListAccordionDivId on first load (!IsPostBack), attaches classification control events via AttachControlEvents
- **Source:** ctl_WCP_Coverages.ascx.vb (Lines 1212-1220)

```vb
Protected Sub Page_Load(ByVal sender As Object, ByVal e As System.EventArgs) Handles Me.Load
    If Not IsPostBack Then
        Me.MainAccordionDivId = Me.divMain.ClientID
        Me.ListAccordionDivId = Me.divClassificationList.ClientID
    End If

    AttachControlEvents()
    Exit Sub
End Sub
```

---

#### Event: lnkSaveGeneralInfo.Click
- **Handler:** lnkBtnSave_Click
- **Trigger:** User clicks **"Save"** link in General Info accordion (from Utah's findings)
- **Logic:** Calls Save_FireSaveEvent(), then Populate() to refresh display
- **Source:** ctl_WCP_Coverages.ascx.vb (Lines 1222-1225)

```vb
Private Sub lnkBtnSave_Click(sender As Object, e As EventArgs) Handles lnkSaveGeneralInfo.Click, lnkSaveEndorsements.Click, btnSave.Click, btnSaveClassifications.Click
    Me.Save_FireSaveEvent()
    Populate()
End Sub
```

---

#### Event: lnkSaveEndorsements.Click
- **Handler:** lnkBtnSave_Click
- **Trigger:** User clicks **"Save"** link in Endorsements accordion (from Utah's findings)
- **Logic:** Same as lnkSaveGeneralInfo - calls Save_FireSaveEvent(), then Populate()
- **Source:** ctl_WCP_Coverages.ascx.vb (Lines 1222-1225)

---

#### Event: btnSave.Click
- **Handler:** lnkBtnSave_Click
- **Trigger:** User clicks **"Save"** button (master save button from Utah's findings)
- **Logic:** Same as other save handlers - calls Save_FireSaveEvent(), then Populate()
- **Source:** ctl_WCP_Coverages.ascx.vb (Lines 1222-1225)

---

#### Event: btnSaveClassifications.Click
- **Handler:** lnkBtnSave_Click
- **Trigger:** User clicks **"Save Classifications"** button (from Utah's findings)
- **Logic:** Same as other save handlers - calls Save_FireSaveEvent(), then Populate()
- **Source:** ctl_WCP_Coverages.ascx.vb (Lines 1222-1225)

---

#### Event: btnSaveAndRate.Click
- **Handler:** btnSaveAndRate_Click
- **Trigger:** User clicks **"Save & Rate"** button (from Utah's findings)
- **Logic:** Sets Session("valuationValue") = "False", calls Save_FireSaveEvent(False), then Fire_GenericBoardcastEvent(BroadCastEventType.RateRequested) to trigger rating module
- **Cross-Module:** Triggers Rating module integration
- **Source:** ctl_WCP_Coverages.ascx.vb (Lines 1231-1234)

```vb
Private Sub btnSaveAndRate_Click(sender As Object, e As EventArgs) Handles btnSaveAndRate.Click
    Session("valuationValue") = "False"
    Save_FireSaveEvent(False)
    Me.Fire_GenericBoardcastEvent(BroadCastEventType.RateRequested)
End Sub
```

---

#### Event: lbAddNewClassification.Click
- **Handler:** lbAddNewClassification_Click
- **Trigger:** User clicks **"Add New Classification"** link (from Utah's findings)
- **Logic:** Calls AddNewClassification() method to create new classification
- **Source:** ctl_WCP_Coverages.ascx.vb (Lines 1227-1229)

```vb
Private Sub lbAddNewClassification_Click(sender As Object, e As EventArgs) Handles lbAddNewClassification.Click
    AddNewClassification()
End Sub
```

---

#### Event: txtExpMod.TextChanged
- **Handler:** txtExpMod_TextChanged
- **Trigger:** User changes value in **"Experience Modification"** textbox (from Utah's findings)
- **Logic:** If txtExpMod = 1 → disables bdpExpModEffDate and sets label text to "Experience Mod.Eff. Date", else enables bdpExpModEffDate and sets label text to "*Experience Mod.Eff. Date" (asterisk indicates required)
- **Progressive Disclosure:** Controls ExpModEffDate field availability based on ExpMod value
- **Source:** ctl_WCP_Coverages.ascx.vb (Lines 1236-1246)

```vb
Private Sub txtExpMod_TextChanged(sender As Object, e As EventArgs) Handles txtExpMod.TextChanged
    If IsNumeric(txtExpMod.Text) Then
        Dim val As Decimal = CDec(txtExpMod.Text)
        If val = 1 Then
            bdpExpModEffDate.Enabled = False
            lblExpModEffDt.Text = "Experience Mod.Eff. Date"
        Else
            bdpExpModEffDate.Enabled = True
            lblExpModEffDt.Text = "*Experience Mod.Eff. Date"
        End If
    End If
End Sub
```

---

#### JavaScript Event Bindings (AddScriptWhenRendered)

**Handler:** AddScriptWhenRendered  
**Purpose:** Attaches client-side JavaScript event handlers to coverage checkboxes and textboxes  
**Source:** ctl_WCP_Coverages.ascx.vb (Lines 62-121)

**Endorsement Checkbox JavaScript Bindings:**

```vb
chkInclusionOfSoleProp.Attributes.Add("onchange", "Wcp.CoverageCheckboxChanged('INCLSOLE', '" & chkInclusionOfSoleProp.ClientID & "','', '', '','','');")
chkBlanketWaiverOfSubro.Attributes.Add("onchange", "Wcp.CoverageCheckboxChanged('BLNKTW', '" & chkBlanketWaiverOfSubro.ClientID & "', '', '', '', '','');")
chkWaiverofSubro.Attributes.Add("onchange", "Wcp.CoverageCheckboxChanged('WAIVERSUBRO', '" & chkWaiverofSubro.ClientID & "', '" & trNumberOfWaiversRow.ClientID & "', '', '', '','');")
chkExclusionOfAmishWorkers.Attributes.Add("onchange", "Wcp.CoverageCheckboxChanged('AMISH', '" & chkExclusionOfAmishWorkers.ClientID & "', '', '', '', '','');")
chkExclusionOfSoleProprietorsEtc_IL.Attributes.Add("onchange", "Wcp.CoverageCheckboxChanged('EXCLSOLE_IL', '" & chkExclusionOfSoleProprietorsEtc_IL.ClientID & "', '', '', '', '','');")
```

**State-Specific Logic for chkExclusionOfExecutiveOfficer:**
- If Indiana (IN) is on quote: Shows trInfo1 row when checkbox changes
- If Illinois (IL) or Kentucky (KY) only: Does NOT show trInfo1 row
- Source: Lines 75-87

**ExpMod JavaScript Binding:**
```vb
txtExpMod.Attributes.Add("onkeyup", "Wcp.ExperienceModificationValueChanged('" & txtExpMod.ClientID & "','" & bdpExpModEffDate.ClientID & "');")
```

---

### File: ctl_WCP_Classification.ascx.vb

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Classification.ascx.vb

#### Event: Page_Load
- **Handler:** Page_Load
- **Trigger:** Classification control page load
- **Logic:** Sets MainAccordionDivId on first load, attaches class code lookup event handler (AddHandler ctl_ClassCodeLookup.SelectedClassCodeChanged, AddressOf HandleClassCodeLookup)
- **Source:** ctl_WCP_Classification.ascx.vb (Lines 421-435)

```vb
Protected Sub Page_Load(ByVal sender As Object, ByVal e As System.EventArgs) Handles Me.Load
    Try
        If Not IsPostBack Then
            Me.MainAccordionDivId = Me.divWCPClass.ClientID
        End If

        AddHandler ctl_ClassCodeLookup.SelectedClassCodeChanged, AddressOf HandleClassCodeLookup

        Exit Sub
    Catch ex As Exception
        HandleError("Page LOAD", ex)
        Exit Sub
    End Try
End Sub
```

---

#### Event: lnkSave.Click
- **Handler:** lnkSave_Click
- **Trigger:** User clicks **"Save"** link on classification control (from Utah's findings)
- **Logic:** Calls Save_FireSaveEvent() to persist classification data
- **Source:** ctl_WCP_Classification.ascx.vb (Lines 437-444)

```vb
Private Sub lnkSave_Click(sender As Object, e As EventArgs) Handles lnkSave.Click
    Try
        Me.Save_FireSaveEvent()
        Exit Sub
    Catch ex As Exception
        HandleError("Save", ex)
        Exit Sub
    End Try
End Sub
```

---

#### Event: lnkClear.Click
- **Handler:** lnkClear_Click
- **Trigger:** User clicks **"Clear"** link on classification control (from Utah's findings)
- **Logic:** Determines QuickQuoteState (multistate or single-state), raises DeleteClassificationRequested event for current classification, raises AddClassificationRequested event to create new blank classification, raises RequestClassificationPopulate event to refresh display
- **Source:** ctl_WCP_Classification.ascx.vb (Lines 446-466)

```vb
Private Sub lnkClear_Click(sender As Object, e As EventArgs) Handles lnkClear.Click
    Dim qqState As QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState = QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState.None
    If IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate(Quote.EffectiveDate) Then
        qqState = ClassificationState
    Else
        qqState = Quote.QuickQuoteState
    End If
    RaiseEvent DeleteClassificationRequested(qqState, StateQuoteClassificationIndex)
    RaiseEvent AddClassificationRequested(qqState)
    RaiseEvent RequestClassificationPopulate()
    Exit Sub
End Sub
```

---

#### Event: lnkDelete.Click
- **Handler:** lnkDelete_Click
- **Trigger:** User clicks **"Delete"** link on classification control (from Utah's findings)
- **Logic:** Determines QuickQuoteState (multistate or single-state), raises DeleteClassificationRequested event to remove classification
- **Source:** ctl_WCP_Classification.ascx.vb (Lines 468-477)

```vb
Private Sub lnkDelete_Click(sender As Object, e As EventArgs) Handles lnkDelete.Click
    If IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate(Quote.EffectiveDate) Then
        RaiseEvent DeleteClassificationRequested(ClassificationState, StateQuoteClassificationIndex)
    Else
        RaiseEvent DeleteClassificationRequested(Quote.QuickQuoteState, StateQuoteClassificationIndex)
    End If
End Sub
```

---

#### Event: btnClassCodeLookup.Click
- **Handler:** btnClassCodeLookup_Click
- **Trigger:** User clicks **"Class Code Lookup"** button (from Utah's findings)
- **Logic:** Sets Session("WCP_ClassCodeLookup_" & Session.SessionID) = "1", determines state context (multistate vs single-state), sets Session("WCP_CCLookup_StateId") to lock state dropdown in lookup popup, calls ctl_ClassCodeLookup.Populate()
- **Business Rule:** State dropdown disabled for first classification on each state (StateQuoteClassificationIndex = 0)
- **Source:** ctl_WCP_Classification.ascx.vb (Lines 479-508)

```vb
Private Sub btnClassCodeLookup_Click(sender As Object, e As EventArgs) Handles btnClassCodeLookup.Click
    Session("WCP_ClassCodeLookup_" & Session.SessionID) = "1"

    If IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate(Quote.EffectiveDate) Then
        Dim myMultiStateClass As ClassIficationItem_enum = MyClassification_MultiState
        If myMultiStateClass.IsNotNull Then
            If (Not myMultiStateClass.Equals(New ClassIficationItem_enum)) AndAlso myMultiStateClass.Classification IsNot Nothing AndAlso myMultiStateClass.Classification.ClassificationTypeId <> "9999999" AndAlso myMultiStateClass.Classification.ClassificationTypeId.Trim <> "" Then
                Dim diaStateId As Integer = QuickQuote.CommonMethods.QuickQuoteHelperClass.DiamondStateIdForQuickQuoteState(myMultiStateClass.QuickQuoteState)
                If diaStateId > 0 Then
                    Session("WCP_CCLookup_StateId") = diaStateId.ToString
                End If
            Else
                Session("WCP_CCLookup_StateId") = Nothing
                If myMultiStateClass.Classification IsNot Nothing AndAlso myMultiStateClass.Classification.ClassificationTypeId = "9999999" AndAlso StateQuoteClassificationIndex = 0 Then
                    If hdnStateId.Value IsNot Nothing AndAlso hdnStateId.Value <> "" Then
                        Session("WCP_CCLookup_StateId") = hdnStateId.Value
                    End If
                End If
            End If
        End If
    Else
        Session("WCP_CCLookup_StateId") = Nothing
    End If

    Me.ctl_ClassCodeLookup.Populate()
End Sub
```

---

### File: ctl_WCP_NamedIndividual.ascx.vb

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx.vb

#### Event: Page_Load
- **Handler:** Page_Load
- **Trigger:** Named Individual control page load
- **Logic:** Sets NIType property from hdnNIType.Value
- **Source:** ctl_WCP_NamedIndividual.ascx.vb (Lines 255-266)

```vb
Protected Sub Page_Load(ByVal sender As Object, ByVal e As System.EventArgs) Handles Me.Load
    Try
        If hdnNIType.Value IsNot Nothing AndAlso hdnNIType.Value <> "" Then NIType = hdnNIType.Value

        If Not IsPostBack Then
            'Me.MainAccordionDivId = Me.divWCPWorkplace.ClientID
        End If

        Exit Sub
    Catch ex As Exception
        HandleError("Page LOAD", ex)
        Exit Sub
    End Try
End Sub
```

---

#### Event: lnkSave.Click
- **Handler:** lnkSave_Click
- **Trigger:** User clicks **"Save"** link on Named Individual control (from Utah's findings - Application module)
- **Logic:** Calls Save_FireSaveEvent() to persist Named Individual data
- **Cross-Module:** Saves endorsement-triggered Application page data
- **Source:** ctl_WCP_NamedIndividual.ascx.vb (Lines 268-275)

```vb
Private Sub lnkSave_Click(sender As Object, e As EventArgs) Handles lnkSave.Click
    Try
        Me.Save_FireSaveEvent()
        Exit Sub
    Catch ex As Exception
        HandleError("Save", ex)
        Exit Sub
    End Try
End Sub
```

---

#### Event: lnkNew.Click
- **Handler:** lnkNew_Click
- **Trigger:** User clicks **"New"** link to add another Named Individual (from Utah's findings)
- **Logic:** Based on NIType, adds new record to appropriate state quote collection:
  - InclusionOfSoleProprietersEtc → GoverningStateQuote.InclusionOfSoleProprietorRecords.AddNew()
  - WaiverOfSubrogation → GoverningStateQuote.WaiverOfSubrogationRecords.AddNew()
  - ExclusionOfAmishWorkers → INQuote.ExclusionOfAmishWorkerRecords.AddNew()
  - ExclusionOfSoleOfficer → INQuote.ExclusionOfSoleProprietorRecords.AddNew()
  - ExclusionOfSoleProprietor_IL → ILQuote.ExclusionOfSoleProprietorRecords_IL.AddNew()
  - RejectionOfCoverageEndorsement → KYQuote.KentuckyRejectionOfCoverageEndorsementRecords.AddNew()
- **Cross-Module:** Creates Application page Named Individual records triggered by Coverage endorsement selections
- **Source:** ctl_WCP_NamedIndividual.ascx.vb (Lines 277-348)

```vb
Private Sub lnkNew_Click(sender As Object, e As EventArgs) Handles lnkNew.Click
    Try
        If Quote IsNot Nothing Then
            Select Case Me.NIType
                Case NIType_Enum.InclusionOfSoleProprietersEtc
                    Dim govStateQuote As QuickQuote.CommonObjects.QuickQuoteObject = Me.GoverningStateQuote
                    If govStateQuote IsNot Nothing Then
                        If govStateQuote.InclusionOfSoleProprietorRecords Is Nothing Then govStateQuote.InclusionOfSoleProprietorRecords = New List(Of QuickQuote.CommonObjects.QuickQuoteInclusionOfSoleProprietorRecord)
                        govStateQuote.InclusionOfSoleProprietorRecords.AddNew()
                        Save_FireSaveEvent(False)
                        Populate_FirePopulateEvent()
                        Save_FireSaveEvent(False)
                        RaiseEvent ChangeNIActiveAccordion(NIType_Enum.InclusionOfSoleProprietersEtc, NamedIndividualIndex)
                    End If
                    Exit Select
                Case NIType_Enum.WaiverOfSubrogation
                    Dim govStateQuote As QuickQuote.CommonObjects.QuickQuoteObject = Me.GoverningStateQuote
                    If govStateQuote IsNot Nothing Then
                        If govStateQuote.WaiverOfSubrogationRecords Is Nothing Then govStateQuote.WaiverOfSubrogationRecords = New List(Of QuickQuote.CommonObjects.QuickQuoteWaiverOfSubrogationRecord)
                        govStateQuote.WaiverOfSubrogationRecords.AddNew()
                        Save_FireSaveEvent(False)
                        Populate_FirePopulateEvent()
                        Save_FireSaveEvent(False)
                        RaiseEvent ChangeNIActiveAccordion(NIType_Enum.WaiverOfSubrogation, NamedIndividualIndex)
                    End If
                    Exit Select
                ' [Additional cases for other endorsement types...]
            End Select
        End If
        Exit Sub
    Catch ex As Exception
        HandleError("lnkNew_Click", ex)
        Exit Sub
    End Try
End Sub
```

---

#### Event: lnkDelete.Click
- **Handler:** lnkDelete_Click
- **Trigger:** User clicks **"Delete"** link to remove Named Individual (from Utah's findings)
- **Logic:** Based on NIType, removes record from appropriate state quote collection at NamedIndividualIndex, repopulates, raises ChangeNIActiveAccordion event
- **Cross-Module:** Deletes Application page Named Individual records
- **Source:** ctl_WCP_NamedIndividual.ascx.vb (Lines 350-419)

---

### File: ctl_WorkflowMgr_Quote_WCP.ascx.vb

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WorkflowMgr_Quote_WCP.ascx.vb

#### Event: Page_Load
- **Handler:** Page_Load
- **Trigger:** Workflow manager page load
- **Logic:** Attaches event handler for classification populate requests (AddHandler ctl_WCPCoverages.RequestClassificationPopulate, AddressOf HandleClassificationPopulateRequest), sets DirtyFormDiv, calls Populate() on first load
- **Source:** ctl_WorkflowMgr_Quote_WCP.ascx.vb (Lines 189-195)

```vb
Protected Sub Page_Load(ByVal sender As Object, ByVal e As System.EventArgs) Handles Me.Load
    AddHandler ctl_WCPCoverages.RequestClassificationPopulate, AddressOf HandleClassificationPopulateRequest
    If Not IsPostBack Then
        DirectCast(Me.Page, BasePage).DirtyFormDiv = "divEditControls"
        Me.Populate()
    End If
End Sub
```

---

#### Event: ctlTreeView Navigation Events
- **Handler:** ctlTreeView_ShowPolicyholders, ctl(ShowCoverages), ctlTreeView_ShowQuoteSummary, ctlTreeView_ShowIRPM
- **Trigger:** User clicks tree view navigation items (from Utah's findings)
- **Logic:** Each handler calls SetCurrentWorkFlow with appropriate WorkflowSection enum to display corresponding control
- **Cross-Module:** Navigation between Coverage, Application, Summary modules
- **Source:** ctl_WorkflowMgr_Quote_WCP.ascx.vb (Lines 235-248)

```vb
Private Sub ctlTreeView_ShowPolicyholders(sender As Object, e As EventArgs) Handles ctlTreeView.ShowPolicyholders
    SetCurrentWorkFlow(Workflow.WorkflowSection.policyHolders, "")
End Sub

Private Sub ctl(sender As Object, e As EventArgs) Handles ctlTreeView.ShowCoverages
    SetCurrentWorkFlow(Workflow.WorkflowSection.coverages, "")
End Sub

Private Sub ctlTreeView_ShowQuoteSummary(sender As Object, e As EventArgs) Handles ctlTreeView.ShowQuoteSummary
    SetCurrentWorkFlow(Workflow.WorkflowSection.summary, "")
End Sub

Private Sub ctlTreeView_ShowIRPM(sender As Object, e As EventArgs) Handles ctlTreeView.ShowIRPM
    SetCurrentWorkFlow(Workflow.WorkflowSection.farmIRPM, "")
End Sub
```

---

## Section 2.2: Business Logic Methods

### File: ctl_WCP_Coverages.ascx.vb

#### Method: Populate
- **Purpose:** Populates all Coverage page controls with quote data, handles state-specific endorsement visibility, multi-state vs single-state logic
- **Called By:** Page lifecycle, Save events, Populate_FirePopulateEvent
- **Source:** ctl_WCP_Coverages.ascx.vb (Lines 246-479)

**Key Logic Steps:**
1. Loads static data (ddlEmployersLiability dropdown)
2. Sets endorsement checkbox labels based on state combination (IN/IL/KY)
3. Populates ExpMod and ExpModEffDate fields from Quote.ExperienceModificationFactor and Quote.RatingEffectiveDate
4. Enables/disables bdpExpModEffDate based on ExpMod value (Lines 276-285)
5. Calls PopulateClassifications() to load classification repeater
6. Populates Employers Liability dropdown selection
7. Populates endorsement checkboxes from GoverningStateQuote and state-specific subquotes
8. Shows/hides state-specific endorsement rows based on SubQuotesContainsState checks (Lines 385-467)

**State-Specific Visibility Logic:**

```vb
' KY Gov State vs KY Subquote logic
Select Case Me.Quote.QuickQuoteState
    Case QuickQuoteHelperClass.QuickQuoteState.Kentucky
        ' KY Gov State - change labels, show KY endorsement
        lblInclusionOfSoleProp.Text = "Inclusion of Sole Proprietors, Partners, and LLC Members (WC 00 03 10)(IN/IL/KY)"
        lblExclusionOfExecutiveOfficer.Text = "Exclusion of Executive Officer (WC 00 03 08)(IN/KY)"
        trRejectionOfCoverageEndorsementRow.Attributes.Add("style", "display:''")
        ' Show/hide Waiver endorsements based on IN/IL subquotes
        If SubQuotesContainsState("IN") OrElse SubQuotesContainsState("IL") Then
            trBlanketWaiverOfSubroRow.Attributes.Add("style", "display:''")
            trWaiverOfSubroRow.Attributes.Add("style", "display:''")
        Else
            trBlanketWaiverOfSubroRow.Attributes.Add("style", "display:none")
            trWaiverOfSubroRow.Attributes.Add("style", "display:none")
        End If
    Case Else
        ' KY Subquote, IN or IL Gov State
        ' [Additional label logic...]
End Select
```

**Endorsement Visibility Rules:**
- **IN/KY:** Show trExclusionOfExecutiveOfficer_row (Lines 408-423)
- **IN only:** Show trExclusionOfAmishWorkers_row (Lines 426-436)
- **IL only:** Show trExclusionOfSoleProprietorsEtc_IL_row (Lines 440-450)
- **KY only:** Show trRejectionOfCoverageEndorsementRow (Lines 461-473)
- **trInfo1 row:** Show only if Indiana on policy AND ExclusionOfExecutiveOfficer checked (Lines 453-459)

---

#### Method: PopulateClassifications
- **Purpose:** Populates classification repeater for multi-state or single-state quotes, sets classification control properties
- **Called By:** Populate() method
- **Source:** ctl_WCP_Coverages.ascx.vb (Lines 481-564)

**Multi-State Logic:**
```vb
If IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate(Quote.EffectiveDate) Then
    ' MULTISTATE
    Dim Classifications As List(Of ClassIficationItem_enum) = GetMultistateClassifications()
    rptClassifications.DataSource = Classifications
    rptClassifications.DataBind()

    Dim controlindex As Integer = -1
    Dim clsndx As Integer = -1
    Dim currState As QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState = Nothing
    If Classifications IsNot Nothing AndAlso Classifications.Count > 0 Then currState = Classifications(0).QuickQuoteState

    For Each ci As ClassIficationItem_enum In Classifications
        controlindex += 1
        If currState <> ci.QuickQuoteState Then
            currState = ci.QuickQuoteState
            clsndx = -1
        End If
        clsndx += 1

        Me.FindChildVrControls()
        Dim ctls As List(Of ctl_WCP_Classification) = GatherChildrenOfType(Of ctl_WCP_Classification)()
        Dim myWCPControl As ctl_WCP_Classification = ctls(controlindex)
        Dim diaStateId As Integer = QuickQuote.CommonMethods.QuickQuoteHelperClass.DiamondStateIdForQuickQuoteState(currState)
        If diaStateId > 0 Then
            myWCPControl.ClassificationStateId = diaStateId.ToString
        End If
        myWCPControl.StateQuoteClassificationIndex = clsndx
        myWCPControl.ClassificationIndex = controlindex
        myWCPControl.Populate()
    Next
End If
```

**Single-State Logic:**
```vb
Else
    ' SINGLE STATE
    If Quote.Locations Is Nothing Then Quote.Locations = New List(Of QuickQuote.CommonObjects.QuickQuoteLocation)
    If Quote.Locations.Count = 0 Then
        Dim newloc As New QuickQuote.CommonObjects.QuickQuoteLocation()
        newloc.Address = New QuickQuote.CommonObjects.QuickQuoteAddress
        newloc.Address.StateId = Quote.StateId
        Quote.Locations.Add(newloc)
    End If
    If Quote.Locations(0).Classifications Is Nothing Then Quote.Locations(0).Classifications = New List(Of QuickQuote.CommonObjects.QuickQuoteClassification)

    If Quote.Locations IsNot Nothing AndAlso Quote.Locations.HasItemAtIndex(0) AndAlso Quote.Locations(0).Classifications IsNot Nothing AndAlso Quote.Locations(0).Classifications.Count > 0 Then
        rptClassifications.DataSource = Quote.Locations(0).Classifications
        rptClassifications.DataBind()
    Else
        rptClassifications.DataSource = Nothing
        rptClassifications.DataBind()
    End If

    Me.FindChildVrControls()
    Dim ClassificationIndex As Int32 = 0
    For Each cnt In Me.GatherChildrenOfType(Of ctl_WCP_Classification)
        cnt.ClassificationIndex = ClassificationIndex
        cnt.StateQuoteClassificationIndex = ClassificationIndex
        cnt.ClassificationStateId = Quote.Locations(0).Address.StateId
        cnt.Populate()
        ClassificationIndex += 1
    Next
End If
```

---

#### Method: GetMultistateClassifications
- **Purpose:** Returns list of all classifications across all states on quote (for multi-state quotes)
- **Called By:** PopulateClassifications(), AddNewClassification()
- **Return Value:** List(Of ClassIficationItem_enum) containing classifications organized by QuickQuoteState
- **Source:** ctl_WCP_Coverages.ascx.vb (Lines 566-598)

**Logic:**
```vb
Private Function GetMultistateClassifications() As List(Of ClassIficationItem_enum)
    Dim CLassificationList As New List(Of ClassIficationItem_enum)
    Dim quoteStates As List(Of QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState) = Quote.QuoteStates
    If quoteStates IsNot Nothing AndAlso quoteStates.Count > 0 Then
        For Each qs As QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState In quoteStates
            Dim locsForState As List(Of QuickQuote.CommonObjects.QuickQuoteLocation) = QQHelper.LocationsForQuickQuoteState(Quote.Locations, qs)
            If locsForState IsNot Nothing AndAlso locsForState.Count > 0 AndAlso locsForState(0) IsNot Nothing Then
                If locsForState(0).Classifications IsNot Nothing AndAlso locsForState(0).Classifications.Count > 0 Then
                    For Each cls As QuickQuote.CommonObjects.QuickQuoteClassification In locsForState(0).Classifications
                        Dim clsItem As New ClassIficationItem_enum()
                        clsItem.Classification = cls
                        clsItem.QuickQuoteState = qs
                        CLassificationList.AddItem(clsItem)
                    Next
                End If
            End If
        Next
    End If
    Return CLassificationList
End Function
```

---

#### Method: AddNewClassification
- **Purpose:** Adds new blank classification to appropriate state quote location
- **Called By:** lbAddNewClassification_Click event handler, lnkClear_Click (from classification control via event)
- **Parameters:** Optional qqState As QuickQuoteState (added 12/28/2018)
- **Source:** ctl_WCP_Coverages.ascx.vb (Lines 789-908)

**Multi-State Logic:**
```vb
If IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate(Quote.EffectiveDate) Then
    ' Determine state for new classification
    If System.Enum.IsDefined(GetType(QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState), qqState) = False OrElse qqState = QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState.None Then
        Dim Classifications As List(Of ClassIficationItem_enum) = GetMultistateClassifications()
        If Classifications IsNot Nothing AndAlso Classifications.Count > 0 Then
            qqState = Classifications(Classifications.Count - 1).QuickQuoteState
        End If
        If System.Enum.IsDefined(GetType(QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState), qqState) = False OrElse qqState = QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState.None Then
            qqState = Quote.QuickQuoteState
        End If
    End If

    ' Get or create location for state
    Dim locForState As QuickQuote.CommonObjects.QuickQuoteLocation = Nothing
    Dim locsForState As List(Of QuickQuote.CommonObjects.QuickQuoteLocation) = QQHelper.LocationsForQuickQuoteState(Quote.Locations, qqState)
    If locsForState IsNot Nothing AndAlso locsForState.Count > 0 Then
        locForState = locsForState(0)
    Else
        If Quote.Locations Is Nothing Then Quote.Locations = New List(Of QuickQuote.CommonObjects.QuickQuoteLocation)
        locForState = New QuickQuote.CommonObjects.QuickQuoteLocation
        Quote.Locations.Add(locForState)
    End If
    
    ' Initialize address and classifications
    If locForState.Address Is Nothing Then locForState.Address = New QuickQuote.CommonObjects.QuickQuoteAddress
    locForState.Address.QuickQuoteState = qqState
    If locForState.Classifications Is Nothing Then locForState.Classifications = New List(Of QuickQuote.CommonObjects.QuickQuoteClassification)
    
    ' Add new blank classification
    Dim newcls As New QuickQuote.CommonObjects.QuickQuoteClassification()
    newcls.ClassificationTypeId = "9999999"
    locForState.Classifications.Add(newcls)
End If
```

**Single-State Logic:**
```vb
Else
    ' SINGLE STATE
    If Quote.Locations Is Nothing Then Quote.Locations = New List(Of QuickQuote.CommonObjects.QuickQuoteLocation)
    If Quote.Locations.Count <= 0 Then Quote.Locations.Add(New QuickQuote.CommonObjects.QuickQuoteLocation)
    If Quote.Locations(0).Classifications Is Nothing Then Quote.Locations(0).Classifications = New List(Of QuickQuote.CommonObjects.QuickQuoteClassification)

    Dim newcls As New QuickQuote.CommonObjects.QuickQuoteClassification()
    newcls.ClassificationTypeId = "9999999"
    Quote.Locations(0).Classifications.Add(newcls)
End If

' Save and repopulate
Save_FireSaveEvent(False)
Me.Populate()
Me.hdnAccordClassList.Value = TotalNumberOfClassificationsOnQuote.ToString
```

---

#### Method: DeleteClassification
- **Purpose:** Removes classification from state quote location at specified index
- **Called By:** ctl_WCP_Classification.lnkDelete_Click event (via event raising)
- **Parameters:** qqState As QuickQuoteState, ClassificationIndex As String
- **Source:** ctl_WCP_Coverages.ascx.vb (Lines 910-997)

**Logic:**
```vb
Private Sub DeleteClassification(ByVal qqState As QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState, ByVal ClassificationIndex As String)
    Dim errr As String = Nothing

    If Quote IsNot Nothing Then
        Dim trySingleStateLogic As Boolean = False
        Dim quoteStates As List(Of QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState) = Quote.QuoteStates
        If IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate(Quote.EffectiveDate) AndAlso quoteStates IsNot Nothing AndAlso quoteStates.Count > 0 AndAlso quoteStates.Contains(qqState) = True Then
            Dim locsForState As List(Of QuickQuote.CommonObjects.QuickQuoteLocation) = QQHelper.LocationsForQuickQuoteState(Quote.Locations, qqState)
            If locsForState IsNot Nothing AndAlso locsForState.Count > 0 AndAlso locsForState(0) IsNot Nothing AndAlso locsForState(0).Classifications IsNot Nothing AndAlso locsForState(0).Classifications.HasItemAtIndex(ClassificationIndex) Then
                locsForState(0).Classifications.RemoveAt(ClassificationIndex)
                If Me.Quote.QuoteTransactionType = QuickQuote.CommonObjects.QuickQuoteObject.QuickQuoteTransactionType.ReadOnlyImage Then
                    'no save
                ElseIf Me.Quote.QuoteTransactionType = QuickQuote.CommonObjects.QuickQuoteObject.QuickQuoteTransactionType.EndorsementQuote Then
                    Dim successfulEndorsementSave As Boolean = VR.Common.QuoteSave.QuoteSaveHelpers.SuccessfullySavedEndorsementQuote(Me.Quote, errorMessage:=errr)
                Else
                    IFM.VR.Common.QuoteSave.QuoteSaveHelpers.SaveQuote(Me.QuoteId, Me.Quote, errr)
                End If
                Populate()
            End If
        End If
    End If
End Sub
```

---

#### Method: CheckWaiverOfSubro
- **Purpose:** Shows or hides "Number of Waivers" row based on "Waiver of Subrogation" checkbox state
- **Called By:** Populate() method after loading endorsement data
- **Progressive Disclosure:** Controls visibility of txtNumberOfWaivers field
- **Source:** ctl_WCP_Coverages.ascx.vb (Lines 600-607)

```vb
Private Sub CheckWaiverOfSubro()
    If chkWaiverofSubro.Checked Then
        trNumberOfWaiversRow.Attributes.Add("style", "display:''")
    Else
        trNumberOfWaiversRow.Attributes.Add("style", "display:none")
    End If
End Sub
```

---

#### Method: ResetEmpLiabilityCheck
- **Purpose:** Resets Employers Liability dropdown to 500/500/500 if current value is 100/500/100 AND quote requires policy holder restart (umbrella requirement)
- **Called By:** AddScriptWhenRendered() method
- **Business Rule:** If SubQuoteFirst.EmployersLiabilityId = "311" (100/500/100) AND requires restart → set to "313" (500/500/500) and display alert
- **Source:** ctl_WCP_Coverages.ascx.vb (Lines 94-107)

```vb
Private Sub ResetEmpLiabilityCheck()
    If Me.SubQuoteFirst IsNot Nothing Then
        Dim requireReset = EffectiveDateHelper.doesRequireAPolicyHolderRestart(Quote)
        If SubQuoteFirst.EmployersLiabilityId <> "" AndAlso requireReset = False Then
            ddlEmployersLiability.SelectedValue = SubQuoteFirst.EmployersLiabilityId
        Else
            If SubQuoteFirst.EmployersLiabilityId = "311" Then '100/500/100
                ddlEmployersLiability.SelectedValue = "313" '500/500/500
                If requireReset Then
                    VRScript.AddScriptLine("alert('The Employers Liability limit defaulted to 500/500/500, which is the minimum limit required to quote an umbrella.');")
                End If
            End If
        End If
    End If
End Sub
```

---

#### Method: AttachControlEvents
- **Purpose:** Attaches event handlers to dynamically created classification controls in repeater
- **Called By:** Page_Load event
- **Source:** ctl_WCP_Coverages.ascx.vb (Lines 109-120)

```vb
Private Sub AttachControlEvents()
    For Each cntrl As RepeaterItem In Me.rptClassifications.Items
        Dim ClassControl As ctl_WCP_Classification = cntrl.FindControl("ctl_Classification")
        AddHandler ClassControl.AddClassificationRequested, AddressOf AddNewClassification
        AddHandler ClassControl.DeleteClassificationRequested, AddressOf DeleteClassification
        AddHandler ClassControl.RequestClassificationPopulate, AddressOf HandleClassificationPopulateRequest
    Next
End Sub
```

---

#### Method: NumberOfLocationsOnState
- **Purpose:** Returns count of locations for specified QuickQuoteState
- **Called By:** Validation methods, workflow initialization
- **Parameters:** qqstate As QuickQuoteState
- **Return Value:** Integer count of locations
- **Source:** ctl_WCP_Coverages.ascx.vb (Lines 174-191)

---

#### Method: StateQuoteHasClassification
- **Purpose:** Determines if state quote has at least one classification
- **Called By:** ValidateControl() method for multi-state validation
- **Parameters:** qqState As QuickQuoteState
- **Return Value:** Boolean (True if classifications exist, False otherwise)
- **Source:** ctl_WCP_Coverages.ascx.vb (Lines 763-777)

```vb
Private Function StateQuoteHasClassification(ByVal qqState As QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState) As Boolean
    Dim hasCls As Boolean = False
    Dim locsForState As List(Of QuickQuote.CommonObjects.QuickQuoteLocation) = QQHelper.LocationsForQuickQuoteState(Quote.Locations, qqState)
    If locsForState IsNot Nothing AndAlso locsForState.Count > 0 AndAlso locsForState(0) IsNot Nothing AndAlso locsForState(0).Classifications IsNot Nothing AndAlso locsForState(0).Classifications.Count > 0 Then
        hasCls = True
    End If
    Return hasCls
End Function
```

---

### File: ctl_WCP_Classification.ascx.vb

#### Method: Populate
- **Purpose:** Populates classification control fields (txtClassCode, txtDescription, txtEmployeePayroll, txtID) from Quote data structure
- **Called By:** Page lifecycle, PopulateClassifications() parent method
- **Source:** ctl_WCP_Classification.ascx.vb (Lines 170-245)

**Multi-State Logic:**
```vb
If IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate(Quote.EffectiveDate) Then
    Dim myMultiStateClass As ClassIficationItem_enum = MyClassification_MultiState
    If myMultiStateClass.IsNotNull Then
        If myMultiStateClass.Classification IsNot Nothing then
            If myMultiStateClass.Classification.ClassCode <> "" Then txtClassCode.Text = myMultiStateClass.Classification.ClassCode
            If myMultiStateClass.Classification.Description <> "" Then txtDescription.Text = myMultiStateClass.Classification.Description
            If myMultiStateClass.Classification.ClassificationTypeId <> "" Then
                If myMultiStateClass.Classification.ClassificationTypeId <> "9999999" Then
                    txtID.Text = myMultiStateClass.Classification.ClassificationTypeId
                Else
                    txtID.Text = ""
                End If
            End If
            If myMultiStateClass.Classification.Payroll <> "" Then txtEmployeePayroll.Text = myMultiStateClass.Classification.Payroll
        End if    
        Dim diaStateId As Integer = QuickQuote.CommonMethods.QuickQuoteHelperClass.DiamondStateIdForQuickQuoteState(myMultiStateClass.QuickQuoteState)
        If diaStateId > 0 Then
            hdnStateId.Value = diaStateId.ToString
        End If                    
    End If
End If
```

**Delete Link Visibility Logic:**
```vb
If StateQuoteClassificationIndex = 0 Then
    lnkDelete.Visible = False
    lnkClear.Visible = False
Else
    lnkDelete.Visible = True
    lnkClear.Visible = True
End If
```

---

#### Method: UpdateAccordHeader
- **Purpose:** Updates classification accordion header text with class code number and description
- **Called By:** Populate() method
- **Source:** ctl_WCP_Classification.ascx.vb (Lines 139-168)

**Logic:**
```vb
Private Sub UpdateAccordHeader()
    If IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate(Quote.EffectiveDate) Then
        Dim myMultiStateClass As ClassIficationItem_enum = MyClassification_MultiState
        If myMultiStateClass.IsNotNull Then
            Dim dsc As String = Nothing
            Dim st As String = ""
            If myMultiStateClass.Classification IsNot Nothing
                If myMultiStateClass.Classification.ClassificationTypeId <> "9999999" OrElse StateQuoteClassificationIndex = 0 Then
                    Dim stAbrev As String = QuickQuote.CommonMethods.QuickQuoteHelperClass.StateAbbreviationForQuickQuoteState(myMultiStateClass.QuickQuoteState)
                    If String.IsNullOrWhiteSpace(stAbrev) = False Then
                        st = " (" & stAbrev & ")"
                    End If
                End If

                If (myMultiStateClass.Classification.Description.Trim & st).Length <= 27 Then
                    dsc = myMultiStateClass.Classification.Description.ToUpper & st
                Else
                    dsc = myMultiStateClass.Classification.Description.ToUpper.Substring(0, 22) & st & "..."
                End If
            End if
            lblAccordHeader.Text = "Class Code # " & ClassificationIndex + 1.ToString & " " & dsc
        Else
            lblAccordHeader.Text = "Class Code # " & ClassificationIndex + 1.ToString
        End If
    End If
End Sub
```

---

#### Method: HandleClassCodeLookup
- **Purpose:** Handles selected class code from lookup popup, updates classification fields
- **Called By:** ctl_ClassCodeLookup.SelectedClassCodeChanged event (attached in Page_Load)
- **Parameters:** ClassCode As String, Desc As String, DiaClass_Id As String, StateId As String
- **Source:** ctl_WCP_Classification.ascx.vb (Lines 388-419)

```vb
Private Sub HandleClassCodeLookup(ByVal ClassCode As String, ByVal Desc As String, ByVal DiaClass_Id As String, ByVal StateId As String)
    If IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate(Quote.EffectiveDate) Then
        If MyClassification_MultiState.IsNotNull Then
            txtClassCode.Text = ClassCode
            txtDescription.Text = Desc
            txtID.Text = DiaClass_Id
            hdnStateId.Value = StateId
            txtEmployeePayroll.Focus()

            ' Update header with state abbreviation
            Dim dsc As String = ""
            Dim st As String = ""
            If QQHelper.IsPositiveIntegerString(hdnStateId.Value) = True Then
                Dim stateAbrev As String = QuickQuote.CommonMethods.QuickQuoteHelperClass.StateAbbreviationForDiamondStateId(QQHelper.IntegerForString(hdnStateId.Value))
                If String.IsNullOrWhiteSpace(stateAbrev) = False Then
                    st = " (" & stateAbrev & ")"
                End If
            End If

            If (txtDescription.Text.Trim & st).Length <= 27 Then
                dsc = txtDescription.Text.ToUpper & st
            Else
                dsc = txtDescription.Text.ToUpper.Substring(0, 22) & st & "..."
            End If

            dsc = "Class Code # " & ClassificationIndex + 1 & " " & dsc
            lblAccordHeader.Text = dsc
        End If
    End If
End Sub
```

---

#### Method: GetMultiStateClassificationItem
- **Purpose:** Finds classification item based on QuickQuoteState value, returns state abbreviation and classification index
- **Called By:** Save() method when state changes on classification
- **Parameters:** cls As ClassIficationItem_enum, ByRef StateAbbrev As String, ByRef StateClassificationIndex As Integer
- **Return Value:** QuickQuoteClassification or Nothing
- **Source:** ctl_WCP_Classification.ascx.vb (Lines 256-285)

---

### File: ctl_WCP_NamedIndividual.ascx.vb

#### Method: Populate
- **Purpose:** Populates Named Individual control fields (txtName, ddlType) based on NIType and MyNamedIndividual property
- **Called By:** Page lifecycle, Populate_FirePopulateEvent
- **Source:** ctl_WCP_NamedIndividual.ascx.vb (Lines 124-180)

**Logic:**
```vb
Public Overrides Sub Populate()
    Dim err As String = Nothing

    Try
        LoadStaticData()
        ddlType.SelectedValue = "7"  ' Default is Sole Proprietor

        ClearInputFields()

        If MyNamedIndividual IsNot Nothing Then
            Select Case NIType
                Case NIType_Enum.InclusionOfSoleProprietersEtc
                    Dim sp As QuickQuote.CommonObjects.QuickQuoteInclusionOfSoleProprietorRecord = MyNamedIndividual
                    If sp.Name.DisplayName.ToUpper.Contains("INCLUSION NAME") Then
                        txtName.Text = ""
                    Else
                        txtName.Text = sp.Name.DisplayName
                    End If
                    ddlType.SelectedValue = sp.PositionTitleTypeId
                    Exit Select
                Case NIType_Enum.WaiverOfSubrogation
                    Dim ws As QuickQuote.CommonObjects.QuickQuoteWaiverOfSubrogationRecord = MyNamedIndividual
                    txtName.Text = ws.Name.DisplayName
                    Exit Select
                ' [Additional cases for other NIType enums...]
            End Select
        End If

        Me.PopulateChildControls()
        Exit Sub
    Catch ex As Exception
        HandleError("Populate", ex)
    End Try
End Sub
```

---

#### Method: SetControlType
- **Purpose:** Shows/hides Type field and Info row based on NIType enum value
- **Called By:** NIType property setter
- **Progressive Disclosure:** InclusionOfSoleProprietersEtc shows trTypeRow and trInfoRow, all others hide both
- **Source:** ctl_WCP_NamedIndividual.ascx.vb (Lines 78-101)

```vb
Private Sub SetControlType()
    trTypeRow.Attributes.Add("style", "display:none")
    trInfoRow.Attributes.Add("style", "display:none")

    Select Case NIType
        Case NIType_Enum.InclusionOfSoleProprietersEtc
            trTypeRow.Attributes.Add("style", "display:''")
            trInfoRow.Attributes.Add("style", "display:''")
            Exit Select
        Case NIType_Enum.WaiverOfSubrogation
            Exit Select
        Case NIType_Enum.ExclusionOfAmishWorkers
            Exit Select
        Case NIType_Enum.ExclusionOfSoleOfficer
            Exit Select
        Case NIType_Enum.ExclusionOfSoleProprietor_IL
            Exit Select
        Case NIType_Enum.RejectionOfCoverageEndorsement
            Exit Select
        Case Else
            Exit Select
    End Select

    UpdateAccordHeader()
    Exit Sub
End Sub
```

---

#### Method: UpdateAccordHeader
- **Purpose:** Updates accordion header text based on NIType enum value
- **Called By:** SetControlType() method
- **Source:** ctl_WCP_NamedIndividual.ascx.vb (Lines 113-137)

```vb
Private Sub UpdateAccordHeader()
    Select Case NIType
        Case NIType_Enum.InclusionOfSoleProprietersEtc
            lblAccordHeader.Text = "Inclusion of Sole Proprietors... - #" & NamedIndividualIndex + 1.ToString
            Exit Select
        Case NIType_Enum.WaiverOfSubrogation
            lblAccordHeader.Text = "Waiver of Subrogation - #" & NamedIndividualIndex + 1.ToString
            Exit Select
        Case NIType_Enum.ExclusionOfAmishWorkers
            lblAccordHeader.Text = "Exclusion of Amish Workers - #" & NamedIndividualIndex + 1.ToString
            Exit Select
        Case NIType_Enum.ExclusionOfSoleOfficer
            lblAccordHeader.Text = "Exclusion of Sole Officer - #" & NamedIndividualIndex + 1.ToString
            Exit Select
        Case NIType_Enum.ExclusionOfSoleProprietor_IL
            lblAccordHeader.Text = "Exclusion of Sole Proprietors... IL - #" & NamedIndividualIndex + 1.ToString
            Exit Select
        Case NIType_Enum.RejectionOfCoverageEndorsement
            lblAccordHeader.Text = "Rejection of Coverage Endorsement - #" & NamedIndividualIndex + 1.ToString
            Exit Select
        Case Else
            lblAccordHeader.Text = "*Error*"
            Exit Select
    End Select
End Sub
```

---

### File: ctl_WorkflowMgr_Quote_WCP.ascx.vb

#### Method: SetCurrentWorkFlow
- **Purpose:** Switches visible control based on workflow section, initializes locations and classifications if needed for coverages section
- **Called By:** HandleStartUpWorkFlowSelection, tree view navigation event handlers
- **Parameters:** workflow As WorkflowSection, subWorkFlowIndex As String
- **Source:** ctl_WorkflowMgr_Quote_WCP.ascx.vb (Lines 91-187)

**Coverages Section Initialization Logic:**
```vb
Case IFM.VR.Common.Workflow.Workflow.WorkflowSection.coverages
    Dim needToSave As Boolean = False

    If Quote IsNot Nothing Then
        Dim quoteStates As List(Of QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState) = Quote.QuoteStates

        If IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate(Quote.EffectiveDate) = True AndAlso quoteStates IsNot Nothing AndAlso quoteStates.Count > 1 Then
            ' MULTISTATE - Ensure each state has at least one location with one classification
            Dim statesWithoutLoc As List(Of QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState) = Nothing
            For Each qs As QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState In quoteStates
                Dim locsForState As List(Of QuickQuote.CommonObjects.QuickQuoteLocation) = QQHelper.LocationsForQuickQuoteState(Quote.Locations, qs)
                If locsForState IsNot Nothing AndAlso locsForState.Count > 0 Then
                    ' Update state if missing
                    Dim locCounter As Integer = 0
                    For Each l As QuickQuote.CommonObjects.QuickQuoteLocation In locsForState
                        locCounter += 1
                        If l.Address Is Nothing Then
                            l.Address = New QuickQuote.CommonObjects.QuickQuoteAddress
                            needToSave = True
                        End If
                        If l.Address.HasData = False AndAlso l.Address.QuickQuoteState <> qs Then
                            l.Address.QuickQuoteState = qs
                            needToSave = True
                        End If
                        ' Check 1st location for classifications
                        If locCounter = 1 Then
                            AddLocationClassificationIfNeeded(l, needToSave:=needToSave)
                        End If
                    Next
                Else
                    QuickQuote.CommonMethods.QuickQuoteHelperClass.AddQuickQuoteStateToList(qs, statesWithoutLoc)
                End If
            Next
            
            ' Add missing locations
            If statesWithoutLoc IsNot Nothing AndAlso statesWithoutLoc.Count > 0 Then
                For Each s As QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState In statesWithoutLoc
                    Dim l As QuickQuote.CommonObjects.QuickQuoteLocation = Nothing
                    Dim ndx As Integer = -1
                    If QuoteHasUnassignedLocation(ndx) = True Then
                        l = Quote.Locations(ndx)
                    Else
                        l = New QuickQuote.CommonObjects.QuickQuoteLocation
                        Quote.Locations.Add(l)
                    End If
                    If l.Address Is Nothing Then
                        l.Address = New QuickQuote.CommonObjects.QuickQuoteAddress
                    End If
                    l.Address.QuickQuoteState = s
                    AddLocationClassificationIfNeeded(l)
                Next
                needToSave = True
            End If
        Else
            ' SINGLE STATE - Ensure at least one location with one classification
            If Quote.Locations Is Nothing Then
                Quote.Locations = New List(Of QuickQuote.CommonObjects.QuickQuoteLocation)
                needToSave = True
            End If
            If Quote.Locations.Count = 0 Then
                Dim newloc As New QuickQuote.CommonObjects.QuickQuoteLocation()
                newloc.Address = New QuickQuote.CommonObjects.QuickQuoteAddress
                Dim stateIdToUse As String = "16"
                If QQHelper.IsPositiveIntegerString(Quote.StateId) = True Then
                    stateIdToUse = Quote.StateId
                End If
                newloc.Address.StateId = stateIdToUse
                Quote.Locations.Add(newloc)
                needToSave = True
            End If
            If Quote.Locations(0).Classifications Is Nothing Then
                Quote.Locations(0).Classifications = New List(Of QuickQuote.CommonObjects.QuickQuoteClassification)
                needToSave = True
            End If
            If Quote.Locations(0).Classifications.Count = 0 Then
                Dim newclass As New QuickQuote.CommonObjects.QuickQuoteClassification()
                newclass.ClassificationTypeId = "9999999"
                Quote.Locations(0).Classifications.Add(newclass)
                needToSave = True
            End If
        End If
    End If

    If needToSave Then
        Save_FireSaveEvent(False)
    End If
    Populate_FirePopulateEvent()
    Me.ctl_WCPCoverages.Visible = True
    Exit Select
```

---

#### Method: AddLocationClassificationIfNeeded
- **Purpose:** Helper method to ensure location has classifications collection initialized with at least one blank classification
- **Called By:** SetCurrentWorkFlow() method during coverages section initialization
- **Parameters:** ByRef l As QuickQuoteLocation, Optional ByRef needToSave As Boolean = False, Optional ByVal resetNeedToSave As Boolean = False
- **Source:** ctl_WorkflowMgr_Quote_WCP.ascx.vb (Lines 75-89)

```vb
Private Sub AddLocationClassificationIfNeeded(ByRef l As QuickQuote.CommonObjects.QuickQuoteLocation, Optional ByRef needToSave As Boolean = False, Optional ByVal resetNeedToSave As Boolean = False)
    If resetNeedToSave = True Then
        needToSave = False
    End If

    If l IsNot Nothing Then
        If l.Classifications Is Nothing Then
            l.Classifications = New List(Of QuickQuote.CommonObjects.QuickQuoteClassification)
            needToSave = True
        End If
        If l.Classifications.Count = 0 Then
            Dim newclass As New QuickQuote.CommonObjects.QuickQuoteClassification()
            newclass.ClassificationTypeId = "9999999"
            l.Classifications.Add(newclass)
            needToSave = True
        End If
        If QQHelper.IsPositiveIntegerString(l.Classifications(0).ClassificationTypeId) = False Then
            l.Classifications(0).ClassificationTypeId = "9999999"
            needToSave = True
        End If
    End If
End Sub
```

---

#### Method: HandleClassificationPopulateRequest
- **Purpose:** Handles classification populate request event from ctl_WCPCoverages, saves quote and repopulates
- **Called By:** ctl_WCPCoverages.RequestClassificationPopulate event (attached in Page_Load)
- **Source:** ctl_WorkflowMgr_Quote_WCP.ascx.vb (Lines 25-38)

```vb
Private Sub HandleClassificationPopulateRequest()
    Dim errrr As String = ""

    If String.IsNullOrWhiteSpace(Me.ReadOnlyPolicyIdAndImageNum) = False Then
        'no save
    ElseIf String.IsNullOrWhiteSpace(Me.EndorsementPolicyIdAndImageNum) = False Then
        Dim successfulEndorsementSave As Boolean = VR.Common.QuoteSave.QuoteSaveHelpers.SuccessfullySavedEndorsementQuote(Me.Quote, errorMessage:=errrr)
    Else
        IFM.VR.Common.QuoteSave.QuoteSaveHelpers.SaveQuote(Me.QuoteId, Me.Quote, errrr)
    End If
    Me.ctl_WCPCoverages.Populate()

    Exit Sub
End Sub
```

---

## Section 2.3: Validation Methods

### File: ctl_WCP_Coverages.ascx.vb

#### Method: ValidateControl
- **Purpose:** Validates Coverage page fields, locations, classifications before save or rate
- **Called By:** Validation framework during Save_FireSaveEvent(True) or rate request
- **Parameters:** valArgs As VRValidationArgs
- **Source:** ctl_WCP_Coverages.ascx.vb (Lines 609-761)

**Validation Rules:**

**1. Employers Liability Required:**
```vb
If ddlEmployersLiability.SelectedIndex < 0 Then
    Me.ValidationHelper.AddError(ddlEmployersLiability, "Missing Employers Liability", accordList)
End If
```

**2. Experience Modification Required and Valid:**
```vb
If txtExpMod.Text = "" Then
    Me.ValidationHelper.AddError(txtExpMod, "Missing Experience Modification", accordList)
Else
    If Not IsNumeric(txtExpMod.Text) OrElse CDec(txtExpMod.Text) <= 0 Then
        Me.ValidationHelper.AddError(txtExpMod, "Invalid Experience Modification", accordList)
    Else
        ' Exp Mod Eff Date only required if Exp Mod > 1
        If CDec(txtExpMod.Text) > 1 Then
            If bdpExpModEffDate.SelectedValue Is Nothing Then
                Me.ValidationHelper.AddError(bdpExpModEffDate, "Missing Experience Mod. Eff. Date", accordList)
            End If
        End If
    End If
End If
```

**3. Waiver of Subrogation Number Required:**
```vb
If Me.chkWaiverofSubro.Checked Then
    If Me.txtNumberOfWaivers.Text = "" Then
        Me.ValidationHelper.AddError(txtNumberOfWaivers, "Missing Number of Waivers", accordList)
    Else
        If Not IsNumeric(txtNumberOfWaivers.Text) OrElse CInt(txtNumberOfWaivers.Text) <= 0 Then
            Me.ValidationHelper.AddError(txtNumberOfWaivers, "Invalid Number of Waivers", accordList)
        End If
    End If
End If
```

**4. Multi-State Location Validation:**
```vb
Dim quoteStates As List(Of QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState) = Quote.QuoteStates
If IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate(Quote.EffectiveDate) AndAlso quoteStates IsNot Nothing AndAlso quoteStates.Count > 1 Then
    Dim statesWithoutLoc As List(Of QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState) = Nothing
    Dim statesWithoutCls As List(Of QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState) = Nothing
    For Each qs As QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState In quoteStates
        If NumberOfLocationsOnState(qs) = 0 Then
            QuickQuote.CommonMethods.QuickQuoteHelperClass.AddQuickQuoteStateToList(qs, statesWithoutLoc)
        End If
        If StateQuoteHasClassification(qs) = False Then
            QuickQuote.CommonMethods.QuickQuoteHelperClass.AddQuickQuoteStateToList(qs, statesWithoutCls)
        End If
    Next
    If statesWithoutLoc IsNot Nothing AndAlso statesWithoutLoc.Count > 0 Then
        Me.ValidationHelper.AddError("You must have at least one location for each state on the quote (missing: " & QuickQuote.CommonMethods.QuickQuoteHelperClass.StringOfQuickQuoteStates(statesWithoutLoc, splitter:=", ") & ")")
    End If
    If statesWithoutCls IsNot Nothing AndAlso statesWithoutCls.Count > 0 Then
        Me.ValidationHelper.AddError("You have entered a multistate quote but have not entered a classification for each state.  Each state must have at least one classification.")
    End If
End If
```

**5. Single-State Location and Classification Validation:**
```vb
Else
    If Quote.Locations Is Nothing OrElse Quote.Locations.Count <= 0 OrElse Quote.Locations(0) Is Nothing Then
        Me.ValidationHelper.AddError("You must have at least one location and classification on the quote")
    Else
        If Quote.Locations(0).Classifications Is Nothing OrElse Quote.Locations(0).Classifications.Count <= 0 Then
            Me.ValidationHelper.AddError("At least one classification is required.")
        End If
    End If
End If
```

---

### File: ctl_WCP_Classification.ascx.vb

#### Method: ValidateControl
- **Purpose:** Validates classification fields (class code, payroll)
- **Called By:** Validation framework via parent ValidateChildControls()
- **Parameters:** valArgs As VRValidationArgs
- **Source:** ctl_WCP_Classification.ascx.vb (Lines 339-356)

**Validation Rules:**

```vb
Public Overrides Sub ValidateControl(valArgs As VRValidationArgs)
    Try
        MyBase.ValidateControl(valArgs)
        Dim accordList As List(Of VRAccordionTogglePair) = Me.MyAccordionList
        Me.ValidationHelper.GroupName = "Classification #" & ClassificationIndex + 1

        If txtClassCode.Text.Trim = String.Empty Then
            Me.ValidationHelper.AddError(txtClassCode, "Missing Class Code", accordList)
        End If

        If txtEmployeePayroll.Text.Trim = String.Empty Then
            Me.ValidationHelper.AddError(txtEmployeePayroll, "Missing Payroll", accordList)
        End If

        Me.ValidateChildControls(valArgs)

        Exit Sub
    Catch ex As Exception
        HandleError("ValidateControls", ex)
        Exit Sub
    End Try
End Sub
```

---

### File: ctl_WCP_NamedIndividual.ascx.vb

#### Method: ValidateControl
- **Purpose:** Validates Named Individual fields (name required, type required for InclusionOfSoleProprieters)
- **Called By:** Validation framework via parent ValidateChildControls()
- **Parameters:** valArgs As VRValidationArgs
- **Source:** ctl_WCP_NamedIndividual.ascx.vb (Lines 211-245)

**Validation Rules:**

```vb
Public Overrides Sub ValidateControl(valArgs As VRValidationArgs)
    Try
        MyBase.ValidateControl(valArgs)
        Dim accordList As List(Of VRAccordionTogglePair) = Me.MyAccordionList

        Select Case NIType
            Case NIType_Enum.InclusionOfSoleProprietersEtc
                Me.ValidationHelper.GroupName = "Inclusion of Sole Proprietors... - #" & NamedIndividualIndex + 1.ToString
                If ddlType.SelectedIndex < 0 Then
                    Me.ValidationHelper.AddError(ddlType, "Missing Type", accordList)
                End If
                Exit Select
            Case NIType_Enum.WaiverOfSubrogation
                Me.ValidationHelper.GroupName = "Waiver of Subrogation - #" & NamedIndividualIndex + 1.ToString
                Exit Select
            Case NIType_Enum.ExclusionOfAmishWorkers
                Me.ValidationHelper.GroupName = "Exclusion of Amish Workers - #" & NamedIndividualIndex + 1.ToString
                Exit Select
            Case NIType_Enum.ExclusionOfSoleOfficer
                Me.ValidationHelper.GroupName = "Exclusion of Sole Officer - #" & NamedIndividualIndex + 1.ToString
                Exit Select
            Case NIType_Enum.ExclusionOfSoleProprietor_IL
                Me.ValidationHelper.GroupName = "Exclusion of Sole Proprietors... IL - #" & NamedIndividualIndex + 1.ToString
                Exit Select
            Case NIType_Enum.RejectionOfCoverageEndorsement
                Me.ValidationHelper.GroupName = "Rejection Of Coverage Endorsement - #" & NamedIndividualIndex + 1.ToString
                Exit Select
        End Select

        If txtName.Text.Trim = "" Then
            Me.ValidationHelper.AddError(txtName, "Missing Name", accordList)
        End If

        Me.ValidateChildControls(valArgs)

        Exit Sub
    Catch ex As Exception
        HandleError("ValidateControls", ex)
        Exit Sub
    End Try
End Sub
```

---

### File: ctl_WorkflowMgr_Quote_WCP.ascx.vb

#### Method: ValidateControl
- **Purpose:** Validates policy-level requirements using IFM.VR.Validation.ObjectValidation.CommLines.LOB.WC.PolicyLevelValidations
- **Called By:** Validation framework during rate request
- **Parameters:** valArgs As VRValidationArgs
- **Source:** ctl_WorkflowMgr_Quote_WCP.ascx.vb (Lines 197-212)

```vb
Public Overrides Sub ValidateControl(valArgs As VRValidationArgs)
    Me.ctlIsuredList.ValidateControl(valArgs)
    Dim accordList As List(Of VRAccordionTogglePair) = Me.MyAccordionList
    Me.ValidationHelper.GroupName = "Policy Level"

    Dim valList = IFM.VR.Validation.ObjectValidation.CommLines.LOB.WC.PolicyLevelValidations.ValidatePolicyLevel(Me.Quote, valArgs.ValidationType)
    If valList.Any() Then
        For Each v In valList
            If v.IsWarning Then
                Me.ValidationHelper.AddWarning(v.Message)
            Else
                Me.ValidationHelper.AddError(v.Message)
            End If
        Next
    End If
End Sub
```

---

## Section 2.4: Progressive Disclosure Logic

### Pattern 1: ExpMod → ExpModEffDate

**Trigger:** txtExpMod.Text value changes  
**Location:** ctl_WCP_Coverages.ascx.vb

**Server-Side Logic (Lines 1236-1246):**
```vb
Private Sub txtExpMod_TextChanged(sender As Object, e As EventArgs) Handles txtExpMod.TextChanged
    If IsNumeric(txtExpMod.Text) Then
        Dim val As Decimal = CDec(txtExpMod.Text)
        If val = 1 Then
            bdpExpModEffDate.Enabled = False
            lblExpModEffDt.Text = "Experience Mod.Eff. Date"
        Else
            bdpExpModEffDate.Enabled = True
            lblExpModEffDt.Text = "*Experience Mod.Eff. Date"
        End If
    End If
End Sub
```

**Client-Side Logic (Line 89):**
```vb
txtExpMod.Attributes.Add("onkeyup", "Wcp.ExperienceModificationValueChanged('" & txtExpMod.ClientID & "','" & bdpExpModEffDate.ClientID & "');")
```

**Populate Logic (Lines 276-285):**
```vb
' Exp Mod Date is disabled when Exp Mod is 1, enabled otherwise
If IsNumeric(txtExpMod.Text) Then
    Dim val As Decimal = 0
    val = CDec(txtExpMod.Text)
    If val = 1 Then
        bdpExpModEffDate.Enabled = False
    Else
        bdpExpModEffDate.Enabled = True
    End If
End If
```

**Business Rule:** If ExpMod = 1 (no modification) → ExpModEffDate is disabled and not required. If ExpMod > 1 → ExpModEffDate is enabled and REQUIRED (validation enforces this).

---

### Pattern 2: WaiverOfSubro → NumberOfWaivers

**Trigger:** chkWaiverofSubro.Checked changes  
**Location:** ctl_WCP_Coverages.ascx.vb

**Server-Side Logic (Lines 600-607):**
```vb
Private Sub CheckWaiverOfSubro()
    If chkWaiverofSubro.Checked Then
        trNumberOfWaiversRow.Attributes.Add("style", "display:''")
    Else
        trNumberOfWaiversRow.Attributes.Add("style", "display:none")
    End If
End Sub
```

**Client-Side Logic (Line 67):**
```vb
chkWaiverofSubro.Attributes.Add("onchange", "Wcp.CoverageCheckboxChanged('WAIVERSUBRO', '" & chkWaiverofSubro.ClientID & "', '" & trNumberOfWaiversRow.ClientID & "', '', '', '','');")
```

**Called By:** Populate() method after loading endorsement checkbox states (Line 385)

**Business Rule:** If chkWaiverofSubro checked → show txtNumberOfWaivers field and REQUIRE numeric value > 0 (validation enforces this).

---

### Pattern 3: State-Specific Endorsement Visibility

**Trigger:** SubQuotesContainsState() checks during Populate()  
**Location:** ctl_WCP_Coverages.ascx.vb (Lines 303-473)

**IN/KY Visibility (Lines 408-423):**
```vb
If SubQuotesContainsState("IN") OrElse SubQuotesContainsState("KY") Then
    trExclusionOfExecutiveOfficer_row.Attributes.Add("style", "display:''")
    ' Set value from IN quote if exists, else KY quote
    Dim INQuote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState("IN")
    If INQuote IsNot Nothing Then
        chkExclusionOfExecutiveOfficer.Checked = INQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers
    Else
        Dim KYQuote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState("KY")
        If KYQuote IsNot Nothing Then
            chkExclusionOfExecutiveOfficer.Checked = KYQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers
        Else
            chkExclusionOfExecutiveOfficer.Checked = False
        End If
    End If
Else
    trExclusionOfExecutiveOfficer_row.Attributes.Add("style", "display:none")
End If
```

**IN Only Visibility (Lines 426-436):**
```vb
If SubQuotesContainsState("IN") Then
    trExclusionOfAmishWorkers_row.Attributes.Add("style", "display:''")
    Dim INQuote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState("IN")
    If INQuote IsNot Nothing Then
        chkExclusionOfAmishWorkers.Checked = INQuote.HasExclusionOfAmishWorkers
    Else
        chkExclusionOfAmishWorkers.Checked = False
    End If
Else
    trExclusionOfAmishWorkers_row.Attributes.Add("style", "display:none")
End If
```

**IL Only Visibility (Lines 440-450):**
```vb
If IsMultistateCapableEffectiveDate(Quote.EffectiveDate) AndAlso SubQuotesContainsState("IL") Then
    trExclusionOfSoleProprietorsEtc_IL_row.Attributes.Add("style", "display:''")
    Dim ILQuote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState("IL")
    If ILQuote IsNot Nothing Then
        chkExclusionOfSoleProprietorsEtc_IL.Checked = ILQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers_IL
    Else
        chkExclusionOfSoleProprietorsEtc_IL.Checked = False
    End If
Else
    trExclusionOfSoleProprietorsEtc_IL_row.Attributes.Add("style", "display:none")
End If
```

**KY Only Visibility (Lines 461-473):**
```vb
If (IsDate(Quote.EffectiveDate) AndAlso (CDate(Quote.EffectiveDate).Date >= CDate(IFM.VR.Common.Helpers.MultiState.General.KentuckyWCPEffectiveDate).Date) AndAlso SubQuotesContainsState("KY")) OrElse Quote.QuickQuoteState = QuickQuoteHelperClass.QuickQuoteState.Kentucky Then
    Dim KYQuote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState(QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteState.Kentucky)
    trRejectionOfCoverageEndorsementRow.Attributes.Add("style", "display:''")
    If KYQuote.HasKentuckyRejectionOfCoverageEndorsement Then
        chkRejectionOfCoverageEndorsement.Checked = True
    Else
        chkRejectionOfCoverageEndorsement.Checked = False
    End If
Else
    trRejectionOfCoverageEndorsementRow.Attributes.Add("style", "display:none")
    chkRejectionOfCoverageEndorsement.Checked = False
End If
```

**trInfo1 Row Visibility (Lines 453-459):**
```vb
trInfo1.Attributes.Add("style", "display:none")
If chkExclusionOfExecutiveOfficer.Checked = True OrElse IsMultistateCapableEffectiveDate(Quote.EffectiveDate) = False Then
    If IFM.VR.Common.Helpers.MultiState.General.SubQuotesContainsState(SubQuotes, "IN") Then
        trInfo1.Attributes.Add("style", "display:''")
    Else
        trInfo1.Attributes.Add("style", "display:none")
    End If
Else
    trInfo1.Attributes.Add("style", "display:none")
End If
```

**Business Rule:** Info row only shows when Indiana is on policy AND ExclusionOfExecutiveOfficer is checked (or pre-multistate effective date).

---

### Pattern 4: InclusionOfSoleProprietersEtc Type Field

**Trigger:** NIType property set to NIType_Enum.InclusionOfSoleProprietersEtc  
**Location:** ctl_WCP_NamedIndividual.ascx.vb

**Logic (Lines 78-101):**
```vb
Private Sub SetControlType()
    trTypeRow.Attributes.Add("style", "display:none")
    trInfoRow.Attributes.Add("style", "display:none")

    Select Case NIType
        Case NIType_Enum.InclusionOfSoleProprietersEtc
            trTypeRow.Attributes.Add("style", "display:''")
            trInfoRow.Attributes.Add("style", "display:''")
            Exit Select
        Case NIType_Enum.WaiverOfSubrogation
            Exit Select
        ' [All other cases hide Type and Info rows]
    End Select

    UpdateAccordHeader()
    Exit Sub
End Sub
```

**Business Rule:** Only InclusionOfSoleProprietersEtc Named Individuals require Type (Sole Proprietor, Partner, LLC Member, etc.) selection.

---

## Section 2.5: Cross-Module Interactions (Coverage→Application, Coverage→Rating)

### Interaction 1: Coverage → Rating Module (SaveAndRate)

**Trigger:** btnSaveAndRate.Click event  
**Source Module:** ctl_WCP_Coverages (Coverage module)  
**Target Module:** Rating module (Diamond Rating Engine integration)  
**Source:** ctl_WCP_Coverages.ascx.vb (Lines 1231-1234)

**Logic:**
```vb
Private Sub btnSaveAndRate_Click(sender As Object, e As EventArgs) Handles btnSaveAndRate.Click
    Session("valuationValue") = "False"
    Save_FireSaveEvent(False)
    Me.Fire_GenericBoardcastEvent(BroadCastEventType.RateRequested)
End Sub
```

**Data Passed:**
- Session("valuationValue") = "False" (suppresses valuation calculation)
- Entire Quote object persisted via Save_FireSaveEvent(False)
- BroadCastEventType.RateRequested event triggers rating workflow

**Purpose:** User clicks Save & Rate → Coverage data saved → Rating module invoked to calculate premium

**RateWasRequested Handler (Workflow Manager):**
**Source:** ctl_WorkflowMgr_Quote_WCP.ascx.vb (Lines 214-283)

```vb
Protected Overrides Sub RateWasRequested()
    ControlsToValidate_Custom.Add(Me)
    Dim valArgs As New VRValidationArgs(IFM.VR.Validation.ObjectValidation.ValidationItem.ValidationType.quoteRate)
    Me.Save_FireSaveEvent(True)
    If Me.ValidationSummmary.HasErrors() = False Then
        Dim saveErr As String = Nothing
        Dim loadErr As String = Nothing

        Dim ratedQuote As QuickQuote.CommonObjects.QuickQuoteObject = Nothing
        If String.IsNullOrWhiteSpace(Me.ReadOnlyPolicyIdAndImageNum) = False Then
            'no rate
        ElseIf String.IsNullOrWhiteSpace(Me.EndorsementPolicyIdAndImageNum) = False Then
            Dim successfulEndorsementRate As Boolean = Common.QuoteSave.QuoteSaveHelpers.SuccessfullySavedAndRatedEndorsementQuoteFromContext(Me.EndorsementPolicyId, Me.EndorsementPolicyImageNum, qqEndorsementResults:=ratedQuote, errorMessage:=saveErr)
        Else
            ratedQuote = Common.QuoteSave.QuoteSaveHelpers.SaveAndRate(Me.QuoteId, saveErr, loadErr)
        End If

        ' Check for quote stop or kill
        If Me.Quote IsNot Nothing AndAlso (Me.Quote.QuoteStatus = QuickQuote.CommonMethods.QuickQuoteXML.QuickQuoteStatusType.QuoteKilled OrElse Me.Quote.QuoteStatus = QuickQuote.CommonMethods.QuickQuoteXML.QuickQuoteStatusType.AppKilled) Then
            IFM.VR.Common.Helpers.QuickQuoteObjectHelper.CheckQuoteForKillorStopEvent(Me.Quote, Me.Page, Response, Session)
        End If

        ' Force quote reload
        If String.IsNullOrWhiteSpace(Me.ReadOnlyPolicyIdAndImageNum) = False Then
            Common.QuoteSave.QuoteSaveHelpers.ForceReadOnlyImageReloadByPolicyIdAndImageNum(Me.ReadOnlyPolicyId, Me.ReadOnlyPolicyImageNum)
        ElseIf String.IsNullOrWhiteSpace(Me.EndorsementPolicyIdAndImageNum) = False Then
            Common.QuoteSave.QuoteSaveHelpers.ForceEndorsementReloadByPolicyIdAndImageNum(Me.EndorsementPolicyId, Me.EndorsementPolicyImageNum)
        Else
            IFM.VR.Common.QuoteSave.QuoteSaveHelpers.ForceQuoteReloadById(Me.QuoteId)
        End If

        ' Set rated quote cache
        If ratedQuote IsNot Nothing Then
            DirectCast(Me.Page.Master, VelociRater).GetRatedQuotefromCache(False, ratedQuote)
        Else
            DirectCast(Me.Page.Master, VelociRater).GetRatedQuotefromCache(True)
        End If

        ' Handle rating errors/success
        If String.IsNullOrWhiteSpace(saveErr) = False Or String.IsNullOrWhiteSpace(loadErr) = False Then
            If String.IsNullOrWhiteSpace(saveErr) = False Then
                Me.ValidationHelper.AddError(saveErr)
            End If
            If String.IsNullOrWhiteSpace(loadErr) = False Then
                Me.ValidationHelper.AddError(loadErr)
            End If
        Else
            If ratedQuote IsNot Nothing Then
                WebHelper_Personal.GatherRatingErrorsAndWarnings(ratedQuote, Me.ValidationHelper)
                If ratedQuote.Success Then
                    If ratedQuote.QuoteStatus = QuickQuote.CommonMethods.QuickQuoteXML.QuickQuoteStatusType.QuoteStopped OrElse ratedQuote.QuoteStatus = QuickQuote.CommonMethods.QuickQuoteXML.QuickQuoteStatusType.AppStopped Then
                        'stay where you are - don't show summary
                    Else
                        SetCurrentWorkFlow(IFM.VR.Common.Workflow.Workflow.WorkflowSection.summary, "")
                        ctlTreeView.RefreshRatedQuote()
                    End If
                Else
                    'stay where you are - probably coverages
                End If
            End If
        End If
    End If
End Sub
```

---

### Interaction 2: Inclusion of Sole Proprietors → Application Named Individuals

**Trigger:** chkInclusionOfSoleProp.Checked = True in Coverage module  
**Source Module:** ctl_WCP_Coverages (Coverage module)  
**Target Module:** ctl_WCP_NamedIndividual (Application module)  
**Data Location:** GoverningStateQuote.InclusionOfSoleProprietorRecords

**Save Logic (Coverage Side):**
**Source:** ctl_WCP_Coverages.ascx.vb (Lines 664-665)

```vb
Dim govStateQuote As QuickQuote.CommonObjects.QuickQuoteObject = Me.GoverningStateQuote
If govStateQuote IsNot Nothing Then
    govStateQuote.HasInclusionOfSoleProprietorsPartnersOfficersAndOthers = chkInclusionOfSoleProp.Checked
    ' [Additional logic...]
End If
```

**Application Page Data Entry:**
**Source:** ctl_WCP_NamedIndividual.ascx.vb (Lines 28-36, 182-193, 277-291)

```vb
' Property to retrieve Named Individual record
Case NIType_Enum.InclusionOfSoleProprietersEtc
    If GoverningStateQuote() IsNot Nothing AndAlso GoverningStateQuote.InclusionOfSoleProprietorRecords IsNot Nothing AndAlso GoverningStateQuote.InclusionOfSoleProprietorRecords.HasItemAtIndex(NamedIndividualIndex) Then
        Return GoverningStateQuote.InclusionOfSoleProprietorRecords(NamedIndividualIndex)
    Else
        Return Nothing
    End If
```

```vb
' Save logic (Application side)
Case NIType_Enum.InclusionOfSoleProprietersEtc
    Dim NI As QuickQuote.CommonObjects.QuickQuoteInclusionOfSoleProprietorRecord = MyNamedIndividual
    NI.Name.CommercialName1 = txtName.Text
    NI.PositionTitleTypeId = ddlType.SelectedValue
    NI.Name.TypeId = "2"
    Exit Select
```

```vb
' Add new Named Individual (lnkNew.Click)
Case NIType_Enum.InclusionOfSoleProprietersEtc
    Dim govStateQuote As QuickQuote.CommonObjects.QuickQuoteObject = Me.GoverningStateQuote
    If govStateQuote IsNot Nothing Then
        If govStateQuote.InclusionOfSoleProprietorRecords Is Nothing Then govStateQuote.InclusionOfSoleProprietorRecords = New List(Of QuickQuote.CommonObjects.QuickQuoteInclusionOfSoleProprietorRecord)
        govStateQuote.InclusionOfSoleProprietorRecords.AddNew()
        Save_FireSaveEvent(False)
        Populate_FirePopulateEvent()
        Save_FireSaveEvent(False)
        RaiseEvent ChangeNIActiveAccordion(NIType_Enum.InclusionOfSoleProprietersEtc, NamedIndividualIndex)
    End If
    Exit Select
```

**Required Application Fields:**
- **Name:** txtName (required - validation at line 238)
- **Type:** ddlType (Sole Proprietor, Partner, LLC Member, etc. - required - validation at line 229)

**Purpose:** When user checks "Inclusion of Sole Proprietors" endorsement in Coverage module, Application page Named Individuals section must be populated with names and types of individuals to be included.

---

### Interaction 3: Waiver of Subrogation → Application Named Individuals

**Trigger:** chkWaiverofSubro.Checked = True AND txtNumberOfWaivers.Text > 0 in Coverage module  
**Source Module:** ctl_WCP_Coverages (Coverage module)  
**Target Module:** ctl_WCP_NamedIndividual (Application module)  
**Data Location:** GoverningStateQuote.WaiverOfSubrogationRecords

**Save Logic (Coverage Side):**
**Source:** ctl_WCP_Coverages.ascx.vb (Lines 673-686)

```vb
If chkWaiverofSubro.Checked Then
    govStateQuote.HasWaiverOfSubrogation = True
    If IsNumeric(txtNumberOfWaivers.Text) Then
        govStateQuote.WaiverOfSubrogationNumberOfWaivers = txtNumberOfWaivers.Text
    Else
        govStateQuote.WaiverOfSubrogationNumberOfWaivers = 0
    End If
    govStateQuote.WaiverOfSubrogationPremiumId = "3"  ' $50
Else
    govStateQuote.HasWaiverOfSubrogation = False
    govStateQuote.WaiverOfSubrogationNumberOfWaivers = 0
    govStateQuote.WaiverOfSubrogationPremiumId = ""
End If
```

**Application Page Data Entry:**
**Source:** ctl_WCP_NamedIndividual.ascx.vb (Lines 37-43, 194-198, 299-312)

```vb
' Property to retrieve Named Individual record
Case NIType_Enum.WaiverOfSubrogation
    If GoverningStateQuote() IsNot Nothing AndAlso GoverningStateQuote.WaiverOfSubrogationRecords IsNot Nothing AndAlso GoverningStateQuote.WaiverOfSubrogationRecords.HasItemAtIndex(NamedIndividualIndex) Then
        Return GoverningStateQuote.WaiverOfSubrogationRecords(NamedIndividualIndex)
    Else
        Return Nothing
    End If
```

```vb
' Save logic (Application side)
Case NIType_Enum.WaiverOfSubrogation
    Dim NI As QuickQuote.CommonObjects.QuickQuoteWaiverOfSubrogationRecord = MyNamedIndividual
    NI.Name.CommercialName1 = txtName.Text
    NI.Name.TypeId = "2"
    Exit Select
```

```vb
' Add new Named Individual (lnkNew.Click)
Case NIType_Enum.WaiverOfSubrogation
    Dim govStateQuote As QuickQuote.CommonObjects.QuickQuoteObject = Me.GoverningStateQuote
    If govStateQuote IsNot Nothing Then
        If govStateQuote.WaiverOfSubrogationRecords Is Nothing Then govStateQuote.WaiverOfSubrogationRecords = New List(Of QuickQuote.CommonObjects.QuickQuoteWaiverOfSubrogationRecord)
        govStateQuote.WaiverOfSubrogationRecords.AddNew()
        Save_FireSaveEvent(False)
        Populate_FirePopulateEvent()
        Save_FireSaveEvent(False)
        RaiseEvent ChangeNIActiveAccordion(NIType_Enum.WaiverOfSubrogation, NamedIndividualIndex)
    End If
    Exit Select
```

**Required Application Fields:**
- **Name:** txtName (name of entity for whom subrogation is waived - required - validation at line 238)

**Purpose:** When user checks "Waiver of Subrogation" endorsement and specifies number of waivers in Coverage module, Application page Named Individuals section must be populated with names of entities for whom subrogation rights are waived.

---

### Interaction 4: Exclusion of Amish Workers (IN) → Application Named Individuals

**Trigger:** chkExclusionOfAmishWorkers.Checked = True in Coverage module (IN only)  
**Source Module:** ctl_WCP_Coverages (Coverage module)  
**Target Module:** ctl_WCP_NamedIndividual (Application module)  
**Data Location:** INQuote.ExclusionOfAmishWorkerRecords

**Save Logic (Coverage Side):**
**Source:** ctl_WCP_Coverages.ascx.vb (Lines 706-711)

```vb
If SubQuotesContainsState("IN") Then
    Dim INQuote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState("IN")
    If INQuote IsNot Nothing Then
        INQuote.HasExclusionOfAmishWorkers = chkExclusionOfAmishWorkers.Checked
    End If
End If
```

**Application Page Data Entry:**
**Source:** ctl_WCP_NamedIndividual.ascx.vb (Lines 44-52, 199-204, 314-327)

```vb
' Property to retrieve Named Individual record
Case NIType_Enum.ExclusionOfAmishWorkers
    Dim INquote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState(QuickQuoteState.Indiana)
    If INquote IsNot Nothing AndAlso INquote.ExclusionOfAmishWorkerRecords IsNot Nothing AndAlso INquote.ExclusionOfAmishWorkerRecords.HasItemAtIndex(NamedIndividualIndex) Then
        Return INquote.ExclusionOfAmishWorkerRecords(NamedIndividualIndex)
    Else
        Return Nothing
    End If
```

```vb
' Save logic (Application side)
Case NIType_Enum.ExclusionOfAmishWorkers
    Dim NI As QuickQuote.CommonObjects.QuickQuoteExclusionOfAmishWorkerRecord = MyNamedIndividual
    NI.Name.CommercialName1 = txtName.Text
    NI.Name.TypeId = "2"
    Exit Select
```

```vb
' Add new Named Individual (lnkNew.Click)
Case NIType_Enum.ExclusionOfAmishWorkers
    Dim INquote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState(QuickQuoteState.Indiana)
    If INquote IsNot Nothing Then
        If INquote.ExclusionOfAmishWorkerRecords Is Nothing Then INquote.ExclusionOfAmishWorkerRecords = New List(Of QuickQuote.CommonObjects.QuickQuoteExclusionOfAmishWorkerRecord)
        INquote.ExclusionOfAmishWorkerRecords.AddNew()
        Save_FireSaveEvent(False)
        Populate_FirePopulateEvent()
        Save_FireSaveEvent(False)
        RaiseEvent ChangeNIActiveAccordion(NIType_Enum.ExclusionOfAmishWorkers, NamedIndividualIndex)
    End If
    Exit Select
```

**Required Application Fields:**
- **Name:** txtName (name of Amish worker to exclude - required - validation at line 238)

**Purpose:** When user checks "Exclusion of Amish Workers" endorsement (IN only) in Coverage module, Application page Named Individuals section must be populated with names of Amish workers to be excluded from coverage.

---

### Interaction 5: Exclusion of Executive Officer (IN/KY) → Application Named Individuals

**Trigger:** chkExclusionOfExecutiveOfficer.Checked = True in Coverage module (IN/KY)  
**Source Module:** ctl_WCP_Coverages (Coverage module)  
**Target Module:** ctl_WCP_NamedIndividual (Application module)  
**Data Location:** INQuote.ExclusionOfSoleProprietorRecords OR KYQuote.ExclusionOfSoleProprietorRecords

**Save Logic (Coverage Side):**
**Source:** ctl_WCP_Coverages.ascx.vb (Lines 691-704)

```vb
If chkExclusionOfExecutiveOfficer.Checked = True Then
    Dim INQuote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState("IN")
    Dim KYQuote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState("KY")
    Dim QuoteHasIN As Boolean = QuickQuoteHelperClass.QuickQuoteState.Indiana AndAlso QuickQuote.CommonMethods.QuickQuoteHelperClass.QuoteHasState(Quote, QuickQuoteHelperClass.QuickQuoteState.Indiana)
    Dim QuoteHasKY As Boolean = QuickQuoteHelperClass.QuickQuoteState.Indiana AndAlso QuickQuote.CommonMethods.QuickQuoteHelperClass.QuoteHasState(Quote, QuickQuoteHelperClass.QuickQuoteState.Kentucky)

    If stateWithExclusionOfSoleProprietorsPartnersOfficersAndOthers = QuickQuoteHelperClass.QuickQuoteState.Indiana AndAlso QuoteHasIN Then
        INQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers = True
    ElseIf stateWithExclusionOfSoleProprietorsPartnersOfficersAndOthers = QuickQuoteHelperClass.QuickQuoteState.Kentucky AndAlso QuoteHasKY = True Then
        KYQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers = True
    ElseIf QuoteHasIN = True Then
        INQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers = True
    ElseIf QuoteHasKY = True Then
        KYQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers = True
    End If
End If
```

**Application Page Data Entry:**
**Source:** ctl_WCP_NamedIndividual.ascx.vb (Lines 53-67, 205-209, 329-342)

```vb
' Property to retrieve Named Individual record
Case NIType_Enum.ExclusionOfSoleOfficer
    Dim INquote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState(QuickQuoteState.Indiana)
    If INquote IsNot Nothing AndAlso INquote.ExclusionOfSoleProprietorRecords IsNot Nothing AndAlso INquote.ExclusionOfSoleProprietorRecords.HasItemAtIndex(NamedIndividualIndex) Then
        Return INquote.ExclusionOfSoleProprietorRecords(NamedIndividualIndex)
    Else
        Dim KYQuote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState(QuickQuoteState.Kentucky)
        If KYQuote IsNot Nothing Then
            Return KYQuote.ExclusionOfSoleProprietorRecords(NamedIndividualIndex)
        End If
        Return Nothing
    End If
```

```vb
' Save logic (Application side)
Case NIType_Enum.ExclusionOfSoleOfficer
    Dim NI As QuickQuote.CommonObjects.QuickQuoteExclusionOfSoleProprietorRecord = MyNamedIndividual
    NI.Name.CommercialName1 = txtName.Text
    NI.Name.TypeId = "2"
    Exit Select
```

```vb
' Add new Named Individual (lnkNew.Click)
Case NIType_Enum.ExclusionOfSoleOfficer
    Dim INquote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState(QuickQuoteState.Indiana)
    If INquote IsNot Nothing Then
        If INquote.ExclusionOfSoleProprietorRecords Is Nothing Then INquote.ExclusionOfSoleProprietorRecords = New List(Of QuickQuote.CommonObjects.QuickQuoteExclusionOfSoleProprietorRecord)
        INquote.ExclusionOfSoleProprietorRecords.AddNew()
        Save_FireSaveEvent(False)
        Populate_FirePopulateEvent()
        Save_FireSaveEvent(False)
        RaiseEvent ChangeNIActiveAccordion(NIType_Enum.ExclusionOfSoleOfficer, NamedIndividualIndex)
    End If
    Exit Select
```

**Required Application Fields:**
- **Name:** txtName (name of executive officer to exclude - required - validation at line 238)

**Purpose:** When user checks "Exclusion of Executive Officer" endorsement (IN/KY) in Coverage module, Application page Named Individuals section must be populated with names of executive officers to be excluded from coverage.

---

### Interaction 6: Exclusion of Sole Proprietors (IL) → Application Named Individuals

**Trigger:** chkExclusionOfSoleProprietorsEtc_IL.Checked = True in Coverage module (IL only, multistate effective date)  
**Source Module:** ctl_WCP_Coverages (Coverage module)  
**Target Module:** ctl_WCP_NamedIndividual (Application module)  
**Data Location:** ILQuote.ExclusionOfSoleProprietorRecords_IL

**Save Logic (Coverage Side):**
**Source:** ctl_WCP_Coverages.ascx.vb (Lines 714-719)

```vb
If IsMultistateCapableEffectiveDate(Quote.EffectiveDate) AndAlso SubQuotesContainsState("IL") Then
    Dim ILQuote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState("IL")
    If ILQuote IsNot Nothing Then
        ILQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers_IL = chkExclusionOfSoleProprietorsEtc_IL.Checked
    End If
End If
```

**Application Page Data Entry:**
**Source:** ctl_WCP_NamedIndividual.ascx.vb (Lines 68-75, 210-214, 344-357)

```vb
' Property to retrieve Named Individual record
Case NIType_Enum.ExclusionOfSoleProprietor_IL
    Dim ILquote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState(QuickQuoteState.Illinois)
    If ILquote IsNot Nothing AndAlso ILquote.ExclusionOfSoleProprietorRecords_IL IsNot Nothing AndAlso ILquote.ExclusionOfSoleProprietorRecords_IL.HasItemAtIndex(NamedIndividualIndex) Then
        Return ILquote.ExclusionOfSoleProprietorRecords_IL(NamedIndividualIndex)
    Else
        Return Nothing
    End If
```

```vb
' Save logic (Application side)
Case NIType_Enum.ExclusionOfSoleProprietor_IL
    Dim NI As QuickQuote.CommonObjects.QuickQuoteExclusionOfSoleProprietorRecord_IL = MyNamedIndividual
    NI.Name.CommercialName1 = txtName.Text
    NI.Name.TypeId = "2"
    Exit Select
```

```vb
' Add new Named Individual (lnkNew.Click)
Case NIType_Enum.ExclusionOfSoleProprietor_IL
    Dim ILquote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState(QuickQuoteState.Illinois)
    If ILquote IsNot Nothing Then
        If ILquote.ExclusionOfSoleProprietorRecords_IL Is Nothing Then ILquote.ExclusionOfSoleProprietorRecords_IL = New List(Of QuickQuote.CommonObjects.QuickQuoteExclusionOfSoleProprietorRecord_IL)
        ILquote.ExclusionOfSoleProprietorRecords_IL.AddNew()
        Save_FireSaveEvent(False)
        Populate_FirePopulateEvent()
        Save_FireSaveEvent(False)
        RaiseEvent ChangeNIActiveAccordion(NIType_Enum.ExclusionOfSoleProprietor_IL, NamedIndividualIndex)
    End If
    Exit Select
```

**Required Application Fields:**
- **Name:** txtName (name of sole proprietor to exclude - required - validation at line 238)

**Purpose:** When user checks "Exclusion of Sole Proprietors" endorsement (IL only, multistate effective date) in Coverage module, Application page Named Individuals section must be populated with names of sole proprietors to be excluded from coverage.

---

### Interaction 7: Rejection of Coverage Endorsement (KY) → Application Named Individuals

**Trigger:** chkRejectionOfCoverageEndorsement.Checked = True in Coverage module (KY only, effective date >= KentuckyWCPEffectiveDate OR KY Gov State)  
**Source Module:** ctl_WCP_Coverages (Coverage module)  
**Target Module:** ctl_WCP_NamedIndividual (Application module)  
**Data Location:** KYQuote.KentuckyRejectionOfCoverageEndorsementRecords

**Save Logic (Coverage Side):**
**Source:** ctl_WCP_Coverages.ascx.vb (Lines 722-727)

```vb
If (CDate(Quote.EffectiveDate).Date >= CDate(IFM.VR.Common.Helpers.MultiState.General.KentuckyWCPEffectiveDate).Date AndAlso SubQuotesContainsState("KY")) OrElse Quote.QuickQuoteState = QuickQuoteHelperClass.QuickQuoteState.Kentucky Then
    Dim KYQuote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState("KY")
    If KYQuote IsNot Nothing Then
        KYQuote.HasKentuckyRejectionOfCoverageEndorsement = chkRejectionOfCoverageEndorsement.Checked
    End If
End If
```

**Application Page Data Entry:**
**Source:** ctl_WCP_NamedIndividual.ascx.vb (Lines 76-83, 215-220, 359-372)

```vb
' Property to retrieve Named Individual record
Case NIType_Enum.RejectionOfCoverageEndorsement
    Dim KYQuote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState(QuickQuoteState.Kentucky)
    If KYQuote IsNot Nothing AndAlso KYQuote.KentuckyRejectionOfCoverageEndorsementRecords IsNot Nothing AndAlso KYQuote.KentuckyRejectionOfCoverageEndorsementRecords.HasItemAtIndex(NamedIndividualIndex) Then
        Return KYQuote.KentuckyRejectionOfCoverageEndorsementRecords(NamedIndividualIndex)
    Else
        Return Nothing
    End If
```

```vb
' Save logic (Application side)
Case NIType_Enum.RejectionOfCoverageEndorsement
    Dim NI As QuickQuote.CommonObjects.QuickQuoteKentuckyRejectionOfCoverageEndorsement = MyNamedIndividual
    NI.Name.CommercialName1 = txtName.Text
    NI.Name.TypeId = "2"
    Exit Select
```

```vb
' Add new Named Individual (lnkNew.Click)
Case NIType_Enum.RejectionOfCoverageEndorsement
    Dim KYquote As QuickQuote.CommonObjects.QuickQuoteObject = SubQuoteForState(QuickQuoteState.Kentucky)
    If KYquote IsNot Nothing Then
        If KYquote.KentuckyRejectionOfCoverageEndorsementRecords Is Nothing Then KYquote.KentuckyRejectionOfCoverageEndorsementRecords = New List(Of QuickQuote.CommonObjects.QuickQuoteKentuckyRejectionOfCoverageEndorsement)
        KYquote.KentuckyRejectionOfCoverageEndorsementRecords.AddNew()
        Save_FireSaveEvent(False)
        Populate_FirePopulateEvent()
        Save_FireSaveEvent(False)
        RaiseEvent ChangeNIActiveAccordion(NIType_Enum.RejectionOfCoverageEndorsement, NamedIndividualIndex)
    End If
    Exit Select
```

**Required Application Fields:**
- **Name:** txtName (name of individual rejecting coverage - required - validation at line 238)

**Purpose:** When user checks "Rejection of Coverage Endorsement" endorsement (KY only) in Coverage module, Application page Named Individuals section must be populated with names of individuals rejecting coverage.

---

## Notes for Validation Rules Specialist (Victor)

**Victor:** The following server-side validation methods are closely related to your business validation rules extraction:

1. **ValidateControl (ctl_WCP_Coverages.ascx.vb, Lines 609-761):** 
   - Employers Liability required
   - ExpMod required, must be > 0
   - ExpMod Eff Date required if ExpMod > 1
   - NumberOfWaivers required if WaiverOfSubro checked, must be numeric > 0
   - Multi-state location/classification validation (at least one per state)
   - Single-state location/classification validation

2. **ValidateControl (ctl_WCP_Classification.ascx.vb, Lines 339-356):**
   - Class Code required
   - Payroll required

3. **ValidateControl (ctl_WCP_NamedIndividual.ascx.vb, Lines 211-245):**
   - Name required for all Named Individual types
   - Type required for InclusionOfSoleProprietersEtc

4. **ValidateControl (ctl_WorkflowMgr_Quote_WCP.ascx.vb, Lines 197-212):**
   - Calls IFM.VR.Validation.ObjectValidation.CommLines.LOB.WC.PolicyLevelValidations.ValidatePolicyLevel
   - This external validator may contain additional business rules you should document

**Recommendation:** Analyze IFM.VR.Validation.ObjectValidation.CommLines.LOB.WC.PolicyLevelValidations class for comprehensive policy-level business rules.

---

## Notes for Alert/Message Specialist (Mary)

**Mary:** The following alert/message triggers discovered during code-behind extraction should be exhaustively tested in your Alert/Message findings:

1. **ResetEmpLiabilityCheck Alert (ctl_WCP_Coverages.ascx.vb, Line 103):**
   - **Trigger:** Employers Liability = 100/500/100 AND requires policy holder restart
   - **Alert Text:** "The Employers Liability limit defaulted to 500/500/500, which is the minimum limit required to quote an umbrella."
   - **Alert Type:** JavaScript alert (VRScript.AddScriptLine)
   - **Business Context:** Umbrella policy requirement forces minimum Employers Liability limit

2. **Validation Error Messages (Multiple locations):**
   - **ValidationHelper.AddError calls throughout ValidateControl methods**
   - **Examples:**
     - "Missing Employers Liability"
     - "Missing Experience Modification"
     - "Invalid Experience Modification"
     - "Missing Experience Mod. Eff. Date"
     - "Missing Number of Waivers"
     - "Invalid Number of Waivers"
     - "Missing Class Code"
     - "Missing Payroll"
     - "Missing Name"
     - "Missing Type"
     - "You must have at least one location for each state on the quote (missing: [states])"
     - "You have entered a multistate quote but have not entered a classification for each state. Each state must have at least one classification."
     - "At least one classification is required."
   - **Alert Type:** Validation summary display (red error messages)

3. **Rating Error/Warning Messages (ctl_WorkflowMgr_Quote_WCP.ascx.vb, Line 267):**
   - **Trigger:** Rating service returns errors or warnings
   - **Method:** WebHelper_Personal.GatherRatingErrorsAndWarnings(ratedQuote, Me.ValidationHelper)
   - **Note:** Rating errors come from external Diamond Rating Engine - you may need to document common rating failure messages

---

## Code-Behind Patterns Observed

**For Lessons Learned Metadata:**

1. **Multi-State vs Single-State Pattern:**
   - Pervasive throughout WCP code-behind
   - Check: `IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate(Quote.EffectiveDate)`
   - Multi-state: Classifications stored at Location 0 per state quote (locsForState(0).Classifications)
   - Single-state: Classifications stored at Quote.Locations(0).Classifications
   - Recommendation: Future LOBs with multi-state support should use same pattern

2. **State-Specific Endorsement Storage Pattern:**
   - Governing State endorsements: Stored on GoverningStateQuote (InclusionOfSoleProp, WaiverOfSubro)
   - State-specific endorsements: Stored on respective state quote (IN: ExclusionOfAmishWorkers, IL: ExclusionOfSoleProprietor_IL, KY: RejectionOfCoverage)
   - Mixed endorsements (IN/KY): Logic determines which state quote to use based on availability

3. **Progressive Disclosure JavaScript + Server-Side Pattern:**
   - JavaScript bindings: AddScriptWhenRendered() method attaches client-side event handlers
   - Server-side enforcement: Populate() method applies same logic on page load
   - Validation enforcement: ValidateControl() enforces business rules
   - Example: ExpMod → ExpModEffDate (JavaScript: onkeyup, Server: txtExpMod_TextChanged, Validation: ExpMod > 1 requires ExpModEffDate)

4. **Event Raising Pattern for Parent-Child Communication:**
   - Child controls raise events: `RaiseEvent AddClassificationRequested`, `RaiseEvent DeleteClassificationRequested`, `RaiseEvent RequestClassificationPopulate`
   - Parent control attaches handlers: `AddHandler ClassControl.AddClassificationRequested, AddressOf AddNewClassification`
   - AttachControlEvents() method: Called in Page_Load to wire up dynamically created child controls

5. **Accordion Header Update Pattern:**
   - UpdateAccordHeader() method: Updates accordion label with dynamic content (classification description, named individual type)
   - Called after: Populate(), SetControlType(), HandleClassCodeLookup()
   - Pattern: "Class Code # [index] [description with state abbreviation]"

6. **Classification Index Dual Tracking Pattern:**
   - ClassificationIndex: Position in repeater (0-based sequential across all states)
   - StateQuoteClassificationIndex: Position within state quote classifications (0-based per state)
   - Critical for: Delete operations, validation, first classification business rules (can't delete index 0 per state)

7. **Endorsement → Application Data Flow Pattern:**
   - Coverage module: Checkbox checked → sets Has[Endorsement] flag on state quote
   - Application module: NIType_Enum determines which Named Individual record collection to use
   - MyNamedIndividual property: Resolves correct record based on NIType and NamedIndividualIndex
   - Repeater pattern: Application page displays multiple Named Individuals per endorsement type

---

**END OF CODE-BEHIND FINDINGS**
