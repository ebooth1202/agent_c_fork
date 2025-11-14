# Lesson Learned: Source Code Details Format Standard

**Date Identified:** 2025-11-14  
**Identified By:** Mr. Ethan  
**LOB Context:** WCP (Workers Compensation)  
**Issue Type:** Format Compliance

---

## Issue Description

During WCP final delivery review, Mr. Ethan identified that Source Code Details sections did not follow the exact format standard specified in `LOB_PLC_doc_standard.md`.

**Incorrect Format (What We Did):**
- Used category headers: "Coverage Page Checkbox Definition:", "JavaScript Alert and Confirmation:", "Data Storage:", etc.
- Full file paths: `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx`
- Multiple paragraphs with different category labels

**Correct Format (What Standard Requires):**
```
**Primary Location:** filename Lines X-Y (description)

**Secondary Location:** filename Lines X-Y (description), Lines A-B (description)

**External Dependencies:** filename OR "NA"
```

---

## Key Rules for Source Code Details

1. **NO Category Headers** - Do not use custom headers like "Configuration Option Set:", "Page Load and Population:", etc.
2. **Three Labels Only:** Use ONLY **Primary Location:**, **Secondary Location:**, **External Dependencies:**
3. **Shortened Filenames** - Use just filename (e.g., `ctl_WCP_Coverages.ascx`) not full path
4. **Separate Lines** - NO bullets, each label on its own line
5. **Comma-Separated Line Ranges** - Multiple line ranges in same file separated by commas
6. **Primary = Main UI Definition** - Typically the .ascx control definition line
7. **Secondary = All Supporting Logic** - All code-behind, JavaScript, related controls consolidated
8. **External Dependencies** - Configuration files, or "NA" if none

---

## Example: Correct Format

**Before (Incorrect):**
```
#### 1.17 Source Code Details

Configuration Option Set:
//ifi/source-code/Primary Source Code/WebSystems_VelociRater/DiamondStaticData.xml (Lines 12110-12164)

Page Load and Population:
//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (Line 39 - Control definition)
```

**After (Correct):**
```
#### 1.17 Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx Line 39 (dropdown definition)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 167-183 (ResetEmpLiabilityCheck umbrella logic), Lines 244-247 (Populate method LoadStaticData call), Lines 616-653 (Save method SubQuote storage), Lines 790-792 (required field validation), Line 136 (umbrella alert message)

**External Dependencies:** DiamondStaticData.xml Lines 12110-12164 for option loading
```

---

## Root Cause

- **Misinterpretation of Standard:** Mason interpreted "organize by category" as requiring separate labeled sections
- **Gold Standard Missing:** WCP was first LOB - no existing example to reference
- **Pre-Gate Scope:** Doug Clone pre-gate validation focused on structure (numbering, bold quotes) but not detailed format of Source Code Details content

---

## Impact

- **WCP LOB:** 13 Source Code Details sections required reformatting
- **Validation Cycle:** Caught post-Quinn QG2 approval by Mr. Ethan (not caught in Pre-Gate or QG2)
- **Effort:** ~30 minutes to fix all 13 sections (Doug fixed 4, Mason fixed 9)

---

## Prevention for Future LOBs

1. **Pre-Gate Enhancement:** Update Doug Clone pre-gate validation checklist to verify Source Code Details format
   - Check for presence of **Primary Location:**, **Secondary Location:**, **External Dependencies:** labels
   - Flag any custom category headers
   - Verify shortened filenames (not full paths)

2. **Mason Briefing:** When briefing Mason for future LOBs, explicitly reference WCP sections 1.17, 2.37, 3.12 as gold standard examples

3. **Quinn Validation:** Add Source Code Details format check to Quinn's deep validation scope
   - Verify three-label structure (Primary/Secondary/External Dependencies)
   - Verify shortened filenames
   - Verify no custom category headers

4. **Rita Extraction:** Remind specialists to provide source references in simplified format (filename + lines) during extraction phase

---

## Application to Future LOBs

✅ **DO:**
- Use ONLY: **Primary Location:**, **Secondary Location:**, **External Dependencies:**
- Shorten filenames to just the file (ctl_WCP_Coverages.ascx)
- Consolidate all code-behind logic into Secondary Location with commas
- Use "NA" for External Dependencies if no config files

❌ **DON'T:**
- Create custom category headers (Configuration, Data Storage, Validation, etc.)
- Use full file paths
- Use bullets
- Separate closely related code into multiple paragraphs

---

**Lesson Captured By:** Doug  
**Date:** 2025-11-14  
**Status:** Applied to WCP, ready for future LOBs
