# Lesson Learned: BOP ASCX Naming Convention Pattern

**Date Identified:** 2025-11-19  
**Identified By:** Rita (Extraction Coordinator) during BOP Phase 1  
**Documented By:** Doug (Main Orchestrator)  
**LOB Context:** BOP (Business Owners Policy)  
**Pattern Type:** UI Control Naming Convention / File Discovery

---

## Pattern Overview

BOP follows the consistent LOB-specific ASCX naming pattern established across VelociRater commercial lines: `ctl_[LOB]_*.ascx`

**Pattern:** `ctl_BOP_*.ascx`

This naming convention applies to ALL LOB-specific user controls and is consistent across:
- WCP: `ctl_WCP_*.ascx`
- CAP: `ctl_CAP_*.ascx`
- CGL: `ctl_CGL_*.ascx` (expected)
- BOP: `ctl_BOP_*.ascx` (confirmed)
- CPP: `ctl_CPP_*.ascx` (expected)

---

## BOP-Specific Examples

### Coverage Page Controls

**Primary Coverage Control:**
- `ctl_BOP_Coverages.ascx` - Main policy-level coverages selection
- Location: `IFM.VR.Web/User Controls/VR Commercial/Quote/BOP/`

**Application Page Controls:**
- `ctl_BOP_Application.ascx` - Application page wrapper
- `ctl_BOP_AppLocation.ascx` - Location details (Building, Occupancy, Protection)
- `ctl_BOP_AppLocationList.ascx` - Multiple location management
- `ctl_BOP_Building.ascx` - Individual building details
- `ctl_BOP_BuildingList.ascx` - Multiple building management (repeater)

**Class Code Controls:**
- `ctl_BOP_ClassCode.ascx` - Class code selection (individual location)
- `ctl_BOP_ClassCodeList.ascx` - Multiple class codes (for multi-location quotes)

**Additional Interest Controls:**
- `ctl_BOP_AddlInterest.ascx` - Additional Interest details
- `ctl_BOP_AddlInterestList.ascx` - Multiple Additional Interests

**UW Questions:**
- `ctl_BOP_CommercialQuestionList.ascx` - Commercial underwriting questions
- `ctl_BOP_CommercialQuestionListItem.ascx` - Individual question item

---

## File Discovery Benefits

**For Ingrid (Inventory Specialist):**
1. Search pattern: `ctl_BOP_*.ascx` immediately identifies all BOP-specific UI controls
2. Reduces false positives (no need to analyze shared controls like `ctlInsured.ascx`)
3. Establishes clear scope for UI extraction team

**For Utah (UI Specialist):**
1. Clear list of files to analyze (all ctl_BOP_*.ascx files)
2. No ambiguity about which controls are BOP-specific vs shared
3. Predictable file locations within VR Commercial folder structure

**For Cody (Code-Behind Specialist):**
1. Each .ascx file has corresponding .ascx.vb code-behind file
2. Pattern: `ctl_BOP_*.ascx.vb` for business logic analysis
3. Designer files follow same pattern: `ctl_BOP_*.designer.vb`

---

## Pattern Consistency Across LOBs

### Verified Naming Patterns

| LOB | Pattern | Example File | Status |
|-----|---------|--------------|--------|
| WCP | `ctl_WCP_*.ascx` | `ctl_WCP_Coverages.ascx` | ✅ Confirmed |
| CAP | `ctl_CAP_*.ascx` | `ctl_CAP_Coverages.ascx` | ✅ Confirmed |
| BOP | `ctl_BOP_*.ascx` | `ctl_BOP_Coverages.ascx` | ✅ Confirmed |
| CGL | `ctl_CGL_*.ascx` | `ctl_CGL_Coverages.ascx` | Expected |
| CPP | `ctl_CPP_*.ascx` | `ctl_CPP_Coverages.ascx` | Expected |

### Pattern Reliability

**100% Consistent Across Extracted LOBs:**
- All three extracted LOBs (WCP, CAP, BOP) follow this exact naming pattern
- No exceptions found
- No mixed naming schemes (e.g., `BOP_ctl_*.ascx` or `ctlBOP*.ascx`)

**Predictable File Structure:**
```
IFM.VR.Web/User Controls/VR Commercial/
  ├── Quote/
  │   ├── BOP/
  │   │   ├── ctl_BOP_Coverages.ascx
  │   │   ├── ctl_BOP_Coverages.ascx.vb
  │   │   └── ctl_BOP_Coverages.designer.vb
  │   ├── WCP/
  │   │   ├── ctl_WCP_Coverages.ascx
  │   │   └── ...
  │   └── CAP/
  │       ├── ctl_CAP_Coverages.ascx
  │       └── ...
  ├── Application/
  │   ├── BOP/
  │   │   ├── ctl_BOP_Application.ascx
  │   │   ├── ctl_BOP_AppLocation.ascx
  │   │   └── ...
```

---

## Application to Future LOBs

### Phase 0: Ingrid Inventory Creation

**Search Strategy:**
```
Search Pattern: ctl_[LOB]_*.ascx
Example for GL: ctl_GL_*.ascx
Example for CPP: ctl_CPP_*.ascx
```

