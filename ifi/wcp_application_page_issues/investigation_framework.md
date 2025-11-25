# WCP Application Page Extraction Error Investigation Framework

## Executive Summary

This framework provides a structured approach to investigating 14 extraction errors across 6 categories. The analysis focuses on identifying **systemic extraction methodology failures** rather than individual mistakes, enabling pattern-based prevention protocols.

---

## 1. Root Cause Hypothesis Matrix

### Category 1: Incorrect Error Messages (3 instances)
**Priority: HIGH** - Indicates fundamental text extraction accuracy issues

#### Hypothesized Root Causes:
| Cause ID | Root Cause Hypothesis | Likelihood | Systemic Risk |
|----------|----------------------|------------|---------------|
| EM-1 | **Paraphrasing instead of exact extraction** - Clone summarized message text instead of extracting verbatim | HIGH | ⚠️ **CRITICAL** - Affects all text extraction |
| EM-2 | **Multiple message versions** - Code contains conditional message variations; clone extracted wrong context | MEDIUM | MODERATE - Requires context-aware extraction |
| EM-3 | **Server-side vs client-side confusion** - Clone captured code-behind message when JavaScript displays different text | MEDIUM | MODERATE - Requires UI/code-behind coordination |
| EM-4 | **Resource file disconnect** - Messages stored in external .resx files; clone looked at default placeholder | LOW | MODERATE - Requires resource file awareness |

#### Investigation Tasks:
- **Clone Task EM-A:** Compare extracted error messages to actual source code literals (search for exact quoted strings)
- **Clone Task EM-B:** Trace message display path (code-behind → .aspx → JavaScript → rendered HTML)
- **Clone Task EM-C:** Identify if messages come from resource files, database, or configuration

---

### Category 2: Missing Conditional Visibility/Requirement Rules (2 instances)
**Priority: CRITICAL** - Reveals dynamic behavior analysis gap

#### Hypothesized Root Causes:
| Cause ID | Root Cause Hypothesis | Likelihood | Systemic Risk |
|----------|----------------------|------------|---------------|
| CV-1 | **JavaScript event handler oversight** - Clone analyzed markup but didn't trace jQuery show/hide, enable/disable logic | HIGH | ⚠️ **CRITICAL** - Dynamic behavior invisible to static analysis |
| CV-2 | **Utah-Cody coordination gap** - Utah extracted UI structure; Cody extracted code-behind; neither captured client-side conditional logic | HIGH | ⚠️ **CRITICAL** - Specialist handoff issue |
| CV-3 | **Conditional logic in external files** - Show/hide logic in shared .js file or master page JavaScript | MEDIUM | HIGH - Requires cross-file tracing |
| CV-4 | **Implicit dependency assumptions** - Clone didn't document "if A is visible, then B becomes required" chains | MEDIUM | MODERATE - Requires synthesis |

#### Investigation Tasks:
- **Clone Task CV-A:** Map ALL JavaScript event handlers (onChange, onClick, onBlur) for each field in WCP Application page
- **Clone Task CV-B:** Trace show/hide function calls - identify what triggers visibility changes
- **Clone Task CV-C:** Review Utah and Cody extraction files - identify WHERE conditional logic should have been captured but wasn't
- **Clone Task CV-D:** Check if Iris (interaction specialist) was engaged for dynamic behavior analysis

---

### Category 3: Incorrect Required/Optional Status (3 instances)
**Priority: HIGH** - Directly impacts compliance accuracy

