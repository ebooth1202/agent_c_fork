# BOP Data Access Extraction Findings

**Extraction Date:** 2024-12-19  
**LOB:** BOP (Business Owners Policy)  
**Specialist:** Dana (Data Access Specialist)  
**Files Analyzed:** 13  
**Operations Documented:** 14  
**Stored Procedures Identified:** 4

---

## File: QueryHelper.vb

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/BOP/QueryHelper.vb  
**Purpose:** Primary data access layer for BOP class data, program types, and classification information

### Data Retrieval Operations:

**Operation: GetClassDescFromClassification**  
**Purpose:** Retrieve class description for a given classification type ID  
**Operation Type:** Data Retrieval (SELECT)  
**Database Interaction:** Stored Procedure via GetDataByClassification  
**Parameters:**
  - @dia_classificationtype_id: Integer - Diamond classification type identifier
  - @UsedInNewBOP: Bit - Filter for new BOP classes (value: 1)
**Return Type:** String (ClassDesc column from DataTable)  
**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/BOP/QueryHelper.vb (Line 7-10)  
**Code Snippet:**
```vb
Public Function GetClassDescFromClassification(dia_classificationtype_id As Integer) As String
    Dim Data = GetDataByClassification(dia_classificationtype_id)
    Return Data.Rows(0).Item("ClassDesc").ToString
End Function
```

**Stored Procedure:** usp_get_BopClassNewData  
**Parameters:** @dia_classificationtype_id (int), @UsedInNewBOP (bit)  
**Returns:** BOP class data including ClassDesc, BOPClass_Id, ProgramType

---

**Operation: GetBOPClassIdFromClassification**  
**Purpose:** Retrieve BOP class ID for a given classification type ID  
**Operation Type:** Data Retrieval (SELECT)  
**Database Interaction:** Stored Procedure via GetDataByClassification  
**Parameters:**
  - @dia_classificationtype_id: Integer - Diamond classification type identifier
  - @UsedInNewBOP: Bit - Filter for new BOP classes (value: 1)
**Return Type:** String (BOPClass_Id column from DataTable)  
**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/BOP/QueryHelper.vb (Line 12-15)  
**Code Snippet:**
```vb
Public Function GetBOPClassIdFromClassification(dia_classificationtype_id As Integer) As String
    Dim Data = GetDataByClassification(dia_classificationtype_id)
    Return Data.Rows(0).Item("BOPClass_Id").ToString
End Function
```

**Stored Procedure:** usp_get_BopClassNewData  
**Parameters:** @dia_classificationtype_id (int), @UsedInNewBOP (bit)  
**Returns:** BOPClass_Id from BOP class data

---

**Operation: GetProgramNameFromClassification**  
**Purpose:** Retrieve program name for a given classification type ID and translate program type code to friendly name  
**Operation Type:** Data Retrieval (SELECT)  
**Database Interaction:** Stored Procedure via GetDataByClassification  
**Parameters:**
  - @dia_classificationtype_id: Integer - Diamond classification type identifier
  - @UsedInNewBOP: Bit - Filter for new BOP classes (value: 1)
**Return Type:** String (Program name: Apartments, Contractors, Office, Retail, Restaurant, Service, Warehouse, etc.)  
**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/BOP/QueryHelper.vb (Line 17-50)  
**Code Snippet:**
```vb
Public Function GetProgramNameFromClassification(dia_classificationtype_id As Integer) As String
    Dim Data = GetDataByClassification(dia_classificationtype_id)
    Select Case Data.Rows(0).Item("ProgramType").ToString().ToUpper()
        Case "AP"
            Return "Apartments"
        Case "CT"
            Return "Contractors"
        Case "CTO"
            Return "Contractors - Office"
        Case "CTS"
            Return "Contractors - Service"
        Case "MO"
            Return "MO???"
        Case "OF"
            Return "Office"
        Case "RE"
            Return "Retail"
        Case "RS"
            Return "Restaurant"
        Case "SE"
            Return "Service"
        Case "WH"
            Return "Warehouse"
        Case Else
            Return "UnKnown"
    End Select
End Function
```

**Stored Procedure:** usp_get_BopClassNewData  
**Parameters:** @dia_classificationtype_id (int), @UsedInNewBOP (bit)  
**Returns:** ProgramType code translated to friendly program name

---

**Operation: GetProgramNameByClassCode**  
**Purpose:** Retrieve program name for a given BOP class code  
**Operation Type:** Data Retrieval (SELECT)  
**Database Interaction:** Stored Procedure usp_get_BopClassNewData  
**Parameters:**
  - @ClassCode: String - BOP class code (leading zeros trimmed)
**Return Type:** String (Program name: Apartments, Contractors, Office, Retail, Restaurant, Service, Warehouse, etc.)  
**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/BOP/QueryHelper.vb (Line 52-85)  
**Code Snippet:**
```vb
Public Function GetProgramNameByClassCode(classcode As String) As String
    Using sproc As New SPManager("ConnQQ", "usp_get_BopClassNewData")
        sproc.AddStringParameter("@ClassCode", classcode.TrimStart("0"c))
        Dim Data = sproc.ExecuteSPQuery()
        Select Case Data.Rows(0).Item("ProgramType").ToString().ToUpper()
            Case "AP"
                Return "Apartments"
            Case "CT"
                Return "Contractors"
            ' ... [additional cases]
            Case Else
                Return "UnKnown"
        End Select
    End Using
End Function
```

**Stored Procedure:** usp_get_BopClassNewData  
**Parameters:** @ClassCode (varchar)  
**Returns:** ProgramType code translated to friendly program name  
**Connection String:** "ConnQQ"

---

**Operation: GetProgramNameByBOPClassId**  
**Purpose:** Retrieve program name for a given BOP class ID  
**Operation Type:** Data Retrieval (SELECT)  
**Database Interaction:** Stored Procedure via GetDataByBOPClassId  
**Parameters:**
  - @BOPClassId: Integer - BOP class identifier
  - @UsedInNewBOP: Bit - Filter for new BOP classes (value: 1)
**Return Type:** String (Program name: Apartments, Contractors, Office, Retail, Restaurant, Service, Warehouse, etc.)  
**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/BOP/QueryHelper.vb (Line 87-117)  
**Code Snippet:**
```vb
Public Function GetProgramNameByBOPClassId(BOPClassId As Integer) As String
    Dim Data = GetDataByBOPClassId(BOPClassId)
    Select Case Data.Rows(0).Item("ProgramType").ToString().ToUpper()
        Case "AP"
            Return "Apartments"
        ' ... [additional cases]
        Case Else
            Return "UnKnown"
    End Select
End Function
```

