# CAP (Commercial Auto Policy) - Source Code Inventory
**Created by:** Rita (Extraction Coordinator)  
**LOB:** CAP - Commercial Auto Policy  
**Date:** Phase 0 Preparation  

---

## Primary Source Code Location
**Root Directory:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/`

---

## UI Components (ASCX Files)

### Quote Section (6 files)
**Location:** `IFM.VR.Web/User Controls/VR Commercial/Quote/CAP/`

1. **ctl_CAP_Coverages.ascx** + .ascx.vb
   - Primary coverage selection page
   - Likely similar to WCP coverage patterns

2. **ctl_CAP_Vehicle.ascx** + .ascx.vb
   - Individual vehicle entry form
   - Vehicle details, classifications, usage

3. **ctl_CAP_VehicleList.ascx** + .ascx.vb
   - Vehicle list management
   - Add/edit/delete vehicle entries

4. **ctl_CAP_PFSummary.ascx** + .ascx.vb
   - Premium & Fee Summary display
   - Rating results presentation

5. **ctl_CAP_QuoteSummary.ascx** + .ascx.vb
   - Quote-level summary view
   - Overall policy information display

6. **ctl_WorkflowMgr_Quote_CAP.ascx** + .ascx.vb
   - Workflow management for Quote section
   - Page navigation control

### Application Section (7 files)
**Location:** `IFM.VR.Web/User Controls/VR Commercial/Application/CAP/`

1. **ctl_CAP_Driver.ascx** + .ascx.vb
   - Individual driver entry form
   - Driver details, violations, experience

2. **ctl_CAP_DriverList.ascx** + .ascx.vb
   - Driver list management
   - Add/edit/delete driver entries

3. **ctl_CAP_App_Vehicle.ascx** + .ascx.vb
   - Vehicle details on Application page
   - Additional vehicle information beyond Quote page

4. **ctl_CAP_App_Vehiclelist.ascx** + .ascx.vb
   - Vehicle list view on Application page

5. **ctl_CAP_Symbols.ascx** + .ascx.vb
   - Coverage symbols configuration
   - ISO Commercial Auto symbols

6. **ctl_AppSection_CAP.ascx** + .ascx.vb
   - Application section container/wrapper

7. **ctl_WorkflowMgr_App_CAP.ascx** + .ascx.vb
   - Workflow management for Application section
   - Page navigation control

---

## Business Logic Helpers (4 files)
**Location:** `IFM.VR.Common/Helpers/CAP/`

1. **CAPCustomWrapOrPaintJobHelper.vb**
   - Custom wrap or paint job business logic
   - Vehicle customization handling

2. **CAPDriverListHelper.vb**
   - Driver list management logic
   - Driver validation and processing

3. **CAPScheduledCredit.vb**
   - Scheduled vehicle credit calculations
   - Rating adjustment logic

4. **CAP_UMPDLimitsHelper.vb**
   - Uninsured/Underinsured Motorist Property Damage limits helper
   - Coverage limits validation and logic

---

## Configuration Files

### DiamondStaticData.xml
**Location:** `IFM.VR.Web/DiamondStaticData.xml`

**Note:** Grep search for "CAP" returned NO results. This suggests:
- CAP may use generic/shared dropdown configurations (not LOB-labeled)
- CAP may rely more heavily on database-dependent dropdowns
- Configuration data may use different naming patterns

**Action for Connie (Config Specialist):** Manually review XML for Commercial Auto-related sections, vehicle types, coverage options, etc.

---

## Module Dependencies & Flow

### Quote → Application Flow (Observed Pattern)
Similar to WCP LOB pattern:
1. **Quote Section:**
   - Vehicle entry (ctl_CAP_Vehicle.ascx)
   - Coverage selection (ctl_CAP_Coverages.ascx)
   - Quote summary display

2. **Application Section:**
   - Driver entry (ctl_CAP_Driver.ascx)
   - Additional vehicle details (ctl_CAP_App_Vehicle.ascx)
   - Coverage symbols (ctl_CAP_Symbols.ascx)

### Expected Cross-Module Interactions:
- Coverage selection → Application page requirements (similar to WCP endorsement pattern)
- Vehicle count on Quote → Driver requirements on Application
- Rating triggers → Premium display updates

---

## Lessons Learned from WCP (Apply to CAP)

### UI Extraction (Utah)
- ✅ ctl_CAP_*.ascx naming pattern confirmed
- ✅ Look for progressive disclosure (checkboxes → conditional fields)
- ✅ Check both JavaScript and code-behind for conditional logic

### Code-Behind Extraction (Cody)
- ✅ Check AddScriptWhenRendered method for event handler mappings
- ✅ Document JavaScript function parameters passed to server-side methods

### Configuration Extraction (Connie)
- ⚠️ DiamondStaticData.xml may not have explicit "CAP" labels
- ✅ Look for QQHelper.LoadStaticDataOptionsDropDown method calls in code-behind
- ✅ Check for "ignoreForLists" patterns

### Data Access Extraction (Dana)
- ✅ Check for multistate storage patterns (if CAP is multistate)
- ✅ Document which properties store at which level (Top-Level, Governing State, SubQuotes)

### Validation Extraction (Victor)
- ✅ Document WHEN validation rules apply, not just WHAT they check
- ✅ Look for conditional validation patterns (If X Then validate Y)

### Alert Testing (Mary - Clone Delegation)
- ✅ Plan for 10+ Mary clones for exhaustive alert testing
- ✅ Break workload into 15-25min chunks with NO overlap

### Cross-Module Extraction (Iris)
- ✅ Check for Quote → Application data flow patterns
- ✅ Document coverage selections that trigger Application page requirements

---

## Phase 1A Readiness
**Status:** ✅ READY FOR PHASE 1A EXTRACTION

**Phase 1A Specialists (Can Start Immediately):**
- Utah (UI/ASCX Specialist) - 13 ASCX files identified
- Connie (Configuration Specialist) - DiamondStaticData.xml + code-behind config calls
- Dana (Data Access Specialist) - 13 code-behind files + 4 helper files

**Output Locations:**
- Utah: `//ifi/lob_analysis/cap/extraction/ui_findings.md`
- Connie: `//ifi/lob_analysis/cap/extraction/config_findings.md`
- Dana: `//ifi/lob_analysis/cap/extraction/data_access_findings.md`

**Metadata Status Updates:**
- `//ifi/meta/lob_analysis/cap/extraction_status/utah_specialist`
- `//ifi/meta/lob_analysis/cap/extraction_status/connie_specialist`
- `//ifi/meta/lob_analysis/cap/extraction_status/dana_specialist`

---

**End of Inventory**
