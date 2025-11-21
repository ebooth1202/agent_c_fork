# WCP Application Page - UI/ASCX Extraction Findings

**Extraction Date:** 2025-01-XX  
**LOB:** Workers Compensation (WCP) - Application Page  
**Specialist:** Utah (UI/ASCX Specialist)  
**Files Analyzed:** 18 ASCX control files  
**Fields Documented:** 150+ fields across all controls  

---

## Page Architecture Overview

**Entry Point:** VR3WCPApp.aspx  
**Primary Control:** ctl_WorkflowMgr_App_WCP.ascx (Workflow Manager)  
**Main Application Control:** ctl_AppSection_WCP.ascx (orchestrates all child controls)

**Workflow Manager Structure:**
- Left Navigation: ctlTreeView (navigation tree)
- Right Content Area: Application sections loaded dynamically
  - ctlCommercialUWQuestionList (UW Questions)
  - ctl_AttachmentUpload (File Upload)
  - ctl_WCP_QuoteSummary (Quote Summary Display - read-only)
  - **ctl_AppSection_WCP** (Main Application Data Entry)
  - ctl_WCP_PFSummary (Print-Friendly Summary - read-only)
  - ctl_ReturnToQuoteSide (Navigation Button)
  - ctlCommercial_IRPM (IRPM Credits/Debits)
  - ctlCommercial_DocPrint (Document Printing)

---

## WCP-Specific Controls

### File: ctl_WCP_Workplace.ascx

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_Workplace.ascx  
**Purpose:** Workplace address data entry (repeater control - multiple instances)  
**Pattern:** Multiple workplaces can be added via "Add New Workplace" button

#### Header Controls:

### Field: lblAccordHeader
- Type: Label
- Label: **"Workplace #"**
- Required: N/A
- Default: Dynamically numbered (e.g., **"Workplace #1"**, **"Workplace #2"**)
- Progressive Disclosure: None
- Source: ctl_WCP_Workplace.ascx (Line 3)

---

### Field: lnkDelete
- Type: LinkButton
- Label: **"Remove"**
- Required: N/A
- Tooltip: **"Remove Workplace"**
- Progressive Disclosure: None
- Source: ctl_WCP_Workplace.ascx (Line 6)

---

### Field: lnkClear
- Type: LinkButton
- Label: **"Clear"**
- Required: N/A
- Tooltip: **"Clear Workplace Information"**
- Progressive Disclosure: None
- Source: ctl_WCP_Workplace.ascx (Line 7)

---

### Field: lnkSave
- Type: LinkButton
- Label: **"Save"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctl_WCP_Workplace.ascx (Line 8)

---

#### Address Fields:

### Field: txtStreetNum
- Type: Textbox
- Label: **"*Street #:"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: Not specified
- TabIndex: 1
- Progressive Disclosure: None
- Source: ctl_WCP_Workplace.ascx (Line 20-22)

---

### Field: txtStreetName
- Type: Textbox
- Label: **"*Street Name:"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: Not specified
- TabIndex: 2
- Progressive Disclosure: None
- Source: ctl_WCP_Workplace.ascx (Line 26-28)

---

### Field: txtApartmentNumber
- Type: Textbox
- Label: **"Apt/Suite #:"**
- Required: No
- Default: None
- MaxLength: Not specified
- TabIndex: 3
- Progressive Disclosure: None
- Source: ctl_WCP_Workplace.ascx (Line 41-43)

---

### Field: txtZipcode
- Type: Textbox
- Label: **"*ZIP:"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: Not specified
- TabIndex: 4
- Progressive Disclosure: Triggers city dropdown population via ZIP lookup
- Source: ctl_WCP_Workplace.ascx (Line 32-34)

---

### Field: ddCityName
- Type: Dropdown
- Label: **"*City:"**
- Required: Yes (UI asterisk present)
- Default: None
- Options: DATASOURCE - Dynamically populated based on ZIP code entry
- TabIndex: 5 (dropdown)
- Progressive Disclosure: None
- Source: ctl_WCP_Workplace.ascx (Line 38-40)

---

### Field: txtCity
- Type: Textbox
- Label: **"*City:"** (shares label with ddCityName)
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: 25
- TabIndex: 5 (textbox - alternate to dropdown)
- Progressive Disclosure: Alternate input to ddCityName (one or the other is used)
- Source: ctl_WCP_Workplace.ascx (Line 40)

---

### Field: ddState
- Type: Dropdown
- Label: **"*State:"**
- Required: Yes (UI asterisk present)
- Default: None
- Options: DATASOURCE - State list
- TabIndex: 6
- Progressive Disclosure: None
- Source: ctl_WCP_Workplace.ascx (Line 47-49)

---

### Field: txtCounty
- Type: Textbox
- Label: **"*County:"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: Not specified
- TabIndex: 7
- Progressive Disclosure: None
- Source: ctl_WCP_Workplace.ascx (Line 54-56)

---

### Field: lblMsg
- Type: Label
- Label: **"&nbsp;"** (default blank)
- Required: N/A
- Default: Blank space
- ForeColor: Red
- Progressive Disclosure: None
- Note: Used for error/validation message display
- Source: ctl_WCP_Workplace.ascx (Line 59)

---

### File: ctl_WCP_NamedIndividual.ascx

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx  
**Purpose:** Named individual endorsements (inclusion/exclusion) - repeater control  
**State-Specific Endorsements:** Multiple repeaters in ctl_AppSection_WCP.ascx for different endorsement types:
- **rptInclOfSoleProprieters** - Inclusion of Sole Proprietors
- **rptWaiverOfSubro** - Waiver of Subrogation
- **rptExclOfAmish** - Exclusion of Amish
- **rptExclOfSoleOfficer** - Exclusion of Sole Officer
- **rptExclOfSoleProprietorsEtc_IL** - Exclusion of Sole Proprietors (IL-specific)
- **rptRejectionOfCoverageEndorsement** - Rejection of Coverage Endorsement

#### Header Controls:

### Field: lblAccordHeader
- Type: Label
- Label: **"NI Type"** (dynamically set based on endorsement type)
- Required: N/A
- Default: Varies by endorsement type
- Progressive Disclosure: None
- Source: ctl_WCP_NamedIndividual.ascx (Line 2)

---

### Field: lnkNew
- Type: LinkButton
- Label: **"Add New"**
- Required: N/A
- Tooltip: **"Add new Named Individual"**
- Progressive Disclosure: None
- Source: ctl_WCP_NamedIndividual.ascx (Line 4)

---

### Field: lnkDelete
- Type: LinkButton
- Label: **"Remove"**
- Required: N/A
- Tooltip: **"Delete Workplace"** (Note: appears to be copy/paste error in tooltip)
- Progressive Disclosure: None
- Source: ctl_WCP_NamedIndividual.ascx (Line 5)

---

### Field: lnkSave
- Type: LinkButton
- Label: **"Save"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctl_WCP_NamedIndividual.ascx (Line 6)

---

#### Named Individual Fields:

### Field: txtName
- Type: Textbox
- Label: **"*Name"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: Not specified
- Progressive Disclosure: None
- Source: ctl_WCP_NamedIndividual.ascx (Line 27-29)

---

### Field: ddlType
- Type: Dropdown
- Label: **"*Type"**
- Required: Yes (UI asterisk present)
- Default: None
- Options: DATASOURCE - Dynamically populated based on endorsement type
- Progressive Disclosure: None
- Source: ctl_WCP_NamedIndividual.ascx (Line 34-36)

---

### Field: trInfoRow (Informational Text)
- Type: Static Text (informational)
- Label: **"Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter."**
- Required: N/A
- Progressive Disclosure: Conditionally displayed based on endorsement type
- Source: ctl_WCP_NamedIndividual.ascx (Line 38-42)

---