**Stored Procedure:** usp_get_BopClassNewData  
**Parameters:** @BOPClassId (varchar converted from int), @UsedInNewBOP (bit)  
**Returns:** ProgramType code translated to friendly program name

---

**Operation: GetClassCodeByBOPClassId**  
**Purpose:** Retrieve class code for a given BOP class ID  
**Operation Type:** Data Retrieval (SELECT)  
**Database Interaction:** Stored Procedure via GetDataByBOPClassId  
**Parameters:**
  - @BOPClassId: Integer - BOP class identifier
  - @UsedInNewBOP: Bit - Filter for new BOP classes (value: 1)
**Return Type:** String (ClassCode column from DataTable)  
**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/BOP/QueryHelper.vb (Line 119-122)  
**Code Snippet:**
```vb
Public Function GetClassCodeByBOPClassId(BOPClassId As Integer) As String
    Dim Data = GetDataByBOPClassId(BOPClassId)
    Return Data.Rows(0).Item("ClassCode").ToString
End Function
```

**Stored Procedure:** usp_get_BopClassNewData  
**Parameters:** @BOPClassId (varchar), @UsedInNewBOP (bit)  
**Returns:** ClassCode from BOP class data

---

**Operation: GetClassificationtypeByBOPClassId**  
**Purpose:** Retrieve Diamond classification type ID for a given BOP class ID  
**Operation Type:** Data Retrieval (SELECT)  
**Database Interaction:** Stored Procedure via GetDataByBOPClassId  
**Parameters:**
  - @BOPClassId: Integer - BOP class identifier
  - @UsedInNewBOP: Bit - Filter for new BOP classes (value: 1)
**Return Type:** String (Dia_classificationtype_id column from DataTable)  
**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/BOP/QueryHelper.vb (Line 124-127)  
**Code Snippet:**
```vb
Public Function GetClassificationtypeByBOPClassId(BOPClassId As Integer) As String
    Dim Data = GetDataByBOPClassId(BOPClassId)
    Return Data.Rows(0).Item("Dia_classificationtype_id").ToString
End Function
```

**Stored Procedure:** usp_get_BopClassNewData  
**Parameters:** @BOPClassId (varchar), @UsedInNewBOP (bit)  
**Returns:** Dia_classificationtype_id from BOP class data

---

**Operation: GetFootnoteByBOPClassId**  
**Purpose:** Retrieve footnote text for a given BOP class ID  
**Operation Type:** Data Retrieval (SELECT)  
**Database Interaction:** Stored Procedure via GetDataByBOPClassId  
**Parameters:**
  - @BOPClassId: Integer - BOP class identifier
  - @UsedInNewBOP: Bit - Filter for new BOP classes (value: 1)
**Return Type:** String (Footnote column from DataTable)  
**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/BOP/QueryHelper.vb (Line 129-132)  
**Code Snippet:**
```vb
Public Function GetFootnoteByBOPClassId(BOPClassId As Integer) As String
    Dim Data = GetDataByBOPClassId(BOPClassId)
    Return Data.Rows(0).Item("Footnote").ToString
End Function
```

**Stored Procedure:** usp_get_BopClassNewData  
**Parameters:** @BOPClassId (varchar), @UsedInNewBOP (bit)  
**Returns:** Footnote text from BOP class data

---

**Operation: GetClassDescByProgramType**  
**Purpose:** Retrieve all class descriptions for a specific program type, sorted alphabetically  
**Operation Type:** Data Retrieval (SELECT)  
**Database Interaction:** Stored Procedure usp_get_BopClassNewData  
**Parameters:**
  - @ProgramType: String - Program type code (AP, CT, OF, RE, RS, SE, WH, etc.)
  - @UsedInNewBOP: Bit - Filter for new BOP classes (value: 1)
**Return Type:** DataTable (sorted by ClassDesc ascending)  
**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/BOP/QueryHelper.vb (Line 134-142)  
**Code Snippet:**
```vb
Public Function GetClassDescByProgramType(ProgramType As String) As DataTable
    Using sproc As New SPManager("ConnQQ", "usp_get_BopClassNewData")
        sproc.AddStringParameter("@ProgramType", ProgramType)
        sproc.AddBitParamater("@UsedInNewBOP", 1)
        Dim Data = sproc.ExecuteSPQuery()
        Dim SortedTable As DataView = Data.DefaultView
        SortedTable.Sort = "ClassDesc asc"
        Return SortedTable.ToTable()
    End Using
End Function
```

**Stored Procedure:** usp_get_BopClassNewData  
**Parameters:** @ProgramType (varchar), @UsedInNewBOP (bit)  
**Returns:** DataTable with all BOP classes for program type, sorted by ClassDesc  
**Connection String:** "ConnQQ"

---

**Operation: GetDataByClassification**  
**Purpose:** Consolidated method to retrieve all BOP class data by classification type ID  
**Operation Type:** Data Retrieval (SELECT)  
**Database Interaction:** Stored Procedure usp_get_BopClassNewData  
**Parameters:**
  - @dia_classificationtype_id: Integer - Diamond classification type identifier
  - @UsedInNewBOP: Bit - Filter for new BOP classes (value: 1)
**Return Type:** DataTable (complete BOP class record)  
**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/BOP/QueryHelper.vb (Line 145-151)  
**Code Snippet:**
```vb
Public Function GetDataByClassification(dia_classificationtype_id As Integer) As DataTable
    Using sproc As New SPManager("ConnQQ", "usp_get_BopClassNewData")
        sproc.AddIntegerParamater("@dia_classificationtype_id", dia_classificationtype_id)
        sproc.AddBitParamater("@UsedInNewBOP", 1)
        Return sproc.ExecuteSPQuery()
    End Using
End Function
```

**Stored Procedure:** usp_get_BopClassNewData  
**Parameters:** @dia_classificationtype_id (int), @UsedInNewBOP (bit)  
**Returns:** DataTable with complete BOP class data  
**Connection String:** "ConnQQ"

---

**Operation: GetDataByBOPClassId**  
**Purpose:** Consolidated method to retrieve all BOP class data by BOP class ID  
**Operation Type:** Data Retrieval (SELECT)  
**Database Interaction:** Stored Procedure usp_get_BopClassNewData  
**Parameters:**
  - @BOPClassId: Integer - BOP class identifier
  - @UsedInNewBOP: Bit - Filter for new BOP classes (value: 1)