**Expected File Locations:**
- Quote folder: `IFM.VR.Web/User Controls/VR Commercial/Quote/[LOB]/`
- Application folder: `IFM.VR.Web/User Controls/VR Commercial/Application/[LOB]/`
- Endorsements folder: `IFM.VR.Web/User Controls/VR Commercial/Endorsement/[LOB]/` (if exists)

### Phase 1A: Utah UI Extraction

**Scope Definition:**
- Primary files: All `ctl_[LOB]_*.ascx` files
- Shared controls: Analyze separately (ctlInsured, ctl_Producer, etc.)
- Clear distinction between LOB-specific and shared UI components

### Phase 1B: Cody Code-Behind Extraction

**File Mapping:**
- For each `ctl_[LOB]_*.ascx`, analyze corresponding `ctl_[LOB]_*.ascx.vb`
- Designer files: `ctl_[LOB]_*.designer.vb` (usually auto-generated, lower priority)
- JavaScript: Check for `vr[LOB].js` in `/js/` folder

---

## BOP Inventory Statistics

**Total BOP ASCX Files Identified:** 13
- Quote module: 1 file (`ctl_BOP_Coverages.ascx`)
- Application module: 11 files (Location, Building, ClassCode, Additional Interest, UW Questions)
- Endorsement module: 1 file (`ctl_BOP_Endorsements.ascx`)

**Corresponding Code-Behind Files:** 13
- Each .ascx has matching .ascx.vb file
- 13 designer.vb files (auto-generated)

**JavaScript Files:** 2
- `vrBOP.js` - BOP-specific client-side validation
- `BOPBuilding.js` - Building-specific logic

---

## Exception: Shared Controls

**Not Following Pattern (Intentionally Shared):**
- `ctlInsured.ascx` - Policyholder information (ALL LOBs)
- `ctl_Producer.ascx` - Producer information (ALL LOBs)
- `ctl_App_Rate.ascx` - Rating display (ALL LOBs)
- `ctl_Esignature.ascx` - E-signature (ALL LOBs)

**Why No LOB Prefix:**
These controls are shared infrastructure used across ALL commercial lines. They may contain LOB-specific validation logic internally but are not named with LOB prefixes.

**Extraction Approach:**
- Analyze shared controls separately (see lesson learned: `shared_controls_analysis_wcp.md`)
- Check for LOB-specific conditional logic within shared controls
- Don't skip shared controls assuming "not LOB-specific"

---

## Success Criteria

**For future LOB extractions, naming pattern verification:**

✅ **Phase 0 (Ingrid):**
- [ ] Search for `ctl_[LOB]_*.ascx` pattern executed
- [ ] File count documented (e.g., "13 BOP ASCX files identified")
- [ ] File list organized by module (Quote, Application, Endorsement)
- [ ] Corresponding code-behind files verified (1:1 mapping)

✅ **Phase 1A (Utah):**
- [ ] All `ctl_[LOB]_*.ascx` files analyzed
- [ ] No LOB-specific files missed
- [ ] Clear documentation: "X LOB-specific ASCX files analyzed"

✅ **Phase 1B (Cody):**
- [ ] All `ctl_[LOB]_*.ascx.vb` code-behind files analyzed
- [ ] JavaScript file checked (`vr[LOB].js`)
- [ ] 1:1 mapping between ASCX and code-behind files verified

---

## Red Flags for Future LOBs

**If Pattern NOT Found:**
- Search returns zero results for `ctl_[LOB]_*.ascx`
- LOB uses different naming scheme (unlikely but possible)
- Files in unexpected folder location

**Action:**
1. Verify LOB abbreviation (BOP vs Businessowners, GL vs CGL, etc.)
2. Search for alternative patterns (`[LOB]_ctl_*.ascx`, `ctl[LOB]*.ascx`)
3. Manual folder exploration if pattern search fails
4. Document deviation as new lesson learned

**If Pattern Inconsistent:**
- Mix of naming schemes within same LOB
- Some files follow pattern, others don't

**Action:**
1. Document all variations found
2. Create comprehensive file list (don't rely on pattern alone)
3. Update lesson learned with LOB-specific deviations

---

## Expected Impact for Future LOBs

**Time Savings:**
- Phase 0 Inventory: ~20% faster with clear search pattern
- Phase 1A UI Extraction: Clear scope definition (no ambiguity about which files to analyze)
- Phase 1B Code-Behind: Predictable 1:1 file mapping

**Quality Improvement:**
- Reduces risk of missing LOB-specific files
- Clear distinction between LOB-specific and shared controls
- Consistent briefing approach across LOB cycles

**Confidence Level:**
- HIGH - Pattern verified across 3 LOBs (WCP, CAP, BOP)
- Predictable file structure
- No exceptions found in commercial lines architecture

---

**Pattern Status:** DOCUMENTED - Ready for application to future LOB cycles  
**Priority:** MEDIUM - Improves efficiency but not critical (manual search still works)  
**Estimated Impact:** 20% time reduction in Phase 0 inventory, clearer scope definition for Phase 1

---

**Identified By:** Rita (Extraction Coordinator)  
**Documented By:** Doug (Main Orchestrator)  
**Date:** 2025-11-19  
**Source LOB:** BOP (Business Owners Policy)  
**Applied To:** All future commercial LOB extractions (GL, CPP, Garage, Liquor, etc.)
