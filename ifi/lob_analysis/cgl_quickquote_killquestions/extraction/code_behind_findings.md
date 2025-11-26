# CGL Quick Quote Kill Questions - Code-Behind Extraction Findings

**Extraction Date:** 2024-12-19  
**LOB:** CGL (Commercial General Liability)  
**Focus:** Quick Quote Modal - Kill Questions ONLY  
**Specialist:** Cody (Code-Behind Specialist)  
**Files Analyzed:** 3  
**Event Handlers Documented:** 2  
**Methods Analyzed:** 8  

---

## 1.0 QUESTION DEFINITION LOGIC

### 1.1 GetCGLUnderwritingQuestions Method

**Method:** GetCGLUnderwritingQuestions()  
**Class:** VR.Common.UWQuestions.UWQuestions  
**Purpose:** Defines the 6 CGL kill questions with unique PolicyUnderwritingCodeIds

**Method Signature:**
```vb
Public Shared Function GetCGLUnderwritingQuestions() As List(Of VRUWQuestion)
```

---

### 1.2 Question Definitions

**Question 1 (PolicyUnderwritingCodeId: 9345):**
- **Question Text:** **"1. Any prior coverage declined, cancelled or non-renewed during the prior 3 years?"**
- **Question Number:** 1
- **IsTrueUwQuestion:** True
- **Source:** UWQuestions.vb (Lines 966-971)

---

**Question 2 (PolicyUnderwritingCodeId: 9346):**
- **Question Text:** **"2. Any past losses or claims relating to sexual abuse or molestation allegations, discrimination or negligent hiring?"**
- **Question Number:** 2
- **IsTrueUwQuestion:** True
- **Source:** UWQuestions.vb (Lines 973-978)

---

**Question 3 (PolicyUnderwritingCodeId: 9347):**
- **Question Text:** **"3. Do any operations include blasting or utilize or store explosive material?"**
- **Question Number:** 3
- **IsTrueUwQuestion:** True
- **Source:** UWQuestions.vb (Lines 980-985)

---

**Question 4 (PolicyUnderwritingCodeId: 9348):**
- **Question Text:** **"4. Are subcontractors allowed to work without providing you with a certificate of insurance?"**
- **Question Number:** 4
- **IsTrueUwQuestion:** True
- **Source:** UWQuestions.vb (Lines 987-992)

---

**Question 5 (PolicyUnderwritingCodeId: 9349):**
- **Question Text:** **"5. Does applicant lease equipment to others with or without operators?"**
- **Question Number:** 5
- **IsTrueUwQuestion:** True
- **Source:** UWQuestions.vb (Lines 994-999)

---

**Question 6 (PolicyUnderwritingCodeId: 9350):**
- **Question Text:** **"6. Any products related to the aircraft or space industry?"**
- **Question Number:** 6
- **IsTrueUwQuestion:** True
- **Source:** UWQuestions.vb (Lines 1001-1006)

---

## 2.0 MODAL TRIGGER LOGIC

### 2.1 Page_Load Event Handler

**Event Handler:** Page_Load  
**Trigger:** User navigates to VR3Cgl.aspx with newQuote query string parameter  
**Purpose:** Detects new CGL quote request and triggers kill question modal

---

**Logic Flow:**

1. **New Quote Detection** (Lines 662-663):
   - Checks if ReadOnly or Endorsement context (IF statement line 662)
   - If newQuote query string parameter exists, parses LOB ID (Line 663-665)

2. **CGL LOB Validation** (Line 666):
   - Validates LOB ID is supported (CGL = 9)

3. **Agency Cancellation Check** (Lines 668-672):
   - Checks if agency is in cancelled session list
   - If cancelled, displays alert: **"New Business Quoting is not permitted on [cancelled agency text] agencies."**
   - Prevents modal from displaying

4. **Trigger Modal for New Quote** (Lines 673-679):
   - Sets isNewQuote = True
   - Sets NewQuoteRequestLOBID = lobID (9 for CGL)
   - **Calls PopulateQuestions(lobID.ToString())** to load CGL kill questions
   - If LOB requires effective date at quote start, sets hdnShowDatePickerOnPageLoad.Value = True

5. **Commercial System LOBs Check** (Lines 680-683):
   - If CGL is commercial system LOB (it is), redirects to QuickQuote_ClientSearch page
   - **CRITICAL:** This redirect likely prevents standard kill question modal for CGL in some scenarios

**Source:** ctlUWQuestionsPopup.ascx.vb (Lines 654-688)