**Return Type:** DataTable (complete BOP class record)  
**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/BOP/QueryHelper.vb (Line 153-159)  
**Code Snippet:**
```vb
Public Function GetDataByBOPClassId(BOPClassId As Integer) As DataTable
    Using sproc As New SPManager("ConnQQ", "usp_get_BopClassNewData")
        sproc.AddStringParameter("@BOPClassId", BOPClassId)
        sproc.AddBitParamater("@UsedInNewBOP", 1)
        Return sproc.ExecuteSPQuery()
    End Using
End Function
```

**Stored Procedure:** usp_get_BopClassNewData  
**Parameters:** @BOPClassId (varchar converted from int), @UsedInNewBOP (bit)  
**Returns:** DataTable with complete BOP class data  
**Connection String:** "ConnQQ"

---

## File: NaicsCodeHelper.vb

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/BOP/NaicsCodeHelper.vb  
**Purpose:** NAICS code lookup and description retrieval

### Data Retrieval Operations:

**Operation: LookUpNaicsDescription**  
**Purpose:** Retrieve NAICS code description for display in UI  
**Operation Type:** Data Retrieval (SELECT)  
**Database Interaction:** Stored Procedure usp_Get_NAICS_Description  
**Parameters:**
  - @NaicsCode: String - NAICS code to lookup
**Return Type:** String (NAICS description or empty string if not found)  
**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/BOP/NaicsCodeHelper.vb (Line 9-21)  
**Code Snippet:**
```vb
Public Shared Function LookUpNaicsDescription(NaicsCode As String) As String
    If String.IsNullOrEmpty(NaicsCode) Then
        Return String.Empty
    End If
    Using sproc As New SPManager("connDiamondReports", "usp_Get_NAICS_Description")
        sproc.AddStringParameter("@NaicsCode", NaicsCode)
        Dim Data = sproc.ExecuteSPQuery()
        If Data IsNot Nothing AndAlso Data.Rows.Count > 0 AndAlso Data.Rows(0).ItemArray.Length > 0 AndAlso Not String.IsNullOrWhiteSpace(Data.Rows(0).Item(0)) Then
            Return Data.Rows(0).Item(0).ToString
        Else
            Return String.Empty
        End If
    End Using
End Function
```

**Stored Procedure:** usp_Get_NAICS_Description  
**Parameters:** @NaicsCode (varchar)  
**Returns:** NAICS description text  
**Connection String:** "connDiamondReports"

---

**Operation: GetNaicsCodes**  
**Purpose:** Search NAICS codes by item number, description starts with, or description contains  
**Operation Type:** Data Retrieval (SELECT)  
**Database Interaction:** Stored Procedure usp_Get_NAICS_ClassCodeData  
**Parameters:**
  - @SearchItemNum: String - Item number search (SearchTypeid = "1")
  - @SearchStartsWithDscr: String - Description starts with search (SearchTypeid = "2")
  - @SearchContainsDscr: String - Description contains search (SearchTypeid = Else)
**Return Type:** List(Of NaicsCodeLookupResult) with NacisType_Id, Code, Description properties  
**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/BOP/NaicsCodeHelper.vb (Line 23-50)  
**Code Snippet:**
```vb
Public Shared Function GetNaicsCodes(SearchTypeid As String, searchString As String) As List(Of NaicsCodeLookupResult)
    Dim qqh As New QuickQuote.CommonMethods.QuickQuoteHelperClass()
    Dim spm As New SPManager("connDiamondReports", "usp_Get_NAICS_ClassCodeData")

    Select Case SearchTypeid
        Case "1"  ' Item Number
            spm.AddStringParameter("@SearchItemNum", searchString.Trim)
        Case "2"  ' Description Starts with
            spm.AddStringParameter("@SearchStartsWithDscr", searchString.Trim)
        Case Else  ' Description Contains
            spm.AddStringParameter("@SearchContainsDscr", searchString.Trim)
    End Select

    Dim tbl As DataTable = spm.ExecuteSPQuery()
    Dim results As New List(Of NaicsCodeLookupResult)
    If tbl IsNot Nothing AndAlso tbl.Rows.Count > 0 Then
        For Each dr As DataRow In tbl.Rows
            Dim item As New NaicsCodeLookupResult
            item.NacisType_Id = qqh.IntegerForString(dr(0).ToString)
            item.Code = dr(1).ToString
            item.Description = dr(2).ToString
            results.Add(item)
        Next
    End If

    Return results
End Function
```

**Stored Procedure:** usp_Get_NAICS_ClassCodeData  
**Parameters:** @SearchItemNum OR @SearchStartsWithDscr OR @SearchContainsDscr (varchar)  
**Returns:** DataTable with columns: NacisType_Id (column 0), Code (column 1), Description (column 2)  
**Connection String:** "connDiamondReports"

---

## File: ClassificationHelper.vb

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/BOP/ClassificationHelper.vb  
**Purpose:** BOP classification search and program name lookup

### Data Retrieval Operations:

**Operation: GetClassificationsForProgramTypeId**  
**Purpose:** Search BOP classifications by program type with optional filtering for office or shop classifications  
**Operation Type:** Data Retrieval (SELECT)  
**Database Interaction:** Stored Procedure usp_BOPCLASSNEW_ClassCode_Classification_Search  
**Parameters:**
  - @programtype: String - Program type code (CT, CTO, CTS, AP, OF, RE, RS, SE, WH, etc.)
  - @searchstring: String - Search filter ("Office" for CTO, "Shop" for CTS, empty for others)
**Return Type:** List(Of KeyValuePair(Of String, String)) with text (ClassDesc) and value (ClassCode-ClassDesc{[Dia_classificationtype_id}])  
**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/BOP/ClassificationHelper.vb (Line 9-63)  
**Code Snippet:**
```vb
Public Shared Function GetClassificationsForProgramTypeId(programType As String) As List(Of KeyValuePair(Of String, String))
    Dim results As New List(Of KeyValuePair(Of String, String))

    Using conn As New System.Data.SqlClient.SqlConnection(System.Configuration.ConfigurationManager.AppSettings("connQQ"))
        Using cmd As New System.Data.SqlClient.SqlCommand()
            If (programType.ToLower().Trim() = "cto") Then
                cmd.Parameters.AddWithValue("@programtype", "CT")
                cmd.Parameters.AddWithValue("@searchstring", "Office")
            Else
                If programType.ToLower().Trim() = "cts" Then
                    cmd.Parameters.AddWithValue("@programtype", "CT")
                    cmd.Parameters.AddWithValue("@searchstring", "Shop")
                Else
                    cmd.Parameters.AddWithValue("@programtype", programType)
                    cmd.Parameters.AddWithValue("@searchstring", "")
                End If
            End If
            cmd.Connection = conn
            conn.Open()

            cmd.CommandText = "usp_BOPCLASSNEW_ClassCode_Classification_Search"
            cmd.CommandType = CommandType.StoredProcedure

            Using reader As System.Data.SqlClient.SqlDataReader = cmd.ExecuteReader()
                If reader.HasRows Then
                    While reader.Read()
                        If reader.IsDBNull(0) = False AndAlso reader.IsDBNull(1) = False AndAlso reader.IsDBNull(2) = False Then
                            Dim text As String = reader.GetString(1)
                            Dim v As String = reader.GetString(0) + "-" + reader.GetString(1) + "{[" + reader.GetInt32(2).ToString() + "}]"
                            Dim valPair As New KeyValuePair(Of String, String)(text, v)
                            results.Add(valPair)
                        End If
                    End While
                End If
            End Using
        End Using
    End Using

    Return results
End Function
```