#### Hypothesized Root Causes:
| Cause ID | Root Cause Hypothesis | Likelihood | Systemic Risk |
|----------|----------------------|------------|---------------|
| RO-1 | **Markup vs validation mismatch** - ASCX has "required" attribute but server-side doesn't enforce; or vice versa | HIGH | HIGH - Trust markup vs trust validation logic |
| RO-2 | **Conditional requirement logic missed** - Field required only in certain contexts (e.g., "required if State = WA") | HIGH | ⚠️ **CRITICAL** - Overlaps with CV-1 |
| RO-3 | **Utah-Victor coordination gap** - Utah marked based on markup; Victor validated rules; inconsistency not resolved | MEDIUM | HIGH - Specialist handoff issue |
| RO-4 | **Client-side vs server-side requirement conflict** - JavaScript enforces requirement, but server-side doesn't (or vice versa) | MEDIUM | MODERATE - Requires tracing both layers |

#### Investigation Tasks:
- **Clone Task RO-A:** For each field, compare: ASCX required attribute, JavaScript validation, code-behind validation, Victor's extraction
- **Clone Task RO-B:** Identify fields with **conditional requirements** - extract ALL context-dependent rules
- **Clone Task RO-C:** Review Victor's validation extraction - check if he verified against Utah's UI extraction for consistency
- **Clone Task RO-D:** Check Rita's Quality Gate 1 verification - did she catch Utah-Victor inconsistencies?

---

### Category 4: Incomplete Dropdown Options (3 instances)
**Priority: MEDIUM** - Data completeness issue, not logic failure

#### Hypothesized Root Causes:
| Cause ID | Root Cause Hypothesis | Likelihood | Systemic Risk |
|----------|----------------------|------------|---------------|
| DO-1 | **Sampling instead of exhaustive listing** - Clone listed "e.g., Option1, Option2..." instead of ALL options | HIGH | MODERATE - Template discipline issue |
| DO-2 | **Dynamic data population** - Dropdown populated from database/config at runtime; clone couldn't see all values | HIGH | HIGH - Requires Dana coordination |
| DO-3 | **Conditional option availability** - Some options appear only in certain contexts (e.g., "Theft" only if Coverage = Comprehensive) | MEDIUM | MODERATE - Requires conditional tracing |
| DO-4 | **Hardcoded vs data-driven options mixed** - Some options in markup, others from database; clone only captured one source | MEDIUM | HIGH - Requires multi-source synthesis |

#### Investigation Tasks:
- **Clone Task DO-A:** For each dropdown, identify data source: hardcoded in ASCX, code-behind list, database query, config file
- **Clone Task DO-B:** If database-driven, have Dana query actual data to get complete option list
- **Clone Task DO-C:** Check if Utah used "e.g." language (sampling) instead of exhaustive listing in template
- **Clone Task DO-D:** Review if any dropdown options are conditionally added/removed based on other field values

---

### Category 5: Out-of-Scope Elements (2 instances)
**Priority: CRITICAL** - Indicates scope definition failure

#### Hypothesized Root Causes:
| Cause ID | Root Cause Hypothesis | Likelihood | Systemic Risk |
|----------|----------------------|------------|---------------|
| OS-1 | **Scope definition ambiguity** - "WCP Application Page" not clearly defined; clone analyzed entire file/module | HIGH | ⚠️ **CRITICAL** - Extraction boundaries unclear |
| OS-2 | **Multi-view page confusion** - Page has multiple modes (Application, Policy Summary, Endorsements); clone mixed them | HIGH | ⚠️ **CRITICAL** - View-specific extraction required |
| OS-3 | **Modal/popup inclusion error** - Clone followed code path into popup (e.g., CLUE Report modal) thinking it's part of Application page | MEDIUM | HIGH - Requires visibility context awareness |
| OS-4 | **Code-behind shared logic** - Code-behind file serves multiple pages; clone extracted all logic instead of Application-page-specific | MEDIUM | HIGH - Requires page-specific filtering |
| OS-5 | **Ingrid inventory ambiguity** - Ingrid's file inventory didn't clearly separate Application page files from related files | LOW | MODERATE - Inventory precision issue |