**VB.NET Code:**
```vb
Protected Sub Page_Load(ByVal sender As Object, ByVal e As System.EventArgs) Handles Me.Load
    _script = DirectCast(Me.Page.Master, VelociRater).StartUpScriptManager

    If Not IsPostBack Then
        If String.IsNullOrWhiteSpace(Me.ReadOnlyPolicyIdAndImageNum) = True AndAlso String.IsNullOrWhiteSpace(Me.EndorsementPolicyIdAndImageNum) = True Then
            If Request.QueryString("newQuote") IsNot Nothing Then
                Dim lobID As Int32 = -1
                If Int32.TryParse(Request.QueryString("newQuote"), lobID) Then
                    If VR.Common.QuoteSearch.QuoteSearch.GetVrSupportedLobs().Values.Contains(lobID) Then
                        Dim agencyId As Integer = DirectCast(Me.Page.Master, VelociRater).AgencyID
                        If agencyId > 0 AndAlso qqHelper.IsAgencyIdInCancelledSessionList(agencyId.ToString) = True Then
                            Dim cancelledAgencyText As String = QuickQuoteHelperClass.CancelledAgencyBaseText()
                            _script.AddScriptLine("alert('New Business Quoting is not permitted on " & cancelledAgencyText & " agencies.');")
                        Else
                            isNewQuote = True
                            Me.NewQuoteRequestLOBID = lobID
                            PopulateQuestions(lobID.ToString())
                            If IFM.VR.Common.Helpers.GenericHelper.LOBRequiresEffectiveDateAtQuoteStart(NewQuoteRequestLOBType) = True Then
                                Me.hdnShowDatePickerOnPageLoad.Value = True
                            End If
                            If IFM.VR.Common.QuoteSearch.QQSearchResult.commSystemLobs.Contains(lobID.ToString()) Then
                                Response.Redirect(System.Configuration.ConfigurationManager.AppSettings("QuickQuote_ClientSearch") + "?newquote=" + Request.QueryString("newQuote"), True)
                                Return
                            End If
                        End If
                    Else
                        _script.AddScriptLine("alert('This line of business is not supported.');")
                    End If
                End If
            End If
        End If
    End If
End Sub
```

---

### 2.2 PopulateQuestions Method

**Method:** PopulateQuestions(LobId As String)  
**Called By:** Page_Load (Line 675)  
**Purpose:** Coordinates question loading and modal display

**Logic:**
1. Adds JavaScript variable with LOB ID: `var kqLobId = [LobId];`
2. Calls Loadquestions(LobId) to retrieve and bind CGL kill questions
3. Calls ShowPopup() to display modal

**Source:** ctlUWQuestionsPopup.ascx.vb (Lines 873-877)

**VB.NET Code:**
```vb
Public Sub PopulateQuestions(LobId As String)
    Dim _script = DirectCast(Me.Page.Master, VelociRater).StartUpScriptManager
    _script.AddVariableLine("var kqLobId = " + LobId + ";")
    Loadquestions(LobId)
    ShowPopup()
End Sub
```

---

### 2.3 Loadquestions Method

**Method:** Loadquestions(lobid As Int32)  
**Called By:** PopulateQuestions (Line 875)  
**Purpose:** Retrieves CGL kill questions from UWQuestions class and binds to Repeater control

---

**Logic Flow:**

1. **Question Retrieval** (Line 1027):
   - **Calls VR.Common.UWQuestions.UWQuestions.GetKillQuestions(lobid, EffectiveDate)**
   - For CGL: `GetKillQuestions(9, EffectiveDate)` returns list of 6 VRUWQuestion objects
   - Questions filtered by LOB ID = 9 and effective date

2. **Answer Matching** (Line 1043):
   - Calls SetKillQuestionAnswers(questions) to match existing responses if copied quote

3. **UI Binding** (Lines 1045-1046):
   - Sets Repeater1.DataSource = questions
   - Calls Repeater1.DataBind() to render questions in modal UI

4. **Visibility Control** (Lines 1048-1057):
   - Hides all LOB-specific sections (divFormType, divAddtionalAutoQuestions, etc.)
   - CGL has no additional sections visible (only kill questions display)

**Source:** ctlUWQuestionsPopup.ascx.vb (Lines 1008-1061)

**VB.NET Code:**
```vb
Private Sub Loadquestions(lobid As Int32)
    Dim questions As List(Of VRUWQuestion)
    If NewQuoteRequestLOBType <> QuickQuoteObject.QuickQuoteLobType.UmbrellaPersonal Then
        questions = VR.Common.UWQuestions.UWQuestions.GetKillQuestions(lobid, EffectiveDate)
    End If

    Select Case NewQuoteRequestLOBType
        Case QuickQuoteObject.QuickQuoteLobType.Farm
            questions.RemoveAt(questions.Count() - 1)
            Exit Select
        ' ... other LOB cases
    End Select

    SetKillQuestionAnswers(questions)

    Me.Repeater1.DataSource = questions
    Me.Repeater1.DataBind()

    Me.divFormType.Visible = False
    Me.divAddtionalAutoQuestions.Visible = False
    ' ... other visibility controls
End Sub
```

