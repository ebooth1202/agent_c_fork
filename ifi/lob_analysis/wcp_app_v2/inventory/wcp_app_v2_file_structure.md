# WCP Application Page v2 File Inventory

**Generated:** 2024
**LOB:** Workers Compensation (WCP)
**Scope:** Application Page ONLY (excludes policy level coverages)
**Total Files Identified:** 32 verified files

---

## Executive Summary

This inventory documents all files related to the WCP Application Page within the VelociRater solution. Files are organized by project and type, with all paths verified and accessible.

**Key Components:**
- 4 User Controls (Application Page structure, Workplace addresses, Named Individuals, Workflow Manager)
- 1 ASPX Application Page
- 1 JavaScript file (client-side behavior)
- 2 Helpers (Database queries, class code lookup)
- 1 Validation class (Policy-level validations)
- 2 Handlers (Class code search)
- 10 Configuration files (Static data + state overrides)

---

## IFM.VR.Web Project (Web Application - VB.NET)

### 1. Application Page (ASPX)

**VR3WCPApp.aspx** - Main WCP Application Page
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/VR3WCPApp.aspx`
- **Type:** ASPX Page
- **Purpose:** Entry point for WCP Application workflow
- **Master Page:** VelociRater.Master
- **Key References:** ctl_WorkflowMgr_App_WCP, vrCAP.js, VrApp.js, VrAllLines.js

**VR3WCPApp.aspx.vb** - Application Page Code-Behind
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/VR3WCPApp.aspx.vb`
- **Type:** VB.NET Code-Behind
- **Class:** IFM.VR.Web.VR3WCPApp

**VR3WCPApp.aspx.designer.vb** - Application Page Designer File
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/VR3WCPApp.aspx.designer.vb`
- **Type:** VB.NET Designer
- **Purpose:** Auto-generated designer declarations

---

### 2. User Controls - Application Section

**Location:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/`

#### ctl_AppSection_WCP (Main Application Container)
**Purpose:** Master container for WCP Application Page - orchestrates policyholder info, workplaces, named individuals, prior carrier, billing, e-signature, producer, and rating

**ctl_AppSection_WCP.ascx**
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_AppSection_WCP.ascx`
- **Type:** ASCX User Control (UI Markup)
- **Key Features:**
  - Policyholder section (ctl_AppPolicyHolder, ctl_AddlPolicyholderList)
  - Workplace Addresses repeater (ctl_WCP_Workplace)
  - Named Individuals sections (6 types: Inclusion, Waiver of Subrogation, Exclusion of Amish, Exclusion of Sole Officer, Exclusion IL, Rejection KY)
  - Accident History, Prior Carrier, Billing, E-signature, Producer, Rating controls
  - Accordion-based UI with jQuery
  - State-specific logic (IN, KY, IL)

**ctl_AppSection_WCP.ascx.vb**
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_AppSection_WCP.ascx.vb`
- **Type:** VB.NET Code-Behind
- **Class:** IFM.VR.Web.ctl_AppSection_WCP
- **Inherits:** VRControlBase
- **Key Methods:**
  - `Populate()` - Populates workplaces and named individuals based on quote data
  - `AttachControlEvents()` - Wire up events for child controls
  - `AddNewWorkplace()` - Add new workplace location
  - `DeleteWorkplace()` - Remove workplace location
  - `SetNamedIndividualCurrentAccordion()` - Manage accordion state for named individuals
- **Events:** QuoteRated, App_Rate_ApplicationRatedSuccessfully, AIChanged

**ctl_AppSection_WCP.ascx.designer.vb**
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_AppSection_WCP.ascx.designer.vb`
- **Type:** VB.NET Designer
- **Purpose:** Auto-generated control declarations

---

#### ctl_WCP_Workplace (Workplace Address Management)
**Purpose:** Manages individual workplace location addresses and employee counts

**ctl_WCP_Workplace.ascx**
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_Workplace.ascx`
- **Type:** ASCX User Control
- **Purpose:** UI for single workplace location (address, county, employee count)

