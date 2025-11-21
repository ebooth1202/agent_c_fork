# WCP Application Page - Code-Behind Extraction Findings

**Extraction Date:** 2025-01-XX  
**LOB:** Workers Compensation (WCP) Application Page  
**Specialist:** Cody (Code-Behind Specialist)  
**Files Analyzed:** 6 code-behind files  
**Event Handlers Documented:** 25+ handlers  
**Methods Analyzed:** 40+ methods  

**Dependencies:**
- Read Utah's UI findings: `//ifi/lob_analysis/wcp_application/extraction/ui_findings.md` (150+ fields)
- Read Dana's data findings: `//ifi/lob_analysis/wcp_application/extraction/data_access_findings.md` (75+ storage patterns)
- Control IDs and UI context derived from Utah's UI analysis

---

## Page Architecture Event Handlers

### Event: Page_Load (VR3WCPApp.aspx.vb)
- Handler: Page_Load
- Trigger: Application page loads
- Logic: Sets workflow mode to Application, handles ReadOnly/Endorsement modes
- Source: VR3WCPApp.aspx.vb (Lines 5-13)

**VB.NET Code:**
```vb
Protected Sub Page_Load(ByVal sender As Object, ByVal e As System.EventArgs) Handles Me.Load
    Me.Title = "Application"
    If String.IsNullOrWhiteSpace(Me.ReadOnlyPolicyIdAndImageNum) = False Then
        VR.Common.Workflow.Workflow.SetAppOrQuote(Common.Workflow.Workflow.WorkflowAppOrQuote.App, Me.ReadOnlyPolicyIdAndImageNum)
    ElseIf String.IsNullOrWhiteSpace(Me.EndorsementPolicyIdAndImageNum) = False Then
        VR.Common.Workflow.Workflow.SetAppOrQuote(Common.Workflow.Workflow.WorkflowAppOrQuote.App, Me.EndorsementPolicyIdAndImageNum)
    Else
        VR.Common.Workflow.Workflow.SetAppOrQuote(Common.Workflow.Workflow.WorkflowAppOrQuote.App, Me.QuoteId)
    End If
End Sub
```

---

## Workflow Navigation Event Handlers

### Event: ctlTreeView.ShowApplication
- Handler: ctlTreeView_ShowApplication
- Trigger: User clicks Application nav link
- Logic: Validates UW questions answered (6 kill questions + additional questions), navigates to Main App section
- Helper Methods: SetCurrentWorkFlow(WorkflowSection.app, "")
- Validation: Checks Quote.PolicyUnderwritings collection for unanswered questions
- Source: ctl_WorkflowMgr_App_WCP.ascx.vb (Lines 276-305)

**VB.NET Code:**
```vb
Private Sub ctlTreeView_ShowApplication(sender As Object, e As EventArgs) Handles ctlTreeView.ShowApplication
    If Me.Quote IsNot Nothing Then
        Dim Unanswered As Boolean = False
        If Me.Quote.PolicyUnderwritings IsNot Nothing Then
            For Each q In Me.Quote.PolicyUnderwritings
                If q.PolicyUnderwritingAnswer.Trim = "" Then
                    Unanswered = True
                    Exit For
                End If
            Next
            If Unanswered Then
                Me.ValidationHelper.AddError("You must complete the Underwriting Questions before proceeding.")
            Else
                Select Case Quote.LobType
                    Case QuickQuote.CommonObjects.QuickQuoteObject.QuickQuoteLobType.WorkersCompensation
                        If Quote.PolicyUnderwritings IsNot Nothing AndAlso Quote.PolicyUnderwritings.Count > 6 Then
                            SetCurrentWorkFlow(IFM.VR.Common.Workflow.Workflow.WorkflowSection.app, "")
                        Else
                            Me.ValidationHelper.AddError("You must complete the Underwriting Question before proceeding.")
                        End If
                End Select
            End If
        End If
    End If
End Sub
```

---

### Event: ctlTreeView.ShowApplicationSummary
- Handler: ctlTreeView_ShowApplicationSummary
- Trigger: User clicks Summary nav link
- Logic: Navigates to rated quote summary
- Helper Methods: SetCurrentWorkFlow(WorkflowSection.summary, "")
- Source: ctl_WorkflowMgr_App_WCP.ascx.vb (Lines 307-309)

---

### Event: ctlTreeView.ShowUnderwritingQuestions
- Handler: ctlTreeView_ShowUnderwritingQuestions
- Trigger: User clicks UW Questions nav link
- Logic: Navigates to UW Questions section
- Helper Methods: SetCurrentWorkFlow(WorkflowSection.uwQuestions, "")
- Source: ctl_WorkflowMgr_App_WCP.ascx.vb (Lines 311-313)

---

### Event: ctlTreeView.ShowFileUpload
- Handler: ctlTreeView_ShowFileUpload
- Trigger: User clicks File Upload nav link
- Logic: Navigates to file upload section
- Helper Methods: SetCurrentWorkFlow(WorkflowSection.fileUpload, "")
- Source: ctl_WorkflowMgr_App_WCP.ascx.vb (Lines 319-321)

---

### Event: ctlTreeView.ShowIRPM
- Handler: ctlTreeView_ShowIRPM
- Trigger: User clicks IRPM nav link
- Logic: Navigates to IRPM credits/debits section
- Helper Methods: SetCurrentWorkFlow(WorkflowSection.farmIRPM, "")
- Source: ctl_WorkflowMgr_App_WCP.ascx.vb (Lines 315-317)

---

## Rating Event Handlers

### Event: btnFinalRate.Click (ctl_App_Rate.ascx.vb)
- Handler: btnFinalRate_Click
- Trigger: User clicks **"Rate"** button after entering effective date
- Logic: Validates effective date, saves quote, invokes rating engine, navigates to summary if successful
- Helper Methods: 
  - QuoteSaveHelpers.SaveAndRate(QuoteId, saveErr, loadErr, QuickQuoteSaveType.AppGap)
  - QuoteSaveHelpers.ForceQuoteReloadById(QuoteId, QuickQuoteSaveType.AppGap)
  - WebHelper_Personal.GatherRatingErrorsAndWarnings(ratedQuote, ValidationHelper)
- Variables: validateEffectiveDate (Boolean), ratedQuote (QuickQuoteObject), saveErr/loadErr (String)
- Validation: Policy-level validation, Ohio effective date check, NewCo date validation
- Events Raised: ApplicationRated (always), ApplicationRatedSuccessfully (if Success=True)
- Source: ctl_App_Rate.ascx.vb (Lines 313-430)

**VB.NET Code (excerpt):**
```vb
Protected Sub btnFinalRate_Click(sender As Object, e As EventArgs) Handles btnFinalRate.Click
    Me.Save()
    Me.ctl_RouteToUw.Visible = False
    validateEffectiveDate = True
    Me.Save_FireSaveEvent(New VrControlBaseSaveEventArgs(Me, True, New IFM.VR.Web.VRValidationArgs(If(Me.IsOnAppPage, IFM.VR.Validation.ObjectValidation.ValidationItem.ValidationType.appRate, VR.Validation.ObjectValidation.ValidationItem.ValidationType.quoteRate))))
    validateEffectiveDate = False

    If Me.ValidationSummmary.HasErrors() = False Then
        Dim saveErr As String = Nothing
        Dim loadErr As String = Nothing
        Dim ratedQuote As QuickQuoteObject = Nothing
        
        If String.IsNullOrWhiteSpace(Me.EndorsementPolicyIdAndImageNum) = False Then
            Dim successfulEndorsementRate As Boolean = VR.Common.QuoteSave.QuoteSaveHelpers.SuccessfullySavedAndRatedEndorsementQuoteFromContext(Me.EndorsementPolicyId, Me.EndorsementPolicyImageNum, qqEndorsementResults:=ratedQuote, errorMessage:=saveErr, saveTypeView:=QuickQuoteXML.QuickQuoteSaveType.AppGap)
        Else
            ratedQuote = VR.Common.QuoteSave.QuoteSaveHelpers.SaveAndRate(Me.QuoteId, saveErr, loadErr, QuickQuoteXML.QuickQuoteSaveType.AppGap)
        End If

        If ratedQuote IsNot Nothing Then
            DirectCast(Me.Page.Master, VelociRater).GetRatedQuotefromCache(False, ratedQuote)
        End If
        
        Common.QuoteSave.QuoteSaveHelpers.ForceQuoteReloadById(Me.QuoteId, QuickQuoteXML.QuickQuoteSaveType.AppGap)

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
                RaiseEvent ApplicationRated()
                
                If ratedQuote.Success Then
                    If ratedQuote.QuoteStatus <> QuickQuote.CommonMethods.QuickQuoteXML.QuickQuoteStatusType.QuoteStopped AndAlso ratedQuote.QuoteStatus <> QuickQuote.CommonMethods.QuickQuoteXML.QuickQuoteStatusType.AppStopped Then
                        RaiseEvent ApplicationRatedSuccessfully()
                        Me.txtEffectiveDate.Text = ""
                        Me.txtEffectiveDate_Copy.Text = ""
                    End If
                Else
                    Me.ctl_RouteToUw.Visible = True
                End If
            End If
        End If
    End If
End Sub
```