---

## 3.0 USER RESPONSE CAPTURE

### 3.1 Repeater Control Structure

**Control:** Repeater1  
**Purpose:** Dynamically renders each kill question with Yes/No radio buttons and additional info textbox

---

**Each Repeater Item Contains:**

- **radYes** (RadioButton) - User selects if answer is Yes
- **radNo** (RadioButton) - User selects if answer is No  
- **txtMoreInfo** (TextBox) - Required if radYes checked, accepts explanation text (max 249 characters)

**Source:** ctlUWQuestionsPopup.ascx (Markup file - referenced in code-behind Lines 1342-1344, 1813-1815)

---

### 3.2 Validation Requirements

**Client-Side Validation:**
- JavaScript ensures all questions have Yes or No selected before save
- JavaScript ensures txtMoreInfo has value if Yes selected

**Server-Side Validation (Lines 1345-1348):**
- Loops through each RepeaterItem
- Checks if (radYes.Checked = False AND radNo.Checked = False) → validation fails
- Checks if (radYes.Checked AND txtMoreInfo.Text is blank) → validation fails
- Sets shouldTryToSaveToQuoteObject = False if validation fails

**Source:** ctlUWQuestionsPopup.ascx.vb (Lines 1341-1349)

---

## 4.0 SAVE LOGIC (CGL-SPECIFIC)

### 4.1 btnSave_Click Event Handler

**Event Handler:** btnSave_Click  
**Trigger:** User clicks Save button after answering kill questions  
**Purpose:** Initiates save process by calling DoRepeaterSave

**Source:** ctlUWQuestionsPopup.ascx.vb (Line 1329-1330)

**VB.NET Code:**
```vb
Protected Sub btnSave_Click(sender As Object, e As EventArgs) Handles btnSave.Click
    DoRepeaterSave()
End Sub
```

---

### 4.2 DoRepeaterSave Method - CGL Path

**Method:** DoRepeaterSave()  
**Called By:** btnSave_Click  
**Purpose:** Validates responses, creates quote object, saves kill question answers to PolicyUnderwritings collection

---

**CGL-Specific Logic (Case 9):**

**Step 1: Initialize Quote Object** (Lines 1388-1406):
- If new quote (Me.Quote Is Nothing), calls CreateQuote(NewQuoteRequestLOBID) to create CGL quote
- Retrieves quote object: `VR.Common.QuoteSave.QuoteSaveHelpers.GetQuoteById(...)`
- Sets isNewQuote = True

**Step 2: Effective Date Handling** (Lines 1365-1385):
- Validates effective date against StopOnOrBeforeDate and StopOnOrAfterDate restrictions
- If date out of range, displays alert and exits without saving
- Sets qq.EffectiveDate = EffectiveDate (Line 1475)

**Step 3: Retrieve CGL Kill Questions** (Line 1493):
- **Calls VR.Common.UWQuestions.UWQuestions.GetKillQuestions(qq.LobId, qq.EffectiveDate)**
- For CGL: `GetKillQuestions(9, effectiveDate)` returns 6 kill questions

**Step 4: CGL Quote Configuration** (Lines 1627-1634, 1746-1748):
- **Case 9 (CGL) - Lines 1627-1634:** Initializes Locations collection for CGL quote
- **Case 9 (CGL) - Lines 1746-1748:** **Initializes PolicyUnderwritings collection**
  - **Calls SetPolicyUws(stateQuote, New List(Of QuickQuotePolicyUnderwriting))**
  - Clears any existing kill question answers

**Step 5: EPLI Default for CGL** (Lines 1701-1704):
- If CGL, calls `IFM.VR.Common.Helpers.CGL.EPLIHelper.Toggle_EPLI_Is_Applied(qq, True)`
- Sets Employment Practices Liability Insurance (EPLI) coverage to True by default

**Step 6: Loop Through Questions and Save Answers** (Lines 1808-1857):

For each RepeaterItem (each kill question):

1. **Get Question Object** (Line 1811):
   - `Dim question As VR.Common.UWQuestions.VRUWQuestion = questions(index)`

2. **Check if True UW Question** (Line 1812):
   - `If question.IsTrueUwQuestion Then` (all 6 CGL questions are True)

3. **Find Control References** (Lines 1813-1815):
   - radYes, radNo, txtMoreInfo from RepeaterItem