### Field: lblMsg
- Type: Label
- Label: **"&nbsp;"** (default blank)
- Required: N/A
- Default: Blank space
- ForeColor: Red
- Progressive Disclosure: None
- Note: Used for error/validation message display
- Source: ctl_WCP_NamedIndividual.ascx (Line 44)

---

### Field: hdnNIType
- Type: HiddenField
- Label: N/A
- Required: N/A
- Default: None
- Progressive Disclosure: None
- Note: Stores Named Individual type for code-behind processing
- Source: ctl_WCP_NamedIndividual.ascx (Line 45)

---

## Shared Application Controls

### File: ctlInsured.ascx (via ctl_AppPolicyholder.ascx)

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/QuoteEdit/ctlInsured.ascx  
**Purpose:** Policyholder #1 information (Personal or Commercial entity)  
**Modes:** Two modes - Personal (individual) or Commercial (business) - fields conditionally displayed

#### Header Controls:

### Field: lblInsuredTitle
- Type: Label
- Label: **"Label"** (dynamically set - e.g., **"Policyholder #1"**, **"Policyholder #2"**)
- Required: N/A
- Default: Dynamic based on policyholder number
- Progressive Disclosure: None
- Source: ctlInsured.ascx (Line 5)

---

### Field: lnkRemove
- Type: LinkButton
- Label: **"Clear"**
- Required: N/A
- Tooltip: **"Clear this policyholder"**
- Progressive Disclosure: None
- Source: ctlInsured.ascx (Line 7)

---

### Field: lnkSave
- Type: LinkButton
- Label: **"Save"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctlInsured.ascx (Line 8)

---

### Field: btnCopyFromDriver
- Type: Button (HTML input)
- Label: **"Copy from a Driver"**
- Required: N/A
- Title: **"Allows you to use the name part of a driver to create policyholder #2."**
- Progressive Disclosure: Only visible for Policyholder #2 (conditional)
- Source: ctlInsured.ascx (Line 14)

---

#### Informational Text:

### Field: divPrefillInfoText
- Type: Static Text (informational)
- Label: **"Certain fields might be pre-populated with data from our database service. You can modify the prefilled data, but please be aware any changes are subject to review by your underwriter."**
- Required: N/A
- Progressive Disclosure: None
- Source: ctlInsured.ascx (Line 17-19)

---

#### Personal Name Section (divPersName - when mode = Personal):

### Field: txtFirstName
- Type: Textbox
- Label: **"*First Name:"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: 50
- TabIndex: 1
- Autofocus: Yes
- Progressive Disclosure: Only visible when Personal mode
- Source: ctlInsured.ascx (Line 24-25)

---

### Field: txtMiddleName
- Type: Textbox
- Label: **"Middle Name:"**
- Required: No
- Default: None
- MaxLength: 50
- TabIndex: 2
- Progressive Disclosure: Only visible when Personal mode
- Source: ctlInsured.ascx (Line 28-29)

---

### Field: txtLastName
- Type: Textbox
- Label: **"*Last Name:"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: 50
- TabIndex: 3
- Progressive Disclosure: Only visible when Personal mode
- Source: ctlInsured.ascx (Line 32-33)

---

### Field: ddSuffix
- Type: Dropdown
- Label: **"Suffix:"**
- Required: No
- Default: None
- Options: DATASOURCE - Suffix list (Jr., Sr., III, etc.)
- TabIndex: 4
- Progressive Disclosure: Only visible when Personal mode
- Source: ctlInsured.ascx (Line 36-38)

---

### Field: ddSex
- Type: Dropdown
- Label: **"*Gender:"**
- Required: Yes (UI asterisk present)
- Default: None
- Options: DATASOURCE - Gender list
- TabIndex: 5
- Progressive Disclosure: Only visible when Personal mode
- Source: ctlInsured.ascx (Line 41-43)

---

### Field: txtSSN
- Type: Textbox
- Label: **"SSN:"**
- Required: No
- Default: None
- MaxLength: 11
- TabIndex: 6
- Progressive Disclosure: Only visible when Personal mode
- Source: ctlInsured.ascx (Line 46-47)

---

### Field: txtBirthDate
- Type: Textbox
- Label: **"*Birth Date:"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: 10
- TabIndex: 7
- Progressive Disclosure: Only visible when Personal mode
- Source: ctlInsured.ascx (Line 50-51)

---

#### Commercial Name Section (divCommName - when mode = Commercial):

### Field: txtBusinessName
- Type: Textbox
- Label: **"*Name:"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: 50
- Width: 200px
- TabIndex: 1
- Autofocus: Yes
- Progressive Disclosure: Only visible when Commercial mode
- Source: ctlInsured.ascx (Line 58-59)

---

### Field: txtDBA
- Type: Textbox
- Label: **"DBA Name:"**
- Required: No
- Default: None
- MaxLength: 50
- Width: 200px
- TabIndex: 2
- Progressive Disclosure: Only visible when Commercial mode
- Source: ctlInsured.ascx (Line 62-63)

---

### Field: ddBusinessType
- Type: Dropdown
- Label: **"*Legal Entity:"**
- Required: Yes (UI asterisk present)
- Default: None
- Options: DATASOURCE - Business entity types (LLC, Corporation, Partnership, Sole Proprietor, Other, etc.)
- TabIndex: 3
- Progressive Disclosure: Only visible when Commercial mode; triggers txtOtherEntity when "Other" selected
- Source: ctlInsured.ascx (Line 66-67)

---

### Field: txtOtherEntity
- Type: Textbox
- Label: **"*Other Legal Entity:"**
- Required: Yes (UI asterisk present) - conditionally required when ddBusinessType = "Other"
- Default: None
- MaxLength: 250
- Width: 200px
- TabIndex: 4
- Progressive Disclosure: Revealed when ddBusinessType = "Other"
- Source: ctlInsured.ascx (Line 69-71)

---

### Field: ddTaxIDType
- Type: Dropdown
- Label: **"Tax ID Type:"**
- Required: No
- Default: None
- Options: **""** (blank, value: ""), **"FEIN"** (value: 2), **"SSN"** (value: 1)
- TabIndex: 4
- Progressive Disclosure: Only visible when Commercial mode; triggers txtFEIN or txtSSNBusiness based on selection
- Source: ctlInsured.ascx (Line 73-78)

---

### Field: txtFEIN
- Type: Textbox
- Label: **"TIN:"**
- Required: No (conditionally required when ddTaxIDType = "FEIN")
- Default: None
- MaxLength: 11
- TabIndex: 5
- Progressive Disclosure: Revealed when ddTaxIDType = "FEIN"
- Source: ctlInsured.ascx (Line 80-82)

---

### Field: txtSSNBusiness
- Type: Textbox
- Label: **"SSN:"**
- Required: No (conditionally required when ddTaxIDType = "SSN")
- Default: None
- MaxLength: 11
- TabIndex: 6
- Progressive Disclosure: Revealed when ddTaxIDType = "SSN"
- Source: ctlInsured.ascx (Line 84-86)

---

### Field: txtBusinessStarted
- Type: Textbox
- Label: **"Business Started Date:"**
- Required: No
- Default: None
- MaxLength: Not specified
- TabIndex: 7
- Progressive Disclosure: Only visible when Commercial mode
- Source: ctlInsured.ascx (Line 88-90)

---

### Field: txtYearsOfExperience
- Type: Textbox
- Label: **"Years of Experience:"**
- Required: No
- Default: None
- MaxLength: 3
- TabIndex: 8
- Progressive Disclosure: Only visible when Commercial mode
- Note: Numeric input only (keypress validation)
- Source: ctlInsured.ascx (Line 92-94)

---

### Field: txtDescriptionOfOperations
- Type: Textbox
- Label: **"Description of Operations:"**
- Required: No
- Default: None
- MaxLength: Not specified
- TabIndex: 9
- Progressive Disclosure: Only visible when Commercial mode
- Source: ctlInsured.ascx (Line 96-98)

