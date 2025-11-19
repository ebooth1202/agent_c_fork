# BOP Code-Behind Extraction Findings

**Extraction Date:** 2024-12-19  
**LOB:** BOP (Business Owners Policy)  
**Specialist:** Cody (Code-Behind & Cross-Module Specialist)  
**Files Analyzed:** 9 code-behind files + 2 JavaScript files  
**Event Handlers Documented:** 25+  
**Methods Analyzed:** 40+  
**Cross-Module Interactions:** 12

**Dependencies:**
- Read Utah's UI findings: //ifi/lob_analysis/bop/extraction/ui_findings.md (95+ fields)
- Read Dana's data findings: //ifi/lob_analysis/bop/extraction/data_access_findings.md (14 operations)
- Read Connie's config findings: //ifi/lob_analysis/bop/extraction/config_findings.md (88+ options)

---

## 1. Event Handlers: Location-Level Coverages

### File: ctl_BOP_Location_Coverages.ascx.vb
**Path:** //ifi/source-code/.../VR Commercial/Quote/BOP/Locations/ctl_BOP_Location_Coverages.ascx.vb  
**Purpose:** Location-level optional coverages (Equipment Breakdown, Money/Securities, Outdoor Signs, Wind/Hail)

### Event: chkEquipmentBreakdown.Change
- **Handler:** JavaScript Bop.CoverageCheckboxChanged()
- **Trigger:** User checks/unchecks **"Equipment Breakdown"** checkbox
- **Logic:** Shows/hides ddlEquipmentBreakdownDeductible dropdown row
- **Source:** ctl_BOP_Location_Coverages.ascx.vb (Lines 43-49, 233-235)

```vb
' AddScriptWhenRendered() - Lines 43-49
If Me.Quote IsNot Nothing AndAlso QuickQuote.CommonMethods.QuickQuoteHelperClass.IsValidEffectiveDateForMBREquipmentBreakdownVersion(Me.Quote.EffectiveDate) = True Then
    'EB MBR doesn't use dropdown
Else
    chkEquipmentBreakdown.Attributes.Add("onchange", "Bop.CoverageCheckboxChanged('" & chkEquipmentBreakdown.ClientID & "','" & trEquipmentBreakdownRow.ClientID & "','','');")
End If
```

**Business Logic:**
- **MBR Version Check (Lines 56-89):** If effective date >= MBR Equipment Breakdown version, checkbox always checked & disabled with message "Equipment Breakdown is required for BOP policies. The premium is included in the quote."
- **Pre-MBR Version:** Checkbox optional, shows deductible dropdown if checked

---

### Event: chkMoneySecuritiesONPremises.Change
- **Handler:** JavaScript Bop.CoverageCheckboxChanged()
- **Trigger:** User checks/unchecks **"Money and Securities ON Premises"** checkbox
- **Logic:** Shows/hides txtMoneySecuritiesONPremisesLimit textbox row with confirm dialog
- **Source:** ctl_BOP_Location_Coverages.ascx.vb (Lines 50, 236)

```vb
chkMoneySecuritiesONPremises.Attributes.Add("onchange", "Bop.CoverageCheckboxChanged('" & chkMoneySecuritiesONPremises.ClientID & "','" & trMoneySecuritiesONPremisesRow.ClientID & "','','');")
```

**Validation Rule:** Total Limit must be > $10,000 (Line 188)

---

### Event: chkMoneySecuritiesOFFPremises.Change
- **Handler:** JavaScript Bop.CoverageCheckboxChanged()
- **Trigger:** User checks/unchecks **"Money and Securities OFF Premises"** checkbox
- **Logic:** Shows/hides txtMoneySecuritiesOFFPremisesLimit textbox row with confirm dialog
- **Source:** ctl_BOP_Location_Coverages.ascx.vb (Lines 51, 237)

**Validation Rule:** Total Limit must be > $5,000 (Line 201)

---

### Event: chkOutdoorSigns.Change
- **Handler:** JavaScript Bop.CoverageCheckboxChanged()
- **Trigger:** User checks/unchecks **"Outdoor Signs"** checkbox
- **Logic:** Shows/hides txtOutdoorSignsLimit textbox row with confirm dialog
- **Source:** ctl_BOP_Location_Coverages.ascx.vb (Lines 52, 238)

**Validation Rule:** Total Limit must be > $10,000 (Line 216)

---

### Event: lnkSave.Click
- **Handler:** lnkSave_Click()
- **Trigger:** User clicks **"Save"** link button
- **Logic:** Calls Me.Save_FireSaveEvent() to persist location coverage data
- **Source:** ctl_BOP_Location_Coverages.ascx.vb (Lines 258-259)

---

### Event: lnkClear.Click
- **Handler:** lnkClear_Click()
- **Trigger:** User clicks **"Clear"** link button (with confirm dialog)
- **Logic:** Unchecks all coverages, clears all textbox values, hides all data rows
- **Source:** ctl_BOP_Location_Coverages.ascx.vb (Lines 261-281)

```vb
chkEquipmentBreakdown.Checked = False
ddlEquipmentBreakdownDeductible.SelectedIndex = -1
trEquipmentBreakdownRow.Visible = False
' ... repeats for Money/Securities ON, OFF, Outdoor Signs
```

---

## 2. Event Handlers: Application Building Details

### File: ctl_BOP_App_Building.ascx.vb
**Path:** //ifi/source-code/.../VR Commercial/Application/BOP/ctl_BOP_App_Building.ascx.vb  
**Purpose:** Building-level Application page data (Loss Payees, Additional Interests, building update years)

### Event: Page_Load
- **Handler:** Page_Load()
- **Trigger:** Page initialization
- **Logic:** No postback-specific logic (VRControlBase handles populate)
- **Source:** ctl_BOP_App_Building.ascx.vb (Line 169)

---

### Event: lnkSave.Click
- **Handler:** lnkSave_Click()
- **Trigger:** User clicks **"Save"** link button
- **Logic:** Calls Save_FireSaveEvent() to persist building data and Additional Interests
- **Source:** ctl_BOP_App_Building.ascx.vb (Lines 171-173)

**Key Business Logic in Save() Method (Lines 85-141):**
1. **Building Update Years:** Saves txtYearRoofUpdated, txtYearPlumbingUpdated, txtYearWiringUpdated, txtYearHeatUpdated to MyBuilding.Updates
2. **Building Loss Payee AI (Lines 99-123):** If ddlBuildingLimitLossPayeeName selected:
   - Gets/creates Additional Interest with description "Building"
   - Copies name/address from Quote.AdditionalInterests by ListId
   - Sets TypeId, ATIMA/ISAOA flags from dropdowns