**Stored Procedure:** usp_BOPCLASSNEW_ClassCode_Classification_Search  
**Parameters:** @programtype (varchar), @searchstring (varchar)  
**Returns:** DataReader with columns: ClassCode (column 0), ClassDesc (column 1), Dia_classificationtype_id (column 2)  
**Connection String:** "connQQ" (via ConfigurationManager.AppSettings)

**Note:** Method comment indicates this function may not be used - called from JavaScript that is now commented out

---

**Operation: GetProgramNameByClassCode**  
**Purpose:** Retrieve program name for a BOP class code (delegates to QueryHelper)  
**Operation Type:** Data Retrieval (SELECT)  
**Database Interaction:** Delegates to QueryHelper.GetProgramNameByClassCode  
**Parameters:**
  - @ClassCode: String - BOP class code (leading zeros trimmed)
**Return Type:** String (Program name: Apartments, Contractors, Office, Retail, Restaurant, Service, Warehouse, etc.)  
**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/BOP/ClassificationHelper.vb (Line 65-68)  
**Code Snippet:**
```vb
Public Shared Function GetProgramNameByClassCode(ByVal BOPNewClassCode As String) As String
    Dim spQuery = New IFM.VR.Common.Helpers.BOP.QueryHelper()
    Return spQuery.GetProgramNameByClassCode(BOPNewClassCode)
End Function
```

**Stored Procedure:** usp_get_BopClassNewData (via QueryHelper)  
**Parameters:** @ClassCode (varchar)  
**Returns:** Program name via QueryHelper.GetProgramNameByClassCode

**Note:** Contains commented-out code showing previous implementation that called usp_BOPCLASSNEW_ClassCode_Classification_Search directly

---

## Data Binding Patterns

### File: ctl_BOP_NaicsCode.ascx.vb

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/BOP/ClassCode/ctl_BOP_NaicsCode.ascx.vb  
**Purpose:** NAICS code display and capture

**Control Binding: txtNaicsCode**  
**Data Source:** Quote.Policyholder.Name.NAICS property or Quote.GetDevDictionaryItem("", "NAICS")  
**Binding Mechanism:** Manual population in Populate() method  
**Data Type:** String (NAICS code)  
**Source:** Line 24-40  
**Code Snippet:**
```vb
Private Sub PopulateNaicsFields()
    If Quote IsNot Nothing Then
        Dim dictNaicsCode As String = Quote.GetDevDictionaryItem("", "NAICS")
        Dim dictNaicsDescription As String = Quote.GetDevDictionaryItem("", "NAICSdescription")

        If Not String.IsNullOrWhiteSpace(dictNaicsCode) Then
            txtNaicsCode.Text = dictNaicsCode
            If Not String.IsNullOrWhiteSpace(dictNaicsDescription) Then
                txtNaicsDescription.Text = dictNaicsDescription
            Else
                txtNaicsDescription.Text = NaicsCodeHelper.LookUpNaicsDescription(dictNaicsCode)
            End If
            HideNaicsFind()
            Return
        End If

        txtNaicsCode.Text = Quote.Policyholder.Name.NAICS
        txtNaicsDescription.Text = NaicsCodeHelper.LookUpNaicsDescription(Quote.Policyholder.Name.NAICS)
        ShowNaicsFind()
    End If
End Sub
```

**Binds:** txtNaicsCode (TextBox), txtNaicsDescription (TextBox)  
**Data Method:** NaicsCodeHelper.LookUpNaicsDescription() calls usp_Get_NAICS_Description  
**Display:** NAICS code and description  
**Save:** Quote.Policyholder.Name.NAICS = txtNaicsCode.Text (Line 56-59)

---

### File: ctl_BOP_App_Location.ascx.vb

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/BOP/ctl_BOP_App_Location.ascx.vb  
**Purpose:** Location data display and management

**Control Binding: lblAccordHeader**  
**Data Source:** MyLocation.Address.DisplayAddress property (MyLocation = Quote.Locations[LocationIndex])  
**Binding Mechanism:** Manual population in Populate() method  
**Data Type:** String (formatted address)  
**Source:** Line 33-47  
**Code Snippet:**
```vb
Public Overrides Sub Populate()
    Dim title As String = Nothing
    Dim titleLen As Integer = 40

    If Me.MyLocation.IsNotNull Then
        If MyLocation.Address IsNot Nothing AndAlso MyLocation.Address.DisplayAddress IsNot Nothing AndAlso MyLocation.Address.DisplayAddress <> String.Empty Then
            title = "Location #" & (Me.LocationIndex + 1).ToString & " - "
            If MyLocation.Address.DisplayAddress.Length > titleLen Then
                title += MyLocation.Address.DisplayAddress.Substring(0, titleLen) & "..."
            Else
                title += MyLocation.Address.DisplayAddress
            End If
        Else
            title = "Location #" & (Me.LocationIndex + 1).ToString
        End If
        lblAccordHeader.Text = title
    End If

    Me.PopulateChildControls()
End Sub
```

**Binds:** lblAccordHeader (Label)  
**Data Method:** Direct property access to Quote.Locations collection  
**Display:** Location title with address (truncated to 40 chars)  

**Note:** Location detail fields (SquareFeet, YearBuilt, Updates) moved to ctl_BOP_App_Building.ascx.vb

---

### File: ctl_BOP_App_Building.ascx.vb

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/BOP/ctl_BOP_App_Building.ascx.vb  
**Purpose:** Building data display, capture, and additional interest management