---

#### Contact Information Section (shared between Personal and Commercial):

### Field: txtEmail
- Type: Textbox
- Label: **"Email:"**
- Required: No
- Default: None
- MaxLength: 100
- TabIndex: 9
- Progressive Disclosure: None
- Source: ctlInsured.ascx (Line 104-106)

---

### Field: txtPhone
- Type: Textbox
- Label: **"Phone:"**
- Required: No
- Default: None
- MaxLength: 13
- TabIndex: 10
- Progressive Disclosure: None
- Source: ctlInsured.ascx (Line 110-112)

---

### Field: txtPhoneExt
- Type: Textbox
- Label: **"Ext:"**
- Required: No
- Default: None
- MaxLength: 5
- Width: 50px
- TabIndex: 11
- Progressive Disclosure: None
- Source: ctlInsured.ascx (Line 113)

---

### Field: ddPhoneType
- Type: Dropdown
- Label: **"Phone Type:"**
- Required: No
- Default: None
- Options: DATASOURCE - Phone types (Mobile, Home, Work, etc.)
- TabIndex: 12
- Progressive Disclosure: None
- Source: ctlInsured.ascx (Line 116-118)

---

#### Address Information Section (tblAddressInfo):

### Field: txtStreetNum
- Type: Textbox
- Label: **"Street #:"**
- Required: No (conditionally required - see divAddressMessage)
- Default: None
- MaxLength: 35
- TabIndex: 13
- Progressive Disclosure: None
- Source: ctlInsured.ascx (Line 125-126)

---

### Field: txtStreetName
- Type: Textbox
- Label: **"Street Name:"**
- Required: No (conditionally required - see divAddressMessage)
- Default: None
- MaxLength: 65
- TabIndex: 14
- Progressive Disclosure: None
- Source: ctlInsured.ascx (Line 129-130)

---

### Field: txtAptNum
- Type: Textbox
- Label: **"Apt./Suite #:"**
- Required: No
- Default: None
- MaxLength: 30
- TabIndex: 15
- Progressive Disclosure: None
- Source: ctlInsured.ascx (Line 133-134)

---

### Field: txtCO
- Type: Textbox
- Label: **"Other:"**
- Required: No
- Default: None
- MaxLength: 30
- TabIndex: 15
- Progressive Disclosure: Alternate to OtherPrefix/txtPrefixCO (one or the other)
- Source: ctlInsured.ascx (Line 136-139)

---

### Field: OtherPrefix
- Type: Dropdown
- Label: **"Other:"** (shares label with txtCO)
- Required: No
- Default: None
- Options: **"C/O"** (value: 1), **"ATTN"** (value: 2)
- TabIndex: 4
- Progressive Disclosure: Alternate to txtCO (one or the other)
- Source: ctlInsured.ascx (Line 141-145)

---

### Field: txtPrefixCO
- Type: Textbox
- Label: N/A (paired with OtherPrefix dropdown)
- Required: No
- Default: None
- MaxLength: 30
- Width: 76px
- TabIndex: 15
- Progressive Disclosure: Used with OtherPrefix dropdown
- Source: ctlInsured.ascx (Line 146)

---

### Field: txtPOBox
- Type: Textbox
- Label: **"P.O. Box:"**
- Required: No (conditionally required - see divAddressMessage)
- Default: None
- MaxLength: 10
- TabIndex: 16
- Progressive Disclosure: None
- Source: ctlInsured.ascx (Line 151-152)

---

### Field: txtZipCode
- Type: Textbox
- Label: **"*ZIP:"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: 10
- TabIndex: 17
- Progressive Disclosure: Triggers city dropdown population via ZIP lookup
- Source: ctlInsured.ascx (Line 155-156)

---

### Field: ddCityName
- Type: Dropdown
- Label: **"*City:"**
- Required: Yes (UI asterisk present)
- Default: None
- Options: DATASOURCE - Dynamically populated based on ZIP code entry
- TabIndex: 18 (textbox alternate)
- Progressive Disclosure: None
- Source: ctlInsured.ascx (Line 159-161)

---

### Field: txtCityName
- Type: Textbox
- Label: **"*City:"** (shares label with ddCityName)
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: 25
- Width: 90px
- TabIndex: 18
- Progressive Disclosure: Alternate input to ddCityName (one or the other)
- Source: ctlInsured.ascx (Line 161)

---

### Field: ddStateAbbrev
- Type: Dropdown
- Label: **"*State:"**
- Required: Yes (UI asterisk present)
- Default: None
- Options: DATASOURCE - State list
- TabIndex: 19
- Progressive Disclosure: None
- Source: ctlInsured.ascx (Line 165-166)

---

### Field: txtGaragedCounty
- Type: Textbox
- Label: **"*County:"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: 11
- TabIndex: 20
- Progressive Disclosure: None
- Source: ctlInsured.ascx (Line 169-170)

---

### Field: divAddressMessage (Informational Text)
- Type: Static Text (informational)
- Label: **"You must enter the Street # and Street Name or the P.O. Box field."**
- Required: N/A
- Progressive Disclosure: None
- Source: ctlInsured.ascx (Line 173-175)

---

### File: ctl_App_AdditionalPolicyholder.ascx (via ctl_App_AdditionalPolicyholderList.ascx)

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Common/ctl_App_AdditionalPolicyholder.ascx  
**Purpose:** Additional policyholder information (repeater control)  
**Pattern:** Multiple additional policyholders can be added via "Add an Additional Policyholder" button

#### Header Controls:

### Field: lblAccordHeader
- Type: Label
- Label: **"Additional Policyholder #0 - "** (dynamically numbered)
- Required: N/A
- Default: Dynamic based on policyholder number
- Progressive Disclosure: None
- Source: ctl_App_AdditionalPolicyholder.ascx (Line 5)

---

### Field: lnkRemove
- Type: LinkButton
- Label: **"Remove"**
- Required: N/A
- Tooltip: **"Remove"**
- Progressive Disclosure: None
- Source: ctl_App_AdditionalPolicyholder.ascx (Line 7)

---

### Field: lnkSave
- Type: LinkButton
- Label: **"Save"**
- Required: N/A
- Tooltip: **"Save"**
- Progressive Disclosure: None
- Source: ctl_App_AdditionalPolicyholder.ascx (Line 8)

---

### Field: btnAddAdditionalPolicyholder
- Type: Button
- Label: **"Add an Additional Policyholder"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctl_App_AdditionalPolicyholderList.ascx (Line 5)

---

#### Additional Policyholder Fields:

### Field: ddTaxIdType
- Type: Dropdown
- Label: **"*Tax ID Type"**
- Required: Yes (UI asterisk present)
- Default: None
- Options: **""** (blank, value: ""), **"FEIN"** (value: 2), **"SSN"** (value: 1)
- Progressive Disclosure: Triggers txtSSN or txtFEIN based on selection
- Source: ctl_App_AdditionalPolicyholder.ascx (Line 12-17)

---

### Field: txtSSN
- Type: Textbox
- Label: **"*TIN"**
- Required: Yes (UI asterisk present) - conditionally required when ddTaxIdType = "SSN"
- Default: None
- MaxLength: Not specified
- Width: 70%
- Progressive Disclosure: Revealed when ddTaxIdType = "SSN"
- Source: ctl_App_AdditionalPolicyholder.ascx (Line 20-23)

---

### Field: txtFEIN
- Type: Textbox
- Label: **"*TIN"**
- Required: Yes (UI asterisk present) - conditionally required when ddTaxIdType = "FEIN"
- Default: None
- MaxLength: Not specified
- Width: 70%
- Progressive Disclosure: Revealed when ddTaxIdType = "FEIN"
- Source: ctl_App_AdditionalPolicyholder.ascx (Line 20-24)

---

### Field: txtName
- Type: Textbox
- Label: **"*Name"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: Not specified
- Width: 70%
- Progressive Disclosure: None
- Source: ctl_App_AdditionalPolicyholder.ascx (Line 29-31)

