# Policy Level Coverages Content Standard

**Standard For**: Policy Level Coverages Requirements Documentation (All LOBs)  
**Version**: 1.0  
**Created**: 2025-11-25  
**Used By**: Ingrid (Inventory), Rita (Extraction Coordination), Mason (Consolidator)  
**References**: LOB_doc_standard_v2.md (universal formatting), LOB_PLC_doc_standard.md (original v1.0)

---

## Document Purpose

This standard defines CONTENT REQUIREMENTS specific to **Policy Level Coverages** documentation. For universal formatting/structure rules, see `LOB_doc_standard_v2.md`.

**Policy Level Coverages Focus:** Coverage options, limits, deductibles, endorsements, policy-level settings that affect rating and coverage scope.

---

## Scope Identification

### File Pattern Recognition:

**Policy Level Coverages Indicators:**
- ✅ **File Pattern:** `vr3_[LOB].ascx` (e.g., vr3_WCP.ascx, vr3_CAP.ascx, vr3_BOP.ascx)
- ✅ **Page Name:** "Policy Level Coverages", "Coverages", "Coverage Page"
- ✅ **Control Pattern:** `ctl_[LOB]_Coverages.ascx` (main coverage control)

**NOT Policy Level Coverages (Application Page):**
- ❌ **File Pattern:** `VR3[LOB]App.aspx` (e.g., VR3WCPApp.aspx)
- ❌ **Page Name:** "Application Page", "Application", "App"
- ❌ **Control Pattern:** `ctl_AppSection_[LOB].ascx`

### Scope Verification Questions:

Before extraction begins, verify:

1. ❓ **File Check:** Is `vr3_[LOB].ascx` in inventory? (YES = Policy Level Coverages)
2. ❓ **Not Application:** Is inventory focused on VR3[LOB]App.aspx? (YES = WRONG SCOPE - Application Page)

**If scope unclear:** Check with user before proceeding with extraction.

---

## Expected Section Structure

**Policy Level Coverages documents typically have these major sections:**

### Section 1.0: GENERAL INFORMATION FIELDS

**Expected Content:**
- 3-5 policy-level fields (NOT extensive data collection like Application Page)
- Examples: Experience Modification, Employer's Liability Limits, ARAP Election, Premium Installment, State-Specific Options

**NOT Policyholder/Billing/Prior Carrier** - Those are Application Page sections

**Typical Field Pattern:**
```markdown
### 1.1 [Field Name]

#### 1.11 Field Specifications
[Field details - usually dropdown or text input]

#### 1.12 Complete Option Set
[For dropdowns - enumerate all options]

#### 1.13 User Selections/User Interactions
[User workflow with this field]

#### 1.14 UI Alert Messages
[Validation alerts if any]

#### 1.15 Source Code Details
[Evidence trail]
```

**Total Fields Expected:** 3-5 fields (significantly fewer than Application Page 80-120 fields)

---

### Section 2.0: ENDORSEMENT COVERAGES

**Expected Content:**
- 10-20 policy-level endorsement checkboxes
- Each endorsement is user-selectable (optional)
- Most endorsements trigger progressive disclosure (checkbox → progressive field appears)
- Many endorsements have Application Page Requirements (downstream data entry)

**Typical Endorsement Pattern:**
```markdown
### 2.X [Endorsement Name]

#### 2.X1 Field Specifications
[Checkbox field with progressive disclosure details]

#### 2.X2 Application Page Requirements (CRITICAL for endorsements with downstream impacts)
[What happens on Application page when endorsement selected]

#### 2.X3 Conditional Visibility (if state-specific)
[State availability restrictions]

#### 2.X4 User Selections/User Interactions
[Selection workflow, progressive disclosure, deselection confirmation]

#### 2.X5 Data Storage
[Where selection stored]

#### 2.X6 UI Alert Messages
[Deselection confirmation dialog - common pattern]

#### 2.X7 Source Code Details
[Evidence trail]
```

**Common Endorsement Patterns:**

1. **Simple Checkbox** (no progressive disclosure)
   - User checks/unchecks
   - Deselection confirmation dialog: **"Are you sure you want to delete this coverage?"**
   - No additional fields on Coverage Page
   - May have Application Page Requirements (data entry downstream)