4. **Create PolicyUnderwriting Object** (Line 1817):
   - `Dim uw As New QuickQuote.CommonObjects.QuickQuotePolicyUnderwriting()`

5. **Set Question Identifiers** (Lines 1825-1829):
   - `uw.PolicyUnderwritingCodeId = question.PolicyUnderwritingCodeId` (9345-9350 for CGL)
   - `uw.PolicyUnderwritingLevelId = question.PolicyUnderwritingLevelId`
   - `uw.PolicyUnderwritingAnswerTypeId = question.PolicyUnderwritingAnswerTypeId`
   - `uw.PolicyUnderwritingExtraAnswerTypeId = question.PolicyUnderwritingExtraAnswerTypeId`
   - `uw.PolicyUnderwritingTabId = question.PolicyUnderwritingTabId`

6. **Set Answer Values Based on Radio Button Selection** (Lines 1830-1853):

   **If Yes Selected:**
   - `uw.PolicyUnderwritingAnswer = "1"`
   - `uw.PolicyUnderwritingAnswerTypeId = "0"`
   - `uw.PolicyUnderwritingExtraAnswer = txtMoreInfo.Text.Trim().ToMaxLength(249)`
   - `uw.PolicyUnderwritingExtraAnswerTypeId = 1` (1=TEXT, 2=Date, 3=Currency)
   - If txtMoreInfo is blank, sets cannotProceed = True (validation failure)

   **If No Selected:**
   - `uw.PolicyUnderwritingAnswerTypeId = "0"`
   - `uw.PolicyUnderwritingAnswer = "-1"`

7. **Add to Quote PolicyUnderwritings Collection** (Line 1854):
   - **`GetPolicyUws(stateQuote).Add(uw)`**
   - Adds QuickQuotePolicyUnderwriting object to stateQuote.PolicyUnderwritings list

8. **Increment Index** (Line 1857):
   - `index += 1` to move to next question

**Step 7: Save Quote and Redirect** (Lines following 1857):
- Saves quote object to database
- Redirects user to CGL quote page (VR3Cgl.aspx with quoteid parameter)

**Source:** ctlUWQuestionsPopup.ascx.vb (Lines 1331-1857, focusing on CGL Case 9 paths)

**VB.NET Code (CGL-Specific Sections):**
```vb
Private Sub DoRepeaterSave()
    ' ... validation and quote creation logic ...

    ' Line 1475: Set effective date
    qq.EffectiveDate = EffectiveDate

    ' Line 1493: Get CGL kill questions
    questions = VR.Common.UWQuestions.UWQuestions.GetKillQuestions(qq.LobId, qq.EffectiveDate)

    Select Case NewQuoteRequestLOBID
        ' ... other LOB cases ...
        
        Case 9 ' CGL (Lines 1627-1634 - location initialization)
            If qq.Locations Is Nothing Then
                qq.Locations = New List(Of QuickQuoteLocation)()
            End If
            If qq.Locations.Any() = False Then
                qq.Locations.Add(New QuickQuote.CommonObjects.QuickQuoteLocation())
            End If
        ' ... other cases ...
    End Select

    ' Line 1701-1704: Set EPLI default for CGL
    If NewQuoteRequestLOBType = QuickQuoteObject.QuickQuoteLobType.CommercialGeneralLiability Then
        IFM.VR.Common.Helpers.CGL.EPLIHelper.Toggle_EPLI_Is_Applied(qq, True)
    End If

    ' Multi-state quote loop
    Dim multiStateQuotes As List(Of QuickQuote.CommonObjects.QuickQuoteObject) = qqHelper.MultiStateQuickQuoteObjects(qq)
    For Each stateQuote As QuickQuote.CommonObjects.QuickQuoteObject In multiStateQuotes
        Select Case NewQuoteRequestLOBID
            ' ... other cases ...
            
            Case 9 ' CGL (Lines 1746-1748 - PolicyUnderwritings initialization)
                SetPolicyUws(stateQuote, New List(Of QuickQuotePolicyUnderwriting))
            ' ... other cases ...
        End Select

        ' Lines 1808-1857: Loop through kill questions and save answers
        For Each row As RepeaterItem In Me.Repeater1.Items
            Dim question As VR.Common.UWQuestions.VRUWQuestion = questions(index)
            If question.IsTrueUwQuestion Then
                Dim radYes As RadioButton = row.FindControl("radYes")
                Dim radNo As RadioButton = row.FindControl("radNo")
                Dim txtMoreInfo As TextBox = row.FindControl("txtMoreInfo")

                Dim uw As New QuickQuote.CommonObjects.QuickQuotePolicyUnderwriting()

                uw.PolicyUnderwritingCodeId = question.PolicyUnderwritingCodeId
                uw.PolicyUnderwritingLevelId = question.PolicyUnderwritingLevelId
                uw.PolicyUnderwritingAnswerTypeId = question.PolicyUnderwritingAnswerTypeId
                uw.PolicyUnderwritingExtraAnswerTypeId = question.PolicyUnderwritingExtraAnswerTypeId
                uw.PolicyUnderwritingTabId = question.PolicyUnderwritingTabId
                
                If radYes.Checked Then
                    uw.PolicyUnderwritingAnswer = "1"
                    uw.PolicyUnderwritingAnswerTypeId = "0"
                    uw.PolicyUnderwritingExtraAnswer = txtMoreInfo.Text.Trim().ToMaxLength(249)
                    uw.PolicyUnderwritingExtraAnswerTypeId = 1
                    If String.IsNullOrWhiteSpace(txtMoreInfo.Text) Then
                        cannotProceed = True
                    End If
                Else
                    If radNo.Checked Then
                        uw.PolicyUnderwritingAnswerTypeId = "0"
                        uw.PolicyUnderwritingAnswer = "-1"
                    Else
                        uw.PolicyUnderwritingAnswerTypeId = "0"
                        uw.PolicyUnderwritingAnswer = ""
                    End If
                End If
                
                GetPolicyUws(stateQuote).Add(uw)
            End If
            index += 1
        Next
    Next
    
    ' ... save quote and redirect logic ...
End Sub
```