---

### File: ctlAccidentHistoryItem.ascx (via ctlAccidentHistoryList.ascx)

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/QuoteEdit/PPA/ctlAccidentHistoryItem.ascx  
**Purpose:** Loss history item data entry (repeater control)  
**Pattern:** Multiple loss history items can be added via "Add Loss Item" button

#### Header Controls:

### Field: lblAccordianHeader
- Type: Label
- Label: **"Label"** (dynamically set - e.g., **"Loss History Item #1"**)
- Required: N/A
- Default: Dynamic based on item number
- Progressive Disclosure: None
- Source: ctlAccidentHistoryItem.ascx (Line 3)

---

### Field: lnkRemove
- Type: LinkButton
- Label: **"Remove"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctlAccidentHistoryItem.ascx (Line 4)

---

### Field: lnkAdd (on parent list control)
- Type: LinkButton
- Label: **"Add Loss Item"**
- Required: N/A
- Tooltip: **"Add a Loss History Item"**
- Progressive Disclosure: None
- Source: ctlAccidentHistoryList.ascx (Line 10)

---

### Field: lnkSave (on parent list control)
- Type: LinkButton
- Label: **"Save"**
- Required: N/A
- Tooltip: **"Save Page"**
- Progressive Disclosure: None
- Source: ctlAccidentHistoryList.ascx (Line 11)

---

### Field: lnkClueReport (on parent list control)
- Type: LinkButton
- Label: **"View CLUE Report"**
- Required: N/A
- Tooltip: **"View CLUE Report"**
- Progressive Disclosure: None
- Source: ctlAccidentHistoryList.ascx (Line 21)

---

#### Loss History Fields:

### Field: ddLostType
- Type: Dropdown
- Label: **"*Type of Loss"**
- Required: Yes (UI asterisk present)
- Default: None
- Options: DATASOURCE - Loss types
- Progressive Disclosure: None
- Source: ctlAccidentHistoryItem.ascx (Line 10-12)

---

### Field: txtLossDate
- Type: Textbox
- Label: **"*Loss Date"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: 10
- Progressive Disclosure: None
- Source: ctlAccidentHistoryItem.ascx (Line 16-18)

---

### Field: txtAmountOfLoss
- Type: Textbox
- Label: **"*Loss Amount"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: 10
- Progressive Disclosure: None
- Note: Currency formatting applied via JavaScript
- Source: ctlAccidentHistoryItem.ascx (Line 22-24)

---

### Field: ddFaultIndicator
- Type: Dropdown
- Label: **"*Fault Indicator"**
- Required: Yes (UI asterisk present)
- Default: None
- Options: DATASOURCE - Fault indicator values
- Progressive Disclosure: None
- Source: ctlAccidentHistoryItem.ascx (Line 29-31)

---

### Field: txtLossDescription
- Type: Textbox
- Label: **"*Loss Description"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: Not specified
- Width: 95%
- Progressive Disclosure: None
- Source: ctlAccidentHistoryItem.ascx (Line 35-38)

---

### File: ctl_Prior_Carrier_PPA.ascx

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/Application/PPA/ctl_Prior_Carrier_PPA.ascx  
**Purpose:** Prior carrier information

#### Header Controls:

### Field: lnkClearBase
- Type: LinkButton
- Label: **"Clear"**
- Required: N/A
- Tooltip: **"Clear Prior Carrier Information"**
- Progressive Disclosure: None
- Source: ctl_Prior_Carrier_PPA.ascx (Line 6)

---

### Field: lnkBtnSave
- Type: LinkButton
- Label: **"Save"**
- Required: N/A
- Tooltip: **"Save Page"**
- Progressive Disclosure: None
- Source: ctl_Prior_Carrier_PPA.ascx (Line 7)

---

#### Prior Carrier Fields:

### Field: ddName
- Type: Dropdown
- Label: **"*Previous Insurer"**
- Required: Yes (UI asterisk present)
- Default: None
- Options: DATASOURCE - Insurance carrier list
- Progressive Disclosure: None
- Source: ctl_Prior_Carrier_PPA.ascx (Line 13-15)

---

### Field: txtDuration
- Type: Textbox
- Label: **"Duration w/Company"**
- Required: No
- Default: None
- MaxLength: 3
- Progressive Disclosure: None
- Note: Numeric input only (positive numbers)
- Source: ctl_Prior_Carrier_PPA.ascx (Line 19-21)

---

### Field: ddDurationScale
- Type: Dropdown
- Label: N/A (paired with txtDuration)
- Required: No
- Default: None
- Options: DATASOURCE - Time scale (Days, Months, Years)
- Progressive Disclosure: None
- Source: ctl_Prior_Carrier_PPA.ascx (Line 22)

---

### Field: txtPolicyNumber
- Type: Textbox
- Label: **"Policy Number"**
- Required: No
- Default: None
- MaxLength: 30
- Progressive Disclosure: None
- Source: ctl_Prior_Carrier_PPA.ascx (Line 26-28)

---

### Field: txtExpirationDate
- Type: Textbox
- Label: **"*Expiration Date"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: 10
- Progressive Disclosure: None
- Source: ctl_Prior_Carrier_PPA.ascx (Line 32-34)

---

### File: ctl_Billing_Info_PPA.ascx

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/Application/PPA/ctl_Billing_Info_PPA.ascx  
**Purpose:** Billing information and payment plan selection

#### Header Controls:

### Field: lblHeader
- Type: Label
- Label: **"Billing Information"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctl_Billing_Info_PPA.ascx (Line 4)

---

### Field: lnkBtnSave
- Type: LinkButton
- Label: **"Save"**
- Required: N/A
- Tooltip: **"Save Page"**
- Progressive Disclosure: None
- Source: ctl_Billing_Info_PPA.ascx (Line 6)

---

#### Billing Method Fields:

### Field: ddMethod
- Type: Dropdown
- Label: **"*Method:"**
- Required: Yes (UI asterisk present)
- Default: None
- Options: DATASOURCE - Payment methods
- Progressive Disclosure: None
- Source: ctl_Billing_Info_PPA.ascx (Line 22-24)

---

### Field: ddPayPlan
- Type: Dropdown
- Label: **"*Pay Plan:"**
- Required: Yes (UI asterisk present)
- Default: None
- Options: DATASOURCE - Pay plan options
- Progressive Disclosure: Triggers EFT section when EFT pay plan selected
- Source: ctl_Billing_Info_PPA.ascx (Line 28-30)

---

### Field: ddBillTo
- Type: Dropdown
- Label: **"*Bill To:"**
- Required: Yes (UI asterisk present)
- Default: None
- Options: DATASOURCE - Bill to options
- Progressive Disclosure: None
- Source: ctl_Billing_Info_PPA.ascx (Line 34-36)

---

#### Informational Text:

### Field: divRccPayPlanText
- Type: Static Text (informational)
- Label: **"You are currently setup for Recurring Credit Card pay plan. Please contact the Client Communities Group at 800-477-1660 to update the pay plan."**
- Required: N/A
- Progressive Disclosure: Conditionally displayed for RCC pay plan
- Source: ctl_Billing_Info_PPA.ascx (Line 13-15)

---

### Field: divAccountBillAvailText
- Type: Static Text (informational)
- Label: **"Account bill is available on Monthly or EFT Monthly pay plans for commercial accounts with the same named insured and common expiration dates. If desired, please email your UW."**
- Required: N/A
- Progressive Disclosure: Conditionally displayed
- Source: ctl_Billing_Info_PPA.ascx (Line 43-45)

---

### Field: divRccReminderText
- Type: Static Text (informational)
- Label: **"Please be advised for Recurring Credit Card pay plan you will need to submit credit card information once the quote has been submitted. A link will be provided."**
- Required: N/A
- Progressive Disclosure: Conditionally displayed for RCC pay plan
- Source: ctl_Billing_Info_PPA.ascx (Line 46-48)