#### Investigation Tasks:
- **Clone Task OS-A:** Define EXACT scope of "WCP Application Page" - which URL, which view state, which visible sections
- **Clone Task OS-B:** Map page lifecycle - identify if Application page is one view in multi-view file (tabs, wizard steps)
- **Clone Task OS-C:** Review Ingrid's inventory - check if she clearly identified Application-page-specific files vs shared files
- **Clone Task OS-D:** For out-of-scope elements (CLUE Report, Recurring CC, Farm validation), trace WHERE in code they appear and why clone included them
- **Clone Task OS-E:** Check Rita's briefing to specialists - was scope clearly communicated?

---

### Category 6: Missing Compound Validation Rules (1 instance)
**Priority: HIGH** - Complex logic synthesis failure

#### Hypothesized Root Causes:
| Cause ID | Root Cause Hypothesis | Likelihood | Systemic Risk |
|----------|----------------------|------------|---------------|
| CR-1 | **Field-level focus, not cross-field** - Victor analyzed individual field validations; didn't synthesize compound "A OR B required" rules | HIGH | HIGH - Requires synthesis mindset |
| CR-2 | **Custom validation logic obscured** - OR logic in custom JavaScript validator, not standard ASP.NET validator | MEDIUM | MODERATE - Requires custom code tracing |
| CR-3 | **Victor-Cody coordination gap** - OR logic in code-behind; Victor didn't cross-check with Cody's extraction | MEDIUM | HIGH - Specialist handoff issue |
| CR-4 | **Template doesn't prompt for compound rules** - Extraction template asks for individual field rules, not cross-field dependencies | LOW | MODERATE - Template design issue |

#### Investigation Tasks:
- **Clone Task CR-A:** Search WCP Application page code for ALL cross-field validation logic (A AND B, A OR B, A REQUIRES B patterns)
- **Clone Task CR-B:** Review Victor's extraction template - does it have section for "Compound/Cross-Field Validations"?
- **Clone Task CR-C:** Check if Cody extracted compound logic in code-behind but Victor didn't capture it
- **Clone Task CR-D:** Review Rita's Quality Gate 1 - did she verify compound rule completeness?

---

## 2. Investigation Priority Ranking

### 🔴 CRITICAL Priority (Systemic Methodology Failures)
**These reveal fundamental extraction process gaps - highest prevention value**

1. **OS-1: Scope Definition Ambiguity** - If specialists don't know boundaries, all extractions at risk
2. **CV-1: JavaScript Event Handler Oversight** - Dynamic behavior invisible to static analysis
3. **CV-2 / RO-3 / CR-3: Specialist Coordination Gaps** - Handoff issues between Utah-Cody-Victor-Iris
4. **EM-1: Paraphrasing vs Exact Extraction** - Fundamental accuracy discipline issue

**Why Critical:** These affect ALL future LOBs and all extraction categories. Fix these first.

---

### 🟠 HIGH Priority (Accuracy & Completeness Issues)
**These cause direct inaccuracies but don't indicate process breakdown**

5. **RO-1: Markup vs Validation Mismatch** - Need clear "source of truth" protocol
6. **DO-2: Dynamic Data Population** - Need Dana coordination protocol for data-driven elements
7. **OS-4: Code-Behind Shared Logic** - Need page-specific filtering protocol
8. **CR-1: Field-Level Focus, Not Cross-Field** - Need synthesis training for Victor

**Why High:** These cause user-visible inaccuracies but can be fixed with targeted protocols.

---

### 🟡 MEDIUM Priority (Edge Cases & Template Issues)
**These are correctable with template/process refinements**

9. **DO-1: Sampling Instead of Exhaustive Listing** - Template discipline
10. **EM-3: Server-Side vs Client-Side Confusion** - Tracing protocol
11. **RO-4: Client-Side vs Server-Side Requirement Conflict** - Dual-layer verification
12. **CV-3: Conditional Logic in External Files** - Cross-file tracing protocol

**Why Medium:** Fixable with clearer templates and checklists; less systemic risk.