2. **Checkbox with Progressive Disclosure** (field appears when checked)
   - User checks endorsement → Progressive field appears (e.g., "Number of Waivers" textbox)
   - User enters value in progressive field
   - Deselection confirmation when unchecking
   - May have Application Page Requirements

3. **State-Specific Endorsement**
   - Visible only for certain states (IN, IL, KY, etc.)
   - Conditional visibility documented in 2.X3
   - State abbreviations in business label

---

### Section 2.X2: Application Page Requirements (CRITICAL)

**MANDATORY for endorsements with downstream impacts.**

**When to Include:**
- ✅ When endorsement selection triggers Application page data entry section
- ✅ When endorsement requires user to add individual records (Named Individuals, Additional Interests, etc.)
- ✅ When endorsement has validation requirements on Application page
- ❌ When endorsement is self-contained on Coverage Page (no Application page impact)

**Pattern:**

```markdown
#### 2.X2 Application Page Requirements

When the [Endorsement Name] endorsement has been selected on the Policy Level Coverages page, the Application page displays the "[Section Name]" section for data entry.

Users must add individual records equal to the number specified on the coverage page (if quantity field exists), each containing:

**Required Fields:**
- **[Field Name]** (Required) - [Description]
- **[Field Name]** (Required) - [Dropdown with options: Option 1, Option 2, Option 3]
- **[Field Name]** (Optional) - [Description]

**Validation Requirements:**
- If [field] is blank, validation error displays: **"[Exact error text]"**
- If [condition], validation error displays: **"[Exact error text]"**

**Additional Requirements:**
[Any other application page-specific validation, business rules, or data entry requirements]

**Example Values:** [If applicable - demonstrate what users enter]

**Storage:** Individual records stored in [Quote.Collection or property]
```

**Example:**

```markdown
#### 2.32 Application Page Requirements

When the Inclusion of Sole Proprietors endorsement has been selected on the Policy Level Coverages page, the Application page displays the "Named Individual" section for Inclusion of Sole Proprietors data entry.

Users must add individual Named Individual records equal to the number specified in the "Number to be Added" field on the coverage page, each containing:

**Required Fields:**
- **Type** (Required) - Dropdown selecting **"Inclusion of Sole Proprietors"** (pre-selected when adding from this endorsement)
- **First Name** (Required) - Textbox (50 character limit)
- **Last Name** (Required) - Textbox (50 character limit)
- **Birth Date** (Required) - Textbox (MM/DD/YYYY format)
- **SSN** (Optional) - Textbox (XXX-XX-XXXX format with validation)

**Validation Requirements:**
- If Type is blank, validation error displays: **"Missing Type"**
- If First Name is blank, validation error displays: **"Missing First Name"**
- If Last Name is blank, validation error displays: **"Missing Last Name"**
- If Birth Date is blank, validation error displays: **"Missing Birth Date"**
- If SSN format is invalid, validation error displays: **"Invalid SSN format"**

**Storage:** Individual records stored in Quote.NamedIndividuals collection with Type = "Inclusion of Sole Proprietors"
```

**Why Critical:**
- Explains downstream data entry requirements
- Documents validation messages on Application page
- Provides clear user workflow across modules
- Essential for complete coverage implementation understanding

---

## Button Documentation Pattern

**Context:** Buttons (LinkButtons, Buttons, Submit Buttons) require documentation for visibility conditions and click behavior.

### Standard Button Documentation Template:

**Use this template for ALL buttons:**

```markdown
---

**[Button Name] Button:**

- **Button Type:** [LinkButton/Button/Submit Button/Image Button]
- **Button Label:** **"[Exact button text]"**
- **Position:** [Section name], [Page name]
- **Visibility Status:** [See Visibility Options below]
- **Button Action:** [What happens when clicked - brief description of fact and not assumption, summary or any other inferences]

**Click Behavior:**

**Business Rule:**
- **Action:** [What happens when button clicked]
- **Success Condition:** [What happens if action succeeds]
- **Failure Condition:** [What happens if action fails - error message/alert]
- **Validation:** [Any validation performed before/during action]

**Source Evidence:** [File path] Lines [range] ([click handler method name])

---

**[Next Button Name] Button:**

[Repeat pattern]
```

### Button Visibility Status Options:

**1. Always Visible** - Button always displays regardless of context or data
```markdown
- **Visibility Status:** Always Visible
```
**Examples:** Save button, Add New button, Clear button