---

#### EFT Information Section (divEFTInfo):

### Field: EFT Terms Text
- Type: Static Text (informational)
- Label: **"The agency hereby represents that this request for payment via EFT has been duly authorized by the insured. I (the agency) on behalf of the insured authorize Indiana Farmers Mutual Insurance Company to make electronic withdrawals from the bank account according to the account information shown. This authorization remains in effect until I revoke it and Indiana Farmers Mutual has time to act. I understand that these transactions must comply with U.S. laws and that if my bank returns a payment for any reason, Indiana Farmers Mutual may add a return payment fee and/or this may result in the cancellation of insurance. A payment that is dishonored may result in cancellation of insurance."**
- Required: N/A
- Progressive Disclosure: Displayed when EFT pay plan selected
- Source: ctl_Billing_Info_PPA.ascx (Line 54-58)

---

### Field: chkAgreeToEftTerms
- Type: Checkbox
- Label: **"I Agree to the above EFT Terms"**
- Required: Yes (conditionally required when EFT selected)
- Default: Unchecked
- Progressive Disclosure: Displayed when EFT pay plan selected
- Source: ctl_Billing_Info_PPA.ascx (Line 60)

---

### Field: chkDeclineEftTerms
- Type: Checkbox
- Label: **"I Decline to agree to the above EFT Terms"**
- Required: No
- Default: Unchecked
- Progressive Disclosure: Displayed when EFT pay plan selected
- Source: ctl_Billing_Info_PPA.ascx (Line 61)

---

### Field: txtEFTRouting
- Type: Textbox
- Label: **"*Bank Routing Number"**
- Required: Yes (UI asterisk present) - conditionally required when EFT selected
- Default: None
- MaxLength: 9
- Progressive Disclosure: Displayed when EFT pay plan selected
- Note: Numeric digits only
- Source: ctl_Billing_Info_PPA.ascx (Line 67-70)

---

### Field: lblBankName
- Type: Label
- Label: **""** (dynamically populated with bank name after routing number entry)
- Required: N/A
- Default: Blank
- Progressive Disclosure: Displayed after valid routing number entered
- Source: ctl_Billing_Info_PPA.ascx (Line 71)

---

### Field: txtEftAccount
- Type: Textbox
- Label: **"*Bank Account Number"**
- Required: Yes (UI asterisk present) - conditionally required when EFT selected
- Default: None
- MaxLength: 50
- Progressive Disclosure: Displayed when EFT pay plan selected
- Note: Numeric digits only
- Source: ctl_Billing_Info_PPA.ascx (Line 76-78)

---

### Field: ddEftAcountType
- Type: Dropdown
- Label: **"*Bank Account Type"**
- Required: Yes (UI asterisk present) - conditionally required when EFT selected
- Default: None
- Options: **""** (blank, value: ""), **"Checking"** (value: 1), **"Savings"** (value: 2)
- Progressive Disclosure: Displayed when EFT pay plan selected
- Source: ctl_Billing_Info_PPA.ascx (Line 82-87)

---

### Field: txtEftDeductionDate
- Type: Textbox
- Label: **"*Deduction Day"**
- Required: Yes (UI asterisk present) - conditionally required when EFT selected
- Default: None
- MaxLength: 2
- Title: **"Numeric value between 1 and 31"**
- Progressive Disclosure: Displayed when EFT pay plan selected
- Note: Numeric digits only (1-31)
- Source: ctl_Billing_Info_PPA.ascx (Line 91-93)

---

#### Bill To Information Section (divBillingInfoAddress):

### Field: txtFirstName
- Type: Textbox
- Label: **"*First Name"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: Not specified
- Progressive Disclosure: Displayed when Bill To requires address info
- Source: ctl_Billing_Info_PPA.ascx (Line 109-111)

---

### Field: txtMiddleName
- Type: Textbox
- Label: **"Middle Name"**
- Required: No
- Default: None
- MaxLength: Not specified
- Progressive Disclosure: Displayed when Bill To requires address info
- Source: ctl_Billing_Info_PPA.ascx (Line 115-117)

---

### Field: txtLastName
- Type: Textbox
- Label: **"*Last Name"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: Not specified
- Progressive Disclosure: Displayed when Bill To requires address info
- Source: ctl_Billing_Info_PPA.ascx (Line 121-123)

---

### Field: txtStreetNum
- Type: Textbox
- Label: **"*Street Number:"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: Not specified
- Progressive Disclosure: Displayed when Bill To requires address info
- Note: Numeric input only (positive numbers)
- Source: ctl_Billing_Info_PPA.ascx (Line 129-131)

---

### Field: txtStreet
- Type: Textbox
- Label: **"*Street:"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: Not specified
- Progressive Disclosure: Displayed when Bill To requires address info
- Source: ctl_Billing_Info_PPA.ascx (Line 135-137)

---

### Field: txtAptSuiteNum
- Type: Textbox
- Label: **"Apt/Suite Number:"**
- Required: No
- Default: None
- MaxLength: Not specified
- Progressive Disclosure: Displayed when Bill To requires address info
- Source: ctl_Billing_Info_PPA.ascx (Line 141-143)

---

### Field: txtPOBOX
- Type: Textbox
- Label: **"P.O. Box:"**
- Required: No
- Default: None
- MaxLength: Not specified
- Progressive Disclosure: Displayed when Bill To requires address info
- Source: ctl_Billing_Info_PPA.ascx (Line 148-150)

---

### Field: txtCity
- Type: Textbox
- Label: **"*City:"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: Not specified
- Progressive Disclosure: Displayed when Bill To requires address info
- Source: ctl_Billing_Info_PPA.ascx (Line 154-156)

---

### Field: ddState
- Type: Dropdown
- Label: **"*State:"**
- Required: Yes (UI asterisk present)
- Default: None
- Options: DATASOURCE - State list
- Progressive Disclosure: Displayed when Bill To requires address info
- Source: ctl_Billing_Info_PPA.ascx (Line 161-163)

---

### Field: txtZipCode
- Type: Textbox
- Label: **"*ZIP:"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: Not specified
- Progressive Disclosure: Displayed when Bill To requires address info
- Note: Postal code formatting applied
- Source: ctl_Billing_Info_PPA.ascx (Line 168-170)

---

### File: ctl_Producer.ascx

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/Application/ctl_Producer.ascx  
**Purpose:** Producer assignment

#### Header Controls:

### Field: lnkClearBase
- Type: LinkButton
- Label: **"Clear"**
- Required: N/A
- Tooltip: **"Clear Agent Producer"**
- Progressive Disclosure: None
- Source: ctl_Producer.ascx (Line 4)

---

### Field: lnkBtnSave
- Type: LinkButton
- Label: **"Save"**
- Required: N/A
- Tooltip: **"Save Page"**
- Progressive Disclosure: None
- Source: ctl_Producer.ascx (Line 5)

---

#### Producer Fields:

### Field: ddProducer
- Type: Dropdown
- Label: **"Producer"**
- Required: No
- Default: None
- Options: DATASOURCE - Producer list
- Width: 300
- Progressive Disclosure: None
- Source: ctl_Producer.ascx (Line 10)

---

### File: ctl_Esignature.ascx

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/Application/ctl_Esignature.ascx  
**Purpose:** E-signature option selection

#### Header Controls:

### Field: lblEsignatureTitle
- Type: Label
- Label: **"Signature Information"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctl_Esignature.ascx (Line 4)

---

### Field: lnkBtnSave
- Type: LinkButton
- Label: **"Save"**
- Required: N/A
- Tooltip: **"Save Page"**
- Progressive Disclosure: None
- Source: ctl_Esignature.ascx (Line 6)

---

#### E-signature Fields:

### Field: lblEsignature
- Type: Label
- Label: **"Sign application using eSignature:"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctl_Esignature.ascx (Line 11)

---

### Field: rblEsignature
- Type: RadioButtonList
- Label: **"Sign application using eSignature:"**
- Required: No
- Default: None
- Options: **"Yes"**, **"No"**
- RepeatDirection: Horizontal
- Progressive Disclosure: Triggers email field when "Yes" selected
- Source: ctl_Esignature.ascx (Line 12-15)

---

### Field: txtEsigEmail
- Type: Textbox
- Label: **"*Email:"**
- Required: Yes (UI asterisk present) - conditionally required when eSignature = "Yes"
- Default: None
- MaxLength: 100
- Width: 300px
- Progressive Disclosure: Displayed when eSignature = "Yes"
- Source: ctl_Esignature.ascx (Line 18)

---

### File: ctl_App_Rate.ascx

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/Application/ctl_App_Rate.ascx  
**Purpose:** Application rating and effective date selection

#### Rating Controls:

### Field: btnsave
- Type: Button
- Label: **"Save"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctl_App_Rate.ascx (Line 12)

---

### Field: btnShowEffectiveDate
- Type: Button (HTML input)
- Label: **"Rate"**
- Required: N/A
- Progressive Disclosure: Opens effective date popup when clicked
- Source: ctl_App_Rate.ascx (Line 14)

---

### Field: btnFinalRate
- Type: Button
- Label: **"Rate"**
- Required: N/A
- Progressive Disclosure: None
- Note: Hidden by default (style="display:none;")
- Source: ctl_App_Rate.ascx (Line 15)

---

### Field: ctl_RouteToUw
- Type: User Control (nested)
- Label: N/A
- Required: N/A
- Progressive Disclosure: Displayed conditionally
- Source: ctl_App_Rate.ascx (Line 16)

---

#### Effective Date Popup (div_EffectiveDate):

### Field: txtEffectiveDate
- Type: Textbox
- Label: **"*Effective Date:"**
- Required: Yes (UI asterisk present)
- Default: None
- MaxLength: Not specified
- Progressive Disclosure: Displayed in popup dialog
- Note: Date formatting applied via JavaScript
- Source: ctl_App_Rate.ascx (Line 22-24)

---

### Field: btnEffectiveDateDone
- Type: Button (HTML input)
- Label: **"OK"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctl_App_Rate.ascx (Line 27)

---

#### Blanket Acreage Warning (div_blanketAcreage_warning):

### Field: lblBlanketAcreageWarning
- Type: Label
- Label: (dynamically set)
- Required: N/A
- Progressive Disclosure: Displayed conditionally for blanket acreage scenarios
- Source: ctl_App_Rate.ascx (Line 36)

---

### Field: btnblanketAcreageWarningOk
- Type: Button (HTML input)
- Label: **"OK"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctl_App_Rate.ascx (Line 40)

---

## Workflow Manager Child Controls

### File: ctlCommercialUWQuestionItem.ascx (via ctlCommercialUWQuestionList.ascx)

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/BOP/ctlCommercialUWQuestionItem.ascx  
**Purpose:** Underwriting questions (dynamically loaded from database - repeater control)

#### Header Controls:

### Field: lblAnswerAll
- Type: Label
- Label: **"All required questions must be answered."**
- Required: N/A
- Font-Bold: true
- Font-Size: 14px
- ForeColor: Red
- Progressive Disclosure: Displayed when validation fails
- Source: ctlCommercialUWQuestionList.ascx (Line 273)

---

### Field: btnSubmit
- Type: Button
- Label: **"Save"**
- Required: N/A
- Width: 150px
- TabIndex: 500
- Progressive Disclosure: None
- Source: ctlCommercialUWQuestionList.ascx (Line 293)

---

### Field: btnGoToApp
- Type: Button
- Label: **"Application"**
- Required: N/A
- Width: 150px
- TabIndex: 501
- Progressive Disclosure: None
- Source: ctlCommercialUWQuestionList.ascx (Line 294)

---

### Field: lblMsg
- Type: Label
- Label: **"&nbsp;"** (default blank)
- Required: N/A
- ForeColor: Red
- Font-Bold: true
- Progressive Disclosure: None
- Note: Used for error/validation message display
- Source: ctlCommercialUWQuestionList.ascx (Line 297)

---

#### UW Question Item Fields (Repeater):

### Field: lblQuestionText
- Type: Label
- Label: (dynamically bound from database - question text with optional asterisk for required questions)
- Required: Varies by question
- Progressive Disclosure: None
- Source: ctlCommercialUWQuestionItem.ascx (Line 10)

---

### Field: lblAsterisk
- Type: Label
- Label: **"*"**
- Required: N/A
- Font-Bold: true
- ForeColor: Red
- Font-Size: 15px
- Progressive Disclosure: Displayed when question unanswered (validation error)
- Source: ctlCommercialUWQuestionItem.ascx (Line 16)

---

### Field: rbNo
- Type: RadioButton
- Label: **"No"**
- Required: Varies by question
- Default: None
- GroupName: Group0
- Progressive Disclosure: Hides additional information textarea when selected
- Source: ctlCommercialUWQuestionItem.ascx (Line 19)

---

### Field: rbYes
- Type: RadioButton
- Label: **"Yes"**
- Required: Varies by question
- Default: None
- GroupName: Group0
- Progressive Disclosure: Reveals additional information textarea when selected
- Source: ctlCommercialUWQuestionItem.ascx (Line 22)

---

### Field: lblUWQDescriptionTitle
- Type: Label
- Label: **"Additional Information"**
- Required: N/A
- Progressive Disclosure: Displayed when rbYes selected
- Source: ctlCommercialUWQuestionItem.ascx (Line 33)

---

### Field: txtUWQDescription
- Type: Textbox (Multiline)
- Label: **"Additional Information"**
- Required: Varies by question (required when rbYes selected)
- Default: None
- MaxLength: 125
- Rows: 4
- Columns: 50
- TextMode: MultiLine
- Progressive Disclosure: Revealed when rbYes selected
- Note: Character counter displays remaining characters
- Source: ctlCommercialUWQuestionItem.ascx (Line 34)

---

### File: ctl_AttachmentUpload.ascx

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/Application/ctl_AttachmentUpload.ascx  
**Purpose:** File upload for supporting documentation

#### Header Controls:

### Field: lblHeader
- Type: Label
- Label: **"Upload a File"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctl_AttachmentUpload.ascx (Line 66)

---

#### File Upload Fields:

### Field: fileUpload1
- Type: File Input (HTML input)
- Label: **"Select File to Upload:"**
- Required: No
- Width: 400px
- Progressive Disclosure: None
- Note: Locks navigation tree when file selected
- Source: ctl_AttachmentUpload.ascx (Line 71)

---

### Field: btnCancelUpload
- Type: Button (HTML input)
- Label: **"Clear"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctl_AttachmentUpload.ascx (Line 72)

---

### Field: txtDescription
- Type: Textbox (HTML input)
- Label: **"Description:"**
- Required: No
- MaxLength: 100
- Width: 400px
- Title: **"100 max characters"**
- Progressive Disclosure: None
- Source: ctl_AttachmentUpload.ascx (Line 75)

---

### Field: btnUploadFile
- Type: Button (HTML input)
- Label: **"Upload File"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctl_AttachmentUpload.ascx (Line 83)

---

### Field: Supported File Types Text
- Type: Static Text (informational)
- Label: **"Supported file types are:"** followed by **"doc, docx, rtf, txt, csv, mp3, m4a, wav, bmp, gif, jpg, png, tif, xls, xlsx, pdf, mp4, wmv, mpg, avi, mov"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctl_AttachmentUpload.ascx (Line 85-88)

---

### Field: divAttachmentSearchResults
- Type: Div (dynamically populated)
- Label: **"Attached Files"**
- Required: N/A
- Progressive Disclosure: None
- Note: Displays list of uploaded files
- Source: ctl_AttachmentUpload.ascx (Line 91-93)

