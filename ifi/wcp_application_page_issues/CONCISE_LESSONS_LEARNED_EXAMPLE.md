# Lesson Learned: WCP Application Page Error Analysis - Root Causes

**Date Captured:** 2025-11-25  
**Source:** User quality review identified 14 errors in WCP Application Page requirements  
**Applied To:** WCP Application Page (post-delivery analysis)  
**Pattern Type:** Extraction Methodology Failures

---

## Overview

14 user-reported errors traced to **4 systemic extraction methodology failures**. 10 errors confirmed (71%), 1 false error, 3 inconclusive.

---

## Root Causes (Priority-Ranked)

### 🔴 RC1: C# Validation Layer Scope Gap (36% of errors)

**Pattern:** Victor analyzed VB.NET web layer only - did NOT analyze C# validators in IFM.VR.Validation project

**Impact:**
- Error messages in C# validators not extracted (3 errors)
- Conditional requirements in NameValidator.cs missed (1 error)
- Required field status in NameValidator.cs missed (1 error)
- Compound validation in InsuredValidator.cs missed (1+ error)

**Prevention:**
- Explicitly include C# validation layer in Victor's scope
- Search pattern: Analyze ALL `*Validator.cs` files in IFM.VR.Validation

**Files Affected:**
- NameValidator.cs (Description of Operations, Years of Experience, error messages)
- InsuredValidator.cs (Phone OR Email compound rule)
- BillingInformationValidator.cs (error messages, compound EFT validation)

---

### 🔴 RC2: Shared Control LOB Filtering Gap (29% of errors)

**Pattern:** Specialists extracted full shared control structure without filtering for target LOB runtime behavior

**Impact:**
- Farm-specific validation documented for WCP (out of scope)
- Homeowners-only button documented for WCP (hidden for WCP)
- Type of Loss option invalid for WCP included (LOB attribute ignored)

**Prevention:**
- Filter shared control extractions by target LOB
- Verify runtime visibility: `If quote.LobType = LOB.WorkersCompensation`
- Check config LOB attributes: `lobs="PPA,HOM,DFR"` (excludes WCP)

**Code Pattern to Watch:**
```vb
' Conditional visibility - extract ONLY if condition includes target LOB
If quote.LobType = LOB.Farm Then → SKIP for WCP
If quote.LobType = LOB.Homeowners OrElse quote.LobType = LOB.DwellingFire Then → SKIP for WCP
```

---

### 🟠 RC3: Paraphrasing vs Exact Extraction (21% of errors)

**Pattern:** Mason normalized error messages for consistency instead of extracting verbatim from source code

**Examples:**
- "Business type" → "Entity Type"
- "Other Legal Entity" → "Other Entity Type"  
- "Method" → "Billing Method"

**Prevention:**
- Extract error messages in quotes: **"Missing Business type"** (exact text)
- NEVER paraphrase or normalize
- Include source code line reference for verification

---

### 🟠 RC4: Compound Validation Synthesis Failure (29% of errors)

**Pattern:** Victor's field-by-field documentation approach missed cross-field validation patterns

**Impact:**
- Phone OR Email compound rule not documented
- Years of Experience conditional requirement not synthesized
- EFT Pay Plan AND pattern partially documented
- Total: 4 of 6 compound rules missed (67% gap)

**Prevention:**
- Add "Compound/Cross-Field Validation Rules" section to Victor's template
- Search patterns: `If Not A AndAlso Not B Then` (OR), conditional requirements

**Compound Patterns to Document:**
- **OR:** Email OR Phone required
- **AND:** When EFT selected, all 5 EFT fields required
- **Conditional REQUIRES:** If Business Started < 3 years, Years of Experience required

---

## Quick Reference Checklist

**Victor's Extraction Checklist Additions:**

✅ **C# Validation Layer:**
- [ ] Analyzed ALL `*Validator.cs` files in IFM.VR.Validation project
- [ ] Extracted error messages verbatim with source line references
- [ ] Documented compound validation patterns (OR, AND, Conditional)

✅ **Shared Control Filtering:**
- [ ] For shared controls: Filtered by target LOB runtime behavior
- [ ] Verified LOB-conditional visibility: `If quote.LobType = LOB.[Target]`
- [ ] Checked config `lobs` attributes for dropdown options

✅ **Exact Text Extraction:**
- [ ] Error messages extracted in quotes (exact capitalization)
- [ ] NO paraphrasing or normalization
- [ ] Source code line references provided

✅ **Compound Validation:**
- [ ] "Compound/Cross-Field Validation Rules" section completed
- [ ] Searched for OR patterns, AND patterns, Conditional REQUIRES

---

## Application to Future LOBs

**HIGH PRIORITY for these LOBs:**
- Farm Application Page (shared controls, C# validators)
- CPP Application Page (shared controls, compound validation)
- Garage Application Page (C# validators)

**Protocol Changes Required:**
1. Update Victor's briefing: "Analyze C# validation layer + shared control LOB filtering"
2. Update Victor's template: Add "Compound Validation" section
3. Update Mason's protocol: "Extract error messages verbatim"
4. Update Rita's QG1: Add C# validation coverage check

---

## Size Estimate for Lessons Learned Addition

**If added to existing lessons_learned structure:**

**Option 1: Single File (Recommended)**
- File: `//ifi/meta/lessons_learned/extraction_patterns/wcp_application_error_analysis.md`
- **Size:** ~1 page (this document)
- **Impact:** +1 file to extraction_patterns (currently 6 files, would be 7)

**Option 2: Multiple Files (More Detailed)**
- `validation_patterns/c_sharp_validator_scope.md` (~0.5 pages)
- `extraction_patterns/shared_control_lob_filtering.md` (~0.5 pages)
- `extraction_patterns/exact_text_extraction.md` (~0.3 pages)
- `validation_patterns/compound_validation_synthesis.md` (~0.5 pages)
- **Total Size:** ~2 pages across 4 files
- **Impact:** +4 files to lessons_learned

**Recommendation:** Use Option 1 (single concise file) to keep lessons learned focused and avoid clutter.

---

**Pattern Captured By:** Doug (Main Orchestrator)  
**Investigation Duration:** 4 hours (6 parallel clone investigations)  
**Confidence:** HIGH - All findings traced to source code  
**Status:** Ready for application to next LOB cycle