**Control Binding: Building Fields**  
**Data Source:** MyBuilding property (Quote.Locations[LocationIndex].Buildings[BuildingIndex])  
**Binding Mechanism:** Manual population in Populate() method  
**Data Type:** Various (Integer for SquareFeet/YearBuilt, String for Update years, Decimal for Limits)  
**Source:** Line 98-142  
**Code Snippet:**
```vb
Public Overrides Sub Populate()
    If MyBuilding.IsNotNull Then
        Me.lblAccordHeader.Text = "Building #{0} - {1}".FormatIFM(Me.BuildingIndex + 1, Me.MyBuilding.Description).Ellipsis(55)
        lblBuildingLimit.Text = "Building Limit: " & MyBuilding.Limit
        lblPersonalPropertyLimit.Text = "Personal Property Limit: " & MyBuilding.PersonalPropertyLimit

        ' Year Roof Updated
        If MyBuilding.Updates.RoofUpdateYear <> "0" Then txtYearRoofUpdated.Text = MyBuilding.Updates.RoofUpdateYear Else txtYearRoofUpdated.Text = ""
        ' Year Plumbing Updated
        If MyBuilding.Updates.PlumbingUpdateYear <> "0" Then txtYearPlumbingUpdated.Text = MyBuilding.Updates.PlumbingUpdateYear Else txtYearPlumbingUpdated.Text = ""
        ' Year Wiring Updated
        If MyBuilding.Updates.ElectricUpdateYear <> "0" Then txtYearWiringUpdated.Text = MyBuilding.Updates.ElectricUpdateYear Else txtYearWiringUpdated.Text = ""
        ' Year Heat Updated
        If MyBuilding.Updates.CentralHeatUpdateYear <> "0" Then txtYearHeatUpdated.Text = MyBuilding.Updates.CentralHeatUpdateYear Else txtYearHeatUpdated.Text = ""

        If IsNewCo() Then
            ' Square Feet
            If MyBuilding.SquareFeet <> "0" Then txtSquareFeetNewCo.Text = MyBuilding.SquareFeet Else txtSquareFeetNewCo.Text = ""
            txtSquareFeetNewCo.Enabled = False
            ' Year Built
            If MyBuilding.YearBuilt <> "0" Then txtYearBuiltNewCo.Text = MyBuilding.YearBuilt Else txtYearBuiltNewCo.Text = ""
            txtYearBuiltNewCo.Enabled = False
            ' Number of Stories
            If MyBuilding.NumberOfStories <> "0" Then txtNumOfStoriesNewCo.Text = MyBuilding.NumberOfStories Else txtNumOfStoriesNewCo.Text = ""
            txtNumOfStoriesNewCo.Enabled = False
        Else
            ' Square Feet
            If MyBuilding.SquareFeet <> "0" Then txtSquareFeet.Text = MyBuilding.SquareFeet Else txtSquareFeet.Text = ""
            ' Year Built
            If MyBuilding.YearBuilt <> "0" Then txtYearBuilt.Text = MyBuilding.YearBuilt Else txtYearBuilt.Text = ""
        End If
    End If
End Sub
```

**Binds:** Multiple TextBoxes for building properties  
**Data Method:** Direct property access to Quote.Locations.Buildings collection  
**Display:** Building details including limits, square feet, year built, update years  
**Save:** Line 183-194 saves back to MyBuilding properties

---

**Control Binding: Loss Payee Dropdowns**  
**Data Source:** Quote.AdditionalInterests collection  
**Binding Mechanism:** LoadPayeeDDLs() method populates dropdowns  
**Data Type:** List(Of QuickQuoteAdditionalInterest)  
**Source:** Line 39-69  
**Code Snippet:**
```vb
Private Sub LoadPayeeDDLs()
    ddlBuildingLimitLossPayeeName.Items.Clear()
    ddlPersonalPropertyLimitLossPayeeName.Items.Clear()

    Dim li As New ListItem()
    li.Text = "N/A"
    li.Value = ""
    ddlBuildingLimitLossPayeeName.Items.Add(li)
    Dim li2 As New ListItem()
    li2.Text = "N/A"
    li2.Value = ""
    ddlPersonalPropertyLimitLossPayeeName.Items.Add(li2)

    If Quote IsNot Nothing AndAlso Quote.AdditionalInterests IsNot Nothing Then
        For Each ai As QuickQuote.CommonObjects.QuickQuoteAdditionalInterest In Quote.AdditionalInterests
            li = New ListItem
            li.Text = ai.Name.DisplayName
            li.Value = ai.ListId
            ddlBuildingLimitLossPayeeName.Items.Add(li)
            li2 = New ListItem
            li2.Text = ai.Name.DisplayName
            li2.Value = ai.ListId
            ddlPersonalPropertyLimitLossPayeeName.Items.Add(li2)
        Next
    End If
End Sub
```

**Binds:** ddlBuildingLimitLossPayeeName (DropDownList), ddlPersonalPropertyLimitLossPayeeName (DropDownList)  
**Data Method:** Iterates Quote.AdditionalInterests collection  
**Display:** ai.Name.DisplayName  
**Value:** ai.ListId  
**Save:** Line 203-268 saves selected AI to MyBuilding.AdditionalInterests with type, ATIMA/ISAOA flags

---

### File: ctl_BOP_App_LocationList.ascx.vb

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/BOP/ctl_BOP_App_LocationList.ascx.vb  
**Purpose:** Location collection management using Repeater pattern

**Control Binding: Repeater1**  
**Data Source:** Quote.Locations collection  
**Binding Mechanism:** Repeater.DataBind() for structural binding, child controls handle data population  
**Data Type:** List(Of QuickQuoteLocation)  
**Source:** Line 17-29  
**Code Snippet:**
```vb
Public Overrides Sub Populate()
    If Me.Quote.IsNotNull Then
        Me.Repeater1.DataSource = Me.Quote.Locations
        Me.Repeater1.DataBind()

        Me.FindChildVrControls()

        Dim lIndex As Int32 = 0
        For Each cnt In Me.GatherChildrenOfType(Of ctl_BOP_App_Location)
            cnt.LocationIndex = lIndex
            cnt.Populate()
            lIndex += 1
        Next
    End If
End Sub
```

**Binds:** Repeater1 (Repeater control)  
**Data Method:** Direct collection binding - Repeater creates structure, child ctl_BOP_App_Location controls populate individual location data  
**Display:** Location collection accordion  
**Pattern:** Structural binding only - each child control's Populate() method handles property-to-field mapping

---

### File: ctl_BOP_App_BuildingList.ascx.vb

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/BOP/ctl_BOP_App_BuildingList.ascx.vb  
**Purpose:** Building collection management using Repeater pattern