---

### Field: btnReturntoWorkflow
- Type: Button
- Label: **"Return to"** (dynamic text appended)
- Required: N/A
- Progressive Disclosure: None
- Source: ctl_AttachmentUpload.ascx (Line 98)

---

### File: ctlCommercial_IRPM.ascx

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Common/IRPM/ctlCommercial_IRPM.ascx  
**Purpose:** Independent Rating and Pricing Module (IRPM) - credits/debits entry (repeater control)

#### Header Controls:

### Field: lblTitle
- Type: Label
- Label: **"IRPM Information (Credits/Debits)"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctlCommercial_IRPM.ascx (Line 316)

---

### Field: lnkClear
- Type: LinkButton
- Label: **"Clear"**
- Required: N/A
- Tooltip: **"Clear IRPM Data"**
- Progressive Disclosure: None
- Source: ctlCommercial_IRPM.ascx (Line 318)

---

### Field: lnkSave
- Type: LinkButton
- Label: **"Save"**
- Required: N/A
- Tooltip: **"Save IRPM Data"**
- Progressive Disclosure: None
- Source: ctlCommercial_IRPM.ascx (Line 319)

---

### Field: Label7
- Type: Label
- Label: **"All required information must be answered."**
- Required: N/A
- Font-Bold: true
- Font-Size: 14px
- ForeColor: Red
- Progressive Disclosure: Displayed when validation fails
- Source: ctlCommercial_IRPM.ascx (Line 479)

---

#### IRPM Item Fields (Repeater):

### Field: lblQuestionText (IRPM Description)
- Type: Label
- Label: (dynamically bound from database - IRPM item description)
- Required: N/A
- Progressive Disclosure: None
- Source: ctlCommercial_IRPM.ascx (Line 499)

---

### Field: lblAsterisk
- Type: Label
- Label: **"*"**
- Required: N/A
- Font-Bold: true
- ForeColor: Red
- Font-Size: 15px
- Progressive Disclosure: Displayed when validation error
- Source: ctlCommercial_IRPM.ascx (Line 507)

---

### Field: lblRiskRange
- Type: Label
- Label: (dynamically set - e.g., **"min -10% / max 10%"**)
- Required: N/A
- Progressive Disclosure: None
- Source: ctlCommercial_IRPM.ascx (Line 510)

---

### Field: txtRisk
- Type: Textbox (number input)
- Label: N/A (labeled by lblRiskRange)
- Required: No (optional entry)
- Default: 0
- MaxLength: 3
- Progressive Disclosure: Reveals additional information textarea when value != 0
- Note: Min/max range enforced via JavaScript
- Source: ctlCommercial_IRPM.ascx (Line 513)

---

### Field: lblIRPMDescriptionTitle
- Type: Label
- Label: **"Additional Information"**
- Required: N/A
- Progressive Disclosure: Displayed when txtRisk != 0
- Source: ctlCommercial_IRPM.ascx (Line 524)

---

### Field: txtIRPMDescription
- Type: Textbox (Multiline)
- Label: **"Additional Information"**
- Required: Yes (conditionally required when txtRisk != 0)
- Default: None
- MaxLength: 125
- Rows: 4
- Columns: 75
- TextMode: MultiLine
- Progressive Disclosure: Revealed when txtRisk != 0
- Note: Character counter displays remaining characters
- Source: ctlCommercial_IRPM.ascx (Line 525)

---

### Field: TextBox2 (Total)
- Type: Textbox (number input)
- Label: **"Total"**
- Required: N/A
- Default: 0
- Disabled: true (read-only - calculated)
- Progressive Disclosure: None
- Note: Calculated sum of all txtRisk values; min/max validation applied
- Source: ctlCommercial_IRPM.ascx (Line 551)

---

### Field: Note Text
- Type: Static Text (informational)
- Label: (dynamically set - e.g., **"Please note, the total credit cannot exceed min -15% / max 15%, total credits greater than 15% will require Underwriting approval."**)
- Required: N/A
- Progressive Disclosure: None
- Source: ctlCommercial_IRPM.ascx (Line 561)

---

### Field: btnSubmitRate
- Type: Button
- Label: **"Save and Re-Rate"**
- Required: N/A
- Width: 150px
- TabIndex: 500
- Progressive Disclosure: None
- Source: ctlCommercial_IRPM.ascx (Line 565)

---

### Field: btnCancel
- Type: Button
- Label: **"Cancel"**
- Required: N/A
- Width: 150px
- TabIndex: 501
- Progressive Disclosure: None
- Source: ctlCommercial_IRPM.ascx (Line 566)

---

### Field: Button6
- Type: Button (HTML input)
- Label: **"Email for UW Assistance"**
- Required: N/A
- Title: **"Email for UW Assistance"**
- Progressive Disclosure: None
- Source: ctlCommercial_IRPM.ascx (Line 567)

---

### Field: lblMsg
- Type: Label
- Label: **"&nbsp;"** (default blank)
- Required: N/A
- ForeColor: Red
- Font-Bold: true
- Progressive Disclosure: None
- Note: Used for error/validation message display
- Source: ctlCommercial_IRPM.ascx (Line 571)

---

### File: ctlCommercial_DocPrint.ascx

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Common/DocumentPrinting/ctlCommercial_DocPrint.ascx  
**Purpose:** Document printing selection (repeater control)

#### Header Controls:

### Field: Label1
- Type: Label
- Label: **"Document Printing"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctlCommercial_DocPrint.ascx (Line 128)

---

### Field: lblAnswerAll
- Type: Label
- Label: **"Select Documents to Print"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctlCommercial_DocPrint.ascx (Line 135)

---

#### Document Item Fields (Repeater):

### Field: lblAccordHeader
- Type: Label
- Label: **"Form Description"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctlCommercial_DocPrint.ascx (Line 142)

---

### Field: lblAccordHeader2
- Type: Label
- Label: **"Form #"**
- Required: N/A
- Progressive Disclosure: None
- Source: ctlCommercial_DocPrint.ascx (Line 145)

---

### Field: CheckBox
- Type: Checkbox
- Label: N/A (checkbox for document selection)
- Required: No
- Default: Unchecked
- Progressive Disclosure: Enables/disables Print button based on selection
- Source: ctlCommercial_DocPrint.ascx (Line 155)

---

### Field: Description
- Type: Label
- Label: (dynamically bound from database - document description)
- Required: N/A
- Progressive Disclosure: None
- Source: ctlCommercial_DocPrint.ascx (Line 158)

---

### Field: FormNum
- Type: Label
- Label: (dynamically bound from database - form number)
- Required: N/A
- Progressive Disclosure: None
- Source: ctlCommercial_DocPrint.ascx (Line 161)

---

### Field: btnPrint
- Type: Button
- Label: **"No documents were selected to print"** (default) / **"Print Selected Documents"** (when documents selected)
- Required: N/A
- Disabled: Disabled by default (enabled when documents selected)
- TabIndex: 500
- Progressive Disclosure: None
- Source: ctlCommercial_DocPrint.ascx (Line 175)

---

### Field: btnReturn
- Type: Button
- Label: **"Return to App Summary"**
- Required: N/A
- TabIndex: 501
- Progressive Disclosure: None
- Source: ctlCommercial_DocPrint.ascx (Line 176)

---

### Field: lblMsg
- Type: Label
- Label: **"&nbsp;"** (default blank)
- Required: N/A
- ForeColor: Red
- Font-Bold: true
- Progressive Disclosure: None
- Note: Used for error/validation message display
- Source: ctlCommercial_DocPrint.ascx (Line 180)

---

### File: ctl_ReturnToQuoteSide.ascx

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/Application/ctl_ReturnToQuoteSide.ascx  
**Purpose:** Navigation button to return to Quote side