---

## 5.0 EFFECTIVE DATE HANDLING

### 5.1 Effective Date Field

**Field:** txtUWQuestionsEffectiveDate  
**Purpose:** Captures policy effective date for CGL quote, used to filter kill questions and validate date restrictions

---

**Date Picker Configuration:**
- If CGL requires effective date at quote start (GenericHelper.LOBRequiresEffectiveDateAtQuoteStart returns True):
  - Sets hdnShowDatePickerOnPageLoad.Value = True
  - Forces date picker to popup on page load

**Source:** ctlUWQuestionsPopup.ascx.vb (Lines 676-679)

---

### 5.2 Effective Date Validation

**Validation Logic (Lines 1365-1385):**

1. **Date Parsing:**
   - Attempts to parse entered date: `DateTime.TryParse(EffectiveDate, effDate)`

2. **StopOnOrBeforeDate Check:**
   - If StopOnOrBeforeDate is set for CGL and effective date <= restriction date:
   - Displays alert: `alert('[StopOnOrBeforeDateMsg for CGL]')`
   - Returns without saving (Line 1371)

3. **StopOnOrAfterDate Check:**
   - If StopOnOrAfterDate is set for CGL and effective date >= restriction date:
   - Displays alert: `alert('[StopOnOrAfterDateMsg for CGL]')`
   - Returns without saving (Line 1379)

4. **Set to Quote Object:**
   - If validation passes, sets `qq.EffectiveDate = EffectiveDate` (Line 1475)

**Source:** ctlUWQuestionsPopup.ascx.vb (Lines 1365-1385, 1475)

---

## 6.0 UNDERWRITINGQUESTIONSSERVICE REFERENCE

**NOTE:** The ctlUWQuestionsPopup control does NOT use UnderwritingQuestionsService for CGL kill questions. It uses direct calls to UWQuestions.GetKillQuestions method instead.

### 6.1 UnderwritingQuestionsService Methods (Reference Only)

**GetQuestions Method:**
- **Purpose:** Retrieves questions filtered by LOB, governing state, type filters
- **NOT USED for CGL kill questions in ctlUWQuestionsPopup**
- Referenced in commented-out code for PPA Ohio (Lines 1477-1491)

**SaveAnswers Method:**
- **Purpose:** Saves user responses to quote PolicyUnderwritings collection
- **NOT USED for CGL kill questions in ctlUWQuestionsPopup**
- ctlUWQuestionsPopup implements its own save logic in DoRepeaterSave

**Filter Methods:**
- Filter_KillOnly: Removes non-kill questions
- Filter_GoverningState: Filters by governing state
- Filter_ExcludeUnmapped: Excludes questions not mapped to PolicyUnderwritingCodeId
- Filter_MinimumEffectiveDate: Filters by minimum effective date

**Source:** UnderwritingQuestionsService.vb (Lines 120-450)

---

## 7.0 DATA STORAGE

### 7.1 QuickQuoteObject.PolicyUnderwritings Collection

**Property:** stateQuote.PolicyUnderwritings  
**Type:** List(Of QuickQuotePolicyUnderwriting)  
**Purpose:** Stores all kill question responses for CGL quote