3. **Personal Property Loss Payee AI (Lines 125-141):** If ddlPersonalPropertyLimitLossPayeeName selected:
   - Gets/creates Additional Interest with description "Business Personal Property"
   - Copies name/address from Quote.AdditionalInterests by ListId
   - Sets TypeId, ATIMA/ISAOA flags from dropdowns

---

## 3. Event Handlers: NAICS Code Lookup

### File: ctl_BOP_NaicsCode.ascx.vb
**Path:** //ifi/source-code/.../VR Commercial/Application/BOP/ClassCode/ctl_BOP_NaicsCode.ascx.vb  
**Purpose:** NAICS code lookup integration (NewCo only)

### Event: Page_Load
- **Handler:** Page_Load()
- **Trigger:** Page initialization
- **Logic:** If NOT NewCo company, hide entire control
- **Source:** ctl_BOP_NaicsCode.ascx.vb (Lines 53-57)

```vb
Protected Sub Page_Load(ByVal sender As Object, ByVal e As System.EventArgs) Handles Me.Load
    If Not IsNewCo() Then
        Me.Visible = False
    End If
End Sub
```

---

### Event: btnNaicsSearch.Click
- **Handler:** btnClassCodeLookup_Click()
- **Trigger:** User clicks **"NAICS Code Lookup"** button
- **Logic:** Shows ctl_BOP_NaicsCodeLookup modal popup
- **Source:** ctl_BOP_NaicsCode.ascx.vb (Lines 72-74)

**JavaScript Integration:**
- VRScript.AddScriptLine() disables txtNaicsCode and txtNaicsDescription (read-only display fields)
- Button click opens popup via VRNaicsCode.PerformNaicsCodeLookup() JavaScript function

---

### Event: lnkBtnSave.Click
- **Handler:** lnkSave_Click()
- **Trigger:** User clicks **"Save"** link button
- **Logic:** Saves txtNaicsCode.Text to Quote.Policyholder.Name.NAICS
- **Source:** ctl_BOP_NaicsCode.ascx.vb (Lines 70-72, 59-64)

```vb
Public Overrides Function Save() As Boolean
    If Quote IsNot Nothing AndAlso Quote.Policyholder IsNot Nothing Then
        Quote.Policyholder.Name.NAICS = Me.txtNaicsCode.Text
    End If
End Function
```

---

## 4. Event Handlers: UW Questions

### File: ctlCommercialUWQuestionList.ascx.vb
**Path:** //ifi/source-code/.../VR Commercial/Application/BOP/ctlCommercialUWQuestionList.ascx.vb  
**Purpose:** UW questions repeater, program-based section visibility

### Event: Page_Load
- **Handler:** Page_Load()
- **Trigger:** Page initialization
- **Logic:** No explicit logic (Populate() called by workflow control)
- **Source:** ctlCommercialUWQuestionList.ascx.vb (Lines 217-221)

---

### Event: btnSubmit.Click
- **Handler:** btnSubmit_Click()
- **Trigger:** User clicks **"Submit"** or **"Go To Application"** buttons
- **Logic:** Calls Save_FireSaveEvent() to persist UW question answers
- **Source:** ctlCommercialUWQuestionList.ascx.vb (Lines 239-247)

**Business Logic:**
- If btnGoToApp clicked AND validation passes: Fire_BroadcastWorkflowChangeRequestEvent() to navigate to Application module

---

### File: ctlCommercialUWQuestionItem.ascx.vb
**Path:** //ifi/source-code/.../VR Commercial/Application/BOP/ctlCommercialUWQuestionItem.ascx.vb  
**Purpose:** Radio button event handling for individual UW questions

### Event: Radio Button Selection (rbYes/rbNo)
- **Handler:** Save() method (iterates repeater items)
- **Trigger:** User selects Yes or No radio button
- **Logic:** Saves answer to Quote.PolicyUnderwritings collection
- **Source:** ctlCommercialUWQuestionItem.ascx.vb (Lines 38-137)

**Answer Values:**
- rbYes.Checked → PolicyUnderwritingAnswer = "1"
- rbNo.Checked → PolicyUnderwritingAnswer = "-1"
- Neither checked → Not saved (question unanswered)

**Additional Info:**
- txtUWQDescription.Text saved to PolicyUnderwritingExtraAnswer (revealed if Yes selected)

**Special Logic - CGL Contractors Section (Lines 77-132):**
- If contractors section NOT visible: Auto-answer contractor questions (DiamondCodes 9257, 9258, 9259, 9260, 9261, 9038) to "No" (-1)
- Prevents orphaned Yes answers when contractor classifications removed

---

## 5. Dropdown Population Logic

### File: ctl_BOP_Location_Coverages.ascx.vb

### Method: LoadStaticData()
- **Purpose:** Populate Wind/Hail Deductible dropdown
- **Logic:** Calls QQHelper.LoadStaticDataOptionsDropDown() for ddlWindHail
- **Source:** ctl_BOP_Location_Coverages.ascx.vb (Lines 146-158)

```vb
Public Overrides Sub LoadStaticData()
    QQHelper.LoadStaticDataOptionsDropDown(Me.ddlWindHail, QuickQuoteHelperClass.QuickQuoteClassName.QuickQuoteLocation, QuickQuoteHelperClass.QuickQuotePropertyName.WindHailDeductibleLimitId, QuickQuoteStaticDataOption.SortBy.None, Me.Quote.LobType)
    
    Dim NAOption As ListItem = ddlWindHail.Items.FindByText("N/A")
    If OnePctWindHailLessorsRiskHelper.IsOnePctWindHailLessorsRiskAvailable(Quote) Then
        Dim removeNAWindHailOption As Boolean = OnePctWindHailLessorsRiskHelper.CheckWindHailLessorsRisk(Quote, LocationIndex)
        If removeNAWindHailOption Then
            If NAOption IsNot Nothing Then ddlWindHail.Items.Remove(NAOption)
        End If
    End If
End Sub
```

**Business Logic:** Removes "N/A" option for Wind/Hail if lessor's risk detected

---

### File: ctl_BOP_App_Building.ascx.vb

### Method: LoadPayeeDDLs()
- **Purpose:** Populate Building and Personal Property Loss Payee dropdowns
- **Logic:** Reads Quote.AdditionalInterests collection, adds ListItems to ddlBuildingLimitLossPayeeName and ddlPersonalPropertyLimitLossPayeeName
- **Source:** ctl_BOP_App_Building.ascx.vb (Lines 42-72)

