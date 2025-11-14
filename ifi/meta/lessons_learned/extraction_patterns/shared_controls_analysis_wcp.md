# Lesson Learned: Shared Controls Require Full Analysis (WCP Discovery)

**Date Identified:** 2025-11-14  
**Identified By:** Doug (post-delivery review with Mr. Ethan)  
**LOB Context:** WCP (Workers Compensation)  
**Issue Type:** Extraction Scope / Completeness

---

## Issue Description

During WCP final delivery review, Mr. Ethan asked about SSN/Tax ID fields that might be "optional-looking required fields." Investigation revealed that the WCP extraction team focused on **LOB-specific controls** but did NOT fully analyze **shared/common Application page controls**, resulting in three required Tax ID fields being missed in the initial requirements document.

---

## What Was Missed

### Shared Control Not Analyzed
**Control:** `ctlInsured.ascx` (Policyholder section on Application page)  
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/QuoteEdit/ctlInsured.ascx`  
**Usage:** Common control used across ALL commercial LOBs (WCP, CGL, BOP, CPP, etc.)

### Fields Discovered Post-Delivery

**1. ddTaxIDType (Tax ID Type Dropdown)**
- Label: "Tax ID Type:" (no asterisk)
- Options: Blank, "FEIN", "SSN"
- Visibility: Business policyholders only

**2. txtSSNBusiness (SSN Field for Business)**
- Label: "SSN:" (no asterisk despite being **REQUIRED for WCP**)
- Progressive Disclosure: Revealed when Tax ID Type = "SSN"
- **Validation Status:** REQUIRED for WCP business policyholders

**3. txtFEIN (TIN Field for Business)**
- Label: "TIN:" (no asterisk despite being **REQUIRED for WCP**)
- Progressive Disclosure: Revealed when Tax ID Type = "FEIN"
- **Validation Status:** REQUIRED for WCP business policyholders

### Critical Business Rule Missed

**For WCP LOB:** Business policyholders MUST provide either SSN or FEIN. The fields have NO asterisks in UI labels but server-side validation makes them REQUIRED for WCP. This is a textbook example of "optional-looking required fields."

---

## Root Cause Analysis

### Why Shared Controls Were Skipped

**1. LOB-Specific Focus:**
- Utah's briefing directed analysis of WCP-specific controls
- Team prioritized: `ctl_WCP_Coverages.ascx`, `ctl_WCP_NamedIndividual.ascx`, `ctl_WCP_Workplace.ascx`
- Shared controls were assumed to be "common" and not WCP-specific requirements

**2. Naming Convention Confusion:**
- WCP-specific controls have "WCP" in filename (easy to identify)
- Shared controls DON'T have LOB names in filename (`ctlInsured.ascx`, `ctl_Producer.ascx`)
- Team interpreted "WCP requirements" as "controls with WCP in name"

**3. Application Page Partial Analysis:**
- Utah documented Application page USAGE (Named Individuals section) for endorsements
- Did NOT document full Application page STRUCTURE (Policyholder, Producer, Rating sections)
- Focused on endorsement-driven requirements, skipped baseline Policyholder requirements

**4. No "Shared Control Checklist":**
- Rita's Phase 1 briefing didn't include list of shared controls to analyze
- Utah had no guidance on which common controls apply to WCP
- No verification step to confirm shared controls analyzed

---

## Impact

### WCP Requirements Document

**Original Status:** 3 General Information Fields documented (Employer's Liability, Experience Modification, Exp Mod Eff Date)

**Post-Discovery:** 4 General Information Fields (added Policyholder Tax Identification with 3 fields: Tax ID Type, SSN Business, FEIN)

**Gap:** One complete field set with 7 subsections (Field Specifications, Complete Option Set, User Selections, Data Storage, Conditional Validation, UI Alert Messages, Source Code Details) missed initially.

### Validation Discovery

**Victor's Analysis Required:** Post-delivery, Victor analyzed `ctlInsured.ascx.vb` validation logic to confirm fields are REQUIRED for WCP. This analysis should have happened during Phase 1 extraction.

**Effort:** ~2 hours (Victor analysis, document update, lessons learned capture)

---

## Other Shared Controls NOT Fully Analyzed

**Application Page Common Controls:**
- ✅ `ctlInsured.ascx` (Policyholder) - NOW ANALYZED (post-discovery)
- ❓ `ctl_AddlPolicyholderList.ascx` (Additional Policyholders) - **May contain WCP-relevant fields**
- ❓ `ctl_Producer.ascx` (Producer information) - **May contain WCP-relevant fields**
- ❓ `ctl_App_Rate.ascx` (Rating information) - **May contain WCP-relevant fields**
- ❓ `ctl_Esignature.ascx` (E-signature) - **May contain WCP-relevant fields**

**Quote Page Common Controls:**
- ❓ Quote header controls (effective date, states, etc.)
- ❓ Navigation controls
- ❓ Rating controls

**Note:** These controls may contain fields with LOB-specific validation requirements that were missed.

---

## Prevention for Future LOBs

### 1. Create Shared Controls Checklist

**Rita Briefing Enhancement:** Provide list of shared/common controls that MUST be analyzed for EVERY LOB, regardless of LOB-specific naming:

**Application Page Shared Controls:**
- [ ] ctlInsured.ascx (Policyholder section)
- [ ] ctl_AddlPolicyholderList.ascx (Additional Policyholders)
- [ ] ctl_Producer.ascx (Producer information)
- [ ] ctl_App_Rate.ascx (Rating information)
- [ ] ctl_Esignature.ascx (E-signature)
- [ ] ctl_AppPolicyholder.ascx (wrapper control)
- [ ] ctl_AppSection_[LOB].ascx (LOB-specific wrapper - analyze to identify shared controls used)

**Quote Page Shared Controls:**
- [ ] Quote header controls (effective date, policy term, states)
- [ ] Navigation controls (Save, Save and Rate, Continue)
- [ ] Rating display controls

### 2. Distinguish "Common" vs "Not Applicable"

**Utah + Rita Protocol:**
- "Common control" ≠ "Not WCP-specific"
- Common controls may have **LOB-specific validation rules**
- Analyze ALL controls for LOB-specific behavior, even if control is shared

**Example:** ctlInsured.ascx is common across LOBs, BUT has WCP-specific validation for Tax ID fields (REQUIRED for WCP, OPTIONAL for other LOBs).

### 3. Victor Validation Verification

**Enhanced Validation Analysis:**
- For EVERY field in shared controls, check validation logic for LOB-specific binding
- Look for: `IF LOB = [LOB]` or `WHEN Quote.LobType = [LOB]` conditional logic
- Document: "Required for WCP" vs "Optional for WCP" vs "Not applicable to WCP"

### 4. Application Page Structure Analysis

**Utah + Iris Coordination:**
- **Utah:** Document full Application page STRUCTURE (not just endorsement-driven sections)
- **Iris:** Analyze Application page navigation and section requirements
- Map: Coverage page → Application page sections used
- Document: Which Application page sections are required/populated for WCP LOB

### 5. Quality Gate 1 Enhancement

**Rita Verification Checklist:**
- [ ] All LOB-specific controls analyzed
- [ ] All shared Application page controls analyzed
- [ ] All shared Quote page controls analyzed  
- [ ] Validation rules checked for LOB-specific binding in shared controls
- [ ] No assumptions about "common = not LOB-specific"

---

## Application to Future LOBs

### Before Starting Extraction (Rita Briefing)

**Provide Two Control Lists:**

1. **LOB-Specific Controls** (have LOB name in filename)
   - Example for WCP: ctl_WCP_Coverages.ascx, ctl_WCP_NamedIndividual.ascx
   
2. **Shared Controls to Analyze** (common across LOBs, may have LOB-specific behavior)
   - ctlInsured.ascx, ctl_Producer.ascx, ctl_App_Rate.ascx, etc.

**Explicit Instruction:** "Analyze BOTH lists. Shared controls may have [LOB]-specific validation rules."

### During Extraction

**Utah:** Analyze ALL controls (LOB-specific + shared)  
**Victor:** Check validation binding for LOB-specific logic in shared controls  
**Connie:** Check configuration for LOB-specific settings in shared controls

### Quality Gate 1 (Rita Verification)

**Shared Control Verification Questions:**
- Did Utah analyze ctlInsured.ascx Policyholder section?
- Did Victor check validation binding for LOB-specific requirements?
- Are there fields in shared controls that are REQUIRED for this LOB but OPTIONAL for others?

---

## WCP Status

**Updated:** Section 1.4 added to WCP final requirements document  
**Fields Documented:** 4 General Information Fields (was 3)  
**Shared Control Analyzed:** ctlInsured.ascx (Policyholder Tax ID fields)  
**Evidence Audit Trail:** Updated to reflect 4 fields instead of 3

**Remaining Gaps (Lower Priority):**
- Other shared controls (Additional Policyholders, Producer, Rating, E-signature) not fully analyzed
- May contain additional WCP-relevant fields
- Recommend analysis if future LOB cycles identify patterns in these controls

---

## Success Metrics for Future LOBs

**Before Delivery:**
- [ ] All shared Application page controls analyzed
- [ ] LOB-specific validation rules identified in shared controls
- [ ] No "common control" assumptions without verification

**Verification:**
- Ask: "Did we analyze ctlInsured.ascx for this LOB?"
- Ask: "Did we check for LOB-specific validation in shared controls?"
- Ask: "Are there required fields in shared controls without asterisks?"

---

**Lesson Captured By:** Doug  
**Date:** 2025-11-14  
**Status:** Applied to WCP (section 1.4 added), ready for future LOBs  
**Priority:** HIGH - Prevents incomplete requirements documentation