### Field: btnReturnToQuote
- Type: Button
- Label: **"Return to Quote"**
- Required: N/A
- Tooltip: **"Save and return to Quote"**
- Progressive Disclosure: None
- Source: ctl_ReturnToQuoteSide.ascx (Line 3)

---

## Naming Conventions Observed

### Control Naming Patterns:
- **WCP-Specific Controls:** `ctl_*_WCP*.ascx` (e.g., ctl_WorkflowMgr_App_WCP, ctl_AppSection_WCP)
- **Shared Controls:** `ctl_*` or `ctl*` prefix (e.g., ctl_AppPolicyholder, ctlInsured)
- **Commercial Common Controls:** `ctlCommercial_*` (e.g., ctlCommercial_IRPM, ctlCommercial_DocPrint)
- **Repeater Controls:** Multiple instances via ASP.NET Repeater control

### Field Naming Patterns:
- **Textboxes:** `txt*` prefix (e.g., txtFirstName, txtStreetNum, txtZipCode)
- **Dropdowns:** `dd*` or `ddl*` prefix (e.g., ddCityName, ddlType, ddState)
- **Checkboxes:** `chk*` prefix (e.g., chkAgreeToEftTerms)
- **RadioButtons:** `rb*` prefix (e.g., rbYes, rbNo)
- **Radio Button Lists:** `rbl*` prefix (e.g., rblEsignature)
- **Labels:** `lbl*` prefix (e.g., lblHeader, lblMsg)
- **LinkButtons:** `lnk*` or `lnkBtn*` prefix (e.g., lnkSave, lnkClear, lnkRemove)
- **Buttons:** `btn*` prefix (e.g., btnSave, btnUploadFile)
- **Hidden Fields:** `hdn*` or `hdnApp*` prefix (e.g., hdnNIType, hdnAppOriginalEffectiveDate)

### Progressive Disclosure Patterns:
- **Trigger Field → Revealed Field:** ddBusinessType = "Other" → txtOtherEntity (textbox)
- **Trigger Field → Revealed Field:** ddTaxIDType selection → txtFEIN or txtSSNBusiness (textboxes)
- **Trigger Field → Revealed Field:** rblEsignature = "Yes" → txtEsigEmail (textbox)
- **Trigger Field → Revealed Field:** ddPayPlan = EFT option → divEFTInfo section (multiple fields)
- **Trigger Field → Revealed Field:** rbYes (UW Question) → txtUWQDescription (textarea)
- **Trigger Field → Revealed Field:** txtRisk != 0 (IRPM) → txtIRPMDescription (textarea)
- **Trigger Field → Revealed Field:** ZIP code entry → ddCityName population (ZIP lookup)

---

## Notes for Code-Behind Specialist (Cody)

1. **Repeater Controls:** Multiple controls use ASP.NET Repeater pattern (Workplace, Named Individuals, Additional Policyholders, Accident History, UW Questions, IRPM, Doc Print) - analyze ItemDataBound events and dynamic control loading
2. **ZIP Code Lookup:** txtZipcode/txtZipCode fields trigger city dropdown population - examine ZIP lookup service calls and error handling
3. **Progressive Disclosure Logic:** Multiple conditional visibility patterns - review JavaScript show/hide logic and server-side conditional rendering
4. **Validation Chain:** Client-side → Control-level → Policy-level validation flow - document validation sequence and error gathering
5. **EFT Bank Routing Validation:** txtEFTRouting triggers bank name lookup via routing number - examine validation service calls
6. **File Upload Processing:** btnUploadFile triggers file upload with progress tracking - review upload handler and file type validation
7. **IRPM Calculation Logic:** txtRisk fields auto-calculate total with min/max validation - examine calculation JavaScript and server-side enforcement
8. **UW Question Special Cases:** WCP-specific question 9107 triggers ineligibility warning - review HandleRadioButtonClicksWCP function
9. **Document Printing:** Dynamic document list population and print generation - review document selection logic and print handler
10. **Save Events:** Multiple Save buttons throughout - consolidate save event handling patterns and data persistence flow

---

## Notes for Validation Rules Specialist (Victor)

1. **Required Field Markers:** UI asterisks present on many fields - DO NOT assume server-side validation exists; verify RequiredFieldValidator controls in code-behind
2. **Conditional Required Fields:** 
   - txtOtherEntity required when ddBusinessType = "Other"
   - txtFEIN or txtSSNBusiness required when ddTaxIDType selected
   - txtEsigEmail required when rblEsignature = "Yes"
   - EFT fields required when EFT pay plan selected
   - txtUWQDescription required when rbYes selected
   - txtIRPMDescription required when txtRisk != 0
3. **Address Validation:** "Street # and Street Name OR P.O. Box" logic - document mutual exclusivity validation
4. **ZIP Code Validation:** MaxLength=10 suggests ZIP+4 format support - verify format requirements
5. **Date Field Validation:** txtBirthDate, txtBusinessStarted, txtEffectiveDate, txtExpirationDate, txtLossDate - verify date format and range validation
6. **Numeric Field Validation:** txtYearsOfExperience (MaxLength=3), txtDuration (MaxLength=3), txtEftDeductionDate (1-31), txtRisk (IRPM min/max range) - verify numeric and range validation
7. **Currency Field Validation:** txtAmountOfLoss - verify currency formatting and range validation
8. **MaxLength Enforcement:** Many textboxes have MaxLength attributes - verify client-side enforcement and server-side validation
9. **Email Validation:** txtEmail, txtEsigEmail - verify email format validation
10. **Phone Validation:** txtPhone (MaxLength=13) - verify phone format validation
11. **SSN/FEIN/TIN Validation:** txtSSN, txtSSNBusiness, txtFEIN (MaxLength=11) - verify format validation (9 digits + hyphens)
12. **Bank Routing Validation:** txtEFTRouting (MaxLength=9) - verify routing number validation and bank lookup
13. **Bank Account Validation:** txtEftAccount (MaxLength=50) - verify account number validation
14. **UW Question Validation:** All questions must be answered before submission - verify JavaScript ValidateForm function and server-side enforcement
15. **IRPM Total Validation:** Total must be between min/max range - verify JavaScript CalcTotals function and server-side enforcement

---

## Summary

**Total ASCX Controls Analyzed:** 18 control files  
**Total UI Fields Documented:** 150+ fields

**WCP-Specific Controls:** 2 files (ctl_WCP_Workplace, ctl_WCP_NamedIndividual)  
**Shared Application Controls:** 9 files (ctlInsured, ctl_App_AdditionalPolicyholder, ctlAccidentHistoryItem, ctl_Prior_Carrier_PPA, ctl_Billing_Info_PPA, ctl_Producer, ctl_Esignature, ctl_App_Rate, ctl_ReturnToQuoteSide)  
**Workflow Manager Controls:** 4 files (ctlCommercialUWQuestionItem, ctl_AttachmentUpload, ctlCommercial_IRPM, ctlCommercial_DocPrint)

**Key Patterns:**
- **Repeater Controls:** 7 controls use repeater pattern for dynamic data entry
- **Progressive Disclosure:** 10+ conditional visibility patterns identified
- **State-Specific Logic:** Named Individuals control supports 6 different endorsement types with state-specific rules
- **Multi-Mode Controls:** ctlInsured supports both Personal and Commercial modes with different field sets
- **Data-Bound Dropdowns:** 20+ dropdowns populate options from data sources or configuration
- **ZIP Code Lookup:** 2 controls implement ZIP-to-city lookup functionality
- **Validation Layers:** Client-side (JavaScript), Control-level (ASP.NET validators), Server-side validation evident

**All UI elements documented with source evidence. Ready for Phase 1B (Code-Behind and Validation Rules extraction).**

---

**Extraction Complete**  
**Created by:** Utah (IFI UI/ASCX Specialist)  
**Ready for Quality Gate 1 verification by Rita** ✅