**2. Always Hidden** - Button never displays (not applicable to this LOB/page)
```markdown
- **Visibility Status:** Always Hidden - [Reason why not applicable]
```
**Examples:** 
- **"View CLUE Report"** for Commercial Lines (WCP, CAP, BOP, CGL) - CLUE Reports only available for Personal Lines
- LOB-specific buttons on wrong LOB page

**3. Conditional Visible - Page Context**
```markdown
- **Visibility Status:** Conditional Visible - Visible on [Page A], Hidden on [Page B]
```
**Examples:**
- Visible on Application Page, Hidden on Coverage Page
- Visible on Edit mode, Hidden on Read-Only mode

**4. Conditional Visible - Data Dependent**
```markdown
- **Visibility Status:** Conditional Visible - If [data condition], button displays; otherwise hidden
```
**Examples:**
- If loss history records exist, button displays; otherwise hidden
- If workplace count > 0, button displays; otherwise hidden

**5. Conditional Visible - Progressive Disclosure**
```markdown
- **Visibility Status:** Conditional Visible - If [parent field/section] is [condition], button displays
```
**Examples:**
- If EFT section is visible, EFT Terms Agreement button displays
- If endorsement is selected, endorsement detail button displays

**6. Conditional Enabled/Disabled (Visibility Separate)**
```markdown
- **Visibility Status:** Always Visible
- **Enabled Status:** Conditional - If [condition], button is enabled; otherwise disabled (grayed out)
```
**Examples:**
- Button always visible but enabled only when loss data exists
- Button always visible but disabled until required fields completed

**7. Conditional Visible - LOB-Specific**
```markdown
- **Visibility Status:** Conditional Visible - Visible for [LOB types], Hidden for [other LOB types]
```
**Examples:**
- View CLUE Report: Visible for Personal Lines (HOM, PPA), Hidden for Commercial Lines (WCP, CAP, BOP, CGL)
- LOB-specific report buttons

### Button Click Behavior Documentation:

**Document what happens when button is clicked:**

**Success Path:**
- What action is performed
- What data is saved/loaded/displayed
- What page/section user navigates to (if navigation button)

**Failure Path:**
- What validation is performed
- What error messages display if validation fails
- What alerts display if action fails

**Example:**

```markdown
**Click Behavior:**

**Business Rule:**
- **Action:** Attempts to retrieve CLUE report PDF from third-party reporting service for current quote
- **Success Condition:** If CLUE report data exists → PDF file downloads with filename "CLUE_{PolicyNumber}.pdf"
- **Failure Condition:** If no loss records found → Alert displays: **"No Loss Records Found."**
- **Validation:** None (report retrieval attempt always executes)

**Source Evidence:** ctlAccidentHistoryList.ascx.vb Lines 190-199 (lnkClueReport_Click event handler)
```

### When to Document Buttons:

✅ **Document when:**
- Button performs important action (Save, Add, Remove, Calculate, Generate Report)
- Button has conditional visibility
- Button triggers validation
- Button navigates to different page/section
- Button displays confirmation dialogs

❌ **May skip when:**
- Button is standard UI chrome (Close, Cancel in simple contexts)
- Button behavior is obvious and has no business logic

---


### Section 3.0: INTEGRATED COMPONENTS

**Expected Content:**
- Shared dropdowns used across multiple endorsements
- Common components referenced by many endorsements

**Purpose:** Document once, reference from endorsement sections

**Typical Component Pattern:**
```markdown
### 3.1 [Component Name]

#### 3.11 Field Specifications
[Standard field documentation]

#### 3.12 Complete Option Set
[All options - critical since used by multiple endorsements]

#### 3.13 Usage Context

**Used By Endorsements:**
- [Endorsement 1] (Section 2.X)
- [Endorsement 2] (Section 2.Y)
- [Endorsement 3] (Section 2.Z)

**Business Purpose:** [What this component does across endorsements]

#### 3.14 Source Code Details
[Evidence trail]
```

**Example:**