**Control Binding: Repeater1**  
**Data Source:** Quote.Locations[LocationIndex].Buildings collection  
**Binding Mechanism:** Repeater.DataBind() for structural binding, child controls handle data population  
**Data Type:** List(Of QuickQuoteBuilding)  
**Source:** Line 24-44  
**Code Snippet:**
```vb
Public Overrides Sub Populate()
    If Me.Quote.IsNotNull Then
        If Me.Quote.Locations.HasItemAtIndex(Me.LocationIndex) Then
            Dim loc As QuickQuote.CommonObjects.QuickQuoteLocation = Me.Quote.Locations.GetItemAtIndex(Me.LocationIndex)

            If loc.IsNotNull Then
                If loc.Buildings.IsNotNull AndAlso loc.Buildings.Count > 0 Then
                    Me.Repeater1.DataSource = loc.Buildings
                    Me.Repeater1.DataBind()
                End If
            End If

            Me.FindChildVrControls()
            Dim bIndex As Int32 = 0
            For Each cnt In Me.GatherChildrenOfType(Of ctl_BOP_App_Building)
                cnt.LocationIndex = Me.LocationIndex
                cnt.BuildingIndex = bIndex
                cnt.Populate()
                bIndex += 1
            Next
        End If
    End If
End Sub
```

**Binds:** Repeater1 (Repeater control)  
**Data Method:** Direct collection binding - Repeater creates structure, child ctl_BOP_App_Building controls populate individual building data  
**Display:** Building collection accordion within location  
**Pattern:** Structural binding only - each child control's Populate() method handles property-to-field mapping

---

### File: ctlCommercialUWQuestionList.ascx.vb

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/BOP/ctlCommercialUWQuestionList.ascx.vb  
**Purpose:** Underwriting questions collection display and capture

**Control Binding: rptUWQ**  
**Data Source:** VR.Common.UWQuestions.UWQuestions.GetCommercialBOPUnderwritingQuestions() method  
**Binding Mechanism:** Repeater.DataBind() binds UW question sections  
**Data Type:** IEnumerable(Of IEnumerable(Of VRUWQuestion)) grouped by SectionName  
**Source:** Line 45-86  
**Code Snippet:**
```vb
Public Overrides Sub Populate()
    ' ... [setup code] ...
    
    If Me.Quote IsNot Nothing Then
        Select Case Me.Quote.LobType
            Case QuickQuoteObject.QuickQuoteLobType.CommercialBOP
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

                Dim showApartmentSection As Boolean = DetermineShowApartmentSection()

                Dim sections = From question In VR.Common.UWQuestions.UWQuestions.GetCommercialBOPUnderwritingQuestions()
                               Where showApartmentSection Or question.SectionName.ToUpper() <> "Business Owners - Apartments and Condos".ToUpper()
                               Group question By question.SectionName
                               Into Group
                               Select Group

                BindQuestions(sections, Me.SubQuoteFirst?.PolicyUnderwritings)
        End Select
    End If
End Sub
```

**Binds:** rptUWQ (Repeater control)  
**Data Method:** GetCommercialBOPUnderwritingQuestions() retrieves question definitions, PopulateQuestions() merges with Quote.PolicyUnderwritings answers  
**Display:** UW questions grouped by section with Yes/No/Additional Info  
**Save:** Line 208-218 clears and rebuilds SubQuotes.PolicyUnderwritings from child control responses  
**Database Call:** GetProgramNameByBOPNewClassCode() calls ClassificationHelper.GetProgramNameByClassCode() which queries usp_get_BopClassNewData (cached in programLookupCache dictionary)

---

### File: ctl_BOP_App_AdditionalServices.ascx.vb

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/BOP/ctl_BOP_App_AdditionalServices.ascx.vb  
**Purpose:** Beauticians additional services checkbox collection

**Control Binding: Checkboxes**  
**Data Source:** SubQuotes.BeauticiansProfessionalLiabilityDescription property  
**Binding Mechanism:** Manual population parsing comma-separated string  
**Data Type:** String (comma-separated service list)  
**Source:** Line 33-52  
**Code Snippet:**
```vb
Public Overrides Sub Populate()
    Dim additionalServices As String = ""
    If SubQuotes IsNot Nothing Then
        For Each subquote As QuickQuoteObject In SubQuotes
            If subquote.HasBeauticiansProfessionalLiability Then
                additionalServices = UCase(subquote.BeauticiansProfessionalLiabilityDescription)
                chkManicures.Checked = additionalServices.Contains("MANICURES")
                chkPedicures.Checked = additionalServices.Contains("PEDICURES")
                chkWaxes.Checked = additionalServices.Contains("WAXES")
                chkThreading.Checked = additionalServices.Contains("THREADING")
                chkHairExt.Checked = additionalServices.Contains("HAIR EXTENSIONS")
                chkCosmetology.Checked = additionalServices.Contains("COSMETOLOGY SERVICES")
                Exit For
            End If
        Next
    End If
    Me.PopulateChildControls()
End Sub
```

**Binds:** chkManicures, chkPedicures, chkWaxes, chkThreading, chkHairExt, chkCosmetology (CheckBoxes)  
**Data Method:** Parse SubQuotes.BeauticiansProfessionalLiabilityDescription string  
**Display:** Service checkboxes  
**Save:** Line 61-100 builds comma-separated string from checkboxes and saves to SubQuotes.BeauticiansProfessionalLiabilityDescription

---

## Data Flow Patterns

### NAICS Code Lookup Flow

**Source:** User initiates NAICS code search  
**Flow Path:** [UI] → [ctl_BOP_NaicsCode.ascx.vb] → [NaicsCodeHelper] → [usp_Get_NAICS_Description] → [Database]

**Step-by-step:**
1. User selects NAICS code via ctl_BOP_NaicsCodeLookup.ascx popup (JavaScript-based search)
2. ctl_BOP_NaicsCode.ascx.vb.PopulateNaicsFields() calls NaicsCodeHelper.LookUpNaicsDescription()
3. NaicsCodeHelper.LookUpNaicsDescription() executes usp_Get_NAICS_Description stored procedure
4. Result displayed in txtNaicsDescription TextBox
5. Save() method stores txtNaicsCode.Text to Quote.Policyholder.Name.NAICS property

**Source References:**
- UI: //ifi/source-code/.../ctl_BOP_NaicsCode.ascx
- Code-Behind: //ifi/source-code/.../ctl_BOP_NaicsCode.ascx.vb (Line 24-40)
- Helper: //ifi/source-code/.../NaicsCodeHelper.vb (Line 9-21)
- Stored Procedure: usp_Get_NAICS_Description

---

### BOP Classification Lookup Flow

**Source:** User selects BOP program type or classifies building  
**Flow Path:** [UI] → [ctlCommercialUWQuestionList.ascx.vb] → [ClassificationHelper] → [QueryHelper] → [usp_get_BopClassNewData] → [Database]