---

### Event: RateWasRequested (ctl_WorkflowMgr_App_WCP.ascx.vb)
- Handler: RateWasRequested (override)
- Trigger: Rate button click event propagated from child controls
- Logic: Adds controls to validation list, fires save event with appRate validation, handles SaveAndRate, navigates to summary if successful
- Helper Methods: 
  - Save_FireSaveEvent(VrControlBaseSaveEventArgs with appRate validation type)
  - QuoteSaveHelpers.SaveAndRate(QuoteId, saveErr, loadErr, QuickQuoteSaveType.AppGap)
  - QuoteSaveHelpers.ForceQuoteReloadById(QuoteId, QuickQuoteSaveType.AppGap)
  - WebHelper_Personal.GatherRatingErrorsAndWarnings(ratedQuote, ValidationHelper)
  - SetCurrentWorkFlow(WorkflowSection.summary, "")
  - ctlTreeView.RefreshRatedQuote()
- Variables: saveErr/loadErr (String), ratedQuote (QuickQuoteObject)
- Validation: ValidationSummmary.HasErrors check, QuoteStatus check (Stopped/Killed)
- Source: ctl_WorkflowMgr_App_WCP.ascx.vb (Lines 66-146)

---

### Event: btnsave.Click (ctl_App_Rate.ascx.vb)
- Handler: btnsave_Click
- Trigger: User clicks **"Save"** button (no rating)
- Logic: Fires save event with appRate validation type
- Helper Methods: Save_FireSaveEvent(VrControlBaseSaveEventArgs)
- Source: ctl_App_Rate.ascx.vb (Lines 432-434)

---

## WCP-Specific Event Handlers - Workplace

### Event: lnkSave.Click (ctl_WCP_Workplace.ascx.vb)
- Handler: lnkSave_Click
- Trigger: User clicks **"Save"** link on Workplace control
- Logic: Fires save event up to parent control
- Helper Methods: Save_FireSaveEvent()
- Source: ctl_WCP_Workplace.ascx.vb (Lines 300-307)

---

### Event: lnkClear.Click (ctl_WCP_Workplace.ascx.vb)
- Handler: lnkClear_Click
- Trigger: User clicks **"Clear"** link on Workplace control
- Logic: Raises ClearWorkplaceRequested event with WorkplaceIndex
- Events Raised: ClearWorkplaceRequested(WorkplaceIndex)
- Source: ctl_WCP_Workplace.ascx.vb (Lines 305-307)

---

### Event: lnkDelete.Click (ctl_WCP_Workplace.ascx.vb)
- Handler: lnkDelete_Click
- Trigger: User clicks **"Remove"** link on Workplace control
- Logic: Raises DeleteWorkplaceRequested event with WorkplaceIndex
- Events Raised: DeleteWorkplaceRequested(WorkplaceIndex)
- Source: ctl_WCP_Workplace.ascx.vb (Lines 309-311)

---

### Event: ClearWorkplaceRequested (ctl_AppSection_WCP.ascx.vb)
- Handler: ClearWorkplace(WorkplaceIndex)
- Trigger: ClearWorkplaceRequested event from Workplace child control
- Logic: Clears Quote.Locations(WorkplaceIndex).Address, re-populates, saves
- Helper Methods: Populate(), Save_FireSaveEvent(False)
- Variables: Quote.Locations(WorkplaceIndex).Address = New QuickQuoteAddress
- Source: ctl_AppSection_WCP.ascx.vb (Lines 302-310)

**VB.NET Code:**
```vb
Private Sub ClearWorkplace(ByVal WorkplaceIndex As String)
    If Quote.Locations IsNot Nothing AndAlso Quote.Locations.Count >= WorkplaceIndex + 1 Then
        Quote.Locations(WorkplaceIndex).Address = New QuickQuote.CommonObjects.QuickQuoteAddress
        Populate()
        Save_FireSaveEvent(False)
        Me.Populate()
    End If
End Sub
```

---

### Event: DeleteWorkplaceRequested (ctl_AppSection_WCP.ascx.vb)
- Handler: DeleteWorkplace(WorkplaceIndex)
- Trigger: DeleteWorkplaceRequested event from Workplace child control
- Logic: Removes Quote.Locations(WorkplaceIndex) from collection, re-populates, saves
- Helper Methods: Quote.Locations.RemoveAt(WorkplaceIndex), Populate(), Save_FireSaveEvent(False)
- Source: ctl_AppSection_WCP.ascx.vb (Lines 294-300)

**VB.NET Code:**
```vb
Private Sub DeleteWorkplace(ByVal WorkplaceIndex As String)
    If Quote.Locations IsNot Nothing AndAlso Quote.Locations.Count >= WorkplaceIndex + 1 Then
        Quote.Locations.RemoveAt(WorkplaceIndex)
        Populate()
        Save_FireSaveEvent(False)
        Me.Populate()
    End If
End Sub
```

---

### Event: lbAddNewWorkplace.Click (ctl_AppSection_WCP.ascx.vb)
- Handler: lbAddNewWorkplace_Click
- Trigger: User clicks **"Add New Workplace"** button
- Logic: Calls AddNewWorkplace() method to add location to collection
- Helper Methods: AddNewWorkplace()
- Source: ctl_AppSection_WCP.ascx.vb (Lines 363-365)

---

### Event: AddNewWorkplace (ctl_AppSection_WCP.ascx.vb)
- Handler: AddNewWorkplace()
- Trigger: AddWorkplaceRequested event or lbAddNewWorkplace click
- Logic: Adds new QuickQuoteLocation to Quote.Locations collection, re-populates, saves, sets accordion to new workplace
- Helper Methods: Quote.Locations.Add(New QuickQuoteLocation), Populate(), Save_FireSaveEvent(False)
- Variables: hdnAccordWorkplaceList.Value = (Quote.Locations.Count - 1).ToString
- Source: ctl_AppSection_WCP.ascx.vb (Lines 279-292)

**VB.NET Code:**
```vb
Private Sub AddNewWorkplace()
    If Quote IsNot Nothing Then
        If Quote.Locations Is Nothing Then Quote.Locations = New List(Of QuickQuote.CommonObjects.QuickQuoteLocation)
        If Quote.Locations.Count <= 0 Then Quote.Locations.Add(New QuickQuote.CommonObjects.QuickQuoteLocation)

        Quote.Locations.Add(New QuickQuote.CommonObjects.QuickQuoteLocation)

        Me.Populate()
        Save_FireSaveEvent(False)
        Me.Populate()

        Me.hdnAccordWorkplaceList.Value = Quote.Locations.Count - 1.ToString
    End If
End Sub
```

---

## WCP-Specific Event Handlers - Named Individuals

### Event: lnkSave.Click (ctl_WCP_NamedIndividual.ascx.vb)
- Handler: lnkSave_Click
- Trigger: User clicks **"Save"** link on Named Individual control
- Logic: Fires save event up to parent control
- Helper Methods: Save_FireSaveEvent()
- Source: ctl_WCP_NamedIndividual.ascx.vb (Lines 487-494)

---

### Event: lnkNew.Click (ctl_WCP_NamedIndividual.ascx.vb)
- Handler: lnkNew_Click
- Trigger: User clicks **"Add New"** link on Named Individual control
- Logic: Adds new named individual to appropriate state-specific collection based on NIType, saves, repopulates, sets accordion to new item
- Helper Methods: 
  - GoverningStateQuote.InclusionOfSoleProprietorRecords.AddNew() (for Inclusion type)
  - GoverningStateQuote.WaiverOfSubrogationRecords.AddNew() (for Waiver type)
  - SubQuoteForState("IN").ExclusionOfAmishWorkerRecords.AddNew() (for Amish Exclusion)
  - SubQuoteForState("IN").ExclusionOfSoleProprietorRecords.AddNew() (for IN Sole Officer Exclusion)
  - SubQuoteForState("IL").ExclusionOfSoleProprietorRecords_IL.AddNew() (for IL Exclusion)
  - SubQuoteForState("KY").KentuckyRejectionOfCoverageEndorsementRecords.AddNew() (for KY Rejection)
  - Save_FireSaveEvent(False), Populate_FirePopulateEvent()
- Events Raised: ChangeNIActiveAccordion(NIType_Enum, NamedIndividualIndex)
- Variables: govStateQuote, INquote, ILquote, KYquote (QuickQuoteObject)
- Source: ctl_WCP_NamedIndividual.ascx.vb (Lines 496-565)

