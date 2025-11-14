# Lesson Learned: Complete Option Set - Remove Descriptive Text

**Date Identified:** 2025-11-14  
**Identified By:** Mr. Ethan  
**LOB Context:** WCP (Workers Compensation)  
**Issue Type:** Format Compliance - Complete Option Set

---

## Issue Description

During WCP final delivery review, Mr. Ethan identified that the Employer's Liability Complete Option Set included excessive descriptive text that violated the format standard.

**Incorrect Format (What We Did):**
```
- **"100 / 500 / 100"** (Value ID: 311) - $100,000 per employee for bodily injury, $500,000 per occurrence, $100,000 policy limit for bodily injury by disease
- **"500 / 500 / 500"** (Value ID: 313) - $500,000 per employee, $500,000 per occurrence, $500,000 policy limit (Default)
- **"500 / 1,000 / 500"** (Value ID: 314) - $500,000 per employee, $1,000,000 per occurrence, $500,000 policy limit
- **"1,000 / 1,000 / 1,000"** (Value ID: 316) - $1,000,000 per employee, $1,000,000 per occurrence, $1,000,000 policy limit
```

**Correct Format (What Standard Requires):**
```
- **"100 / 500 / 100"** (Value ID: 311)
- **"500 / 500 / 500"** (Value ID: 313) - (Default)
- **"500 / 1,000 / 500"** (Value ID: 314)
- **"1,000 / 1,000 / 1,000"** (Value ID: 316)
```

---

## Key Rules for Complete Option Set

1. **Option Display Text** - Bold quoted UI text (e.g., **"500 / 500 / 500"**)
2. **Value ID** - Database value in parentheses (Value ID: 313)
3. **Default Marker** - Only add " - (Default)" if option is default, nothing else
4. **NO Explanatory Text** - Do not add descriptions like "per employee", "per occurrence", "policy limit"

**Rationale:**
- Complete Option Set is exhaustive enumeration for dropdown/select controls
- UI text should match exactly what user sees in the dropdown
- Additional explanations belong in Field Specifications (if needed), NOT in Complete Option Set
- Keep it clean and scannable - value + ID + default marker only

---

## Specific Text to Remove

❌ **Remove these types of explanatory additions:**
- "per employee"
- "per occurrence" 
- "policy limit"
- "for bodily injury"
- "by disease"
- Dollar amount expansions ($100,000, $500,000, $1,000,000)

✅ **Keep only:**
- Bold quoted UI text as user sees it: **"500 / 500 / 500"**
- Value ID: (Value ID: 313)
- Default marker if applicable: - (Default)

---

## Root Cause

- **Over-Documentation:** Mason tried to provide helpful context for stakeholders
- **Standard Ambiguity:** LOB_PLC_doc_standard.md examples didn't explicitly prohibit explanatory text
- **First LOB Effect:** No gold standard example to reference for this specific dropdown type

---

## Impact

- **WCP LOB:** Section 1.12 Complete Option Set required correction
- **Validation Cycle:** Caught post-Quinn QG2 approval by Mr. Ethan (not caught in Pre-Gate or QG2)
- **Effort:** < 5 minutes to fix (single replacement)

---

## Prevention for Future LOBs

1. **Mason Briefing:** When briefing Mason for future LOBs, explicitly state:
   - "Complete Option Set: UI text + Value ID + Default marker ONLY"
   - "NO explanatory text (per employee, per occurrence, dollar amounts, etc.)"

2. **Pre-Gate Enhancement:** Update Doug Clone pre-gate validation to check Complete Option Set format
   - Flag descriptive text after Value ID (except " - (Default)")
   - Flag dollar amount expansions
   - Flag "per employee", "per occurrence", "policy limit" phrases

3. **Quinn Validation:** Add Complete Option Set format check to Quinn's validation
   - Verify ONLY: **"UI Text"** (Value ID: XXX) [- (Default)]
   - Flag any additional descriptive text

4. **Specialist Extraction:** Remind Connie (Configuration Specialist) to extract ONLY option display text and value IDs, no explanations

---

## Example: Other Dropdown Types

This rule applies to ALL Complete Option Set sections:

**State Dropdown (Hypothetical):**
❌ Incorrect: **"Indiana"** (Value ID: IN) - Hoosier state with workers compensation requirements  
✅ Correct: **"Indiana"** (Value ID: IN)

**Yes/No Dropdown:**
❌ Incorrect: **"Yes"** (Value ID: 1) - User confirms the option  
✅ Correct: **"Yes"** (Value ID: 1) - (Default)

**Coverage Type:**
❌ Incorrect: **"General Liability"** (Value ID: GL) - Covers bodily injury and property damage claims  
✅ Correct: **"General Liability"** (Value ID: GL)

---

## Application to Future LOBs

✅ **DO:**
- List ONLY bold quoted UI text
- Include Value ID in parentheses
- Mark default option with " - (Default)"
- Keep it clean and scannable

❌ **DON'T:**
- Add explanatory text about what the option means
- Expand abbreviations or dollar amounts
- Include descriptions like "per employee", "per occurrence", "policy limit"

---

## Reference

- **WCP Section:** 1.12 Complete Option Set (Employer's Liability)
- **Lines Fixed:** 28-31 in final requirements document
- **Related Standard:** LOB_PLC_doc_standard.md - Complete Option Set formatting

---

**Lesson Captured By:** Doug  
**Date:** 2025-11-14  
**Status:** Applied to WCP, ready for future LOBs