```markdown
### 3.1 Named Individual Type Dropdown

#### 3.11 Field Specifications

- **Field Type:** Dropdown
- **Business Label:** **"Type:"**
- **Position:** Named Individual data entry section, Application Page
- **Required Status:** Required for each Named Individual record

#### 3.12 Complete Option Set

**Available Options (6 total user-accessible options for WCP):**
- **"Inclusion of Sole Proprietors"** (Value: 1)
- **"Waiver of Subrogation"** (Value: 2)
- **"Exclusion of Amish Workers"** (Value: 3)
- **"Exclusion of Sole Proprietors (IN/KY)"** (Value: 4)
- **"Exclusion of Sole Proprietors (IL)"** (Value: 5)
- **"Rejection of Coverage Endorsement"** (Value: 6)

#### 3.13 Usage Context

**Used By Endorsements:**
- Inclusion of Sole Proprietors (Section 2.1)
- Waiver of Subrogation (Section 2.2)
- Exclusion of Amish Workers (Section 2.3)
- Exclusion of Sole Proprietors (Section 2.4, 2.5)
- Rejection of Coverage Endorsement (Section 2.6)

**Business Purpose:** Identifies the type of Named Individual record being added, linking Application page data entry to Coverage page endorsement selection.

#### 3.14 Source Code Details

**Primary Location:** ctl_WCP_NamedIndividual.ascx Lines 22-35 (dropdown definition)

**Secondary Location:** ctl_WCP_NamedIndividual.ascx.vb Lines 89-105 (option loading method)

**External Dependencies:** DiamondStaticData.xml Lines 8900-8950 (NamedIndividualType options for WCP)
```

---

### Section 4.0: EVIDENCE AUDIT TRAIL (MANDATORY)

**Same pattern as Application Page:**

```markdown
## 4.0 EVIDENCE AUDIT TRAIL

### 4.1 Analysis Methodology

This requirements specification was created through systematic reverse engineering of the VelociRater [LOB] Policy Level Coverages implementation. Every documented behavior, field specification, validation rule, and user interaction is verified against source code with file and line references provided.

### 4.2 Cross-System Integration Verification Summary

**Verified Integrations:**
- Application Module integration (downstream endorsement data entry requirements documented in section 2.0)
- [Other verified integrations if applicable]

**Not Independently Verified:**
- External rating engine API specifications (noted where integration points identified)
- [Other out-of-scope integrations]

### 4.3 Source Evidence Locations

**Primary Source Code Files:**
- vr3_[LOB].ascx / vr3_[LOB].ascx.vb (main coverage page)
- ctl_[LOB]_Coverages.ascx / ctl_[LOB]_Coverages.ascx.vb (coverage control)
- ctl_[LOB]_NamedIndividual.ascx / ctl_[LOB]_NamedIndividual.ascx.vb (application module for endorsements)
- [Other key files]

**Configuration Files:**
- DiamondStaticData.xml (option configuration)
- [Other config files]

### 4.4 Analysis Completeness Status

**Verification Level:** 100% source code verified for documented functionality

**Scope Limitations:** Analysis limited to VelociRater UI behavior, data storage, and field validation. External system integrations noted where identifiable in source code but not independently verified.

**Quality Assurance:** All documented behaviors verified in source code. No assumptions or speculative content included.
```

---

## Coverage-Specific Patterns

### Endorsement Checkbox Pattern

**Most common pattern for Policy Level Coverages endorsements:**

**Selection Flow:**
1. User checks endorsement checkbox
2. Progressive field appears (if applicable) - e.g., "Number to be Added" textbox
3. User enters value in progressive field (if required)
4. System stores endorsement selection
5. If endorsement has Application Page Requirements, Application page section appears

**Deselection Flow:**
1. User unchecks endorsement checkbox
2. Confirmation dialog displays: **"Are you sure you want to delete this coverage?"**
3. User clicks **"OK"** → Endorsement removed, progressive field hidden, Application page section removed
4. User clicks **"Cancel"** → Checkbox remains checked, no change

**Deselection Confirmation Dialog - UNIVERSAL PATTERN:**
- ✅ 90%+ of endorsements have this confirmation
- ✅ Alert text almost always: **"Are you sure you want to delete this coverage?"**
- ✅ Buttons: **"OK"**, **"Cancel"**
- ✅ Document in UI Alert Messages subsection

**Example:**

```markdown
#### 2.X6 UI Alert Messages

**Alert 1: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, appears when user unchecks endorsement checkbox
- **Trigger:** User attempts to uncheck the [Endorsement Name] endorsement checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**
- **Button Options:** **"OK"** (confirms deletion), **"Cancel"** (cancels unchecking action)
```