---

## 3. Clone Investigation Assignments - Phase A: Evidence Collection

### Clone 1: Error Message Forensics
- **Tasks:** EM-A, EM-B, EM-C
- **Deliverable:** Report comparing extracted vs actual error messages with source code line numbers
- **Duration:** 30 minutes

### Clone 2: Conditional Logic Mapper
- **Tasks:** CV-A, CV-B, CV-C
- **Deliverable:** Complete map of JavaScript event handlers and show/hide logic for WCP Application page
- **Duration:** 45 minutes

### Clone 3: Required/Optional Auditor
- **Tasks:** RO-A, RO-B, RO-C
- **Deliverable:** Consistency matrix (ASCX vs JS vs code-behind vs Victor's extraction) for all fields
- **Duration:** 45 minutes

### Clone 4: Dropdown Completeness Verifier
- **Tasks:** DO-A, DO-B (coordinate with Dana), DO-C
- **Deliverable:** Complete dropdown option lists with data sources identified
- **Duration:** 30 minutes

### Clone 5: Scope Boundary Investigator
- **Tasks:** OS-A, OS-B, OS-C, OS-D
- **Deliverable:** Precise scope definition + root cause analysis for out-of-scope inclusions
- **Duration:** 45 minutes

### Clone 6: Compound Validation Hunter
- **Tasks:** CR-A, CR-B, CR-C
- **Deliverable:** Complete list of cross-field validation rules + template gap analysis
- **Duration:** 30 minutes

---

## 4. Prevention Protocol Recommendations

### Protocol 1: Scope Definition & Verification (Addresses OS-1, OS-2, OS-5)
**Implementation:**
1. **Rita's Pre-Extraction Brief Must Include:**
   - Exact URL/view state being extracted
   - Screenshot of visible page elements (what's IN scope)
   - List of related pages/modals that are OUT of scope
   - Clear file boundary (if code-behind serves multiple pages)

2. **Ingrid's Inventory Task Modified:**
   - Tag files as "Page-Specific" vs "Shared Logic"
   - Identify multi-view files and document which sections belong to target page

3. **Quality Gate 1 Addition (Rita):**
   - Verify no out-of-scope elements in any specialist extraction
   - Cross-check extracted elements against scope definition screenshot

**Prevents:** Out-of-scope element inclusion, scope ambiguity

---

### Protocol 2: Dynamic Behavior Analysis (Addresses CV-1, CV-2, CV-3)
**Implementation:**
1. **Utah's Template Modified:**
   - Add section: "Conditional Visibility Rules" - MANDATORY for every field
   - Add section: "JavaScript Event Handlers" - list onChange, onClick for every field

2. **Iris Engagement Trigger:**
   - Rita MUST engage Iris for any page with JavaScript event handlers
   - Iris's task: Map all show/hide, enable/disable, conditional requirement logic

3. **Quality Gate 1 Addition (Rita):**
   - Verify conditional visibility documented for all fields with event handlers
   - Cross-check Utah (UI structure) + Iris (dynamic behavior) for completeness

**Prevents:** Missing conditional logic, dynamic behavior invisibility

---

### Protocol 3: Specialist Coordination & Consistency (Addresses RO-3, CR-3, CV-2)
**Implementation:**
1. **Cross-Specialist Verification Matrix (Rita Enforces):**
   - Utah extracts required/optional status → Victor MUST verify against validation code
   - Victor extracts validation rules → Cody MUST verify against code-behind logic
   - Cody extracts compound logic → Victor MUST synthesize into cross-field rules

2. **UNVERIFIED Tag for Inconsistencies:**
   - If Utah says "required" but Victor finds no validation → Flag as UNVERIFIED
   - If Victor finds compound rule but Utah doesn't show it → Flag as UNVERIFIED

3. **Rita's Quality Gate 1 Checklist:**
   - [ ] All fields have consistent required/optional status across Utah and Victor
   - [ ] All compound validation rules synthesized from Victor + Cody
   - [ ] All conditional logic verified across Utah + Iris + Cody

**Prevents:** Specialist handoff gaps, inconsistent extraction

---

### Protocol 4: Text Extraction Accuracy (Addresses EM-1, EM-2, EM-4)
**Implementation:**
1. **Exact Text Extraction Rule (ALL Specialists):**
   - Error messages: Extract verbatim in quotes "Exact text here"
   - Never paraphrase, never summarize
   - If message varies by context, extract ALL variations with conditions

2. **Resource File Protocol:**
   - If error message references resource file (e.g., `Resources.GetString("ErrorKey")`), clone must:
     - Look up resource file
     - Extract actual text from resource
     - Note resource key in extraction

3. **Quality Gate 1 Addition (Rita):**
   - Spot-check 20% of error messages for exact match with source code

**Prevents:** Paraphrased messages, resource file disconnect

---

### Protocol 5: Data-Driven Element Completeness (Addresses DO-2, DO-4)
**Implementation:**
1. **Dana Coordination Trigger:**
   - If dropdown/list populated from database → Rita MUST engage Dana
   - Dana's task: Query database for ALL possible values
   - Dana provides complete option list to Utah

2. **Utah's Template Modified:**
   - Dropdown options: NEVER use "e.g." or sampling
   - Format: "ALL options: [Option1, Option2, ..., OptionN] (source: [hardcoded/database/config])"
   - If source is database: Note "See Dana's extraction for complete list"

3. **Quality Gate 1 Addition (Rita):**
   - Verify all dropdowns have complete option lists or explicit Dana reference

**Prevents:** Incomplete dropdown options, sampling errors

---

### Protocol 6: Compound Validation Synthesis (Addresses CR-1, CR-4)
**Implementation:**
1. **Victor's Template Modified:**
   - Add section: "Cross-Field / Compound Validation Rules" (MANDATORY)
   - Examples: "A OR B required", "A REQUIRES B", "A AND B must both be X"

2. **Victor-Cody Synthesis Loop:**
   - After Victor extracts field-level rules, he reads Cody's code-behind extraction
   - Victor synthesizes any compound logic from Cody's findings
   - Victor documents compound rules in dedicated section

3. **Quality Gate 1 Addition (Rita):**
   - Verify compound validation section exists and is populated (or explicitly marked "None found")

**Prevents:** Missing compound validation rules

---

## 5. Success Metrics

### Immediate (Next LOB Cycle)
- ✅ Zero out-of-scope elements
- ✅ Zero paraphrased error messages
- ✅ Zero Utah-Victor inconsistencies on required/optional status

### Medium-Term (2-3 LOB Cycles)
- ✅ 90% reduction in missing conditional visibility rules
- ✅ 100% dropdown option completeness (verified with Dana)
- ✅ All compound validation rules captured

### Long-Term (All Future LOBs)
- ✅ Quality Gate 1 pass rate > 95% (first attempt)
- ✅ User-identified inaccuracies < 3 per LOB cycle
- ✅ Extraction methodology continuously improving via lessons learned

---

## Investigation Execution Plan

### Recommended Sequence:

**Step 1:** Doug creates clone assignments for Phase A (Clones 1-6)  
**Step 2:** Clones execute evidence collection in parallel (2-3 hours total)  
**Step 3:** Doug reviews Phase A deliverables, identifies patterns  
**Step 4:** Doug creates Clone 7 (Pattern Analyzer) to synthesize findings  
**Step 5:** Doug meets with Rita to review root cause analysis  
**Step 6:** Doug and Rita implement Phase 1 prevention protocols IMMEDIATELY  
**Step 7:** Doug documents findings in `//ifi/meta/lessons_learned/wcp_application_page_error_analysis.md`  
**Step 8:** Doug updates project metadata with protocol changes