```vb
Private Sub LoadPayeeDDLs()
    ddlBuildingLimitLossPayeeName.Items.Clear()
    ddlPersonalPropertyLimitLossPayeeName.Items.Clear()
    
    ' Add "N/A" option
    Dim li As New ListItem()
    li.Text = "N/A"
    li.Value = ""
    ddlBuildingLimitLossPayeeName.Items.Add(li)
    ' ... repeat for PersonalProperty dropdown
    
    ' Load from Quote.AdditionalInterests
    If Quote IsNot Nothing AndAlso Quote.AdditionalInterests IsNot Nothing Then
        For Each ai As QuickQuote.CommonObjects.QuickQuoteAdditionalInterest In Quote.AdditionalInterests
            li = New ListItem
            li.Text = ai.Name.DisplayName
            li.Value = ai.ListId
            ddlBuildingLimitLossPayeeName.Items.Add(li)
            ' ... repeat for PersonalProperty dropdown
        Next
    End If
End Sub
```

**Data Source:** Quote.AdditionalInterests collection (populated from user entries in Additional Insured/Interest sections)

---

### File: BOPBuilding.js (JavaScript)

### Function: BopBuilding.populateClassifications()
- **Purpose:** Populate building classification dropdown based on program type
- **Trigger:** User selects program type dropdown
- **Logic:** Ajax call to ifm.vr.vrdata.BopBuildingClassifications.searchClassifications(programType)
- **Source:** BOPBuilding.js (Lines 11-36)

```javascript
this.populateClassifications = function (ddprogramType, ddClassification, txtClassCode) {
    $('#' + ddClassification).empty();
    $('#' + txtClassCode).val('');
    var programType = $('#' + ddprogramType).val();
    
    ifm.vr.vrdata.BopBuildingClassifications.searchClassifications(programType, function (data) {
        if (data) {
            $("<option />", {val: "", text: ""}).appendTo($('#' + ddClassification));
            $(data).each(function () {
                $("<option />", {
                    val: this.Value,
                    text: this.Key
                }).appendTo($('#' + ddClassification));
            });
        }
    });
};
```

**Cross-Reference:** Dana documented BOP.ClassificationHelper.GetProgramNameByClassCode() database query

---

### Function: BopBuilding.populateClassCode()
- **Purpose:** Populate class code textbox based on classification dropdown selection
- **Trigger:** User selects classification dropdown
- **Logic:** Extracts class code from dropdown value (format: "ClassCode-Description")
- **Source:** BOPBuilding.js (Lines 38-44)

```javascript
this.populateClassCode = function (ddClassification, txtClassCode) {
    var selectedClassification = $('#' + ddClassification).val();
    if (selectedClassification.length > 0)
        $('#' + txtClassCode).val(selectedClassification.split('-')[0]);
    else
        $('#' + txtClassCode).val('');
};
```

---

## 6. Business Logic Methods

### File: ctl_BOP_Location_Coverages.ascx.vb

### Method: Populate()
- **Purpose:** Load location coverage data from Quote object into UI controls
- **Logic:** Retrieves Quote.Locations(LocationIndex) data, sets checkbox/dropdown/textbox values
- **Source:** ctl_BOP_Location_Coverages.ascx.vb (Lines 55-144)

**Key Logic:**
1. **Equipment Breakdown MBR Check (Lines 56-89):**
   - If IsValidEffectiveDateForMBREquipmentBreakdownVersion() = True: Always checked, disabled, no dropdown
   - If False: Optional coverage, shows deductible dropdown if checked
2. **Money/Securities ON/OFF (Lines 91-112):** Checks if limit IsNumeric, sets checkbox & textbox
3. **Outdoor Signs (Lines 114-123):** Checks if limit IsNumeric, sets checkbox & textbox
4. **Wind/Hail Deductible (Line 125):** Sets dropdown from loc.WindHailDeductibleLimitId

---

### Method: Save()
- **Purpose:** Persist location coverage data from UI controls to Quote object
- **Logic:** Updates Quote.Locations(LocationIndex) properties based on checkbox states
- **Source:** ctl_BOP_Location_Coverages.ascx.vb (Lines 160-229)

**Key Logic:**
1. **Equipment Breakdown (Lines 172-180):**
   - If MBR version: Set loc.EquipmentBreakdownDeductibleId = DefaultMBREquipmentBreakdownDeductibleId()
   - If pre-MBR: Set loc.EquipmentBreakdownDeductibleId = ddlEquipmentBreakdownDeductible.SelectedValue
   - If unchecked: Set loc.EquipmentBreakdownDeductibleId = ""
2. **Money/Securities ON (Lines 182-189):**
   - If checked: Set loc.MoneySecuritiesOnPremises = txtMoneySecuritiesONPremisesLimit.Text (or "0" if empty)
   - If unchecked: Set loc.MoneySecuritiesOnPremises = ""
3. **Money/Securities OFF (Lines 191-198):** Similar logic for OFF premises
4. **Outdoor Signs (Lines 200-207):** Similar logic for Outdoor Signs
5. **Wind/Hail (Line 209):** Set loc.WindHailDeductibleLimitId = ddlWindHail.SelectedValue

---

### File: ctl_BOP_App_Building.ascx.vb

### Method: Populate()
- **Purpose:** Load building data from Quote object into UI controls
- **Logic:** Retrieves Quote.Locations(LocationIndex).Buildings(BuildingIndex) data
- **Source:** ctl_BOP_App_Building.ascx.vb (Lines 76-164)

**Key Logic:**
1. **Building Header (Line 77):** lblAccordHeader.Text = "Building #{0} - {1}" (BuildingIndex + 1, Description)
2. **Building/Personal Property Limits (Lines 78-79):** Display from MyBuilding.Limit, MyBuilding.PersonalPropertyLimit
3. **Update Years (Lines 82-87):** txtYearRoofUpdated, txtYearPlumbingUpdated, txtYearWiringUpdated, txtYearHeatUpdated
4. **NewCo vs OldCo (Lines 89-107):** If IsNewCo(), show read-only NewCo fields (square feet, year built, stories); else show editable OldCo fields
5. **Loss Payee Dropdowns (Line 127):** Calls LoadPayeeDDLs() to populate from Quote.AdditionalInterests
6. **Building Additional Interest (Lines 143-146):** Gets AI with description "Building", calls SetBuildingAdditionalInterestFieldsFromAI()
7. **Personal Property Additional Interest (Lines 160-163):** Gets AI with description "Business Personal Property", calls SetPersonalPropertyAdditionalInterestFieldsFromAI()

---

### Method: SetBuildingAdditionalInterestFieldsFromAI()
- **Purpose:** Populate Building Loss Payee dropdowns from Additional Interest object
- **Logic:** Sets ddlBuildingLimitLossPayeeName, ddlBuildingLimitLossPayeeType, ddlBuildingLimitATMA from AI properties
- **Source:** ctl_BOP_App_Building.ascx.vb (Lines 233-264)

