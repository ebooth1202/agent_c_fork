# WCP Locations & Class Codes - File Inventory

**Generated:** 2025-01-27  
**Scope:** Workers Compensation - Location Management & Class Code Management ONLY  
**Total Files:** 29 source files + 2 database stored procedures

---

## 📋 Scope Summary

This inventory contains files whose PRIMARY purpose is:
- **Location Management:** Entry, display, validation of workplace/location data
- **Class Code Management:** Lookup, search, validation of WCP classification codes

**EXCLUDED:** Policy-level coverages, endorsements, workflow orchestrators, summary pages

---

## 🗂️ IFM.VR.Web - Location User Controls

### Quote - Location Entry & Management
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/`

- **ctl_WCP_Location.ascx** - Location entry form (single location)
- **ctl_WCP_Location.ascx.vb** - Code-behind
- **ctl_WCP_Location.ascx.designer.vb** - Designer file
- **ctl_WCP_LocationList.ascx** - Location list/repeater control
- **ctl_WCP_LocationList.ascx.vb** - Code-behind
- **ctl_WCP_LocationList.ascx.designer.vb** - Designer file

### Application - Workplace Entry
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/`

- **ctl_WCP_Workplace.ascx** - Application workplace/location entry
- **ctl_WCP_Workplace.ascx.vb** - Code-behind
- **ctl_WCP_Workplace.ascx.designer.vb** - Designer file

### Common - Location Display Components
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Common/`

- **ctl_Location_displayAddress.ascx** - Single location display (read-only)
- **ctl_Location_displayAddress.ascx.vb** - Code-behind
- **ctl_Location_displayAddress.ascx.designer.vb** - Designer file
- **ctl_Locations_displayAddressList.ascx** - Location list display (read-only)
- **ctl_Locations_displayAddressList.ascx.vb** - Code-behind
- **ctl_Locations_displayAddressList.ascx.designer.vb** - Designer file

### Shared - Address Control
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/QuoteEdit/HOM/Property/`

- **ctlProperty_Address.ascx** - Shared address entry control (used by location controls)
- **ctlProperty_Address.ascx.vb** - Code-behind
- **ctlProperty_Address.ascx.designer.vb** - Designer file

---

## 🗂️ IFM.VR.Web - Class Code User Controls

### Quote - Classification Entry
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/`

- **ctl_WCP_Classification.ascx** - Class code entry/lookup control
- **ctl_WCP_Classification.ascx.vb** - Code-behind
- **ctl_WCP_Classification.ascx.designer.vb** - Designer file

---

## 🗂️ IFM.VR.Web - AJAX Handlers

### Class Code Lookup
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/GenHandlers/VR_Comm/`

- **WCPClassCodeSearch.ashx** - AJAX handler for class code search
- **WCPClassCodeSearch.ashx.vb** - Code-behind (calls WCPClassCodeHelper)

---

## 🗂️ IFM.VR.Web - JavaScript

### Client-Side Logic
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/js/`

- **VRClassCodes.js** - Class code search JavaScript
- **vrWCP.js** - WCP JavaScript (contains `NoOwnedLocationsCheckboxChanged` function for location management)

**Note:** vrWCP.js also contains coverage-related functions (out of scope), but is included due to location-specific functionality.

---

## 🗂️ IFM.VR.Common - Business Logic Helpers

### Class Code Search
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/WCP/`

- **WCPClassCodeHelper.vb** - Class code search business logic (calls `usp_ClassCode_Search_WCP` stored procedure)
- **QueryHelper.vb** - Database query helper for WCP (includes class code queries)

### Multistate Location Management
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/MultiState/`

- **Locations.vb** - Multistate location management logic
  - `DoesEachSubQuoteContainALocation()`
  - `HasIneligibleLocationsForQuote()`
  - `SubQuoteStateIdsWithNoLocation()`
  - `IneligibleLocationStateIdsForQuote()`

---

## 🗂️ IFM.VR.Validation - Validation Rules

### Policy-Level Location Validation
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Validation/ObjectValidation/CommLines/LOB/WC/`

- **PolicyLevelValidations.cs** - Policy-level validation (ONLY location-related methods)
  - `ValidatePolicyLevel()` - Validates location requirements
  - Location validation rules:
    - `notAllSubQuotesHaveLocations` - Ensures each subquote has locations
    - `hasLocationNotAvailabletoQuote` - Validates location eligibility

**Note:** This file contains other validation logic outside scope. Only location-related validation methods are in scope for this extraction.

---

## 🗄️ Database - Stored Procedures

### Class Code Lookup
**Referenced in:** `IFM.VR.Common.Helpers.WCP.WCPClassCodeHelper.vb`

- **usp_ClassCode_Search_WCP** - Class code search stored procedure
  - Parameters: `@searchtype_id`, `@searchstring`, `@VersionId`
  - Returns: Class code lookup results (ClassCode, Description, DIAClass_Id)

- **usp_get_WcpClassNewData** - Class code data retrieval (referenced in code)

**Note:** Stored procedures are not in this source code repository (likely in separate database project).

---

## 📁 File Naming Patterns

### Location Controls
- **Quote:** `ctl_WCP_Location*.ascx` (Location, LocationList)
- **Application:** `ctl_WCP_Workplace*.ascx`
- **Display:** `ctl_Location_displayAddress*.ascx`, `ctl_Locations_displayAddressList*.ascx`

### Class Code Controls
- **Entry:** `ctl_WCP_Classification*.ascx`
- **Handler:** `WCPClassCodeSearch.ashx*`
- **Helper:** `WCPClassCodeHelper.vb`

### Standard Patterns
- **Code-Behind:** `*.ascx.vb`, `*.ashx.vb`
- **Designer Files:** `*.designer.vb`
- **JavaScript:** `VRClassCodes.js`, `vrWCP.js`

---

## 🎯 Key Dependencies

### Location Management Dependencies
1. **ctlProperty_Address.ascx** - Used by ctl_WCP_Location for address entry
2. **Locations.vb (MultiState)** - Used by PolicyLevelValidations for multistate location logic
3. **vrWCP.js** - Handles "No Owned Locations" checkbox behavior

### Class Code Management Dependencies
1. **WCPClassCodeSearch.ashx** → **WCPClassCodeHelper.vb** → **usp_ClassCode_Search_WCP**
2. **VRClassCodes.js** - Client-side class code search UI
3. **QueryHelper.vb** - Database query execution

---

## ✅ Verification Status

- ✅ All 29 source file paths verified and accessible
- ✅ All files grouped by project and purpose
- ✅ Naming patterns documented
- ✅ Database stored procedures identified (not in source repository)
- ✅ Scope boundaries enforced (excluded coverage/workflow files)

---

## 📊 File Count Summary

| Category | Count |
|----------|-------|
| Location User Controls (Quote) | 6 files |
| Location User Controls (Application) | 3 files |
| Location Display Controls | 6 files |
| Shared Address Control | 3 files |
| Class Code User Controls | 3 files |
| AJAX Handlers | 2 files |
| JavaScript | 2 files |
| Business Logic Helpers | 2 files |
| Multistate Helpers | 1 file |
| Validation Classes | 1 file |
| **Total Source Files** | **29 files** |
| Database Stored Procedures (referenced) | 2 procedures |

---

**End of Inventory**