**Step-by-step:**
1. ctlCommercialUWQuestionList.ascx.vb.Populate() iterates Quote.Locations.Buildings.BuildingClassifications
2. For each buildingClass, calls GetProgramNameByBOPNewClassCode(buildingClass.ClassCode)
3. ClassificationHelper.GetProgramNameByClassCode() delegates to QueryHelper
4. QueryHelper.GetProgramNameByClassCode() executes usp_get_BopClassNewData with @ClassCode parameter
5. Result cached in programLookupCache dictionary to minimize database calls
6. Program name determines if "Apartments" UW questions section should display

**Source References:**
- Code-Behind: //ifi/source-code/.../ctlCommercialUWQuestionList.ascx.vb (Line 87-95, Line 239-251)
- Helper: //ifi/source-code/.../ClassificationHelper.vb (Line 65-68)
- QueryHelper: //ifi/source-code/.../QueryHelper.vb (Line 52-85)
- Stored Procedure: usp_get_BopClassNewData

---

### Building Data Save Flow

**Source:** User enters building details and clicks Save  
**Flow Path:** [UI] → [ctl_BOP_App_Building.ascx.vb] → [Quote.Locations[].Buildings[]] → [In-Memory Quote Object]

**Step-by-step:**
1. User enters building details in ctl_BOP_App_Building.ascx UI (SquareFeet, YearBuilt, Update Years, Loss Payees)
2. Save button click triggers ctl_BOP_App_Building.ascx.vb.Save()
3. Save() method copies UI field values to MyBuilding properties
4. MyBuilding properties map to Quote.Locations[LocationIndex].Buildings[BuildingIndex] object
5. Additional Interest selections copied to MyBuilding.AdditionalInterests collection with type/flags
6. Quote object persisted by parent workflow (not shown in this file)

**Source References:**
- UI: //ifi/source-code/.../ctl_BOP_App_Building.ascx
- Code-Behind: //ifi/source-code/.../ctl_BOP_App_Building.ascx.vb (Line 183-259)
- Property: MyBuilding = Quote.Locations[LocationIndex].Buildings[BuildingIndex] (Line 19-26)

**Note:** No direct database operations in building save - data stored in Quote object for batch persistence

---

### Location/Building Collection Binding Flow

**Source:** Page load displays location and building lists  
**Flow Path:** [UI] → [ctl_BOP_App_LocationList.ascx.vb] → [ctl_BOP_App_Location.ascx.vb] → [ctl_BOP_App_BuildingList.ascx.vb] → [ctl_BOP_App_Building.ascx.vb]

**Step-by-step:**
1. ctl_BOP_App_LocationList.ascx.vb.Populate() binds Repeater1.DataSource = Quote.Locations
2. Repeater1.DataBind() creates structural HTML for location accordion
3. For each location, child ctl_BOP_App_Location control Populate() called with LocationIndex
4. ctl_BOP_App_BuildingList.ascx.vb.Populate() binds Repeater1.DataSource = loc.Buildings
5. Repeater1.DataBind() creates structural HTML for building accordion
6. For each building, child ctl_BOP_App_Building control Populate() called with LocationIndex and BuildingIndex
7. ctl_BOP_App_Building.Populate() maps MyBuilding properties to UI fields

**Source References:**
- LocationList: //ifi/source-code/.../ctl_BOP_App_LocationList.ascx.vb (Line 17-29)
- Location: //ifi/source-code/.../ctl_BOP_App_Location.ascx.vb (Line 33-61)
- BuildingList: //ifi/source-code/.../ctl_BOP_App_BuildingList.ascx.vb (Line 24-44)
- Building: //ifi/source-code/.../ctl_BOP_App_Building.ascx.vb (Line 98-167)

**Pattern:** Repeater pattern for structural binding only - child controls handle property-to-field mapping

---

## Stored Procedure Inventory

**Stored Procedures Used by BOP:**

### 1. usp_get_BopClassNewData
   - **Purpose:** Retrieve BOP class data by multiple parameters (classification ID, BOP class ID, class code, program type)
   - **Parameters:**
     - @dia_classificationtype_id (int) - Diamond classification type identifier
     - @BOPClassId (varchar) - BOP class identifier
     - @ClassCode (varchar) - BOP class code
     - @ProgramType (varchar) - Program type code (AP, CT, OF, RE, RS, SE, WH, etc.)
     - @UsedInNewBOP (bit) - Filter for new BOP classes (always 1)
   - **Returns:** DataTable with columns: ClassDesc, BOPClass_Id, ProgramType, ClassCode, Dia_classificationtype_id, Footnote
   - **Called From:**
     - QueryHelper.GetDataByClassification() - Line 145
     - QueryHelper.GetDataByBOPClassId() - Line 153
     - QueryHelper.GetProgramNameByClassCode() - Line 52
     - QueryHelper.GetClassDescByProgramType() - Line 134

---

### 2. usp_Get_NAICS_Description
   - **Purpose:** Retrieve NAICS code description for display
   - **Parameters:**
     - @NaicsCode (varchar) - NAICS code to lookup
   - **Returns:** Single column DataTable with NAICS description text
   - **Called From:**
     - NaicsCodeHelper.LookUpNaicsDescription() - Line 9
     - ctl_BOP_NaicsCode.ascx.vb.PopulateNaicsFields() - Line 24

---

### 3. usp_Get_NAICS_ClassCodeData
   - **Purpose:** Search NAICS codes by item number, description starts with, or description contains
   - **Parameters:**
     - @SearchItemNum (varchar) - Item number search (optional)
     - @SearchStartsWithDscr (varchar) - Description starts with search (optional)
     - @SearchContainsDscr (varchar) - Description contains search (optional)
   - **Returns:** DataTable with columns: NacisType_Id (column 0), Code (column 1), Description (column 2)
   - **Called From:**
     - NaicsCodeHelper.GetNaicsCodes() - Line 23

---

### 4. usp_BOPCLASSNEW_ClassCode_Classification_Search
   - **Purpose:** Search BOP classifications by program type with optional filtering
   - **Parameters:**
     - @programtype (varchar) - Program type code
     - @searchstring (varchar) - Search filter for classification description
   - **Returns:** DataReader with columns: ClassCode (column 0), ClassDesc (column 1), Dia_classificationtype_id (column 2)
   - **Called From:**
     - ClassificationHelper.GetClassificationsForProgramTypeId() - Line 9 (may not be actively used)

---

## Data Access Patterns Observed

**Data Service Naming:**
- Helper pattern: BOP helpers in IFM.VR.Common/Helpers/BOP/ folder
- QueryHelper.vb: Primary data access for BOP class data
- NaicsCodeHelper.vb: NAICS code lookups
- ClassificationHelper.vb: Classification searches