**VB.NET Code (excerpt for Inclusion type):**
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
                ' ... other cases for WaiverOfSubrogation, ExclusionOfAmishWorkers, etc.
            End Select
        End If
    Catch ex As Exception
        HandleError("lnkNew_Click", ex)
    End Try
End Sub
```

---

### Event: lnkDelete.Click (ctl_WCP_NamedIndividual.ascx.vb)
- Handler: lnkDelete_Click
- Trigger: User clicks **"Remove"** link on Named Individual control
- Logic: Removes named individual from appropriate state-specific collection based on NIType, re-populates, saves, sets accordion to last item
- Helper Methods: 
  - GoverningStateQuote.InclusionOfSoleProprietorRecords.RemoveAt(NamedIndividualIndex)
  - GoverningStateQuote.WaiverOfSubrogationRecords.RemoveAt(NamedIndividualIndex)
  - SubQuoteForState("IN").ExclusionOfAmishWorkerRecords.RemoveAt(NamedIndividualIndex)
  - SubQuoteForState("IN").ExclusionOfSoleProprietorRecords.RemoveAt(NamedIndividualIndex)
  - SubQuoteForState("IL").ExclusionOfSoleProprietorRecords_IL.RemoveAt(NamedIndividualIndex)
  - SubQuoteForState("KY").KentuckyRejectionOfCoverageEndorsementRecords.RemoveAt(NamedIndividualIndex)
  - Populate(), Save_FireSaveEvent(False), Populate_FirePopulateEvent()
- Events Raised: ChangeNIActiveAccordion(NIType_Enum, collection.Count - 1)
- Source: ctl_WCP_NamedIndividual.ascx.vb (Lines 567-636)

---

### Event: lnkSave.Click (ctl_AppSection_WCP.ascx.vb)
- Handler: lnkSave_Click
- Trigger: User clicks **"Save"** link on main section or **"Save Workplace"** button or **"Save Named Individuals"** button
- Logic: Fires save event to parent workflow manager
- Helper Methods: Save_FireSaveEvent()
- Source: ctl_AppSection_WCP.ascx.vb (Lines 359-361)

---

## Business Logic Methods

### Method: Save (ctl_WCP_Workplace.ascx.vb)
- Purpose: Saves workplace address fields to Quote.Locations[WorkplaceIndex].Address
- Called By: Save event chain from lnkSave_Click → parent Save → workflow Save
- Logic: Assigns txtStreetNum, txtStreetName, txtCity, ddState, txtCounty, txtApartmentNumber, txtZipcode to MyWorkplace.Address properties, calls UpdateAccordHeader()
- Variables: MyWorkplace (QuickQuoteLocation property)
- Return Value: Boolean (True if successful, False on exception)
- Source: ctl_WCP_Workplace.ascx.vb (Lines 247-277)

**VB.NET Code:**
```vb
Public Overrides Function Save() As Boolean
    Try
        lblMsg.Text = "&nbsp;"

        If MyWorkplace IsNot Nothing Then
            If MyWorkplace.Address Is Nothing Then MyWorkplace.Address = New QuickQuote.CommonObjects.QuickQuoteAddress
            MyWorkplace.Address.HouseNum = txtStreetNum.Text
            MyWorkplace.Address.StreetName = txtStreetName.Text
            MyWorkplace.Address.City = txtCity.Text
            MyWorkplace.Address.StateId = ddState.SelectedValue
            MyWorkplace.Address.County = txtCounty.Text
            MyWorkplace.Address.ApartmentNumber = txtApartmentNumber.Text
            MyWorkplace.Address.Zip = txtZipcode.Text
            UpdateAccordHeader()
        End If

        Me.SaveChildControls()

        Return True
    Catch ex As Exception
        HandleError("Save", ex)
        Return False
    End Try
End Function
```

---

### Method: Save (ctl_WCP_NamedIndividual.ascx.vb)
- Purpose: Saves named individual name and type to appropriate state-specific collection
- Called By: Save event chain from lnkSave_Click → parent Save → workflow Save
- Logic: Based on NIType enum, assigns txtName.Text to Name.CommercialName1, ddlType.SelectedValue to PositionTitleTypeId (Inclusion type only), hardcodes Name.TypeId = "2" (commercial name)
- Variables: NI (casted to appropriate type: QuickQuoteInclusionOfSoleProprietorRecord, QuickQuoteWaiverOfSubrogationRecord, etc.)
- Return Value: Boolean (True if successful, False on exception)
- Source: ctl_WCP_NamedIndividual.ascx.vb (Lines 300-363)

**VB.NET Code (excerpt):**
```vb
Public Overrides Function Save() As Boolean
    Try
        lblMsg.Text = "&nbsp;"

        If MyNamedIndividual IsNot Nothing Then
            Select Case Me.NIType
                Case NIType_Enum.InclusionOfSoleProprietersEtc
                    Dim NI As QuickQuote.CommonObjects.QuickQuoteInclusionOfSoleProprietorRecord = MyNamedIndividual
                    NI.Name.CommercialName1 = txtName.Text
                    NI.PositionTitleTypeId = ddlType.SelectedValue
                    NI.Name.TypeId = "2"
                    Exit Select
                Case NIType_Enum.WaiverOfSubrogation
                    Dim NI As QuickQuote.CommonObjects.QuickQuoteWaiverOfSubrogationRecord = MyNamedIndividual
                    NI.Name.CommercialName1 = txtName.Text
                    NI.Name.TypeId = "2"
                    Exit Select
                ' ... other cases for each NIType
            End Select
        End If

        Me.SaveChildControls()

        Return True
    Catch ex As Exception
        HandleError("Save", ex)
        Return False
    End Try
End Function
```

---

### Method: Populate (ctl_AppSection_WCP.ascx.vb)
- Purpose: Orchestrates repeater binding for Workplaces and state-specific Named Individuals
- Called By: Page lifecycle, after add/delete operations
- Logic: 
  1. Resets all repeaters (DataSource = Nothing, DataBind())
  2. Shows/hides Named Individual sections based on Coverage page endorsement selections
  3. Binds GoverningStateQuote.InclusionOfSoleProprietorRecords to rptInclOfSoleProprieters (if HasInclusionOfSoleProprietorsPartnersOfficersAndOthers)
  4. Binds GoverningStateQuote.WaiverOfSubrogationRecords to rptWaiverOfSubro (if HasWaiverOfSubrogation)
  5. Binds state-specific collections for IN/KY/IL endorsements (ExclusionOfAmishWorkers, ExclusionOfSoleOfficer, ExclusionOfSoleProprietor_IL, RejectionOfCoverageEndorsement)
  6. Sets NIType and NamedIndividualIndex properties on each child control in repeater
  7. Binds Quote.Locations to rptWorkplaces, sets WorkplaceIndex on each child control
  8. Calls PopulateChildControls()
- Variables: govStateQuote, INQuote, ILQuote, KYQuote (QuickQuoteObject), ndx (Integer counter)
- Helper Methods: divXXX.Attributes.Add("style", "display:none" or "display:''")
- Source: ctl_AppSection_WCP.ascx.vb (Lines 72-234)

**VB.NET Code (excerpt - Inclusion of Sole Proprietors):**
```vb
Public Overrides Sub Populate()
    Dim ndx As Integer = 0

    ' Reset Named Individuals repeaters
    rptInclOfSoleProprieters.DataSource = Nothing
    rptInclOfSoleProprieters.DataBind()
    ' ... reset other repeaters

    ' Hide Named Individuals sections
    divInclOfSoleProprietersEtc.Attributes.Add("style", "display:none")
    ' ... hide other sections

    ' Show sections based on Coverage page selections
    Dim govStateQuote As QuickQuote.CommonObjects.QuickQuoteObject = Me.GoverningStateQuote
    If govStateQuote IsNot Nothing Then
        If govStateQuote.HasInclusionOfSoleProprietorsPartnersOfficersAndOthers Then
            rptInclOfSoleProprieters.DataSource = govStateQuote.InclusionOfSoleProprietorRecords
            rptInclOfSoleProprieters.DataBind()
            divInclOfSoleProprietersEtc.Attributes.Add("style", "display:''")

            ' Set control properties for each item
            ndx = 0
            For Each ri As RepeaterItem In rptInclOfSoleProprieters.Items
                For Each ctl As Control In ri.Controls
                    If ctl.ClientID.Contains("ctl_NI_InclOfSoleProprietersEtc") Then
                        Dim myctl As ctl_WCP_NamedIndividual = ctl
                        myctl.NamedIndividualIndex = ndx
                        myctl.NIType = ctl_WCP_NamedIndividual.NIType_Enum.InclusionOfSoleProprietersEtc
                        ndx += 1
                    End If
                Next
            Next
        End If
        ' ... similar logic for Waiver of Subrogation
    End If
    ' ... IN/KY/IL state-specific logic

    ' Bind Workplaces
    rptWorkplaces.DataSource = Quote.Locations
    rptWorkplaces.DataBind()

    Me.FindChildVrControls()
    Dim LocIndex As Int32 = 0
    For Each cnt In Me.GatherChildrenOfType(Of ctl_WCP_Workplace)
        cnt.WorkplaceIndex = LocIndex
        cnt.Populate()
        LocIndex += 1
    Next

    Me.PopulateChildControls()