**ATIMA/ISAOA Logic:**
- Both True → ddlBuildingLimitATMA.SelectedValue = "3"
- ATIMA True only → "1"
- ISAOA True only → "2"
- Both False → "0"

---

### Method: SetPersonalPropertyAdditionalInterestFieldsFromAI()
- **Purpose:** Populate Personal Property Loss Payee dropdowns from Additional Interest object
- **Logic:** Same logic as SetBuildingAdditionalInterestFieldsFromAI() for Personal Property dropdowns
- **Source:** ctl_BOP_App_Building.ascx.vb (Lines 265-295)

---

### File: ctlCommercialUWQuestionList.ascx.vb

### Method: Populate()
- **Purpose:** Bind UW questions repeater with program-based filtering
- **Logic:** Queries VR.Common.UWQuestions.UWQuestions.GetCommercialBOPUnderwritingQuestions(), filters by program
- **Source:** ctlCommercialUWQuestionList.ascx.vb (Lines 53-215)

**BOP-Specific Logic (Lines 71-107):**
1. **DetermineShowApartmentSection() (Lines 73-90):**
   - Iterates Quote.Locations → Buildings → BuildingClassifications
   - Calls GetProgramNameByBOPNewClassCode(buildingClass.ClassCode)
   - If program name = "Apartments": Return True
2. **LINQ Filter (Lines 94-98):**
   - Groups questions by SectionName
   - WHERE: showApartmentSection OR question.SectionName <> "Business Owners - Apartments and Condos"
   - Result: "Apartments" section only shown if Apartments classification exists

**Cross-Reference:** GetProgramNameByBOPNewClassCode() calls IFM.VR.Common.Helpers.BOP.ClassificationHelper.GetProgramNameByClassCode() (Dana documented)

---

## 7. Validation Methods

### File: ctl_BOP_Location_Coverages.ascx.vb

### Method: ValidateControl()
- **Purpose:** Validate location coverage data before save
- **Logic:** Checks Equipment Breakdown deductible selection, Money/Securities limits, Outdoor Signs limits
- **Source:** ctl_BOP_Location_Coverages.ascx.vb (Lines 231-254)

**Validation Rules:**

#### Rule: Equipment Breakdown Deductible Required (Pre-MBR)
```vb
If chkEquipmentBreakdown.Checked Then
    If Me.Quote IsNot Nothing AndAlso QuickQuote.CommonMethods.QuickQuoteHelperClass.IsValidEffectiveDateForMBREquipmentBreakdownVersion(Me.Quote.EffectiveDate) = False Then
        If ddlEquipmentBreakdownDeductible.SelectedIndex < 0 Then
            Me.ValidationHelper.AddError(ddlEquipmentBreakdownDeductible, "Missing Deductible", accordList)
        End If
    End If
End If
```

#### Rule: Money/Securities ON Premises Limit > $10,000
```vb
If chkMoneySecuritiesONPremises.Checked Then
    If txtMoneySecuritiesONPremisesLimit.Text = String.Empty Then
        Me.ValidationHelper.AddError(txtMoneySecuritiesONPremisesLimit, "Missing Total Limit", accordList)
    Else
        If Not IsNumeric(txtMoneySecuritiesONPremisesLimit.Text) Then
            Me.ValidationHelper.AddError(txtMoneySecuritiesONPremisesLimit, "Total Limit is invalid", accordList)
        ElseIf CDec(txtMoneySecuritiesONPremisesLimit.Text) <= 10000 Then
            Me.ValidationHelper.AddError("Total Limit must be greater than $10,000", txtMoneySecuritiesONPremisesLimit.ClientID)
        End If
    End If
End If
```

#### Rule: Money/Securities OFF Premises Limit > $5,000
```vb
If chkMoneySecuritiesOFFPremises.Checked Then
    ' ... (Lines 195-202)
    ElseIf CDec(txtMoneySecuritiesOFFPremisesLimit.Text) <= 5000 Then
        Me.ValidationHelper.AddError(txtMoneySecuritiesOFFPremisesLimit, "Total Limit must be greater than $5,000", accordList)
```

#### Rule: Outdoor Signs Limit > $10,000
```vb
If chkOutdoorSigns.Checked Then
    ' ... (Lines 208-217)
    ElseIf CDec(txtOutdoorSignsLimit.Text) <= 10000 Then
        Me.ValidationHelper.AddError(txtOutdoorSignsLimit, "Total Limit must be greater than $10,000", accordList)
```

---

### File: ctl_BOP_App_Building.ascx.vb

### Method: ValidateControl()
- **Purpose:** Validate building Application data before save
- **Logic:** Checks Square Feet, Year Built, Update Years
- **Source:** ctl_BOP_App_Building.ascx.vb (Lines 175-229)

**Validation Rules:**

#### Rule: Square Feet Required & Numeric (OldCo Only)
```vb
If IsNewCo() = False Then
    If txtSquareFeet.Text.Trim = "" Then
        Me.ValidationHelper.AddError(txtSquareFeet, "Missing Square Feet", accordList)
    Else
        If Not IsNumeric(txtSquareFeet.Text) Then
            Me.ValidationHelper.AddError(txtSquareFeet, "Invalid Square Feet", accordList)
        Else
            Dim sf As Integer = CInt(txtSquareFeet.Text)
            If sf <= 0 Then
                Me.ValidationHelper.AddError(txtSquareFeet, "Invalid Square Feet", accordList)
            End If
        End If
    End If
```

#### Rule: Year Built Required & Valid Range (OldCo Only)
```vb
If txtYearBuilt.Text.Trim = "" Then
    Me.ValidationHelper.AddError(txtYearBuilt, "Missing Year Built", accordList)
Else
    If Not YearBuiltValidationHelper.ValidYearBuilt(txtYearBuilt.Text, Quote) Then
        Me.ValidationHelper.AddError(txtYearBuilt, "Invalid Year Built", accordList)
    End If
End If
```

#### Rule: Update Years Required & Valid (1900 <= year <= current year)
```vb
' ValidYear() helper method (Lines 298-303)
Private Function ValidYear(ByVal testYear As String) As Boolean
    If Not IsNumeric(testYear) Then Return False
    Dim yr As Integer = CInt(testYear)
    If yr > DateTime.Now.Year Then Return False
    If yr < 1900 Then Return False
    Return True
End Function

' Applied to: txtYearRoofUpdated, txtYearPlumbingUpdated, txtYearWiringUpdated, txtYearHeatUpdated (Lines 197-225)
```

---

### File: ctl_BOP_NaicsCode.ascx.vb

### Method: ValidateControl()
- **Purpose:** Validate NAICS code required for NewCo
- **Logic:** If IsNewCo() = True AND txtNaicsCode.Text empty, show error
- **Source:** ctl_BOP_NaicsCode.ascx.vb (Lines 66-76)