**ctl_WCP_Workplace.ascx.vb**
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_Workplace.ascx.vb`
- **Type:** VB.NET Code-Behind
- **Class:** IFM.VR.Web.ctl_WCP_Workplace
- **Events:** AddWorkplaceRequested, ClearWorkplaceRequested, DeleteWorkplaceRequested

**ctl_WCP_Workplace.ascx.designer.vb**
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_Workplace.ascx.designer.vb`
- **Type:** VB.NET Designer
- **Purpose:** Auto-generated control declarations

---

#### ctl_WCP_NamedIndividual (Named Individual Endorsements)
**Purpose:** Manages named individual endorsements (Inclusions, Exclusions, Waivers) - state-specific

**ctl_WCP_NamedIndividual.ascx**
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx`
- **Type:** ASCX User Control
- **Purpose:** UI for individual named individual records (Name, SSN, Type)
- **Supports:** 6 endorsement types (Inclusion, Waiver, Exclusion variants for IN/KY/IL)

**ctl_WCP_NamedIndividual.ascx.vb**
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx.vb`
- **Type:** VB.NET Code-Behind
- **Class:** IFM.VR.Web.ctl_WCP_NamedIndividual
- **Enum:** NIType_Enum (InclusionOfSoleProprietersEtc, WaiverOfSubrogation, ExclusionOfAmishWorkers, ExclusionOfSoleOfficer, ExclusionOfSoleProprietor_IL, RejectionOfCoverageEndorsement)
- **Events:** ChangeNIActiveAccordion

**ctl_WCP_NamedIndividual.ascx.designer.vb**
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx.designer.vb`
- **Type:** VB.NET Designer
- **Purpose:** Auto-generated control declarations

---

#### ctl_WorkflowMgr_App_WCP (Workflow Manager)
**Purpose:** Manages multi-step workflow navigation for WCP Application Page

**ctl_WorkflowMgr_App_WCP.ascx**
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WorkflowMgr_App_WCP.ascx`
- **Type:** ASCX User Control
- **Purpose:** Workflow navigation control (step-by-step application completion)

**ctl_WorkflowMgr_App_WCP.ascx.vb**
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WorkflowMgr_App_WCP.ascx.vb`
- **Type:** VB.NET Code-Behind
- **Class:** IFM.VR.Web.ctl_WorkflowMgr_App_WCP
- **Purpose:** Manages workflow state and navigation between application sections

**ctl_WorkflowMgr_App_WCP.ascx.designer.vb**
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WorkflowMgr_App_WCP.ascx.designer.vb`
- **Type:** VB.NET Designer
- **Purpose:** Auto-generated control declarations

---

### 3. JavaScript Files

**vrWCP.js** - Client-Side WCP Application Logic
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/js/vrWCP.js`
- **Type:** JavaScript
- **Namespace:** Wcp (global object)
- **Key Functions:**
  - `NoOwnedLocationsCheckboxChanged()` - Toggle workplace address fields when "no owned locations" checked
  - `CoverageCheckboxChanged()` - Show/hide coverage fields, confirm deletion, display alerts for Inclusion coverage
  - `ClearCoverageFields()` - Clear input fields for coverage sections
  - `ExperienceModificationValueChanged()` - Validate experience modification input (decimal with 1 decimal point)
  - `EmployersLiabilityLimitsChanged()` - Previously used for $1M limit alert (removed 10/13/2020)

---

### 4. Handlers (ASHX)

**Location:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/GenHandlers/VR_Comm/`

**WCPClassCodeSearch.ashx** - Class Code Search Handler
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/GenHandlers/VR_Comm/WCPClassCodeSearch.ashx`
- **Type:** ASHX Handler (Web Handler)
- **Purpose:** Handles AJAX requests for WCP class code search

**WCPClassCodeSearch.ashx.vb** - Handler Code-Behind
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/GenHandlers/VR_Comm/WCPClassCodeSearch.ashx.vb`
- **Type:** VB.NET Code-Behind
- **Class:** IFM.VR.Web.WCPClassCodeSearch
- **Purpose:** Implements class code search logic, calls WCPClassCodeHelper