End Sub
```

---

### Method: Populate (ctl_WCP_Workplace.ascx.vb)
- Purpose: Loads workplace address data from Quote.Locations[WorkplaceIndex] to UI fields
- Called By: Parent Populate() method after repeater binding
- Logic: Loads static data (state dropdown), shows/hides Delete/Clear buttons based on IsFirstLocationForStatePart, disables state dropdown for first location, hides city dropdown, populates address fields from Quote.Locations(WorkplaceIndex).Address, calls UpdateAccordHeader()
- Variables: Quote.Locations(WorkplaceIndex).Address (QuickQuoteAddress)
- Helper Methods: LoadStaticData(), UpdateAccordHeader(), PopulateChildControls()
- Source: ctl_WCP_Workplace.ascx.vb (Lines 179-195)

---

### Method: Populate (ctl_WCP_NamedIndividual.ascx.vb)
- Purpose: Loads named individual data from state-specific collection to UI fields
- Called By: Parent Populate() method after repeater binding
- Logic: Loads static data (Type dropdown), defaults ddlType to "7" (Sole Proprietor), clears input fields, loads data from MyNamedIndividual property based on NIType (Name, PositionTitleTypeId for Inclusion type), handles default "INCLUSION NAME"/"EXCLUSION NAME"/"REJECTION NAME" text (clears if present)
- Variables: sp, ws, aw, so (various QuickQuote named individual record types)
- Helper Methods: LoadStaticData(), ClearInputFields(), PopulateChildControls()
- Source: ctl_WCP_NamedIndividual.ascx.vb (Lines 220-278)

---

### Method: UpdateAccordHeader (ctl_WCP_Workplace.ascx.vb)
- Purpose: Sets accordion header text with workplace number and address snippet
- Called By: Populate(), Save() (after address data changes)
- Logic: If MyWorkplace.Address.DisplayAddress length <= 24, show full address; else show first 24 characters + "..."; format: "Workplace # [index+1] [address]"
- Variables: dsc (String - address display), lblAccordHeader.Text
- Source: ctl_WCP_Workplace.ascx.vb (Lines 88-100)

**VB.NET Code:**
```vb
Private Sub UpdateAccordHeader()
    If MyWorkplace IsNot Nothing AndAlso MyWorkplace.Address IsNot Nothing Then
        Dim dsc As String = Nothing
        If MyWorkplace.Address.DisplayAddress.Trim.Length <= 24 Then
            dsc = MyWorkplace.Address.DisplayAddress.Trim.ToUpper
        Else
            dsc = MyWorkplace.Address.DisplayAddress.Trim.ToUpper.Substring(0, 24) & "...".ToUpper
        End If
        lblAccordHeader.Text = "Workplace # " & WorkplaceIndex + 1.ToString & " " & dsc
    Else
        lblAccordHeader.Text = "Workplace # " & WorkplaceIndex + 1.ToString
    End If
End Sub
```

---

### Method: UpdateAccordHeader (ctl_WCP_NamedIndividual.ascx.vb)
- Purpose: Sets accordion header text based on endorsement type and index
- Called By: SetControlType(), Populate()
- Logic: Select Case NIType sets lblAccordHeader.Text to endorsement name + " - #" + (NamedIndividualIndex + 1)
- Variables: lblAccordHeader.Text
- Examples: "Inclusion of Sole Proprietors... - #1", "Waiver of Subrogation - #2", "Exclusion of Amish Workers - #1"
- Source: ctl_WCP_NamedIndividual.ascx.vb (Lines 175-198)

---

### Method: SetCurrentWorkFlow (ctl_WorkflowMgr_App_WCP.ascx.vb)
- Purpose: Shows/hides child controls based on workflow section navigation
- Called By: Tree navigation event handlers, HandleStartUpWorkFlowSelection(), ApplicationRatedSuccessfully event handler
- Logic: Calls HideAllControls(), Select Case workflow shows appropriate child control (ctl_AppSection_WCP for app, ctl_WCP_QuoteSummary for summary, ctlCommercialUWQuestionList for uwQuestions, etc.), sets CurrentWorkFlow property, hides/shows wf_returnButton
- Variables: workflow (WorkflowSection enum), ctl_WCP_QuoteSummary.Visible, ctl_AppSection_WCP.Visible, etc.
- Helper Methods: HideAllControls()
- Source: ctl_WorkflowMgr_App_WCP.ascx.vb (Lines 194-228)

---

### Method: AttachControlEvents (ctl_AppSection_WCP.ascx.vb)
- Purpose: Dynamically attaches event handlers for repeater child controls
- Called By: Page_Load
- Logic: Loops through rptWorkplaces.Items, finds ctl_WCP_Workplace controls, attaches AddWorkplaceRequested, ClearWorkplaceRequested, DeleteWorkplaceRequested event handlers; loops through all Named Individual repeaters (rptInclOfSoleProprieters, rptWaiverOfSubro, rptExclOfAmish, rptExclOfSoleOfficer, rptExclOfSoleProprietorsEtc_IL, rptRejectionOfCoverageEndorsement), finds ctl_WCP_NamedIndividual controls, attaches ChangeNIActiveAccordion event handler
- Variables: WPControl (ctl_WCP_Workplace), NICtl (ctl_WCP_NamedIndividual)
- Events Attached: AddWorkplaceRequested, ClearWorkplaceRequested, DeleteWorkplaceRequested, ChangeNIActiveAccordion
- Source: ctl_AppSection_WCP.ascx.vb (Lines 236-262)

---

### Method: SetNamedIndividualCurrentAccordion (ctl_AppSection_WCP.ascx.vb)
- Purpose: Sets accordion active index after add/delete named individual operations
- Called By: ChangeNIActiveAccordion event handler
- Logic: Select Case NIType sets appropriate hidden field value (hdnInclSoleProprieterList, hdnWaiverOfSubroList, hdnExclOfAmishList, hdnExclOfSoleOfficerList, hdnExclOfSoleProprietorList_IL) to collection count - 1 (last item)
- Variables: govStateQuote, INQuote, ILQuote (QuickQuoteObject)
- Source: ctl_AppSection_WCP.ascx.vb (Lines 312-347)

---

## Validation Methods

### Method: ValidateControl (ctl_WCP_Workplace.ascx.vb)
- Purpose: Server-side validation for required workplace address fields
- Called By: Validation event chain from parent ValidateControl → child ValidateControl
- Logic: Validates txtStreetNum, txtStreetName, txtCity, txtZipcode, txtCounty are not empty; adds error to ValidationHelper with accordion reference if validation fails
- Validation Rules:
  - txtStreetNum: Required - "Missing Street Number"
  - txtStreetName: Required - "Missing Street Name"
  - txtCity: Required - "Missing City"
  - txtZipcode: Required - "Missing Zipcode"
  - txtCounty: Required - "Missing County"
- Variables: accordList (List<VRAccordionTogglePair>)
- Helper Methods: ValidationHelper.AddError(control, message, accordList), ValidateChildControls(valArgs)
- Source: ctl_WCP_Workplace.ascx.vb (Lines 279-299)

**VB.NET Code:**
```vb
Public Overrides Sub ValidateControl(valArgs As VRValidationArgs)
    Try
        MyBase.ValidateControl(valArgs)
        Dim accordList As List(Of VRAccordionTogglePair) = Me.MyAccordionList
        Me.ValidationHelper.GroupName = "Workplace #" & WorkplaceIndex + 1

        If txtStreetNum.Text = "" Then
            Me.ValidationHelper.AddError(txtStreetNum, "Missing Street Number", accordList)
        End If
        If txtStreetName.Text = "" Then
            Me.ValidationHelper.AddError(txtStreetName, "Missing Street Name", accordList)
        End If
        If txtCity.Text = "" Then
            Me.ValidationHelper.AddError(txtCity, "Missing City", accordList)
        End If
        If txtZipcode.Text = "" Then
            Me.ValidationHelper.AddError(txtZipcode, "Missing Zipcode", accordList)
        End If
        If txtCounty.Text = "" Then
            Me.ValidationHelper.AddError(txtCounty, "Missing County", accordList)
        End If

        Me.ValidateChildControls(valArgs)
    Catch ex As Exception
        HandleError("ValidateControls", ex)
    End Try