---

### Progressive Disclosure on Coverage Page

**Common Progressive Disclosure Patterns:**

1. **Endorsement Checkbox → Textbox**
   - Checkbox triggers textbox appearance
   - Textbox typically for quantity: "Number of Waivers", "Number to be Added", "Number of Locations"
   - Textbox becomes required when visible

2. **Endorsement Checkbox → Dropdown**
   - Checkbox triggers dropdown appearance
   - Dropdown for selection: Coverage Type, Limit Amount, Option selection
   - Dropdown becomes required when visible

3. **Endorsement Checkbox → Multiple Fields**
   - Checkbox triggers section with 2-3 fields
   - All fields become visible and may be required
   - Example: Endorsement checkbox → Limit dropdown + Deductible dropdown

**Documentation Pattern:**

Within Field Specifications, document progressive field:

```markdown
- **Progressive Field:** **"Number to be Added"** textbox appears when endorsement checkbox is checked, becomes required field for specifying quantity of Named Individuals to add on Application page
```

---

### State-Specific Endorsement Pattern

**Many endorsements are state-specific** (visible only for certain states).

**Documentation Pattern:**

```markdown
#### 2.X3 Conditional Visibility

**Visible When:** Quote includes Indiana (IN) or Illinois (IL) state coverage
**Hidden When:** Quote does not include IN or IL states
**State Dependency:** Endorsement availability restricted to IN and IL only per state regulatory requirements
**Display Logic:** System checks quote state list on page load; checkbox displays only if IN or IL present in state list
```

**Business Label Pattern for State-Specific:**

```markdown
- **Business Label:** **"Exclusion of Sole Proprietors (IN/KY)"** - State abbreviations in label indicate state-specific availability
```

---

## Coverage Page vs Application Page Comparison

| Aspect | Policy Level Coverages | Application Page |
|--------|----------------------|------------------|
| **File Pattern** | vr3_[LOB].ascx | VR3[LOB]App.aspx |
| **Focus** | Coverage selection, limits, endorsements | Data collection, policyholder info, billing |
| **Shared Controls** | Rare/minimal | **EXPECTED/REQUIRED** (7 mandatory) |
| **Primary Sections** | General Info (3-5 fields), Endorsements (10-20) | Policyholder, Billing, Prior Carrier, Locations, Producer, E-signature |
| **Field Count** | 20-40 fields typical | 80-120+ fields typical |
| **Validation Patterns** | Coverage selection, limit validation, endorsement conflicts | Required fields, format validation, EFT validation |
| **Progressive Disclosure** | Moderate (endorsement checkboxes → fields) | Extensive (Personal/Commercial, EFT, Bill To, etc.) |
| **Repeater Collections** | Rare (maybe Named Individuals for endorsements) | Common (Locations, Loss History, Additional PH) |
| **Deselection Confirmations** | Very common (most endorsements) | Rare (mainly for repeater item deletion) |
| **Application Page Requirements** | Common (many endorsements trigger downstream data entry) | N/A (no downstream pages) |

---

## Data Storage Patterns

**Policy Level Coverages typically stores to these Quote object areas:**

### Expected Storage Paths:

- `Quote.Coverages` collection (coverage selections, limits, deductibles)
- `Quote.Endorsements` collection (endorsement checkbox selections)
- `Quote.[LOB]Options` properties (experience mod, ARAP, state-specific settings)
- `govStateQuote.Has[Endorsement]` properties (state-specific endorsement flags)
- `[State]Quote.[Property]` (state-specific quote properties)

**Application Page stores to different areas:**
- `Quote.PolicyHolder` properties
- `Quote.Locations` collection
- `Quote.BillingInfo` properties
- `Quote.ProducerInfo` properties

---

## Inventory Verification Gates

**Used By:** Doug (Phase 0 preparation), Rita (Pre-extraction verification)

### Pre-Extraction Verification Checklist:

**BEFORE Phase 1 Extraction begins, verify:**

#### Gate 1: Scope Confirmation
❓ **Question:** Is `vr3_[LOB].ascx` in inventory?
- ✅ YES = Policy Level Coverages (correct scope)
- ❌ NO = Check if `VR3[LOB]App.aspx` present (Application Page - wrong scope)