---

## IFM.VR.Common Project (Business Logic - VB.NET)

### Helpers - WCP

**Location:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/WCP/`

**QueryHelper.vb** - Database Query Helper
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/WCP/QueryHelper.vb`
- **Type:** VB.NET Class
- **Namespace:** IFM.VR.Common.Helpers.WCP
- **Class:** QueryHelper
- **Key Methods:**
  - `GetDiamondClassCodeAndDescription(classificationtype_id)` - Retrieves class code data from Diamond database
  - `GetDiamondClassificationTypeID(ClassCode, dscr)` - Looks up classification type ID by class code and description
- **Database:** connDiamondReports
- **Stored Procedures:** usp_get_WcpClassNewData

**WCPClassCodeHelper.vb** - Class Code Lookup Helper
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/WCP/WCPClassCodeHelper.vb`
- **Type:** VB.NET Class
- **Namespace:** IFM.VR.Common.Helpers.WCP
- **Class:** WCPClassCodeHelper
- **Key Methods:**
  - `GetClassCodes(SearchTypeid, searchString)` - Searches WCP class codes by type and search string
- **Database:** connQQ (QuickQuote database)
- **Stored Procedures:** usp_ClassCode_Search_WCP
- **Returns:** List(Of WCPClassCodeLookupResult) with ClassCode, Description, DIAClass_Id
- **Note:** Excludes Farm class codes via WCPClassificationExclude table

---

## IFM.VR.Validation Project (Validation Library - C#)

### Object Validation - Commercial Lines - WC

**Location:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Validation/ObjectValidation/CommLines/LOB/WC/`

**PolicyLevelValidations.cs** - WCP Policy-Level Validation
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Validation/ObjectValidation/CommLines/LOB/WC/PolicyLevelValidations.cs`
- **Type:** C# Class
- **Namespace:** IFM.VR.Validation.ObjectValidation.CommLines.LOB.WC
- **Class:** PolicyLevelValidations
- **Key Methods:**
  - `ValidatePolicyLevel(quote, valType)` - Validates WCP quote at policy level
- **Validation Types:** issuance, appRate, quoteRate
- **Key Validations:**
  - Ensures each sub-quote (state) contains at least one location
  - Checks for ineligible location states
  - Multistate-aware validation (IN, KY, IL, OH)
- **Validation IDs:**
  - quoteIsNull: {A83919DA-A002-4BBC-B8C4-CA65895BF33F}
  - notAllSubQuotesHaveLocations: {89725B9D-8766-4B5F-99E7-D2DD076DD97F}
  - hasLocationNotAvailabletoQuote: {81041320-36C6-40E3-8D85-FBEFAB81DEFF}

---

## Configuration Files

### Static Data Configuration

**Location:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/`

**DiamondStaticData.xml** - Master Static Data Configuration
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/DiamondStaticData.xml`
- **Type:** XML Configuration
- **Purpose:** Master configuration for static data across all LOBs (may contain WCP-specific sections)

**State Override Files (9 files):**
1. `DiamondStaticData_Overrides_IL.xml` - Illinois overrides
2. `DiamondStaticData_Overrides_IN.xml` - Indiana overrides
3. `DiamondStaticData_Overrides_KY.xml` - Kentucky overrides
4. `DiamondStaticData_Overrides_OH.xml` - Ohio overrides
5. `DiamondStaticData_Overrides_IL_Company2.xml` - Illinois Company2 overrides
6. `DiamondStaticData_Overrides_IN_Company2.xml` - Indiana Company2 overrides
7. `DiamondStaticData_Overrides_KY_Company2.xml` - Kentucky Company2 overrides
8. `DiamondStaticData_Overrides_OH_Company2.xml` - Ohio Company2 overrides
9. `DiamondStaticData_Overrides_Company2.xml` - General Company2 overrides

**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/DiamondStaticData_Overrides_*.xml`

---

### Web Application Configuration