End Sub
```

---

### Method: ValidateControl (ctl_WCP_NamedIndividual.ascx.vb)
- Purpose: Server-side validation for required named individual fields
- Called By: Validation event chain from parent ValidateControl → child ValidateControl
- Logic: Validates txtName.Text is not empty; validates ddlType.SelectedIndex >= 0 for Inclusion type; adds error to ValidationHelper with accordion reference if validation fails
- Validation Rules:
  - txtName: Required - "Missing Name" (all types)
  - ddlType: Required - "Missing Type" (Inclusion of Sole Proprietors only)
- Variables: accordList (List<VRAccordionTogglePair>)
- Helper Methods: ValidationHelper.AddError(control, message, accordList), ValidateChildControls(valArgs)
- Source: ctl_WCP_NamedIndividual.ascx.vb (Lines 365-400)

**VB.NET Code:**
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
            ' ... other cases set GroupName
        End Select

        If txtName.Text.Trim = "" Then
            Me.ValidationHelper.AddError(txtName, "Missing Name", accordList)
        End If

        Me.ValidateChildControls(valArgs)
    Catch ex As Exception
        HandleError("ValidateControls", ex)
    End Try
End Sub
```

---

### Method: ValidateControl (ctl_App_Rate.ascx.vb)
- Purpose: Validates effective date and policy-level rules
- Called By: Validation event chain (when validateEffectiveDate flag is True)
- Logic: Calls PolicyLevelValidator.PolicyValidation() with hdnAppOriginalEffectiveDate, checks Ohio effective date >= 2/1/2021, checks NewCo effective date requirements, adds errors to ValidationHelper
- Validation Rules:
  - Effective Date: Policy-level validation (format, range)
  - Ohio: Effective date >= 2/1/2021
  - NewCo: Indiana Farmers Indemnity effective date >= configured date
- Variables: valList (validation items), validateEffectiveDate (Boolean flag)
- Helper Methods: PolicyLevelValidator.PolicyValidation(Quote, DefaultValidationType, hdnAppOriginalEffectiveDate.Value), ValidationHelper.AddError(message)
- Source: ctl_App_Rate.ascx.vb (Lines 268-311)

---

### Method: ValidateControl (ctl_WorkflowMgr_App_WCP.ascx.vb)
- Purpose: Validates child controls and policy-level rules when effective date validation is enabled
- Called By: RateWasRequested() override (when validateEffectiveDate flag is True)
- Logic: Calls ValidateChildControls(valArgs) for all child controls, if validateEffectiveDate flag is True, calls PolicyLevelValidator.PolicyValidation() and WC.PolicyLevelValidations.ValidatePolicyLevel() for WCP-specific validation, adds errors/warnings to ValidationHelper
- Validation Rules:
  - Effective Date: Policy-level validation (when validateEffectiveDate = True)
  - WCP-specific: WC.PolicyLevelValidations.ValidatePolicyLevel() (errors and warnings)
- Variables: valList (policy-level validation items), valList2 (WCP-specific validation items), validateEffectiveDate (Boolean flag)
- Helper Methods: ValidateChildControls(valArgs), PolicyLevelValidator.PolicyValidation(), WC.PolicyLevelValidations.ValidatePolicyLevel(), ValidationHelper.AddError(), ValidationHelper.AddWarning()
- Source: ctl_WorkflowMgr_App_WCP.ascx.vb (Lines 154-191)

**VB.NET Code:**
```vb
Public Overrides Sub ValidateControl(valArgs As VRValidationArgs)
    Me.ValidateChildControls(valArgs)

    Me.ValidationHelper.GroupName = "Application Rate"
    MyBase.ValidateControl(valArgs)

    If validateEffectiveDate Then
        Dim valList = IFM.VR.Validation.ObjectValidation.PolicyLevelValidator.PolicyValidation(Me.Quote, Me.DefaultValidationType)
        If valList.Any() Then
            For Each v In valList
                Select Case v.FieldId
                    Case IFM.VR.Validation.ObjectValidation.PolicyLevelValidator.EffectiveDate
                        Me.ValidationHelper.AddError(v.Message)
                End Select
            Next
        End If

        Dim valList2 = IFM.VR.Validation.ObjectValidation.CommLines.LOB.WC.PolicyLevelValidations.ValidatePolicyLevel(Me.Quote, valArgs.ValidationType)
        If valList2.Any() Then
            For Each v In valList2
                If v.IsWarning Then
                    Me.ValidationHelper.AddWarning(v.Message)
                Else
                    Me.ValidationHelper.AddError(v.Message)
                End If
            Next
        End If
    End If
End Sub
```

---

## Progressive Disclosure Logic

### Pattern: First Workplace Cannot Be Deleted/Cleared
- Trigger Field: IsFirstLocationForStatePart property (Line 36-39, ctl_WCP_Workplace.ascx.vb)
- Revealed/Hidden Controls: lnkDelete.Visible = False, lnkClear.Visible = False, ddState.Enabled = False
- Logic: If IsFirstLocationForStatePart = True (first location for any state), hide Delete/Clear buttons and disable State dropdown
- Helper Methods: IFM.VR.Common.Helpers.MultiState.Locations.IsFirstLocationForAnySubQuote(Quote, MyWorkplace)
- Source: ctl_WCP_Workplace.ascx.vb (Lines 111-119, Populate method)

**VB.NET Code:**
```vb
If IsFirstLocationForStatePart Then
    Me.lnkDelete.Visible = False
    Me.lnkClear.Visible = False
Else
    Me.lnkDelete.Visible = True
    Me.lnkClear.Visible = True
End If

Me.ddState.Enabled = Not Me.IsFirstLocationForStatePart
```

---

### Pattern: Named Individual Type Field (Inclusion Only)
- Trigger Field: NIType = NIType_Enum.InclusionOfSoleProprietersEtc
- Revealed Controls: trTypeRow (Type dropdown), trInfoRow (informational text)
- Hidden Controls: trTypeRow, trInfoRow (for all other endorsement types)
- Logic: SetControlType() method shows Type field and info text only for Inclusion of Sole Proprietors endorsement
- Source: ctl_WCP_NamedIndividual.ascx.vb (Lines 139-164, SetControlType method)

**VB.NET Code:**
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
        ' ... other cases keep hidden
    End Select

    UpdateAccordHeader()
End Sub
```

---

### Pattern: State-Specific Named Individual Sections
- Trigger Field: Coverage page endorsement selections (GoverningStateQuote.HasXXX properties, SubQuoteForState("XX").HasXXX properties)
- Revealed Sections: 
  - divInclOfSoleProprietersEtc (if GoverningStateQuote.HasInclusionOfSoleProprietorsPartnersOfficersAndOthers)
  - divWaiverOfSubro (if GoverningStateQuote.HasWaiverOfSubrogation)
  - divExclOfAmish (if SubQuoteForState("IN").HasExclusionOfAmishWorkers)
  - divExclOfSoleOfficer (if SubQuoteForState("IN"/"KY").HasExclusionOfSoleProprietorsPartnersOfficersAndOthers)
  - divExclOfSoleProprietorsEtc_IL (if SubQuoteForState("IL").HasExclusionOfSoleProprietorsPartnersOfficersAndOthers_IL)
  - divRejectionOfCoverageEndorsement (if SubQuoteForState("KY").HasKentuckyRejectionOfCoverageEndorsement)
- Hidden By Default: All Named Individual sections hidden in Populate(), revealed only if Coverage page selected endorsement
- Logic: Populate() method checks HasXXX properties, sets divXXX.Attributes("style") to "display:''" if True, keeps "display:none" if False
- Source: ctl_AppSection_WCP.ascx.vb (Lines 84-219, Populate method)

**VB.NET Code (excerpt):**
```vb
' Hide all Named Individuals sections
divInclOfSoleProprietersEtc.Attributes.Add("style", "display:none")
divWaiverOfSubro.Attributes.Add("style", "display:none")
divExclOfAmish.Attributes.Add("style", "display:none")
divExclOfSoleOfficer.Attributes.Add("style", "display:none")
divExclOfSoleProprietorsEtc_IL.Attributes.Add("style", "display:none")

' Show sections based on Coverage page selections
Dim govStateQuote As QuickQuote.CommonObjects.QuickQuoteObject = Me.GoverningStateQuote
If govStateQuote IsNot Nothing Then
    If govStateQuote.HasInclusionOfSoleProprietorsPartnersOfficersAndOthers Then
        rptInclOfSoleProprieters.DataSource = govStateQuote.InclusionOfSoleProprietorRecords
        rptInclOfSoleProprieters.DataBind()
        divInclOfSoleProprietersEtc.Attributes.Add("style", "display:''")
        ' ... set control properties
    End If
    ' ... similar logic for other endorsements