```vb
Public Overrides Sub ValidateControl(valArgs As VRValidationArgs)
    MyBase.ValidateControl(valArgs)
    Dim accordList As List(Of VRAccordionTogglePair) = Me.MyAccordionList
    ValidationHelper.GroupName = "NAICS Code"
    
    If IsNewCo() = True Then
        If String.IsNullOrWhiteSpace(Me.txtNaicsCode.Text) Then
            Me.ValidationHelper.AddError(btnNaicsSearch, "Missing NAICS Code", accordList)
        End If
    End If
    
    Me.ValidateChildControls(valArgs)
End Sub
```

---

## 8. JavaScript Integration

### File: vrBOP.js

### Function: Bop.CoverageCheckboxChanged()
- **Purpose:** Generic coverage checkbox handler for progressive disclosure
- **Trigger:** Called from VB.NET AddScriptWhenRendered() via checkbox onchange attribute
- **Logic:** Shows/hides data row, confirms deletion if unchecking
- **Source:** vrBOP.js (Lines ~3500-3520)

```javascript
this.CoverageCheckboxChanged = function (CheckBoxId, DataTableRowId) {
    var cb = document.getElementById(CheckBoxId);
    var datarow = document.getElementById(DataTableRowId);
    
    if (cb.checked == true) {
        if (datarow != null) { datarow.style.display = ''; }
    } else {
        if (confirm('Are you sure you want to delete this coverage?') == true) {
            if (datarow != null) {
                datarow.style.display = 'none';
                this.ClearCoverageFields(DataTableRowId)
            }
        } else {
            cb.checked = true;
            return false;
        }
    }
};
```

**Used By:**
- chkEquipmentBreakdown (if pre-MBR version)
- chkMoneySecuritiesONPremises
- chkMoneySecuritiesOFFPremises
- chkOutdoorSigns

---

### Function: Bop.BusinessStartedLessThanThreeYearsAgo()
- **Purpose:** Show/hide Years of Experience field if business started < 3 years ago
- **Trigger:** User enters Date Business Started
- **Logic:** Compares business start date to (current date - 3 years), shows alert if < 3 years and experience field empty
- **Source:** vrBOP.js (Lines ~3570-3605)

```javascript
this.BusinessStartedLessThanThreeYearsAgo = function(StartedDateTxtId, YrsExpLIId, YrsExpTxtId) {
    var dt = document.getElementById(StartedDateTxtId).value;
    var li = document.getElementById(YrsExpLIId);
    var txt = document.getElementById(YrsExpTxtId);
    
    var mydt = new Date(dt);
    var dtnow = new Date();
    var yr = dtnow.getFullYear() - 3;
    var mo = dtnow.getMonth();
    var dy = dtnow.getDate();
    var dtminusthreeyears = new Date(yr, mo, dy);
    
    if (mydt > dtminusthreeyears && mydt <= new Date(dtnow.getFullYear(), mo, dy)) {
        if (txt.value.length == 0 || txt.value == '' || txt.value == '0'){
            alert('Date business started is less than 3 years ago. Please enter years of experience in this type of business operation.');
        }
        li.style.display='';
    } else {
        li.style.display='none';
        txt.value = '';
    }
};
```

**Alert Trigger for Mary:** "Date business started is less than 3 years ago. Please enter years of experience in this type of business operation."

---

### Function: checkMineSub() (jQuery document.ready)
- **Purpose:** Mine Subsidence coverage auto-selection logic for Illinois/Indiana
- **Trigger:** Page load, ZIP/State/County change
- **Logic:** Ajax call to ifm.vr.vrdata.MineSubsidence.GetMineSubsidenceCapableCountyNamesByStateId(), auto-checks if mine county
- **Source:** vrBOP.js (Lines ~3800-3980)

**Illinois Logic:**
- Mine county (required): Checkbox checked & disabled, shows "required" info text
- Non-mine county: First building checkbox enabled, others disabled & synced

**Indiana Logic:**
- Mine county: Show checkbox (optional coverage)
- Non-mine county: Hide checkbox

---

### File: ctl_BOP_NaicsCodeLookup.ascx.vb

### Method: AddScriptWhenRendered()
- **Purpose:** Create NAICS lookup popup form and bind search button
- **Logic:** Creates jQuery dialog popup, binds btnSearch.click to VRNaicsCode.PerformNaicsCodeLookup() JavaScript function
- **Source:** ctl_BOP_NaicsCodeLookup.ascx.vb (Lines 31-35)

```vb
Public Overrides Sub AddScriptWhenRendered()
    Me.VRScript.CreatePopupForm(Me.divMain.ClientID, "NAICS Code Lookup", 750, 550, True, True, False, Me.txtFilterValue.ClientID, "")
    Me.VRScript.CreateJSBinding(Me.btnSearch.ClientID, "click", "VRNaicsCode.PerformNaicsCodeLookup('" + "#" + Me.ddlFilterBy.ClientID + "','#" + Me.txtFilterValue.ClientID + "','#" + Me.divResults.ClientID + "','#" + NaicsDescriptionId + "','#" & NaicsCodeId & "'); return false;")
    Me.VRScript.AddVariableLine("function CloseNaicsLookupForm(){$('#" + Me.btnClose.ClientID + "').click();}")
End Sub
```

**JavaScript Objects:**
- VRNaicsCode.PerformNaicsCodeLookup() - Ajax call to NAICS search service
- CloseNaicsLookupForm() - Closes popup by clicking btnClose

**Result Handling:**
- Search results populate txtNaicsCode (NaicsCodeId) and txtNaicsDescription (NaicsDescriptionId) in parent control

---

## 9. Cross-Module Interactions (VelociRater Internal)

### Interaction: Coverage → Application (Additional Insured)
- **Trigger:** User checks Additional Insured endorsement checkbox in Coverage module
- **Target Module:** Application page - Additional Interest section
- **Data Passed:** Quote.AdditionalInterests collection
- **Purpose:** Additional Insured coverage selection requires user to complete Additional Interest details (name, address, type, ATIMA/ISAOA)
- **Source:** ctl_BOP_Coverages.ascx.vb (not in files read, but Utah documented checkbox), ctl_BOP_App_Building.ascx.vb (Lines 99-141)
- **Evidence:** LoadPayeeDDLs() reads Quote.AdditionalInterests to populate Loss Payee dropdowns

---