---

**Each PolicyUnderwriting Object Contains:**

- **PolicyUnderwritingCodeId:** Question identifier (9345-9350 for CGL)
- **PolicyUnderwritingAnswer:** User response ("1" = Yes, "-1" = No, "" = not answered)
- **PolicyUnderwritingAnswerTypeId:** "0" (standard answer type)
- **PolicyUnderwritingExtraAnswer:** Additional info text if Yes selected (max 249 characters)
- **PolicyUnderwritingExtraAnswerTypeId:** "1" if additional info provided (1=TEXT, 2=Date, 3=Currency)
- **PolicyUnderwritingLevelId:** Level identifier from question definition
- **PolicyUnderwritingTabId:** Tab identifier from question definition

**Storage Location:** Database table (likely PolicyUnderwriting or similar) via QuoteSaveHelpers

---

## 8.0 CROSS-MODULE INTERACTIONS

### 8.1 CGL Quote Page Redirect

**Trigger:** After kill questions saved successfully  
**Target Module:** VR3Cgl.aspx (CGL quote page)  
**Data Passed:** quoteid parameter with newly created quote ID  
**Purpose:** User proceeds to CGL Coverage page after answering kill questions

**Source:** ctlUWQuestionsPopup.ascx.vb (Lines 893-1006 - RedirectToEditPages method)

---

### 8.2 Commercial Client Search Redirect

**Trigger:** If CGL is identified as commercial system LOB during Page_Load  
**Target Module:** QuickQuote_ClientSearch page  
**Data Passed:** newquote parameter with LOB ID (9 for CGL)  
**Purpose:** Some CGL quotes may route through client search workflow instead of standard kill question modal

**Source:** ctlUWQuestionsPopup.ascx.vb (Lines 680-683)

---

## 9.0 EPLI COVERAGE DEFAULT LOGIC

### 9.1 EPLIHelper.Toggle_EPLI_Is_Applied

**Method Call:** IFM.VR.Common.Helpers.CGL.EPLIHelper.Toggle_EPLI_Is_Applied(qq, True)  
**Trigger:** After CGL quote created, before saving kill questions  
**Purpose:** Enables Employment Practices Liability Insurance (EPLI) coverage by default for CGL quotes  
**Logic:** Checks if EPLI is allowed for quote class codes, sets coverage to True if applicable

**Source:** ctlUWQuestionsPopup.ascx.vb (Lines 1701-1704)

---

## 10.0 EVENT HANDLER SUMMARY

### Event Handler List

---

### Event: Page.Load
- **Handler:** Page_Load
- **Trigger:** User navigates to VR3Cgl.aspx with newQuote=9 query string
- **Logic:** Detects new CGL quote, validates agency, calls PopulateQuestions(9) to load kill questions, triggers modal display
- **Source:** ctlUWQuestionsPopup.ascx.vb (Lines 654-688)

---

### Event: btnSave.Click
- **Handler:** btnSave_Click
- **Trigger:** User clicks Save button after answering kill questions
- **Logic:** Calls DoRepeaterSave() to validate responses, create quote, save answers to PolicyUnderwritings
- **Source:** ctlUWQuestionsPopup.ascx.vb (Lines 1329-1330)

---

## 11.0 METHOD SUMMARY

### Method List

---

### Method: GetCGLUnderwritingQuestions
- **Class:** VR.Common.UWQuestions.UWQuestions
- **Purpose:** Defines 6 CGL kill questions with PolicyUnderwritingCodeIds 9345-9350
- **Return:** List(Of VRUWQuestion)
- **Source:** UWQuestions.vb (Lines 961-1009)

---

### Method: PopulateQuestions
- **Class:** ctlUWQuestionsPopup
- **Purpose:** Coordinates question loading and modal display for CGL
- **Parameters:** LobId As String (value: "9" for CGL)
- **Logic:** Calls Loadquestions, then ShowPopup
- **Source:** ctlUWQuestionsPopup.ascx.vb (Lines 873-877)

---

### Method: Loadquestions
- **Class:** ctlUWQuestionsPopup
- **Purpose:** Retrieves CGL kill questions, matches existing answers, binds to Repeater control
- **Parameters:** lobid As Int32 (value: 9 for CGL)
- **Logic:** Calls UWQuestions.GetKillQuestions(9, EffectiveDate), sets Repeater1 data source, data binds
- **Source:** ctlUWQuestionsPopup.ascx.vb (Lines 1008-1061)

---

