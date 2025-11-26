# LOB Requirements Documentation Standard v2 (Universal)

**Standard For**: All LOB Requirements Documents (Application Pages, Policy Level Coverages, and future page types)  
**Version**: 2.0  
**Created**: 2025-11-25  
**Supersedes**: LOB_PLC_doc_standard.md (v1.0 - preserved for reference)  
**Used By**: Mason (Consolidator), Quinn (Validator), all extraction specialists  

---

## Document Purpose

This standard defines UNIVERSAL formatting, structure, and documentation requirements for all LOB requirements documents. These rules apply regardless of page type (Application Page, Policy Level Coverages, Driver Page, Vehicle Page, etc.).

**For page-specific content requirements**, see:
- `application_page_content_standard.md` - Application Page expected sections and controls
- `policy_level_coverages_content_standard.md` - Coverage Page expected sections and patterns

---

## Numbering Hierarchy Standard

**CRITICAL**: Maximum depth is X.XX (two decimal places)

### Numbering Levels:

- **X.0** = Major section (1.0, 2.0, 3.0, 4.0) - UPPERCASE TITLES
- **X.X** = Individual item (1.1, 1.2, 2.1, 2.2) - Title Case
- **X.XX** = Subsection (1.11, 1.12, 2.15, 2.16) - Title Case
- **STOP** = Maximum depth reached

**DO NOT use X.XXX depth** (e.g., 1.111, 2.351) - Violates format standard

### Examples:

✅ **CORRECT:**
```markdown
## 1.0 GENERAL INFORMATION FIELDS
### 1.1 Employer's Liability Limits
#### 1.11 Field Specifications
#### 1.12 Complete Option Set
```

❌ **INCORRECT:**
```markdown
#### 1.111 First Name Field  ← TOO DEEP (X.XXX prohibited)
#### 1.112 Last Name Field   ← TOO DEEP
```

### Markdown Header Levels:

- **##** for X.0 (Major sections)
- **###** for X.X (Items)
- **####** for X.XX (Subsections)
- **STOP** - Do not use ##### headers

---

## Field-Level Documentation Pattern

**Context:** When documenting multiple fields within a single subsection (e.g., X.X1 Field Specifications contains 5+ fields), use this pattern for clear visual separation.

### Pattern: Bold Field Headers + Horizontal Rules

**Each individual field follows this structure:**

```markdown
#### X.X1 Field Specifications

**[Category Name if applicable] (conditional display context):**

[Brief paragraph explaining when this category of fields displays, if applicable]

---

**[Field Name] Field:**

- **Field Type:** [Textbox/Dropdown/Checkbox/Radio Button/etc.]
- **Business Label:** **"[Exact UI label with asterisk if required]"**
- **Position:** [Section name], [Page name]
- **Required Status:** [Required/Optional/Conditional with business context]
- **Character Limit:** [If applicable - e.g., 50 characters]
- **Default Value:** [If applicable - e.g., blank, specific value]
- **Progressive Disclosure:** [If field visibility is conditional - briefly note here]

**Validation Rules:** (if applicable)

**Business Rule Enforced:**
- **Condition:** [Specific condition that triggers validation]
- **Validation Architecture:** [Validator delegation pattern - which classes/methods]
- **Validation Type:** [Required Field / Format Validation / Conditional / Compound / Range]
- **Error Message:** **"[Exact error message text from source code]"**
- **Conditional Logic:** [When validation applies vs when it doesn't - business explanation]

**Validation Location:** [File path] Lines [range] ([method/validator name])

**Complete Option Set:** (for dropdown fields)

- **[Option Display Text]** (Value: [code value])
- **[Option Display Text]** (Value: [code value])
- **[Option Display Text]** (Value: [code value])

**Total:** [X] user-accessible options

**OR if database-driven:**

**Complete Option Set:** DATABASE-DEPENDENT - The [field name] dropdown is populated dynamically from [database/service] at runtime. The exact option list cannot be enumerated from source code analysis alone. Source: [File path] Lines [range]

**Progressive Disclosure:** (if applicable)

- **Trigger:** [Field/condition that shows/hides this field]
- **Behavior:** [What happens - field appears, becomes required, etc.]
- **Affected When:** [Specific condition]

**Data Storage:** [Where data is stored in business terms - e.g., Quote.Policyholder.Name.FirstName property]

---

**[Next Field Name] Field:**

- **Field Type:** [Type]
- **Business Label:** **"[Label]"**
[Continue same pattern]

---

[Continue for all fields]
```