### Interaction: Coverage → Application (Contractors Equipment)
- **Trigger:** User checks Contractors Equipment Installation coverage checkbox in Coverage module
- **Target Module:** Application page - Contractors Equipment section
- **Data Passed:** Quote.AdditionalInterests collection, contractor classification details
- **Purpose:** Contractors Equipment coverage requires contractor classification details and Additional Interests for equipment
- **Source:** ctl_BOP_Coverages.ascx.vb (Utah documented), MyBuilding.AdditionalInterests
- **Evidence:** Comment in ctl_BOP_App_Building.ascx.vb Line 151: "6/7/2017 note on AIs: this control will just work w/ the specific Building AIs that it needs, but the full list, which contains Contractors Equipment AIs, is still in tact"

---

### Interaction: Coverage → Application (Crime Coverage)
- **Trigger:** User checks Crime coverage checkbox in Coverage module
- **Target Module:** Application page - Employee Dishonesty section
- **Data Passed:** Crime coverage selection flag
- **Purpose:** Crime coverage selection may require Employee Dishonesty limit details
- **Source:** ctl_BOP_Coverages.ascx.vb (Utah documented chkCrime checkbox)

---

### Interaction: Coverage → Rating (Program Type Selection)
- **Trigger:** User selects Program Type dropdown (Standard vs Preferred) in General Information
- **Target Module:** VelociRater rating engine
- **Data Passed:** Quote.ProgramType (or similar property)
- **Purpose:** Program Type (Standard vs Preferred) affects rating calculation and premium
- **Source:** ctl_BOP_GeneralInformation.ascx.vb (Lines 54-60 in files read)
- **Evidence:** BOPBuilding.js populateClassifications() filters classifications by program type

---

### Interaction: Coverage → Rating (Coverage Limits)
- **Trigger:** User changes Building Limit, Personal Property Limit, Liability Limits
- **Target Module:** VelociRater rating engine
- **Data Passed:** Quote.Locations, MyBuilding.Limit, MyBuilding.PersonalPropertyLimit
- **Purpose:** Coverage limit selections trigger rating recalculation to determine premium
- **Source:** Save() methods in code-behind files persist limit changes to Quote object

---

### Interaction: Application → Rating (NAICS Code Classification)
- **Trigger:** User selects NAICS code in NAICS Code Lookup
- **Target Module:** VelociRater rating engine (eligibility & rating class determination)
- **Data Passed:** Quote.Policyholder.Name.NAICS
- **Purpose:** NAICS code classification affects eligibility rules and rating class
- **Source:** ctl_BOP_NaicsCode.ascx.vb (Lines 59-64)

```vb
Public Overrides Function Save() As Boolean
    If Quote IsNot Nothing AndAlso Quote.Policyholder IsNot Nothing Then
        Quote.Policyholder.Name.NAICS = Me.txtNaicsCode.Text
    End If
End Function
```

**Cross-Reference:** Dana documented NaicsCodeHelper.LookUpNaicsDescription() database query

---

### Interaction: Application → Rating (Building Attributes)
- **Trigger:** User enters building data (Square Feet, Year Built, Update Years)
- **Target Module:** VelociRater rating engine
- **Data Passed:** MyBuilding.SquareFeet, MyBuilding.YearBuilt, MyBuilding.Updates (RoofUpdateYear, PlumbingUpdateYear, ElectricUpdateYear, CentralHeatUpdateYear)
- **Purpose:** Building attributes affect rating factors (risk assessment for age, updates, size)
- **Source:** ctl_BOP_App_Building.ascx.vb Save() method (Lines 89-94)

```vb
If IsNewCo() = False Then
    MyBuilding.SquareFeet = txtSquareFeet.Text
    MyBuilding.YearBuilt = txtYearBuilt.Text
End If
MyBuilding.Updates.RoofUpdateYear = txtYearRoofUpdated.Text
MyBuilding.Updates.PlumbingUpdateYear = txtYearPlumbingUpdated.Text
MyBuilding.Updates.ElectricUpdateYear = txtYearWiringUpdated.Text
MyBuilding.Updates.CentralHeatUpdateYear = txtYearHeatUpdated.Text
```

---

### Interaction: Application → Rating (UW Question Answers)
- **Trigger:** User answers UW questions (Yes/No radio buttons)
- **Target Module:** VelociRater rating engine (underwriting rules, potential declination)
- **Data Passed:** Quote.PolicyUnderwritings collection (PolicyUnderwritingCodeId, PolicyUnderwritingAnswer)
- **Purpose:** UW question answers trigger underwriting rules and may affect rating or eligibility
- **Source:** ctlCommercialUWQuestionItem.ascx.vb Save() method (Lines 38-137)

**Example DiamondCodes:**
- 9008: Unrelated Business Operations (Yes answer may trigger decline)
- 9257-9261, 9038: Contractor-specific questions

---

### Interaction: Application → Coverage (Program-Based UW Question Visibility)
- **Trigger:** User selects building classification with "Apartments" program name
- **Target Module:** Application page UW Questions section
- **Data Passed:** Building.BuildingClassifications.ClassCode → GetProgramNameByBOPNewClassCode()
- **Purpose:** Show "Business Owners - Apartments and Condos" UW question section only if Apartments classification exists
- **Source:** ctlCommercialUWQuestionList.ascx.vb Populate() method (Lines 73-98)

```vb
Dim DetermineShowApartmentSection = New Func(Of Boolean)(
    Function()
        For Each location As QuickQuoteLocation In Me.Quote.Locations
            If location.Buildings.IsLoaded Then
                For Each building As QuickQuoteBuilding In location.Buildings
                    If building.BuildingClassifications.IsLoaded Then
                        For Each buildingClass As QuickQuoteClassification In building.BuildingClassifications
                            If GetProgramNameByBOPNewClassCode(buildingClass.ClassCode).ToUpper().Trim() = "Apartments".ToUpper() Then
                                Return True
                            End If
                        Next
                    End If
                Next
            End If
        Next
        Return False
    End Function)
```

---

### Interaction: Quote → Application (Building Data Binding)
- **Trigger:** User navigates to Application page
- **Target Module:** Application page building sections
- **Data Passed:** Quote.Locations.Buildings collection (Limit, PersonalPropertyLimit, Description)
- **Purpose:** Display building data entered in Quote module for Application page completion
- **Source:** ctl_BOP_App_Building.ascx.vb Populate() method (Lines 77-79)

**Read-Only Display:**
- lblBuildingLimit.Text = "Building Limit: " & MyBuilding.Limit
- lblPersonalPropertyLimit.Text = "Personal Property Limit: " & MyBuilding.PersonalProperty Limit

---

### Interaction: Application → Quote (Loss Payee Synchronization)
- **Trigger:** User selects Loss Payee from dropdown (sourced from Quote.AdditionalInterests)
- **Target Module:** Quote object (synchronized across modules)
- **Data Passed:** ListId, TypeId, ATIMA/ISAOA flags copied from master AI to building-specific AI
- **Purpose:** Synchronize Additional Interest data between Coverage/Quote and Application modules
- **Source:** ctl_BOP_App_Building.ascx.vb Save() method (Lines 99-123)