### Method: DoRepeaterSave
- **Class:** ctlUWQuestionsPopup
- **Purpose:** Validates responses, creates CGL quote, saves kill question answers to PolicyUnderwritings
- **CGL-Specific Logic:** Case 9 initializes Locations and PolicyUnderwritings, sets EPLI default, loops through questions and creates QuickQuotePolicyUnderwriting objects
- **Source:** ctlUWQuestionsPopup.ascx.vb (Lines 1331-2000+, CGL paths at 1627-1634, 1701-1704, 1746-1748, 1808-1857)

---

### Method: CreateQuote
- **Class:** ctlUWQuestionsPopup
- **Purpose:** Creates new CGL quote in database
- **Parameters:** lobID As Int32 (value: 9 for CGL)
- **Return:** Int32 (new quote ID)
- **Logic:** Calls QuoteSaveHelpers.CreateNewQuote with CGL LOB ID
- **Source:** ctlUWQuestionsPopup.ascx.vb (Lines 879-890)

---

### Method: RedirectToEditPages
- **Class:** ctlUWQuestionsPopup
- **Purpose:** Redirects user to CGL quote page after kill questions saved
- **Parameters:** lobid As Int32 (9), newQuoteId As Int32
- **CGL Logic:** Case 9 redirects to QuickQuote_CGL_Quote_NewLook URL with quoteid parameter
- **Source:** ctlUWQuestionsPopup.ascx.vb (Lines 893-1006)

---

### Method: SetKillQuestionAnswers
- **Class:** ctlUWQuestionsPopup
- **Purpose:** Matches existing kill question answers to question list (for copied quotes)
- **Parameters:** questions As List(Of VRUWQuestion)
- **Logic:** Loops through questions, finds matching PolicyUnderwriting records, sets QuestionAnswerYes/No properties
- **Source:** Referenced at Line 1043 (method implementation not in extracted code sections)

---

### Method: SetPolicyUws
- **Class:** ctlUWQuestionsPopup
- **Purpose:** Initializes or clears PolicyUnderwritings collection for state quote
- **Parameters:** stateQuote As QuickQuoteObject, policyUws As List(Of QuickQuotePolicyUnderwriting)
- **CGL Usage:** Called at Line 1748 with new empty list to clear existing kill questions
- **Source:** Referenced at Line 1748 (method implementation not in extracted code sections)

---

## 12.0 VALIDATION RULES

### 12.1 Client-Side Validation

**JavaScript Validation (Referenced, not extracted):**
- Ensures all 6 questions have Yes or No selected
- Ensures additional info field has value if Yes selected
- Prevents save until all validations pass

**Source:** ctlUWQuestionsPopup.ascx (Client-side JavaScript - not extracted in code-behind analysis)

---

### 12.2 Server-Side Validation

**Validation Logic (Lines 1341-1349):**

**Rule 1: All Questions Must Be Answered**
- **Condition:** For each question, either radYes.Checked OR radNo.Checked must be True
- **Implementation:** Loops through Repeater1.Items, checks radio button states
- **Failure Action:** Sets shouldTryToSaveToQuoteObject = False, exits loop
- **No Error Message:** Validation prevents save but doesn't display explicit error message in extracted code

**Rule 2: Additional Info Required for Yes Responses**
- **Condition:** If radYes.Checked = True, then txtMoreInfo.Text must not be blank
- **Implementation:** Checks `radYes.Checked And String.IsNullOrWhiteSpace(txtMoreInfo.Text)`
- **Failure Action:** Sets shouldTryToSaveToQuoteObject = False, exits loop
- **No Error Message:** Validation prevents save but doesn't display explicit error message in extracted code

**Rule 3: Effective Date Range Validation**
- **Condition:** Effective date must be within allowed date range (StopOnOrBeforeDate, StopOnOrAfterDate)
- **Implementation:** DateTime.TryParse validation, comparison against date restrictions (Lines 1365-1385)
- **Failure Action:** Displays JavaScript alert with date restriction message, returns without saving
- **Error Message:** Alert text from StopOnOrBeforeDateMsg or StopOnOrAfterDateMsg methods

**Source:** ctlUWQuestionsPopup.ascx.vb (Lines 1341-1349, 1365-1385)

---

## 13.0 ALERTS AND MESSAGES

### 13.1 Cancelled Agency Alert

**Trigger:** Agency ID is in cancelled session list during Page_Load  
**Alert Text:** **"New Business Quoting is not permitted on [cancelled agency text] agencies."**  
**Alert Type:** JavaScript alert  
**Source:** ctlUWQuestionsPopup.ascx.vb (Lines 670-671)

---

### 13.2 Unsupported LOB Alert

**Trigger:** LOB ID parsed from query string is not in supported LOBs list  
**Alert Text:** **"This line of business is not supported."**  
**Alert Type:** JavaScript alert  
**Source:** ctlUWQuestionsPopup.ascx.vb (Line 686)