End If
```

---

### Pattern: Effective Date Popup
- Trigger Field: btnShowEffectiveDate button click
- Revealed Controls: div_EffectiveDate (popup dialog with txtEffectiveDate field)
- Hidden Controls: btnFinalRate button (hidden by default, btnShowEffectiveDate visible instead)
- Logic: JavaScript popup shows effective date entry dialog, btnEffectiveDateDone closes popup and triggers btnFinalRate_Click
- Source: ctl_App_Rate.ascx.vb (Lines 199-201, AddScriptAlways method), ctl_App_Rate.ascx (ASCX markup)

**VB.NET Code:**
```vb
Me.btnShowEffectiveDate.Attributes.Add("onclick", "AppRateEffectiveDate.OpenEffectiveDatePopup('" & Quote.EffectiveDate & "');")
```

---

### Pattern: Route to UW Button
- Trigger Field: ratedQuote.Success = False (rating failed)
- Revealed Control: ctl_RouteToUw.Visible = True
- Hidden By Default: ctl_RouteToUw.Visible = False before rating attempt
- Logic: If rating fails (ratedQuote.Success = False), show Route to UW button; if rating succeeds, keep hidden
- Source: ctl_App_Rate.ascx.vb (Lines 316, 421, btnFinalRate_Click method)

**VB.NET Code:**
```vb
Me.ctl_RouteToUw.Visible = False  ' Hide before rating
' ... rating logic
If ratedQuote.Success Then
    ' ... success logic
Else
    Me.ctl_RouteToUw.Visible = True  ' Show if rating failed
End If
```

---

## JavaScript Event Handlers

### Event: txtZipcode.onkeyup (ctl_WCP_Workplace.ascx.vb)
- Handler: DoCityCountyLookup (JavaScript function from VrPersonal.js)
- Trigger: User types in ZIP code field
- Logic: Calls ZIP code lookup service, populates ddCityName dropdown, txtCity textbox, txtCounty textbox, ddState dropdown
- Source: ctl_WCP_Workplace.ascx.vb (Line 66, AddScriptWhenRendered method)

**VB.NET Code:**
```vb
Me.VRScript.CreateJSBinding(Me.txtZipcode, ctlPageStartupScript.JsEventType.onkeyup, "DoCityCountyLookup('" + Me.txtZipcode.ClientID + "','" + Me.ddCityName.ClientID + "','" + Me.txtCity.ClientID + "','" + Me.txtCounty.ClientID + "','" + Me.ddState.ClientID + "');")
```

---

### Event: lnkDelete.click (JavaScript confirm dialog)
- Handler: JavaScript confirm dialog
- Trigger: User clicks **"Remove"** link on Workplace or Named Individual control
- Logic: Displays "Delete?" confirmation dialog; if user clicks OK, fires lnkDelete_Click event; if Cancel, does nothing
- Source: ctl_WCP_Workplace.ascx.vb (Line 64), ctl_WCP_NamedIndividual.ascx.vb (Line 171, AddScriptWhenRendered methods)

**VB.NET Code:**
```vb
Me.VRScript.CreateConfirmDialog(Me.lnkDelete.ClientID, "Delete?")
```

---

### Event: lnkClear.click (JavaScript confirm dialog)
- Handler: JavaScript confirm dialog
- Trigger: User clicks **"Clear"** link on Workplace control
- Logic: Displays "Clear?" confirmation dialog; if user clicks OK, fires lnkClear_Click event; if Cancel, does nothing
- Source: ctl_WCP_Workplace.ascx.vb (Line 65, AddScriptWhenRendered method)

**VB.NET Code:**
```vb
Me.VRScript.CreateConfirmDialog(Me.lnkClear.ClientID, "Clear?")
```

---

## Cross-Module Interactions

### Interaction: Coverage Page → Application Page (Endorsement Requirements)
- Trigger: Coverage page endorsement selections set HasXXX properties on Quote object
- Target Module: Application page Named Individuals sections
- Data Passed: GoverningStateQuote.HasInclusionOfSoleProprietorsPartnersOfficersAndOthers, GoverningStateQuote.HasWaiverOfSubrogation, SubQuoteForState("IN").HasExclusionOfAmishWorkers, SubQuoteForState("IN"/"KY").HasExclusionOfSoleProprietorsPartnersOfficersAndOthers, SubQuoteForState("IL").HasExclusionOfSoleProprietorsPartnersOfficersAndOthers_IL, SubQuoteForState("KY").HasKentuckyRejectionOfCoverageEndorsement
- Purpose: Coverage page endorsement selections determine which Named Individual sections display on Application page
- Source: ctl_AppSection_WCP.ascx.vb (Lines 83-219, Populate method)

---

### Interaction: Application Page → Quote Summary
- Trigger: Successful rating (ratedQuote.Success = True, QuoteStatus <> Stopped/Killed)
- Target Module: ctl_WCP_QuoteSummary (Quote Summary display)
- Data Passed: Rated quote object from cache (DirectCast(Me.Page.Master, VelociRater).GetRatedQuotefromCache())
- Purpose: Display rated premium and quote summary after successful Application page rating
- Source: ctl_WorkflowMgr_App_WCP.ascx.vb (Lines 323-326, ctl_AppSection_WCP_App_Rate_ApplicationRatedSuccessfully handler)

**VB.NET Code:**
```vb
Private Sub ctl_AppSection_WCP_App_Rate_ApplicationRatedSuccessfully() Handles ctl_AppSection_WCP.App_Rate_ApplicationRatedSuccessfully
    If DirectCast(Me.Page.Master, VelociRater).GetRatedQuotefromCache()?.Success Then
        Me.ctl_WCP_QuoteSummary.Populate()
        SetCurrentWorkFlow(IFM.VR.Common.Workflow.Workflow.WorkflowSection.summary, "")
    End If