```vb
If Me.Quote IsNot Nothing AndAlso Me.Quote.AdditionalInterests IsNot Nothing Then
    Dim sourceAI As QuickQuoteAdditionalInterest = QuickQuoteHelperClass.QuickQuoteAdditionalInterestForListId(Me.Quote.AdditionalInterests, .ListId, ...)
    If sourceAI IsNot Nothing Then
        QQHelper.CopyQuickQuoteAdditionalInterestNameAddressEmailsAndPhones(sourceAI, buildingAI)
    End If
End If
```

---

## 10. Application Page Requirements (Endorsement Triggers)

### Requirement: Additional Insured Endorsement → Application Additional Interest
- **Endorsement:** **"Additional Insured"** (Coverage module)
- **Triggers:** Application page Additional Interest section
- **Required Fields:** Name, Address, Type, ATIMA/ISAOA designation
- **Source:** Utah's UI findings documented chkAdditionalInsured, ctl_BOP_App_Building.ascx.vb LoadPayeeDDLs() reads Quote.AdditionalInterests
- **Evidence:** Additional Interests entered in Coverage flow to Loss Payee dropdowns in Application Building section

---

### Requirement: Contractors Equipment → Application Contractor Details
- **Endorsement:** **"Contractors Equipment Installation"** (Coverage module)
- **Triggers:** Application page Contractors Equipment section
- **Required Fields:** Contractor classification, equipment Additional Interests
- **Source:** Utah's UI findings documented chkContractorsEquipmentInstallation, ctl_BOP_App_Building.ascx.vb comment Line 151
- **Evidence:** MyBuilding.AdditionalInterests includes Contractors Equipment AIs

---

### Requirement: Building Classification (Apartments) → UW Questions Section
- **Classification:** **"Apartments"** program type
- **Triggers:** Application page "Business Owners - Apartments and Condos" UW question section
- **Required Fields:** Apartment-specific UW questions
- **Source:** ctlCommercialUWQuestionList.ascx.vb DetermineShowApartmentSection() (Lines 73-90)
- **Evidence:** GetProgramNameByBOPNewClassCode(buildingClass.ClassCode) = "Apartments"

---

## 11. Alert/Message Triggers (NOTE FOR MARY)

### Alert: Coverage Deletion Confirmation
- **Trigger:** User unchecks any coverage checkbox (Equipment Breakdown, Money/Securities, Outdoor Signs, etc.)
- **Alert Type:** JavaScript confirm() dialog
- **Alert Text:** **"Are you sure you want to delete this coverage?"**
- **Source:** vrBOP.js Bop.CoverageCheckboxChanged() (Line ~3513)
- **Behavior:** If user clicks Cancel, re-checks checkbox; if OK, hides data row and clears fields

---

### Alert: Business Started < 3 Years Ago
- **Trigger:** User enters Date Business Started < 3 years from current date AND Years of Experience field is empty
- **Alert Type:** JavaScript alert() dialog
- **Alert Text:** **"Date business started is less than 3 years ago. Please enter years of experience in this type of business operation."**
- **Source:** vrBOP.js Bop.BusinessStartedLessThanThreeYearsAgo() (Line ~3597)
- **Behavior:** Shows Years of Experience textbox, prompts user to complete

---

### Alert: Equipment Breakdown Required for MBR (Informational Text)
- **Trigger:** Quote effective date >= MBR Equipment Breakdown version
- **Alert Type:** Informational label text (lblEB_MBR_Ineligible)
- **Alert Text:** **"Equipment Breakdown is required for BOP policies. The premium is included in the quote."**
- **Source:** ctl_BOP_Location_Coverages.ascx.vb Populate() (Lines 79-84)
- **Behavior:** Checkbox checked & disabled, no dropdown shown

---

### Alert: Clear Coverages Confirmation
- **Trigger:** User clicks **"Clear"** link button with confirm dialog
- **Alert Type:** JavaScript confirm() via VRScript.CreateConfirmDialog()
- **Alert Text:** **"Clear?"**
- **Source:** ctl_BOP_Location_Coverages.ascx.vb AddScriptWhenRendered() (Line 39)
- **Behavior:** If OK, unchecks all coverages and clears all fields

---

### Validation Error Messages
**Money/Securities ON Premises:**
- "Missing Total Limit"
- "Total Limit is invalid"
- **"Total Limit must be greater than $10,000"**

**Money/Securities OFF Premises:**
- "Missing Total Limit"
- "Total Limit is invalid"
- **"Total Limit must be greater than $5,000"**

**Outdoor Signs:**
- "Missing Total Limit"
- "Total Limit must be numeric."
- **"Total Limit must be greater than $10,000"**

**Building Application:**
- "Missing Square Feet" / "Invalid Square Feet"
- "Missing Year Built" / "Invalid Year Built"
- "Missing Year Roof Updated" / "Invalid Year Roof Updated"
- (Similar for Plumbing, Wiring, Heat update years)

**NAICS Code:**
- **"Missing NAICS Code"** (NewCo only)

**Source:** ValidateControl() methods in ctl_BOP_Location_Coverages.ascx.vb (Lines 185-217), ctl_BOP_App_Building.ascx.vb (Lines 179-225), ctl_BOP_NaicsCode.ascx.vb (Line 74)

---

## 12. Notes for Validation Rules Specialist (Victor)

**Server-Side Validation Patterns:**
1. **Coverage Amount Thresholds:** Money/Securities and Outdoor Signs enforce minimum limits ($10k ON, $5k OFF, $10k Signs)
2. **Required Field Validation:** Square Feet, Year Built, Update Years required for OldCo companies
3. **Year Range Validation:** ValidYear() helper checks 1900 <= year <= current year
4. **NewCo-Specific Validation:** NAICS code required only if IsNewCo() = True
5. **Conditional Validation:** Equipment Breakdown deductible required only for pre-MBR versions

**Client-Side Validation (JavaScript):**
- Numeric textbox validation (keypress events for numeric fields)
- UW Questions validation: AllQuestionsAreAnswered(), AllOpenTextboxesHaveValues()
- Date validation: moment.js used for business start date validation

**Validation Helper Patterns:**
- ValidationHelper.AddError(control, message, accordList) adds errors to accordion sections
- ValidationHelper.GroupName sets error grouping (e.g., "Location #1 Location Level Coverages")
- MyAccordionList caches accordion toggle pairs for error highlighting

---

## 13. Code-Behind Patterns Observed