#### Gate 2: LOB-Specific Focus
❓ **Question:** Does inventory focus on LOB-specific coverage files (not extensive shared controls)?
- ✅ YES = Correct scope (Coverage Page has minimal shared controls)
- ❌ NO = If extensive shared controls (Billing, Policyholder, Prior Carrier), likely Application Page scope

#### Gate 3: Expected File Count
❓ **Question:** Does inventory have 20-40 files (not 80-120 like Application Page)?
- ✅ YES = Correct scope for Coverage Page
- ❌ NO = If 80+ files with many shared controls, likely Application Page

#### Gate 4: Endorsement Focus
❓ **Question:** Does inventory include endorsement-related controls (NamedIndividual, AdditionalInterest, etc.)?
- ✅ YES = Correct scope (Coverage Page endorsements trigger Application page requirements)
- ❌ NO = Verify completeness if LOB has endorsements

---

## Expected Document Structure

**Policy Level Coverages documents typically follow this structure:**

```markdown
# [LOB] Policy Level Coverages - Complete Requirements Specification

**Analysis Scope Limitation**
[Standard scope disclaimer]

---

## 1.0 GENERAL INFORMATION FIELDS

### 1.1 [Field Name - e.g., Experience Modification]
[Dropdown or textbox for policy-level setting]

### 1.2 [Field Name - e.g., Employer's Liability Limits]
[Dropdown for limit selection]

### 1.3 [Field Name - e.g., ARAP Election]
[Checkbox or dropdown for option]

[Continue for 3-5 general info fields]

---

## 2.0 ENDORSEMENT COVERAGES

### 2.1 [Endorsement Name - e.g., Inclusion of Sole Proprietors]
[Checkbox with progressive disclosure, Application Page Requirements, deselection confirmation]

### 2.2 [Endorsement Name - e.g., Waiver of Subrogation]
[Checkbox with progressive disclosure, Application Page Requirements, deselection confirmation]

### 2.3 [Endorsement Name - e.g., Additional Insured]
[Checkbox, Application Page Requirements]

[Continue for 10-20 endorsements]

---

## 3.0 INTEGRATED COMPONENTS

### 3.1 [Component Name - e.g., Named Individual Type Dropdown]
[Shared dropdown used across multiple endorsements]

### 3.2 [Component Name - e.g., State Selection]
[Shared component used across sections]

[Continue for shared components]

---

## 4.0 EVIDENCE AUDIT TRAIL

### 4.1 Analysis Methodology
### 4.2 Cross-System Integration Verification Summary
### 4.3 Source Evidence Locations
### 4.4 Analysis Completeness Status
```

---

## Section-Specific Guidance

### 1.0 General Information Fields

**Expected Content:**
- 3-5 policy-level fields (NOT extensive data collection)
- Typically dropdowns for limit selection, option selection
- Text inputs for values like Experience Modification
- Checkboxes for yes/no options

**Examples:**
- Experience Modification (textbox for decimal value)
- Employer's Liability Limits (dropdown with limit options: $100k/$500k/$1M, $100k/$100k/$500k, etc.)
- ARAP Election (checkbox or dropdown for yes/no)
- Premium Installment (dropdown for installment options)
- State-Specific Options (varies by LOB)