---

### 13.3 Effective Date Restriction Alerts

**Trigger:** Effective date violates StopOnOrBeforeDate or StopOnOrAfterDate restrictions  
**Alert Text:** Dynamic text from StopOnOrBeforeDateMsg(LOBId) or StopOnOrAfterDateMsg(LOBId) methods  
**Alert Type:** JavaScript alert  
**Source:** ctlUWQuestionsPopup.ascx.vb (Lines 1370, 1379)

---

### 13.4 Invalid Governing State Alert

**Trigger:** Governing state dropdown selection is invalid (SelectedValue < 1)  
**Alert Text:** **"Invalid Governing State Selection"**  
**Alert Type:** VRScript.ShowAlert method  
**Source:** ctlUWQuestionsPopup.ascx.vb (Line 1458)

---

## 14.0 SOURCE CODE DETAILS

**Primary Locations:**

**Question Definition:**  
UWQuestions.vb Lines 961-1009 (GetCGLUnderwritingQuestions function)

**Modal Trigger & Question Loading:**  
ctlUWQuestionsPopup.ascx.vb Lines 654-688 (Page_Load), Lines 873-877 (PopulateQuestions), Lines 1008-1061 (Loadquestions)

**Save Logic (CGL Case 9):**  
ctlUWQuestionsPopup.ascx.vb Lines 1329-1330 (btnSave_Click), Lines 1331-1857 (DoRepeaterSave with CGL paths at 1627-1634, 1701-1704, 1746-1748, 1808-1857)

**Effective Date Handling:**  
ctlUWQuestionsPopup.ascx.vb Lines 676-679 (date picker config), Lines 1365-1385 (date validation), Line 1475 (set effective date)

**Secondary Locations:**

**UnderwritingQuestionsService (Reference Only - Not Used for CGL):**  
UnderwritingQuestionsService.vb Lines 120-450 (GetQuestions, SaveAnswers, Filter methods)

**External Dependencies:**

QuickQuoteObject class (quote data structure)  
QuickQuotePolicyUnderwriting class (answer data structure)  
VR.Common.QuoteSave.QuoteSaveHelpers (quote creation and retrieval)  
IFM.VR.Common.Helpers.CGL.EPLIHelper (EPLI default coverage logic)

---

## 15.0 CODE-BEHIND PATTERNS OBSERVED

### 15.1 Shared Control Pattern

**Pattern:** ctlUWQuestionsPopup is used by ALL LOBs (HOM, PPA, DFR, WCP, CGL, BOP, CAP, etc.)  
**CGL Implementation:** Uses Select Case statements with `Case 9` for CGL-specific logic  
**Benefit:** Centralized kill question modal logic, LOB-specific behavior via case statements  
**Maintenance Risk:** Changes to shared control affect all LOBs - careful testing required

---

### 15.2 Direct Method Call Pattern (Not Service-Based)

**Pattern:** ctlUWQuestionsPopup calls `UWQuestions.GetKillQuestions(lobid, EffectiveDate)` directly  
**Alternative:** UnderwritingQuestionsService exists but is NOT used for kill questions in this control  
**Reason:** Legacy implementation predates UnderwritingQuestionsService, commented code shows PPA Ohio uses service  
**Implication:** Service may be newer pattern, but CGL still uses direct method call

---

### 15.3 Multi-State Quote Support

**Pattern:** DoRepeaterSave loops through multiStateQuotes collection  
**CGL Usage:** Gets multiStateQuotes via `qqHelper.MultiStateQuickQuoteObjects(qq)`  
**Purpose:** Saves kill question answers to each state quote in multi-state scenarios  
**Logic:** For Each stateQuote loop (Line 1715), saves same answers to all state quotes

---

### 15.4 Repeater Data Binding Pattern

**Pattern:** Questions loaded into List(Of VRUWQuestion), bound to Repeater1 control  
**UI Generation:** Each question dynamically rendered with radYes, radNo, txtMoreInfo controls  
**Save Process:** Loops through Repeater1.Items, uses FindControl to get radio/textbox references  
**Benefit:** Dynamic UI generation based on question count, no hardcoded question fields

---

### 15.5 Effective Date Filter Pattern

**Pattern:** GetKillQuestions accepts EffectiveDate parameter to filter questions  
**Purpose:** Some questions may have MinimumEffectiveDate restrictions  
**CGL Application:** CGL questions (9345-9350) appear to be active for all effective dates (no date restrictions observed in definition)  
**Future-Proofing:** Pattern supports date-based question activation if needed

---

## End of Code-Behind Extraction Findings