### Pattern: JavaScript Progressive Disclosure
- **VB.NET Side:** AddScriptWhenRendered() adds "onchange" attributes to checkbox controls
- **JavaScript Side:** Bop.CoverageCheckboxChanged() handles show/hide logic with confirm dialogs
- **Example:** chkEquipmentBreakdown.Attributes.Add("onchange", "Bop.CoverageCheckboxChanged(...)")

### Pattern: Dropdown Population from Quote Object
- **Common Method:** LoadPayeeDDLs() pattern - clear dropdown, add N/A option, iterate collection, add ListItems
- **Data Source:** Quote.AdditionalInterests, Quote.Locations, Quote.Buildings collections
- **Example:** ctl_BOP_App_Building.ascx.vb LoadPayeeDDLs() (Lines 42-72)

### Pattern: Conditional Logic Based on IsNewCo()
- **NewCo Companies:** Read-only building fields (square feet, year built, stories from NewCo backend data)
- **OldCo Companies:** Editable building fields with validation
- **NAICS Code:** Required for NewCo, entire control hidden for OldCo
- **Example:** ctl_BOP_App_Building.ascx.vb Populate() (Lines 89-107), ctl_BOP_NaicsCode.ascx.vb Page_Load() (Lines 53-57)

### Pattern: Repeater Data Binding with Child Control Population
- **Parent Control:** ctlCommercialUWQuestionList.ascx.vb binds repeater with LINQ-grouped questions
- **Child Control:** ctlCommercialUWQuestionItem.ascx.vb populated in rptUWQ_ItemDataBound() event
- **Child Populate:** subControl.MyQuestions = questions.ToList(); subControl.Populate()
- **Example:** ctlCommercialUWQuestionList.ascx.vb (Lines 224-231)

### Pattern: Additional Interest Object Synchronization
- **Master Collection:** Quote.AdditionalInterests (policy-level)
- **Building-Specific Collection:** MyBuilding.AdditionalInterests (building-level)
- **Synchronization Method:** QQHelper.CopyQuickQuoteAdditionalInterestNameAddressEmailsAndPhones(sourceAI, targetAI)
- **Example:** ctl_BOP_App_Building.ascx.vb Save() (Lines 114-119)

### Pattern: Ajax Data Lookup Integration
- **VB.NET Popup Setup:** CreatePopupForm(), CreateJSBinding() in AddScriptWhenRendered()
- **JavaScript Ajax Call:** VRNaicsCode.PerformNaicsCodeLookup() calls backend search service
- **Result Handling:** JavaScript populates result target controls by ClientID
- **Example:** ctl_BOP_NaicsCodeLookup.ascx.vb (Lines 31-35), BOPBuilding.js populateClassifications() (Lines 11-36)

### Pattern: Effective Date Version Checking
- **Method:** QuickQuoteHelperClass.IsValidEffectiveDateForMBREquipmentBreakdownVersion(Me.Quote.EffectiveDate)
- **Purpose:** Determine if MBR version business logic applies vs legacy logic
- **Impact:** Equipment Breakdown required & no dropdown for MBR, optional with dropdown for pre-MBR
- **Example:** ctl_BOP_Location_Coverages.ascx.vb (Lines 43, 58, 173, 235)

### Pattern: ViewState Property Management
- **Declaration:** Property with Get/Set using ViewState.GetInt32(), ViewState("key") = value
- **Purpose:** Persist control state across postbacks (LocationIndex, BuildingIndex, NaicsCodeId, etc.)
- **Example:** ctl_BOP_App_Building.ascx.vb (Lines 4-18), ctl_BOP_NaicsCodeLookup.ascx.vb (Lines 6-23)

---

## 14. Summary Statistics

**Files Analyzed:** 11 total
- 9 VB.NET code-behind files (.ascx.vb)
- 2 JavaScript files (.js)

**Event Handlers Documented:** 25+
- Page_Load: 3
- Button Click: 8
- Checkbox Change: 7 (JavaScript-driven)
- Dropdown Change: 2 (JavaScript-driven)
- Radio Button Selection: 1 (Save() method iterates)
- Repeater ItemDataBound: 1

**Methods Analyzed:** 40+
- Populate(): 6
- Save(): 6
- LoadStaticData(): 2
- ValidateControl(): 4
- AddScriptWhenRendered(): 5
- JavaScript Functions: 15+

**Business Logic Patterns:**
- Progressive Disclosure (JavaScript onchange handlers)
- Dropdown Population (LoadStaticData, LoadPayeeDDLs patterns)
- Additional Interest Synchronization (Copy from master to building-specific)
- Conditional NewCo vs OldCo logic
- MBR vs Pre-MBR Equipment Breakdown logic
- Program-Based UW Question Filtering
- Ajax-Based Classification Lookup

**Cross-Module Interactions:** 12 documented
- Coverage → Application: 4
- Coverage → Rating: 2
- Application → Rating: 4
- Application → Coverage: 1
- Quote → Application: 1

**Alert/Message Triggers:** 7 documented
- Confirm dialogs: 2
- Alert dialogs: 1
- Informational text: 1
- Validation error messages: 3 categories (15+ individual messages)

---

## 15. Lessons Learned for Future LOBs

1. **JavaScript Progressive Disclosure Pattern:** VB.NET AddScriptWhenRendered() + JavaScript onchange handler is standard pattern for coverage checkboxes
2. **Confirm Dialog Standard:** "Are you sure you want to delete this coverage?" used consistently across coverage deletions
3. **Dropdown Population Pattern:** Clear → Add N/A → Iterate collection → Add ListItems is repeatable pattern
4. **Additional Interest Synchronization:** Master collection (Quote.AdditionalInterests) synchronizes to module-specific collections (Building, Contractors Equipment)
5. **NewCo vs OldCo Pattern:** Conditional IsNewCo() checks affect field visibility, validation, and requirement rules across multiple controls
6. **Version-Based Logic:** Effective date version checks (MBR vs Pre-MBR) drive business logic variations
7. **Ajax Lookup Pattern:** VRScript.CreatePopupForm() + JavaScript Ajax call + result population by ClientID is standard integration pattern
8. **Repeater Child Control Pattern:** Parent binds repeater → ItemDataBound creates child VRControl → child.Populate() → child handles its own Save/Validate
9. **Validation Grouping:** ValidationHelper.GroupName + accordion list provides user-friendly error navigation
10. **ViewState Properties:** Standard pattern for persisting control state across postbacks (LocationIndex, BuildingIndex, etc.)

---

**End of BOP Code-Behind Extraction Findings**

**Next Steps:**
- Rita: Quality Gate 1 verification
- Victor: Read code-behind findings for validation rule extraction
- Mary: Read code-behind findings for alert/message trigger extraction
- Mason: Integrate with UI, Data, Config, and Validation findings for final documentation synthesis