**Web.config** - Main Web Application Configuration
- **Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/Web.config`
- **Type:** XML Configuration
- **Purpose:** Application settings, connection strings, system configuration

**Related Config Files:**
- `diaAppSettings.config` - Application settings
- `diaServiceModelBindings.config` - WCF bindings
- `diaServiceModelClient.config` - WCF client configuration
- `EnterpriseLibraryConfiguration.config` - Enterprise Library settings

---

## Database Resources

### Stored Procedures Referenced

**Diamond Database (connDiamondReports):**
- `usp_get_WcpClassNewData` - Retrieves WCP class code data

**QuickQuote Database (connQQ):**
- `usp_ClassCode_Search_WCP` - Searches WCP class codes with version support

### Tables Referenced

**QuickQuote Database:**
- `WCPClassificationExclude` - Excludes specific class codes (e.g., Farm codes)

---

## File Organization Patterns

### Naming Conventions

**User Controls:**
- Main: `ctl_AppSection_WCP.ascx`
- Specific: `ctl_WCP_{Feature}.ascx` (e.g., ctl_WCP_Workplace, ctl_WCP_NamedIndividual)
- Workflow: `ctl_WorkflowMgr_App_WCP.ascx`

**JavaScript:**
- LOB-specific: `vrWCP.js`

**Handlers:**
- Feature-specific: `WCPClassCodeSearch.ashx`

**Helpers:**
- Purpose-specific: `QueryHelper.vb`, `WCPClassCodeHelper.vb`

**Validation:**
- Scope-specific: `PolicyLevelValidations.cs`

### File Type Distribution

| File Type | Count | Purpose |
|-----------|-------|---------|
| ASCX | 4 | User interface controls |
| ASCX.VB | 4 | Control logic (code-behind) |
| ASCX.DESIGNER.VB | 4 | Auto-generated control declarations |
| ASPX | 1 | Application page markup |
| ASPX.VB | 1 | Page logic (code-behind) |
| ASPX.DESIGNER.VB | 1 | Auto-generated page declarations |
| JS | 1 | Client-side behavior |
| ASHX | 1 | Web handler markup |
| ASHX.VB | 1 | Handler logic |
| VB (Helpers) | 2 | Business logic helpers |
| CS (Validation) | 1 | Validation logic |
| XML (Config) | 10 | Static data + state overrides |
| CONFIG | 1 | Web application configuration |
| **TOTAL** | **32** | **Verified files** |

---

## Key Architectural Insights

### Multi-State Support
- **States Supported:** Indiana (IN), Kentucky (KY), Illinois (IL), Ohio (OH)
- **Multistate Effective Date:** Checked via `IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate()`
- **State-Specific Features:**
  - IN: Exclusion of Amish Workers, Exclusion of Sole Proprietors
  - KY: Rejection of Coverage Endorsement (effective 5/2/2019), Exclusion of Sole Proprietors
  - IL: Exclusion of Sole Proprietors (IL-specific variant)
  - Governing State Quote: Drives Inclusion/Waiver coverage logic

### Named Individual Endorsement Types (6 Types)
1. **Inclusion of Sole Proprietors, Partners, Officers and Others** (Governing State)
2. **Waiver of Subrogation** (Governing State)
3. **Exclusion of Amish Workers** (IN only)
4. **Exclusion of Sole Proprietors, Partners, Officers and Others** (IN/KY)
5. **Exclusion of Sole Proprietors (IL variant)** (IL only, multistate capable dates)
6. **Rejection of Coverage Endorsement** (KY only, effective >= 5/2/2019)

### Workplace/Location Management
- Stored as `Quote.Locations` (List of QuickQuoteLocation objects)
- Repeater-based UI with accordion expansion
- Add/Delete/Clear operations supported
- Displays count in header: "Workplace Addresses (X)"

### E-Signature Integration
- Feature flag controlled: `hasEsigOption`
- Added 1/11/2022 for Bug 67521 MLW

### Validation Architecture
- Supports 3 validation types: issuance, appRate, quoteRate
- Validates location presence per state
- Checks for ineligible location states
- Returns ValidationItemList with specific GUIDs

---

## Dependencies & References

### External User Controls (Shared)
- `ctl_AppPolicyholder.ascx` - Policyholder information
- `ctl_App_AdditionalPolicyholderList.ascx` - Additional policyholders
- `ctlAccidentHistoryList.ascx` - Accident history (from PPA)
- `ctl_Prior_Carrier_PPA.ascx` - Prior carrier info (from PPA)
- `ctl_Billing_Info_PPA.ascx` - Billing information (from PPA)
- `ctl_Producer.ascx` - Producer/agent information
- `ctl_App_Rate.ascx` - Rating functionality
- `ctl_Esignature.ascx` - E-signature capture

### JavaScript Dependencies
- `vrCAP.js` - Commercial Auto shared functions
- `VrApp.js` - Application page shared functions
- `VrAllLines.js` - Cross-LOB shared functions
- `VrPersonal.js` - Personal lines functions (zip lookup)
- `VrAdditionalInterestSearch.js` - Additional interest search

### Common Helpers Referenced
- `IFM.VR.Common.Helpers.MultiState.General` - Multistate utilities
- `IFM.VR.Common.Helpers.MultiState.Locations` - Location validation
- `IFM.VR.Common.Helpers.States` - State abbreviation mapping
- `IFM.VR.Common.Helpers.QuickQuoteObjectHelper` - Quote helper utilities
- `IFM.PrimativeExtensions` - Extension methods

### Base Classes
- `VRControlBase` - Base class for user controls
- `QuickQuote.CommonObjects.QuickQuoteObject` - Quote data structure
- `QuickQuote.CommonObjects.QuickQuoteLocation` - Location data structure

---

## Notes for Extraction Specialists

### Coverage-Specific Files
- **Application Structure:** ctl_AppSection_WCP.ascx/.vb (orchestrates entire page)
- **Workplace Logic:** ctl_WCP_Workplace.ascx/.vb (address + employee count)
- **Named Individuals:** ctl_WCP_NamedIndividual.ascx/.vb (6 endorsement types)
- **Client Behavior:** vrWCP.js (field toggling, validation, alerts)

### State-Specific Logic Locations
- **IN-Specific:** ctl_AppSection_WCP.ascx.vb (lines for Amish exclusion)
- **KY-Specific:** ctl_AppSection_WCP.ascx.vb (Rejection endorsement logic, effective date check)
- **IL-Specific:** ctl_AppSection_WCP.ascx.vb (IL exclusion variant, multistate date check)
- **Governing State:** Determines Inclusion/Waiver eligibility

### Database Integration Points
- **Class Code Lookups:** WCPClassCodeHelper.vb → usp_ClassCode_Search_WCP
- **Diamond Data:** QueryHelper.vb → usp_get_WcpClassNewData
- **Connection Strings:** Web.config (connQQ, connDiamondReports)

### Key Dates Referenced
- **KY WCP Effective Date:** `IFM.VR.Common.Helpers.MultiState.General.KentuckyWCPEffectiveDate` (5/2/2019)
- **Multistate Capable Date:** Checked via `IsMultistateCapableEffectiveDate()`
- **Esig Feature Flag Date:** 1/11/2022 (Bug 67521 MLW)
- **Interoperability Update Date:** 10/13/2020 (removed $1M liability alert)

### Validation Extraction Focus
- **PolicyLevelValidations.cs** contains all application-level business rules
- 3 specific validation IDs (GUIDs) for location requirements
- Multistate-aware error messages

---

## File Verification Status

✅ **All 32 files verified and accessible**
- All paths confirmed via workspace_read operations
- No broken or missing file references
- Full UNC paths documented
- Files span 3 projects: IFM.VR.Web, IFM.VR.Common, IFM.VR.Validation

---

## Inventory Metadata

**Compiled By:** Ingrid (IFI Inventory Specialist)
**Compilation Date:** 2024
**Project:** WCP Application Page v2 Requirements Extraction
**Source Code Version:** VelociRater Solution (9 projects)
**Output Location:** `//ifi/lob_analysis/wcp_app_v2/inventory/wcp_app_v2_file_structure.md`

---

**End of Inventory**