End Sub
```

---

## Application Page Requirements (Coverage → Application)

### App Requirement: Inclusion of Sole Proprietors
- Endorsement: **"Inclusion of Sole Proprietors, Partners, Officers & Others"**
- Triggers: Application page Named Individuals section (Inclusion of Sole Proprietors)
- Required Fields: Name, Type (Sole Proprietor/Partner/Officer/LLC Member)
- States: Governing State (all WCP states)
- Source: ctl_AppSection_WCP.ascx.vb (Lines 83-95, Populate method)

---

### App Requirement: Waiver of Subrogation
- Endorsement: **"Waiver of Subrogation"**
- Triggers: Application page Named Individuals section (Waiver of Subrogation)
- Required Fields: Name
- States: Governing State (all WCP states)
- Source: ctl_AppSection_WCP.ascx.vb (Lines 96-111, Populate method)

---

### App Requirement: Exclusion of Amish Workers (IN Only)
- Endorsement: **"Exclusion of Amish Workers"**
- Triggers: Application page Named Individuals section (Exclusion of Amish Workers)
- Required Fields: Name
- States: Indiana only
- Source: ctl_AppSection_WCP.ascx.vb (Lines 142-171, Populate method)

---

### App Requirement: Exclusion of Sole Officer (IN/KY)
- Endorsement: **"Exclusion of Sole Proprietors, Partners, Officers & Others"**
- Triggers: Application page Named Individuals section (Exclusion of Sole Officer)
- Required Fields: Name
- States: Indiana and Kentucky
- Source: ctl_AppSection_WCP.ascx.vb (Lines 114-139, Populate method)

---

### App Requirement: Exclusion of Sole Proprietors (IL Only)
- Endorsement: **"Exclusion of Sole Proprietors, Partners, Officers & Others (IL)"**
- Triggers: Application page Named Individuals section (Exclusion of Sole Proprietors IL)
- Required Fields: Name
- States: Illinois only (multi-state capable effective date required)
- Effective Date Check: IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate(Quote.EffectiveDate)
- Source: ctl_AppSection_WCP.ascx.vb (Lines 175-195, Populate method)

---

### App Requirement: Rejection of Coverage Endorsement (KY Only)
- Endorsement: **"Rejection of Coverage Endorsement"**
- Triggers: Application page Named Individuals section (Rejection of Coverage Endorsement)
- Required Fields: Name
- States: Kentucky only (effective date >= KentuckyWCPEffectiveDate)
- Effective Date Check: CDate(Quote.EffectiveDate).Date >= CDate(IFM.VR.Common.Helpers.MultiState.General.KentuckyWCPEffectiveDate).Date
- Source: ctl_AppSection_WCP.ascx.vb (Lines 199-219, Populate method)

---

## Save/Rate Flow

### Workflow: User Saves Workplace Data
1. **User Action:** Clicks **"Save"** link on Workplace control (lnkSave)
2. **Event Handler:** lnkSave_Click() in ctl_WCP_Workplace.ascx.vb (Line 300)
3. **Save Event:** Calls Save_FireSaveEvent() - fires SaveRequested event up to parent (ctl_AppSection_WCP)
4. **Parent Handler:** ctl_AppSection_WCP receives SaveRequested event, fires SaveRequested event up to workflow manager
5. **Workflow Manager Handler:** ctl_WorkflowMgr_App_WCP.ctl_AppSection_WCP_SaveRequested() adds controls to validation list (Line 344-347)
6. **Validation Chain:** Workflow manager calls Save_FireSaveEvent() → validates controls → calls Save() on all child controls
7. **Property Assignment:** ctl_WCP_Workplace.Save() assigns txtStreetNum.Text → MyWorkplace.Address.HouseNum, etc. (Lines 268-274)
8. **Context Update:** Quote object updated in HttpContext.Items (in-memory, not persisted yet)
9. **No Rating:** Save without rating - quote remains in context, not persisted to database

---

### Workflow: User Rates Application
1. **User Action:** Clicks **"Rate"** button on ctl_App_Rate control (btnShowEffectiveDate → effective date popup → btnFinalRate)
2. **Event Handler:** btnFinalRate_Click() in ctl_App_Rate.ascx.vb (Line 313)
3. **Effective Date Save:** Calls Save() to save txtEffectiveDate_Copy.Text to Quote.EffectiveDate (Line 314)
4. **Validation Flag:** Sets validateEffectiveDate = True (Line 316)
5. **Save Event:** Calls Save_FireSaveEvent() with appRate validation type (Line 317)
6. **Validation Chain:** 
   - Workflow manager ValidateControl() adds ctlCommercialUWQuestionList, ctlCommercial_IRPM, ctl_AppSection_WCP to validation list
   - Workflow manager ValidateControl() validates effective date with PolicyLevelValidator.PolicyValidation()
   - Workflow manager ValidateControl() validates WCP-specific rules with WC.PolicyLevelValidations.ValidatePolicyLevel()
   - All child control ValidateControl() methods called (Workplace, Named Individuals, Policyholder, Billing, etc.)
7. **Validation Check:** If ValidationSummmary.HasErrors() = True, stop; else proceed to rating (Line 338)
8. **Persist & Rate:** Calls QuoteSaveHelpers.SaveAndRate(QuoteId, saveErr, loadErr, QuickQuoteSaveType.AppGap) (Line 350)
9. **Abstraction Layer:** SaveAndRate → QuickQuoteXML.SaveQuote() (persist to database) + QuickQuoteXML.RateQuote() (invoke Diamond rating engine)
10. **Force Reload:** Calls QuoteSaveHelpers.ForceQuoteReloadById() to clear context cache (Line 366)
11. **Rated Quote Cache:** Sets rated quote in page master cache (Line 361)
12. **Rating Error Gathering:** Calls WebHelper_Personal.GatherRatingErrorsAndWarnings(ratedQuote, ValidationHelper) (Line 380)
13. **Event Propagation:** Raises ApplicationRated event (always), ApplicationRatedSuccessfully event (if ratedQuote.Success = True) (Lines 382, 387)
14. **Navigation:** If successful and not stopped/killed, workflow manager receives ApplicationRatedSuccessfully event, calls SetCurrentWorkFlow(WorkflowSection.summary) to show quote summary (Lines 323-326)

---

## Multi-State Logic

### Pattern: State-Specific SubQuotes for Named Individuals
- Governing State: GoverningStateQuote.InclusionOfSoleProprietorRecords, GoverningStateQuote.WaiverOfSubrogationRecords (applies to primary state)
- Indiana: SubQuoteForState("IN").ExclusionOfAmishWorkerRecords, SubQuoteForState("IN").ExclusionOfSoleProprietorRecords
- Kentucky: SubQuoteForState("KY").ExclusionOfSoleProprietorRecords (shared with IN), SubQuoteForState("KY").KentuckyRejectionOfCoverageEndorsementRecords (KY-only)
- Illinois: SubQuoteForState("IL").ExclusionOfSoleProprietorRecords_IL (IL-specific version)
- Logic: ctl_WCP_NamedIndividual.MyNamedIndividual property routes to appropriate SubQuote collection based on NIType enum
- Source: ctl_WCP_NamedIndividual.ascx.vb (Lines 22-74, MyNamedIndividual property)

---

### Pattern: First Location Per State Cannot Be Deleted
- Logic: IsFirstLocationForStatePart property calls IFM.VR.Common.Helpers.MultiState.Locations.IsFirstLocationForAnySubQuote(Quote, MyWorkplace) to determine if this workplace is the first location for any state in a multi-state policy
- Behavior: If True, lnkDelete/lnkClear hidden, ddState disabled
- Helper: IFM.VR.Common.Helpers.MultiState.Locations helper class
- Source: ctl_WCP_Workplace.ascx.vb (Lines 36-39, IsFirstLocationForStatePart property; Lines 111-119, Populate method)

---

### Pattern: Multi-State Effective Date Check (IL)
- Logic: Illinois Exclusion of Sole Proprietors endorsement only available if IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate(Quote.EffectiveDate) = True
- Helper: IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate() method
- Source: ctl_AppSection_WCP.ascx.vb (Line 175, Populate method)

---

### Pattern: Kentucky WCP Effective Date Check
- Logic: Kentucky Rejection of Coverage Endorsement only available if CDate(Quote.EffectiveDate).Date >= CDate(IFM.VR.Common.Helpers.MultiState.General.KentuckyWCPEffectiveDate).Date
- Helper: IFM.VR.Common.Helpers.MultiState.General.KentuckyWCPEffectiveDate property
- Source: ctl_AppSection_WCP.ascx.vb (Line 199, Populate method); ctl_App_Rate.ascx.vb (Lines 651-654, SetMinimumAndMaximumEffectiveDates method)

---

## Code-Behind Patterns Observed

### Pattern: Repeater Data Binding with Child Control Property Assignment
- **Pattern:** Bind collection to repeater → DataBind() → loop through Items → find child control → set properties (index, type) → call Populate()
- **Example:** rptWorkplaces.DataSource = Quote.Locations, rptWorkplaces.DataBind(), loop to set WorkplaceIndex and call Populate() on each ctl_WCP_Workplace
- **Files:** ctl_AppSection_WCP.ascx.vb (Lines 222-233 for Workplaces, Lines 83-219 for Named Individuals)

---

### Pattern: Event Propagation via Custom Events
- **Pattern:** Child control raises custom event → parent attaches handler in AttachControlEvents() → parent handles event (add/delete/clear)
- **Example:** ctl_WCP_Workplace raises AddWorkplaceRequested event → ctl_AppSection_WCP.AddWorkplace() handler adds location to collection
- **Files:** ctl_WCP_Workplace.ascx.vb (Event declarations Lines 41-43), ctl_AppSection_WCP.ascx.vb (AttachControlEvents Lines 236-262, handlers Lines 279-310)

---

### Pattern: Accordion Header Dynamic Update
- **Pattern:** UpdateAccordHeader() method called in Populate() and Save() to keep accordion header in sync with data
- **Example:** Workplace accordion header shows "Workplace #1 123 MAIN ST..." after address entry
- **Files:** ctl_WCP_Workplace.ascx.vb (Lines 88-100, UpdateAccordHeader method), ctl_WCP_NamedIndividual.ascx.vb (Lines 175-198, UpdateAccordHeader method)

---

### Pattern: Save_FireSaveEvent vs Direct Save
- **Pattern:** Save_FireSaveEvent() fires SaveRequested event up parent hierarchy → validation → all controls Save(); Direct Save() only saves current control
- **Example:** lnkSave_Click calls Save_FireSaveEvent() (not Save()) to trigger validation and parent save chain
- **Files:** ctl_WCP_Workplace.ascx.vb (Line 301), ctl_WCP_NamedIndividual.ascx.vb (Line 488), ctl_AppSection_WCP.ascx.vb (Line 360)

---

### Pattern: State-Specific Logic via SubQuoteForState()
- **Pattern:** Use SubQuoteForState("XX") helper to access state-specific SubQuote collections and properties
- **Example:** SubQuoteForState("IN").ExclusionOfAmishWorkerRecords for Indiana-only endorsement
- **Files:** ctl_WCP_NamedIndividual.ascx.vb (Lines 37-72, MyNamedIndividual property), ctl_AppSection_WCP.ascx.vb (Lines 114-219, Populate method)

---

### Pattern: Validation with Accordion Reference
- **Pattern:** ValidationHelper.AddError(control, message, accordList) includes accordion reference so user can navigate to error
- **Example:** Workplace validation errors include accordList → user clicks error → accordion opens to Workplace
- **Files:** ctl_WCP_Workplace.ascx.vb (Lines 287-296, ValidateControl method), ctl_WCP_NamedIndividual.ascx.vb (Lines 377-393, ValidateControl method)

---

### Pattern: JavaScript Binding via VRScript
- **Pattern:** VRScript.CreateJSBinding(), VRScript.CreateConfirmDialog(), VRScript.CreateDatePicker() create client-side event handlers
- **Example:** VRScript.CreateJSBinding(txtZipcode, onkeyup, "DoCityCountyLookup(...)") for ZIP lookup
- **Files:** ctl_WCP_Workplace.ascx.vb (Line 66), ctl_WCP_NamedIndividual.ascx.vb (Line 171), ctl_App_Rate.ascx.vb (Lines 205-209)

---

### Pattern: ViewState Property Storage
- **Pattern:** WorkplaceIndex, NamedIndividualIndex stored in ViewState with Get/Set properties for postback persistence
- **Example:** WorkplaceIndex property stores/retrieves "vs_WCPWorkplaceIndex" from ViewState
- **Files:** ctl_WCP_Workplace.ascx.vb (Lines 14-23, WorkplaceIndex property), ctl_WCP_NamedIndividual.ascx.vb (Lines 12-20, NamedIndividualIndex property)

---

### Pattern: Effective Date Validation Flag
- **Pattern:** validateEffectiveDate Boolean flag controls whether ValidateControl() performs effective date validation (only when Rating, not when Saving)
- **Example:** btnFinalRate_Click sets validateEffectiveDate = True before Save_FireSaveEvent, resets to False after
- **Files:** ctl_App_Rate.ascx.vb (Lines 316-318, btnFinalRate_Click method; Lines 290-310, ValidateControl method)

---

## Notes for Alert/Message Specialist (Mary)

### Alert Trigger: UW Questions Required Before Application
- **Trigger:** User clicks Application nav link before completing UW questions
- **Alert Text:** **"You must complete the Underwriting Questions before proceeding."**
- **Source:** ctl_WorkflowMgr_App_WCP.ascx.vb (Line 293)

---

### Alert Trigger: Missing Workplace Fields
- **Trigger:** User attempts to rate without required workplace fields
- **Alert Text:** **"Missing Street Number"**, **"Missing Street Name"**, **"Missing City"**, **"Missing Zipcode"**, **"Missing County"**
- **Source:** ctl_WCP_Workplace.ascx.vb (Lines 287-296, ValidateControl method)

---

### Alert Trigger: Missing Named Individual Fields
- **Trigger:** User attempts to rate without required named individual fields
- **Alert Text:** **"Missing Name"**, **"Missing Type"** (Inclusion type only)
- **Source:** ctl_WCP_NamedIndividual.ascx.vb (Lines 377-393, ValidateControl method)

---

### Alert Trigger: Rating Errors/Warnings
- **Trigger:** Rating engine returns validation errors or warnings
- **Alert Text:** (dynamically generated by Diamond rating engine - gathered via WebHelper_Personal.GatherRatingErrorsAndWarnings)
- **Source:** ctl_App_Rate.ascx.vb (Line 380, btnFinalRate_Click method); ctl_WorkflowMgr_App_WCP.ascx.vb (Line 130, RateWasRequested method)

---

### Confirm Dialog: Delete Workplace
- **Trigger:** User clicks **"Remove"** link on Workplace
- **Dialog Text:** **"Delete?"**
- **Source:** ctl_WCP_Workplace.ascx.vb (Line 64, AddScriptWhenRendered method)

---

### Confirm Dialog: Clear Workplace
- **Trigger:** User clicks **"Clear"** link on Workplace
- **Dialog Text:** **"Clear?"**
- **Source:** ctl_WCP_Workplace.ascx.vb (Line 65, AddScriptWhenRendered method)

---

### Confirm Dialog: Delete Named Individual
- **Trigger:** User clicks **"Remove"** link on Named Individual
- **Dialog Text:** **"Delete?"**
- **Source:** ctl_WCP_NamedIndividual.ascx.vb (Line 171, AddScriptWhenRendered method)

---

## Notes for Validation Rules Specialist (Victor)

### Server-Side Validation Pattern
- **Pattern:** ValidateControl(valArgs) method on each control adds errors to ValidationHelper with accordion reference
- **Validation Type:** valArgs.ValidationType determines validation level (appRate for Application rating, quoteRate for Quote rating)
- **Examples:** ctl_WCP_Workplace.ValidateControl (Lines 279-299), ctl_WCP_NamedIndividual.ValidateControl (Lines 365-400)

---

### Policy-Level Validation
- **Validator:** IFM.VR.Validation.ObjectValidation.PolicyLevelValidator.PolicyValidation(Quote, ValidationType, originalEffectiveDate)
- **Called By:** ctl_App_Rate.ValidateControl (Lines 290-310), ctl_WorkflowMgr_App_WCP.ValidateControl (Lines 165-178)
- **Fields Validated:** Effective date format, effective date range, policy-level business rules

---

### WCP-Specific Policy-Level Validation
- **Validator:** IFM.VR.Validation.ObjectValidation.CommLines.LOB.WC.PolicyLevelValidations.ValidatePolicyLevel(Quote, ValidationType)
- **Called By:** ctl_WorkflowMgr_App_WCP.ValidateControl (Lines 180-191)
- **Returns:** Errors and warnings specific to Workers Compensation LOB

---

### Ohio Effective Date Validation
- **Rule:** Ohio quotes must have effective date >= 2/1/2021
- **Validator:** ctl_App_Rate.ValidateControl (Lines 296-300)
- **Error Text:** **"You have selected Ohio as your state. We cannot write in Ohio prior to 2-1-21. Please change your effective date to 2-1-21 or later."**

---

### NewCo Effective Date Validation
- **Rule:** Indiana Farmers Indemnity quotes must have effective date >= configured NewCo effective date
- **Validator:** ctl_App_Rate.ValidateControl (Lines 302-310)
- **Helper:** NewCompanyIdHelper.NewCoGoverningStateEffDate(Quote), NewCompanyIdHelper.isNewCompanyLocked(Quote)

---

## Metadata: Code-Behind Statistics

**Total Event Handlers Documented:** 25+
- **Page Load Events:** 2 (VR3WCPApp, ctl_WCP_Workplace)
- **Save Events:** 5 (lnkSave handlers on Workplace, Named Individuals, App Section, App Rate)
- **Add/Delete/Clear Events:** 7 (AddNewWorkplace, DeleteWorkplace, ClearWorkplace, lnkNew, lnkDelete for Named Individuals)
- **Rating Events:** 3 (btnFinalRate, RateWasRequested, ApplicationRated/ApplicationRatedSuccessfully)
- **Navigation Events:** 5 (Tree navigation: ShowApplication, ShowApplicationSummary, ShowUnderwritingQuestions, ShowFileUpload, ShowIRPM)
- **JavaScript Events:** 3 (ZIP lookup, Delete confirm, Clear confirm)

**Total Methods Documented:** 40+
- **Save Methods:** 4 (Workplace, Named Individuals, App Rate, Workflow Manager)
- **Populate Methods:** 4 (App Section, Workplace, Named Individuals, App Rate)
- **Validation Methods:** 4 (Workplace, Named Individuals, App Rate, Workflow Manager)
- **Business Logic Methods:** 8 (UpdateAccordHeader x2, SetControlType, AttachControlEvents, SetNamedIndividualCurrentAccordion, SetCurrentWorkFlow, AddNewWorkplace, DeleteWorkplace, ClearWorkplace)
- **Helper Methods:** 10+ (MyWorkplace, MyNamedIndividual, IsFirstLocationForStatePart, SetMinimumAndMaximumEffectiveDates, etc.)

**Files Analyzed:**
- VR3WCPApp.aspx.vb
- ctl_WorkflowMgr_App_WCP.ascx.vb
- ctl_AppSection_WCP.ascx.vb
- ctl_WCP_Workplace.ascx.vb
- ctl_WCP_NamedIndividual.ascx.vb
- ctl_App_Rate.ascx.vb

---

## Extraction Completeness Verification

✅ **Main Workflow Events:** Page load, tree navigation, rate workflow documented  
✅ **WCP-Specific Events:** Workplace add/delete/clear, Named Individual add/delete documented  
✅ **Rating Flow:** btnFinalRate_Click, RateWasRequested, SaveAndRate sequence documented  
✅ **Business Logic:** Save methods, Populate methods, repeater binding patterns documented  
✅ **Validation Methods:** Workplace validation, Named Individual validation, policy-level validation documented  
✅ **Progressive Disclosure:** First location protection, state-specific sections, Type field visibility documented  
✅ **JavaScript Events:** ZIP lookup, confirm dialogs documented  
✅ **Cross-Module Interactions:** Coverage→Application endorsement requirements documented  
✅ **Multi-State Logic:** State-specific SubQuotes, effective date checks, first location rules documented  
✅ **Source Evidence:** All event handlers and methods reference source files with line numbers  
✅ **ACTUAL Identifiers:** All method names, variable names, class names from source code (no generic descriptions)  

---

**Extraction Complete**  
**Cody (Code-Behind Specialist)**  
**Ready for Quality Gate 1 Verification by Rita**