### Key Components (MANDATORY):

1. **Horizontal Rule (---)** before each field header
2. **Bold Field Header** - **"[Field Name] Field:"** at start
3. **Field Specifications** - Bullet list of standard field attributes
4. **Validation Rules** - Subsection WITHIN field (not separate section) - Include for ALL validated fields
5. **Complete Option Set** - WITHIN field for dropdown fields
6. **Progressive Disclosure** - WITHIN field if applicable
7. **Data Storage** - Brief note if needed for clarity

### When to Use This Pattern:

✅ **Use when**: Subsection has 5+ fields (e.g., Policyholder Information with 10 fields)
✅ **Use when**: Fields have complex validation rules needing detailed documentation
✅ **Use when**: Fields have progressive disclosure or conditional logic
❌ **Don't use when**: Subsection has 1-2 simple fields (use simpler format without headers/rules)

---

## Validation Architecture Documentation

**CRITICAL:** All validated fields MUST include validation architecture details.

### Validation Rules Subsection (Within Field Documentation)

**Pattern:**

```markdown
**Validation Rules:**

**Business Rule Enforced:**
- **Condition:** [If X then Y - specific trigger condition]
- **Validation Architecture:** [Complete delegation chain - Control → ValidatorClass → SpecificValidator]
- **Validation Type:** [Required Field / Format Validation / Conditional Validation / Compound Validation / Range Validation]
- **Error Message:** **"[Exact error message text from source code]"**
- **Conditional Logic:** [Business explanation of when validation applies vs when it doesn't]

**Validation Location:** [File path] Lines [range] ([method name or validator class reference])
```

### Validation Types:

| Type | Definition | Example |
|------|------------|---------|
| **Required Field** | Field must have value before form submission | "First Name is required" |
| **Format Validation** | Value must match specific format | "SSN must be XXX-XX-XXXX format" |
| **Conditional Validation** | Validated only when certain condition met | "Required for new business, not for endorsements" |
| **Compound Validation** | Multiple fields validated together | "Either SSN or FEIN required" |
| **Range Validation** | Numeric value must be within range | "Deduction Day must be 1-31" |

### Validation Architecture Patterns:

**C# Validator Delegation (Most Common):**
```
UI Control (e.g., ctlInsured) 
  → Validator Class (e.g., InsuredValidator.cs Lines 122-128) 
  → Specific Validator (e.g., NameValidator.ValidateNameObject())
```

**Inline VB.NET Validation:**
```
UI Control code-behind (e.g., ctlControl.ascx.vb) 
  → ValidateControl() method Lines [range]
  → Validation logic in code-behind
```

**Client-Side JavaScript Validation:**
```
JavaScript file (e.g., vrWCP.js) 
  → Function name (e.g., ValidateField()) Lines [range]
  → Regex or conditional check
```

### Error Message Documentation Requirements:

**MANDATORY:** Error messages must use exact text from source code.

✅ **CORRECT:**
- **Error Message:** **"Missing Business Type"**
- **Error Message:** **"Invalid SSN format"**
- **Error Message:** **"Deduction Day must be between 1 and 31"**

❌ **INCORRECT:**
- **Error Message:** Business type is required (paraphrased)
- **Error Message:** SSN validation fails (vague)
- **Error Message:** Missing value (generic)
- Error Message: "Missing Business Type" (not bold quoted)

### When Validation Cannot Be Verified:

**If UI shows asterisk but validation code not found:**

```markdown
**Validation Rules:**

**UI Indicator:** Field label includes asterisk **"*[Field Name]:"** suggesting required field status.

**Validation Status:** UNVERIFIED - Asterisk present in UI markup but corresponding validation logic not located in analyzed source code files. Recommend verification with client or additional code-behind analysis.

**UI Asterisk Discrepancy Pattern:** Per lessons learned, UI asterisk does not always guarantee server-side validation exists (common pattern in legacy applications).
```

---

## Complete Option Set Requirements

**MANDATORY for ALL dropdown/selection fields.**

### When Options ARE Enumerable from Source Code:

```markdown
**Complete Option Set:**

**Available Options ([X] total user-accessible options):**
- **[Display Text]** (Value: [code value]) - [Context if default or special]
- **[Display Text]** (Value: [code value])
- **[Display Text]** (Value: [code value])
[Continue for ALL options]

**Selection Impact Analysis:**
- **Default Selection:** [What system defaults to - if verifiable]
- **Field Validation:** [Validation rules for this field]
- **Business Rules Triggered:** [What happens when options selected - ONLY IF SOURCE-CODE VERIFIABLE]
```

**Requirements:**
- ✅ List ALL user-accessible options (complete enumeration)
- ✅ Include value codes in parentheses: (Value: 311)
- ✅ Note total count: ([X] total user-accessible options)
- ✅ Exclude options marked `IgnoreForLists="Yes"` in source code
- ✅ Note default if verifiable from code
- ❌ NO incomplete lists (e.g., "various options available")

---

### When Options are DATABASE-DEPENDENT:

**If source code shows database/service population and individual options CANNOT be enumerated from source:**

```markdown
**Complete Option Set:** DATABASE-DEPENDENT

The [field name] dropdown is populated dynamically from [database name/service name OR "a data source"] at runtime. The exact option list cannot be enumerated from source code analysis alone.

**Known Information from Source:**
- **Options loaded from:** [Database table/service/API OR "Options source not identified in analyzed files"]
- **Loading method:** [File path] Lines [range] ([method name]) OR "Population method not located in analyzed source files"
- **Verifiable options from source:** [List ONLY options found in code comments, hardcoded comparisons, or conditional logic - if NONE found: "None - no hardcoded options found in source code"]
- **Estimated option count:** [X] options (ONLY if count is verifiable from previous extractions or client documentation - include source reference)

**Source Evidence:** [File path] Lines [range] ([description of database population logic OR "dropdown definition - options source not identified"])
```

**Example:**

```markdown
**Complete Option Set:** DATABASE-DEPENDENT

The Previous Insurer dropdown is populated dynamically from the QuickQuote database at runtime via LoadCarrierOptions method. The exact option list cannot be enumerated from source code analysis alone.

**Known Information from Source:**
- **Options loaded from:** Carrier table in QuickQuote database
- **Loading method:** ctl_Prior_Carrier_PPA.ascx.vb Lines 125-140 (LoadCarrierOptions database query)
- **Verifiable options from source:** Major carriers referenced in code comments or conditional logic (if any found - otherwise: None)
- **Estimated option count:** 113 carrier options (verified from production system inspection in original WCP extraction - 2025-11-14)

**Source Evidence:** ctl_Prior_Carrier_PPA.ascx.vb Lines 125-140 (database query populating dropdown)
```

**Benefits:**
- ✅ Clear explanation WHY options not enumerated
- ✅ Documents WHAT IS knowable from source
- ✅ Preserves evidence trail (WHERE options come from)
- ✅ Allows referencing previous extractions for counts
- ✅ Prevents "various options" vague language

---

## Visual Readability Standards

**Purpose:** Ensure documents are easy to scan, navigate, and read for technical reviewers and business stakeholders.

### Horizontal Rules (---)

**MANDATORY Usage:**
- ✅ Between individual fields within Field Specifications subsections (when 5+ fields present)
- ✅ Before bold field headers: **"[Field Name] Field:"**
- ❌ NOT between major sections (markdown headers provide separation)
- ❌ NOT within bullet lists

**Example:**

```markdown
#### 1.11 Field Specifications

---

**First Name Field:**
[Field content]

---

**Last Name Field:**
[Field content]

---
```

### Vertical Spacing Requirements:

**Required Spacing:**
- ✅ Blank line BEFORE horizontal rule
- ✅ Blank line AFTER horizontal rule
- ✅ Blank line before and after code blocks
- ✅ Blank line between subsections (####)
- ✅ ONE blank line between paragraphs in narrative sections
- ❌ NO extra blank lines within bullet lists
- ❌ NO blank lines between bullet items

**Example:**

```markdown
**Character Limit:** 50 characters
                                    ← Blank line before rule
---
                                    ← Blank line after rule
**Middle Name Field:**
```

### Bold Subheadings for Clarity

**Use bold subheadings** (not numbered headers) for:
- ✅ Field names within Field Specifications: **"First Name Field:"**, **"Last Name Field:"**
- ✅ Category groupings: **"Personal Name Fields:"**, **"Commercial Name Fields:"**, **"Address Fields:"**
- ✅ Subsection labels within fields: **"Validation Rules:"**, **"Complete Option Set:"**, **"Progressive Disclosure:"**
- ✅ Alert types: **"Alert 1: Required Field Validation"**, **"Alert 2: Deselection Confirmation"**

**DO NOT use bold subheadings for:**
- ❌ Major sections (use ## headers)
- ❌ Items (use ### headers)
- ❌ Subsections (use #### headers)

### Visual Hierarchy Summary:

```
## X.0 MAJOR SECTION (## header, UPPERCASE, largest)
   ↓
### X.X Item (### header, Title Case, medium)
   ↓
#### X.XX Subsection (#### header, Title Case, smaller)
   ↓
**Bold Subheading** (Field names, categories, labels - NOT numbered)
   ↓
**"Bold Quoted Text"** (UI labels, error messages, alert text)
   ↓
Regular text (descriptions, explanations, narrative)
```

**Maximum markdown header depth:** #### (four hash marks = X.XX level)

---

## Field-Level Documentation Structure

### Standard Field Documentation Template:

**Use this template for EVERY field:**

```markdown
---

**[Field Name] Field:**

- **Field Type:** [Textbox/Dropdown/Checkbox/Radio Button List/etc.]
- **Business Label:** **"[Exact UI label - include asterisk if required: *Label]"**
- **Position:** [Section name], [Page name]
- **Required Status:** [See Required Status Options below]
- **Character Limit:** [If applicable]
- **Default Value:** [If applicable]
- **Tab Index:** [If documented in source - optional]

**Required Status Options:**

1. **Required** - Field always required regardless of context
   - Example: `- **Required Status:** Required`

2. **Optional** - Field never required
   - Example: `- **Required Status:** Optional`

3. **Conditional Required** - Field required only when specific condition met
   - Format: `- **Required Status:** Conditional Required - If [parent field/condition], then this field is required`
   - Examples:
     - `- **Required Status:** Conditional Required - If Prior Insurer is not None, then this field is required`
     - `- **Required Status:** Conditional Required - If Phone Number is entered, then Phone Type is required`
     - `- **Required Status:** Conditional Required - If Legal Entity = "Other", then this field is required`
     - `- **Required Status:** Conditional Required - If Pay Plan requires EFT, then all EFT fields are required`

4. **Compound Required** - At least one of multiple fields must be provided (document in each field)
   - Format: `- **Required Status:** Compound Required - At least one of [Field A] or [Field B] must be provided`
   - Examples:
     - `- **Required Status:** Compound Required - At least one of Phone or Email must be provided`
     - `- **Required Status:** Compound Required - Either SSN or FEIN must be provided for Commercial entities`

**Validation Rules:** (if field has validation)

**Business Rule Enforced:**
- **Condition:** [Specific condition that triggers validation]
- **Validation Architecture:** [Complete delegation chain with file/line references]
- **Validation Type:** [Required Field / Format Validation / Conditional / Compound / Range]
- **Error Message:** **"[Exact error message text from source code]"**
- **Conditional Logic:** [Business explanation - when validation applies vs when it doesn't]

**Validation Location:** [File path] Lines [range] ([validator class/method name])

**Complete Option Set:** (for dropdown/selection fields)

**Available Options ([X] total user-accessible options):**
- **[Display Text]** (Value: [code value])
- **[Display Text]** (Value: [code value])
[List ALL options]

**OR if database-driven:**

**Complete Option Set:** DATABASE-DEPENDENT

[Explanation following DATABASE-DEPENDENT pattern - see "Complete Option Set Requirements" section]

**Progressive Disclosure:** (if field visibility/enablement is conditional)

- **Trigger:** [Field/condition that shows/hides/enables this field]
- **Behavior:** [What happens - field appears, becomes required, becomes enabled, etc.]
- **Affected When:** [Specific condition - e.g., when Legal Entity = "Other"]

**Data Storage:** [Business-friendly description of where data is stored - e.g., Quote.Policyholder.Name.FirstName property]

---

**[Next Field Name] Field:**

[Repeat template]

---
```

### Template Component Explanations:

**Horizontal Rule (---):**
- MANDATORY before each field header
- Provides clear visual separation
- Makes it easy to see where one field ends and next begins

**Bold Field Header:**
- **"[Field Name] Field:"** format
- Immediately after horizontal rule
- Identifies which field is being documented

**Field Specifications Bullets:**
- Core attributes (Type, Label, Position, Required, Character Limit, Default)
- Bullet format (dash with bold labels)
- Required for ALL fields

**Validation Rules Subsection:**
- ONLY include if field has validation
- Embedded within field (not separate section)
- Includes error message with exact text
- Includes validation architecture trace

**Complete Option Set:**
- ONLY for dropdown/selection fields
- List ALL options OR explain DATABASE-DEPENDENT
- Include value codes

**Progressive Disclosure:**
- ONLY if field visibility/enablement is conditional
- Brief description of trigger and behavior

**Data Storage:**
- Brief note for clarity (optional)
- Business-friendly language

---

## Multi-Field Section Organization

**Context:** When a major section (e.g., "1.1 Policyholder Information") contains 10+ fields spanning multiple categories.

### Organization Pattern:

```markdown
### 1.1 [Section Name]

[Introductory paragraph describing overall section purpose, control pattern, and high-level context]

#### 1.11 Field Specifications

**[Category 1 Name] (conditional display context if applicable):**

[1-2 sentence paragraph describing when/why this category of fields displays]

---

**[Field Name 1] Field:**
[Full field documentation following template]

---

**[Field Name 2] Field:**
[Full field documentation]

---

[Continue for all fields in Category 1]

**[Category 2 Name] (conditional display context if applicable):**

[1-2 sentence paragraph describing when/why this category displays]

---

**[Field Name X] Field:**
[Full field documentation]

---

[Continue for all fields in Category 2]

#### 1.12 User Selections/User Interactions

[Paragraph narrative covering user workflow across all fields in section]

#### 1.13 Data Storage

[Storage details for section if not already covered in individual field docs]

#### 1.14 UI Alert Messages

[Alert documentation for section]

#### 1.15 Source Code Details

[Combined source details for entire section]
```

### Category Grouping Examples:

**Policyholder Information:**
- **Personal Name Fields** (divPersName) - First, Middle, Last, Suffix, Gender, SSN, Birth Date
- **Commercial Name Fields** (divCommName) - Business Name, DBA, Legal Entity, Other Entity, Tax ID Type, FEIN, SSN, Business Started Date
- **Contact Information Fields** - Email, Phone, Extension, Phone Type
- **Address Information Fields** - Street, Apt/Suite, PO Box, ZIP, City, State, County

**Prior Carrier Information:**
- **Carrier Selection Fields** - Previous Insurer, Duration (with scale)
- **Policy Details Fields** - Policy Number, Expiration Date

**Billing Information:**
- **Payment Method Fields** - Method, Pay Plan, Bill To
- **EFT Information Fields** (conditional) - Routing, Account, Account Type, Deduction Day, Terms Agreement
- **Bill To Address Fields** (conditional) - First Name, Last Name, Street, Apt, PO Box, City, State, ZIP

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

## Bold Quote Formatting (CRITICAL)

**ALL user-visible text MUST use bold quotes format.**

### Required Bold Quote Usage:

✅ **UI Labels:** **"*First Name:"**, **"Gender:"**, **"Previous Insurer"**
✅ **Error Messages:** **"Missing Business Type"**, **"Invalid SSN format"**
✅ **Alert Text:** **"Are you sure you want to delete this coverage?"**
✅ **Confirmation Dialogs:** **"Changes have been saved"**, **"OK"**, **"Cancel"**
✅ **Informational Guidance:** **"Sole Proprietors must provide written proof of health insurance..."**
✅ **Button Labels:** **"Save"**, **"Clear"**, **"Add New"**, **"Remove"**
✅ **Dropdown Options:** **"LLC"**, **"Corporation"**, **"FEIN"**, **"Checking"**, **"Savings"**

### Format Rules:

**Correct Format:** `**"Text"**`
- Bold opening: `**`
- Opening quote: `"`
- Text content
- Closing quote: `"`
- Bold closing: `**`

**Examples:**

✅ **CORRECT:**
```markdown
- **Business Label:** **"*First Name:"**
- **Error Message:** **"Missing Business Type"**
- **Alert Text:** **"Are you sure you want to delete this coverage?"**
- Options: **"LLC"**, **"Corporation"**, **"Partnership"**
```

❌ **INCORRECT:**
```markdown
- **Business Label:** "*First Name:" (not bold)
- **Error Message:** Missing Business Type (no quotes, not bold)
- **Alert Text:** **Are you sure you want to delete this coverage?** (no quotes)
- Options: LLC, Corporation, Partnership (no quotes, not bold)
```

### Special Cases:

**Asterisk Position:**
- Asterisk goes INSIDE quotes: **"*First Name:"** ✅
- NOT outside: **"First Name:"*** ❌

**Button Labels in Alerts:**
- **"OK"** and **"Cancel"** buttons in alert dialogs = bold quoted
- Example: User clicks **"OK"** or **"Cancel"**

---

## Source Code Details Formatting

**MANDATORY for all items** - EXACT format required.

### Format Pattern:

```markdown
#### X.XX Source Code Details

**Primary Location:** [File path] Lines [range] ([description]), Lines [range] ([description])

**Secondary Location:** [File path] Lines [range] ([description]) OR "NA"

**External Dependencies:** [External system/file/service] OR "NA"
```

### Formatting Rules:

1. **Separate lines** - Each location type on its own line (NO bullets)
2. **Multiple line ranges** - Comma-separated within same file
3. **Descriptions in parentheses** - After line range
4. **Blank line** - Between each location type
5. **"NA"** - When Secondary or External don't apply

### Examples:

✅ **CORRECT:**
```markdown
**Primary Location:** ctl_WCP_Coverages.ascx Lines 19-30 (dropdown definition), Lines 45-47 (label)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 450-465 (data loading method), Lines 890-895 (save method)

**External Dependencies:** DiamondStaticData.xml Lines 5600-5650 (option configuration)
```

❌ **INCORRECT:**
```markdown
**Primary Location:**
- ctl_WCP_Coverages.ascx Lines 19-30  ← NO bullets
- Lines 45-47                         ← NO bullets

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 450-465, Lines 890-895  ← No descriptions

**External Dependencies:** None  ← Use "NA" not "None"
```

### When to Use Each Location Type:

**Primary Location:**
- UI markup (ASCX files) - Field definition, labels, controls
- Main code-behind logic (ASCX.VB files) - Populate methods, save methods
- ALWAYS required

**Secondary Location:**
- Supporting code files (Validator classes, Helper classes)
- Additional code-behind methods (secondary logic)
- Configuration files
- Use "NA" if none exist

**External Dependencies:**
- Database tables/stored procedures
- External services/APIs
- Configuration files (if not already in Secondary)
- JavaScript files (if significant logic)
- Use "NA" if none exist

---

## Business Language Requirements

**Purpose:** Documents must be readable by business stakeholders, not just developers.

### Remove Technical Elements:

❌ **DO NOT USE:**
- Method calls: `CheckWaiverOfSubro()`, `ValidateControl()`, `Populate()`
- Property names: `govStateQuote.HasWaiver`, `INQuote.ExpMod`, `Quote.Policyholder.Name.FirstName`
- Event handlers: `lnkNew_Click`, `txtExpMod_TextChanged`, `ddBusinessType_SelectedIndexChanged`
- Technical jargon: polymorphism, dependency injection, validators, delegates
- Control IDs: txtFirstName, ddBusinessType, lnkSave

**EXCEPTION:** Property names acceptable in **Data Storage** subsections (technical audience context)

### Use Business Language:

✅ **DO USE:**
- "When the endorsement checkbox is selected"
- "The system stores the selection"
- "The Application page displays"
- "Users must add individual records"
- "System validates each entry"
- "If field is blank, validation error displays"
- "When user clicks Save button"

### Examples:

❌ **INCORRECT (Technical):**
```markdown
The lnkSave_Click event handler calls ValidateControl() method which invokes InsuredValidator.ValidateNameObject() to check if Quote.Policyholder.Name.FirstName property is null.
```

✅ **CORRECT (Business):**
```markdown
When the user clicks the Save button, the system validates that the First Name field contains a value. If the field is blank, the validation error **"Missing First Name"** displays, preventing the save operation.
```

### Validation Architecture Exception:

**Within "Validation Rules" subsections**, technical architecture is acceptable (but still use business language for conditions):

✅ **ACCEPTABLE:**
```markdown
**Validation Architecture:** ctlInsured delegates to InsuredValidator.cs Lines 122-128 which delegates to NameValidator.ValidateNameObject() for entity type validation
```

This provides technical traceability while keeping business conditions readable.

---

## Paragraph vs Bullet Formatting

### Use Paragraphs with Bullets For:

**User Selections/User Interactions** - Dash (`-`) at start of each paragraph:

```markdown
#### 1.15 User Selections/User Interactions

- When users access the Application Page, the Policyholder Information section displays with Personal name fields visible by default (First Name, Middle Name, Last Name, etc.).

- Users enter policyholder information in the displayed fields. Required fields (marked with asterisk) must be completed before saving: First Name, Last Name, Gender, Birth Date, ZIP, City, State, County.

- If the policyholder is a business entity, users select the Commercial policyholder type which toggles the display from personal name fields to commercial name fields (Business Name, Legal Entity, Tax ID Type, etc.).

- When the user clicks the Save button, the system validates all required fields. If any required field is blank, the validation error displays and the save operation is prevented.
```

### Use Bullets For:

- Field Specifications components (Field Type, Business Label, Position, etc.)
- Complete Option Set option lists
- Validation Rules components (Condition, Architecture, Type, Error Message, etc.)
- UI Alert Messages components (Location, Trigger, Alert Text)
- Dropdown option enumerations

### Use Numbered Lists For:

- Field Enablement Logic steps (1, 2, 3...)
- Multi-step user workflows
- Sequential process descriptions

### Use Paragraphs (No Bullets) For:

- Introductory descriptions (section overheads, control pattern explanations)
- Data Storage descriptions
- Single-paragraph explanations
- Narrative flows

---

## Content Requirements

### Prohibited Content (DO NOT INCLUDE)

❌ **Executive Summaries**  
❌ **Business Purpose explanations** (insurance context, compliance frameworks)  
❌ **Modernization Recommendations**  
❌ **Agent Involvement explanations**  
❌ **Business Impact analysis**  
❌ **Technical Implementation Details sections** (architecture diagrams, design patterns)  
❌ **Quality Assurance sections** (testing guidance, QA procedures)  
❌ **Paraphrased error messages** (must use exact text from source code)  
❌ **Summarized validation rules** (must include complete architecture details)  
❌ **Incomplete option enumerations** (when options ARE enumerable from source)  
❌ **Vague references** ("various options available", "standard fields")  

### ❌ Prohibited Assumption-Based Language

**DO NOT USE these words/phrases - they indicate speculation without source code evidence:**

❌ **"Typical" options/values/fields**  
❌ **"Common" options/patterns**  
❌ **"Usually" includes/contains**  
❌ **"Generally" has/includes**  
❌ **"Often" contains**  
❌ **"Most likely" options**  
❌ **"Probably" includes**  
❌ **"Expected" to contain** (when not verifiable)  
❌ **"Standard" options** (when not verifiable)  
❌ **"Various" options available**  

**WHY PROHIBITED:** These words indicate speculation/assumption, not source code verification. Every claim must be backed by source code evidence.

**INSTEAD USE:**
- ✅ **"Options enumerated from source code:"** (then list with file/line references)
- ✅ **"DATABASE-DEPENDENT - options cannot be enumerated from source code"**
- ✅ **"Verifiable options from source:"** (then list ONLY options found in code)
- ✅ **"Options source not identified in analyzed files"** (honest admission when source unknown)
- ✅ **"No hardcoded options found in source code"**

**EXAMPLE OF VIOLATION:**
```markdown
❌ WRONG: "Typical phone type options include: Home, Mobile, Work, Fax"
✅ CORRECT: "Options source not identified in analyzed files - no hardcoded options found in ASCX markup or code-behind"
```  

### Required Content (MUST INCLUDE)

✅ **Field Specifications** for every field  
✅ **Validation Rules** for every validated field (with error messages)  
✅ **Complete Option Set** for every dropdown (ALL options OR DATABASE-DEPENDENT explanation)  
✅ **User Selections/User Interactions** (paragraph narrative)  
✅ **Source Code Details** for every item (evidence trail)  
✅ **UI Alert Messages** (even if "No specific alerts")  
✅ **Progressive Disclosure** documentation (when fields conditional)  
✅ **Data Storage** (when needed for clarity)  
✅ **Evidence Audit Trail** section (4.0 in document)  

---

## Standard Subsection Pattern

**Most items (fields, endorsements, components) should have these subsections:**

### Typical Subsection Sequence:

```markdown
### X.X [Item Name]

[Introductory paragraph]

#### X.X1 Field Specifications
[Field details with bold headers + horizontal rules]

#### X.X2 Complete Option Set (for dropdowns) OR Application Page Requirements (for endorsements)
[Options enumeration OR downstream requirements]

#### X.X3 Conditional Validation Behavior (if applicable)
[Complex validation logic]

#### X.X4 Conditional Visibility (if applicable)
[State-dependent or conditional display logic]

#### X.X5 User Selections/User Interactions
[Paragraph narrative - user workflow]

#### X.X6 Data Storage
[Storage details if not in field specs]

#### X.X7 UI Alert Messages
[Alert documentation - MANDATORY even if "No specific alerts"]

#### X.X8 Source Code Details
[Evidence trail - MANDATORY]
```

**Not all subsections required for every item** - Include only applicable subsections.

**MANDATORY subsections for ALL items:**
- X.X1 Field Specifications
- X.X5 User Selections/User Interactions (or X.X4 for some items)
- X.X7 or X.X8 UI Alert Messages
- X.X8 or X.X9 Source Code Details

---

## Quality Checklist (Before Finalizing)

### Structure Verification
- [ ] Document header matches standard format
- [ ] Major sections numbered X.0 (UPPERCASE)
- [ ] Items numbered X.X (Title Case)
- [ ] Subsections numbered X.XX (Title Case)
- [ ] NO X.XXX depth numbering
- [ ] Evidence Audit Trail section (4.0) included

### Content Verification  
- [ ] Every error message in **bold quotes**: **"Text"**
- [ ] Every alert message in **bold quotes**
- [ ] Every UI label in **bold quotes**
- [ ] Every dropdown option in **bold quotes**
- [ ] All statements backed by source code evidence
- [ ] No prohibited content (summaries, recommendations, paraphrasing)
- [ ] Business-friendly language throughout (no method calls in narrative text)

### Field Documentation Verification
- [ ] Field Specifications for all fields
- [ ] Bold field headers for each field (**"Field Name Field:"**)
- [ ] Horizontal rules (---) between fields in multi-field sections
- [ ] Validation Rules subsection for all validated fields
- [ ] Error messages exact text from source code
- [ ] Validation architecture traced to specific code locations

### Option Documentation Verification
- [ ] Complete Option Set for all dropdown fields
- [ ] All options enumerated (when enumerable from source)
- [ ] DATABASE-DEPENDENT properly documented (when not enumerable)
- [ ] DATABASE-DEPENDENT sections explain WHY + WHAT IS knowable
- [ ] Estimated option counts provided if available
- [ ] No "various options" or incomplete lists

### Visual Readability Verification
- [ ] Horizontal rules (---) between fields in multi-field sections
- [ ] Blank lines before/after horizontal rules
- [ ] Bold field headers used (**"Field Name Field:"**)
- [ ] Bold category groupings used (**"Personal Name Fields:"**)
- [ ] Vertical spacing consistent throughout
- [ ] Visual hierarchy clear (headers → subheadings → content)

### Validation Documentation Verification
- [ ] Every validated field has **Validation Rules** subsection
- [ ] Error messages exact text (not paraphrased)
- [ ] Validation architecture complete (delegation chain documented)
- [ ] Conditional validation logic explained (when applies vs doesn't)
- [ ] UI asterisk discrepancies noted if validation not found
- [ ] Validation Location includes file path + line numbers

### Section Completeness
- [ ] Field Specifications for all items
- [ ] User Selections/User Interactions for all items (paragraph format)
- [ ] UI Alert Messages for all items (even if "No specific alerts")
- [ ] Source Code Details for all items (separate lines, no bullets)
- [ ] Data Storage sections (when needed for clarity)
- [ ] Progressive Disclosure documented (when applicable)

### Formatting Consistency
- [ ] Source Code Details on separate lines (NO bullets)
- [ ] Paragraphs for User Selections (with dash bullets)
- [ ] Bold quotes for all UI text
- [ ] Consistent bullet formatting where bullets used
- [ ] Proper markdown header hierarchy (##, ###, ####)
- [ ] No ##### headers (too deep)

---

## Success Criteria

**A document following this standard will:**
- ✅ Have clear visual separation between fields (horizontal rules + bold headers)
- ✅ Include complete validation documentation (error messages, architecture, conditional logic)
- ✅ Enumerate all options OR properly document DATABASE-DEPENDENT
- ✅ Use business-friendly language (technical details only in validation architecture)
- ✅ Be easy to scan and navigate (visual hierarchy, spacing, organization)
- ✅ Provide complete evidence traceability (source code references for all claims)
- ✅ Meet stakeholder expectations for professional requirements documentation
- ✅ Enable accurate development/modernization with zero assumptions

---

**End of Universal Standard v2**