**NOT in General Information:**
- ❌ Policyholder name/address (that's Application Page)
- ❌ Billing information (that's Application Page)
- ❌ Prior carrier (that's Application Page)
- ❌ Loss history (that's Application Page)

---

### 2.0 Endorsement Coverages

**Expected Content:**
- 10-20 policy-level endorsement checkboxes
- Each endorsement = separate numbered item (2.1, 2.2, 2.3, etc.)
- Most endorsements have deselection confirmation
- Many endorsements have Application Page Requirements (section 2.X2)

**Documentation Requirements for Each Endorsement:**

1. **Field Specifications (2.X1)** - MANDATORY
   - Checkbox field with progressive disclosure details
   - State availability if applicable
   - Progressive field description

2. **Application Page Requirements (2.X2)** - MANDATORY if endorsement has downstream impact
   - What section appears on Application page
   - Required fields on Application page
   - Validation requirements with exact error messages

3. **Conditional Visibility (2.X3)** - If state-specific
   - States where endorsement visible
   - State dependency explanation

4. **User Selections/User Interactions (2.X4 or 2.X5)** - MANDATORY
   - Selection workflow
   - Progressive disclosure behavior
   - Deselection confirmation

5. **Data Storage (2.X5 or 2.X6)** - MANDATORY
   - Where endorsement selection stored

6. **UI Alert Messages (2.X6 or 2.X7)** - MANDATORY
   - Deselection confirmation dialog (almost always present)

7. **Source Code Details (2.X7 or 2.X8)** - MANDATORY
   - Evidence trail

---

### 3.0 Integrated Components

**Expected Content:**
- Shared dropdowns used across multiple endorsements
- Document once, reference from endorsement sections
- Reduces duplication in document

**When to Document in Integrated Components:**
- ✅ Dropdown/component used by 3+ endorsements
- ✅ Component has significant option list (10+ options)
- ✅ Component has complex business logic

**When to Document Within Endorsement:**
- ❌ Component used by only 1-2 endorsements (include in endorsement section)
- ❌ Simple component with 2-3 options

**Example Components:**
- Named Individual Type dropdown (used by 6 endorsements in WCP)
- State Selection dropdown (used by state-specific endorsements)
- Additional Insured Type dropdown (used by multiple additional insured endorsements)

---

## Common Failure Patterns

### Failure Pattern 1: Missing Application Page Requirements

**Symptom:** Endorsement documented without Application Page Requirements section when downstream data entry is required

**Impact:** Incomplete coverage implementation understanding, users don't know what data to enter on Application page

**Example:**
- Endorsement: "Inclusion of Sole Proprietors" documented
- Missing: Section 2.X2 explaining Named Individual data entry requirements on Application page
- Result: User checks endorsement but doesn't know what fields to enter on Application page

**Prevention:**
1. For EVERY endorsement, determine if Application page data entry is required
2. If YES: Include 2.X2 Application Page Requirements with required fields + validation messages
3. Cross-verify with Application module files (ctl_[LOB]_NamedIndividual.ascx, etc.)

---

### Failure Pattern 2: Missing Deselection Confirmation

**Symptom:** Endorsement documented without deselection confirmation dialog in UI Alert Messages

**Impact:** Incomplete user workflow documentation, missing alert text

**Example:**
- Endorsement documented with selection workflow
- Missing: Alert message for deselection confirmation: **"Are you sure you want to delete this coverage?"**
- Result: User workflow incomplete (deselection behavior not documented)

**Prevention:**
1. For EVERY endorsement checkbox, test/verify deselection behavior in code
2. 90%+ of endorsements have confirmation dialog
3. Document in 2.X6 or 2.X7 UI Alert Messages subsection

---

## Quality Assurance for Coverage Pages

### Coverage Page-Specific Checks:

**Before delivering Policy Level Coverages document, verify:**

- [ ] General Information Fields section present (1.0) with 3-5 fields
- [ ] Endorsement Coverages section present (2.0) with 10-20 endorsements
- [ ] Each endorsement has Field Specifications (2.X1)
- [ ] Endorsements with downstream impacts have Application Page Requirements (2.X2)
- [ ] State-specific endorsements have Conditional Visibility (2.X3)
- [ ] Each endorsement has User Selections/User Interactions (2.X4 or 2.X5)
- [ ] Each endorsement has UI Alert Messages (2.X6 or 2.X7) with deselection confirmation
- [ ] Each endorsement has Source Code Details (2.X7 or 2.X8)
- [ ] Integrated Components section present if shared dropdowns exist (3.0)
- [ ] Evidence Audit Trail section present (4.0)

**If Application Page Requirements missing for endorsements with downstream impacts:** Document is incomplete.

---

## Success Criteria

**A Policy Level Coverages document following this standard will:**
- ✅ Focus on coverage selection, limits, deductibles, endorsements
- ✅ Include 3-5 General Information fields (NOT extensive data collection)
- ✅ Document 10-20 policy-level endorsement checkboxes
- ✅ Include Application Page Requirements for endorsements with downstream impacts
- ✅ Document deselection confirmation dialogs for endorsements
- ✅ Include Integrated Components section for shared dropdowns
- ✅ Have 20-40 fields documented (vs 80-120 for Application Pages)
- ✅ Focus on coverage options and policy settings (vs data collection)
- ✅ Provide complete evidence traceability for coverage implementation

---

**End of Policy Level Coverages Content Standard**