**Stored Procedure Naming:**
- usp_get_BopClassNewData: BOP class data retrieval (multiple parameter variants)
- usp_Get_NAICS_Description: NAICS description lookup
- usp_Get_NAICS_ClassCodeData: NAICS code search
- usp_BOPCLASSNEW_ClassCode_Classification_Search: Classification search

**Connection Management:**
- "ConnQQ": BOP class data and classification queries (QueryHelper, ClassificationHelper)
- "connDiamondReports": NAICS code lookups (NaicsCodeHelper)
- SPManager class: Centralized stored procedure execution helper
- Using statement pattern: Ensures proper connection disposal

**Error Handling:**
- Null checks before accessing DataTable rows
- String.IsNullOrEmpty/IsNullOrWhiteSpace validation
- IsLoaded extension method checks on collections
- Try-catch not evident in helper methods - exceptions propagate to calling code

**Parameter Construction:**
- SPManager methods: AddStringParameter, AddIntegerParamater, AddBitParamater
- SqlParameter objects with explicit data types
- Parameterized queries throughout - no string concatenation SQL

**Data Binding Patterns:**
- Repeater pattern: Structural binding to collections (Locations, Buildings)
- Property-to-field mapping: Quote object properties populate UI controls
- Manual population: Populate() methods in code-behind files
- Collection management: AdditionalInterests, PolicyUnderwritings, SubQuotes
- Checkbox parsing: Comma-separated string to/from checkbox collection

**Caching:**
- programLookupCache dictionary in ctlCommercialUWQuestionList.ascx.vb
- Minimizes repeated database calls for BOP program name lookups
- Dictionary<String, String> caches ClassCode → ProgramName mappings

---

## Connection String Configuration

**Connection String: "ConnQQ"**
- **Configuration Location:** ConfigurationManager.AppSettings("connQQ") or ConnectionStrings("ConnQQ")
- **Usage Context:** BOP class data queries, classification searches
- **Used By:**
  - QueryHelper.vb: SPManager("ConnQQ", "usp_get_BopClassNewData")
  - ClassificationHelper.vb: SqlConnection(ConfigurationManager.AppSettings("connQQ"))
- **Source:** //ifi/source-code/.../QueryHelper.vb (Line 52, 134, 145, 153), ClassificationHelper.vb (Line 14)

---

**Connection String: "connDiamondReports"**
- **Configuration Location:** ConfigurationManager.AppSettings or ConnectionStrings
- **Usage Context:** NAICS code lookups and searches
- **Used By:**
  - NaicsCodeHelper.vb: SPManager("connDiamondReports", "usp_Get_NAICS_Description")
  - NaicsCodeHelper.vb: SPManager("connDiamondReports", "usp_Get_NAICS_ClassCodeData")
- **Source:** //ifi/source-code/.../NaicsCodeHelper.vb (Line 13, 26)

---

## Notes for Cross-Module Interaction Specialist

**Cross-Module Data Patterns:**
1. **Quote Object Sharing:** BOP controls access shared QuickQuoteObject passed between modules
2. **Additional Interests:** Quote.AdditionalInterests collection shared across modules - BOP building controls manage loss payees copied from global AI list
3. **SubQuotes Collection:** Multi-state quotes use SubQuotes collection - BOP controls access SubQuoteFirst or iterate SubQuotes
4. **Classification Data:** BOP program types and class codes may be referenced by rating or underwriting modules
5. **NAICS Code Storage:** Quote.Policyholder.Name.NAICS stored at policyholder level - shared across LOBs
6. **PolicyUnderwritings:** UW question answers stored in SubQuotes.PolicyUnderwritings - may be read by underwriting workflow or rating modules
7. **BuildingClassifications:** Quote.Locations.Buildings.BuildingClassifications collection drives UW question visibility and program type determination

**Data Dependencies:**
- ClassificationHelper.GetProgramNameByClassCode() used by ctlCommercialUWQuestionList.ascx.vb to determine if "Apartments" UW section should display
- NaicsCodeHelper.LookUpNaicsDescription() called when populating NAICS fields to retrieve description from code
- QueryHelper methods provide centralized BOP class data access for multiple UI controls

---

## Notes for Mason (Consolidator)

**Data Storage Requirements:**
1. **NAICS Code:** Quote.Policyholder.Name.NAICS (String) - stored at policyholder level, shared across LOBs
2. **Building Properties:** SquareFeet, YearBuilt, NumberOfStories, Updates (RoofUpdateYear, PlumbingUpdateYear, ElectricUpdateYear, CentralHeatUpdateYear)
3. **Building Limits:** Limit (Building), PersonalPropertyLimit
4. **Additional Interests:** Loss Payee selections with TypeId, ATIMA/ISAOA flags, stored in MyBuilding.AdditionalInterests with "Building" or "Business Personal Property" description
5. **UW Question Answers:** PolicyUnderwritingCodeId, PolicyUnderwritingAnswer (1=Yes, -1=No, 0=Not Answered), PolicyUnderwritingExtraAnswer stored in SubQuotes.PolicyUnderwritings
6. **Program Classification:** BOP class code stored in BuildingClassifications collection, program type derived via database lookup
7. **Additional Services:** BeauticiansProfessionalLiabilityDescription (comma-separated string) stored in SubQuotes for beautician program

**Database-Driven Options:**
- NAICS codes: usp_Get_NAICS_ClassCodeData returns searchable list
- BOP classifications: usp_get_BopClassNewData returns class descriptions by program type
- Program types: AP (Apartments), CT (Contractors), CTO (Contractors - Office), CTS (Contractors - Service), OF (Office), RE (Retail), RS (Restaurant), SE (Service), WH (Warehouse)
- Loss Payee types: ddlBuildingLimitLossPayeeType and ddlPersonalPropertyLimitLossPayeeType populated from Static Data

**Collection Management:**
- Locations: List(Of QuickQuoteLocation) managed by Repeater pattern
- Buildings: List(Of QuickQuoteBuilding) per location managed by Repeater pattern
- AdditionalInterests: Shared global list, filtered copies in MyBuilding.AdditionalInterests
- PolicyUnderwritings: List(Of QuickQuotePolicyUnderwriting) per SubQuote
- SubQuotes: Multi-state support - List(Of QuickQuoteObject)

**Data Flow Key Points:**
- NAICS code lookup happens on-demand via stored procedure (not cached in static data)
- BOP program name derived from class code via database query (cached in ctlCommercialUWQuestionList)
- Building data saved to in-memory Quote object, not directly to database (persistence handled by parent workflow)
- Repeater binding creates structure only - child controls populate individual item data

---

**Extraction Complete**  
**Date:** 2024-12-19  
**Next Phase:** Quality Gate 1 - Rita verification
