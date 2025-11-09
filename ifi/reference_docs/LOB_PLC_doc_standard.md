# LOB Policy Level Coverage Documentation Standard

**Standard For**: LOB-Specific Policy Level Coverage Requirements Documents  
**Version**: 1.0  
**Based On**: WCP_policy_level_coverages_v1.md (Gold Standard)  
**Used By**: Mason IFI Requirements Consolidator  
**Output Format**: MUST match WCP example structure PERFECTLY

---

## Document Purpose

This standard defines the EXACT structure, formatting, and content requirements for documenting LOB-specific policy-level coverage requirements. Following this standard ensures output matches client-preferred WCP format.

**Non-Negotiable**: Output documents MUST match WCP structure, numbering, formatting, and section patterns exactly.

---

## Document Header Format

```markdown
# [LOB] Policy Level Coverages - Complete Requirements Specification

**Analysis Scope Limitation**
This analysis covers VelociRater system functionality only. Documentation is limited to UI behavior, data storage, and field validation verifiable in source code. Integration with external systems (rating engines, policy administration, document generation) is noted where source evidence exists but detailed external system analysis is outside scope.
```

**Replace [LOB] with**: WCP, CGL, BOP, CPP, etc.

---

## Major Section Structure

### Required Major Sections (X.0 numbering):

```markdown
## 1.0 GENERAL INFORMATION FIELDS

[Non-endorsement policy-level fields like limits, experience modification, etc.]

## 2.0 ENDORSEMENT COVERAGES  

[Policy-level endorsement checkboxes]

## 3.0 INTEGRATED COMPONENTS

[Shared components used across multiple endorsements - e.g., Named Individual Type dropdown]

## 4.0 EVIDENCE AUDIT TRAIL

### 4.1 Analysis Methodology
[Brief description of analysis approach]

### 4.2 Cross-System Integration Verification Summary
[What integrations were verified]

### 4.3 Source Evidence Locations
[Key source code files analyzed]

### 4.4 Analysis Completeness Status
[Confirmation of completeness - "100% source verified" or noting limitations]
```

**Numbering**: Major sections = X.0 (uppercase titles)

---

## Numbering Hierarchy Standard

**CRITICAL**: Use WCP's simpler numbering (X.XX maximum depth)

### Numbering Levels:

- **X.0** = Major section (1.0, 2.0, 3.0, 4.0) - UPPERCASE TITLES
- **X.X** = Individual item (1.1, 1.2, 2.1, 2.2) - Title Case
- **X.XX** = Subsection (1.11, 1.12, 2.15, 2.16) - Title Case

**DO NOT use X.XXX depth** (e.g., 2.311) - WCP stops at X.XX maximum

### Examples:
```markdown
## 1.0 GENERAL INFORMATION FIELDS

### 1.1 Employer's Liability Limits

#### 1.11 Field Specifications

#### 1.12 Complete Option Set

#### 1.13 User Selections/User Interactions
```

**NOT**:
```markdown
#### 1.131 User Action Step 1  ← TOO DEEP
#### 1.132 User Action Step 2  ← TOO DEEP
```

---

## Item Documentation Pattern

### For Non-Endorsement Fields (General Information):

```markdown
### X.X [Field Name]

#### X.X1 Field Specifications

- **Field Type:** [Input type - Dropdown/Text Input/Checkbox/etc.]
- **Business Label:** "[Exact label with asterisk if required]"
- **Position:** [Location in interface - section, page]
- **Required Status:** [Required/Optional with business context]
- **Character Limit:** [If applicable]
- **Default Value:** [If applicable]

#### X.X2 Complete Option Set (REQUIRED for dropdowns/selections)

**Available Options ([X] total user-accessible options):**
- **[Option Display Text]** (Value: [code value]) - [Additional context if default/special]
- **[Option Display Text]** (Value: [code value])
- [Continue for ALL options]

**Selection Impact Analysis:**
- **Default Selection:** [What system defaults to -- NO ANALYSIS. NO ASSUMPTIONS]
- **Field Validation:** [Validation rules for this field]
- **Data Storage:** [Basic storage note if needed]
- **Business Rules Triggered:** [What happens when each option selected - if significant and **ONLY IF SOURCE-CODE VERIFIABLE**]

#### X.X3 Conditional Validation Behavior (if applicable)

**Business Rule Enforced:**
- **Condition:** [If X then Y]
- **Condition:** [If A then B]

**Field Enablement Logic:** (if complex)
1. [Step 1]
2. [Step 2]
3. [Step 3]

#### X.X4 Conditional Visibility (if applicable)

**Visible When:** [Condition for field to show]
**Hidden When:** [Condition for field to hide]
**State Dependency:** [If state-specific]
**Display Logic:** [Business explanation of visibility behavior]

#### X.X5 User Selections/User Interactions

- [Paragraph 1: Initial user interaction or default behavior]

- [Paragraph 2: User action options and system responses]

- [Paragraph 3: Validation or error handling behavior]

- [Paragraph 4: Save or completion behavior]

**FORMAT**: Paragraph narrative with bullets (dash `-` at start of each paragraph), business language, user-focused

#### X.X6 Data Storage (if not obvious from User Selections)

[Single paragraph describing where data is stored in business terms]

**Example**: "The selected Employer's Liability value is stored on each state quote object for all states included on the quote."

#### X.X7 UI Alert Messages

**FORMAT Option 1** (when alerts exist):
```markdown
**Alert 1: [Alert Name/Type]**
- **Location:** [Specific page/section where alert appears]
- **Trigger:** [Specific condition that causes the alert]
- **Alert Text:** **"[Exact message text in bold quotes]"**

**Alert 2: [Alert Name/Type]**
- **Location:** [Where it appears]
- **Trigger:** [What causes it]
- **Alert Text:** **"[Exact message text]"**
```

**FORMAT Option 2** (when no alerts):
```markdown
No specific alerts for this field - form validation messages appear during form submission if validation fails.
```

**MANDATORY**: Always include this section (even if "No specific alerts")

#### X.X8 Source Code Details

**Primary Location:** [File path] Lines [range] ([description of code]), Lines [range] ([description])

**Secondary Location:** [File path] Lines [range] ([description]) OR "NA"

**External Dependencies:** [External system/file] OR "NA"

**FORMAT**: 
- Each location on separate line (NO bullets)
- Multiple line ranges separated by commas
- Descriptions in parentheses
- "NA" when none
```

---

### For Endorsement Items:

```markdown
### X.X [Endorsement Name]

#### X.X1 Field Specifications

- **Field Type:** Checkbox with progressive disclosure (or simple checkbox)
- **Business Label:** "[Exact label]([Form code if shown])(State abbreviations if state-specific)"
- **Position:** Endorsements section, Policy Level Coverages page
- **Required Status:** Optional (user choice) OR Required with context
- **State Availability:** [States where endorsement available]
- **Progressive Field:** [Field that appears when checked, if applicable]

#### X.X2 Application Page Requirements (if applicable)

[Paragraph 1: What happens on Application page when endorsement selected]

[Paragraph 2: User data entry requirements in Application module]

**Required Fields:**
- **[Field Name]** (Required) - [Description]
- **[Field Name]** (Required) - [Dropdown/input type with options if applicable]

**Validation Requirements:**
- If [field] is blank, validation error displays: **"[Error Text]"**
- If [condition], validation error displays: **"[Error Text]"**

#### X.X3 Conditional Visibility (if state-dependent)

**Visible When:** [State condition]
**Hidden When:** [When not visible]
**State Dependency:** [State-specific note]
**Display Logic:** [Business explanation]

#### X.X4 User Selections/User Interactions

- [Paragraph 1: Checkbox selection behavior]

- [Paragraph 2: Progressive disclosure behavior - fields appearing]

- [Paragraph 3: Field requirements and validation]

- [Paragraph 4: Deselection behavior and confirmation]

- [Paragraph 5: Save/data storage behavior]

**FORMAT**: Paragraph narrative with bullets (dash `-` at start of each paragraph), business language

#### X.X5 Data Storage

[Where endorsement selection and related data is stored in business terms]

#### X.X6 UI Alert Messages

**Alert 1: [Selection Notification]** (if applicable)
- **Location:** [Where]
- **Trigger:** [When endorsement checkbox checked]
- **Alert Text:** **"[Exact message]"**

**Alert 2: Deselection Confirmation Dialog** (common for endorsements)
- **Location:** [Where]
- **Trigger:** User unchecks endorsement checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

**ENDORSEMENT PATTERN**: Most endorsements have deselection confirmation dialog

#### X.X7 Informational Guidance (if applicable)

**Guidance 1: [Guidance Name]**
- **Display Trigger:** [When guidance appears]
- **Content:** **"[Exact guidance text]"**
- **Purpose:** [Why this guidance provided]
- **Source:** [File reference]

#### X.X8 Source Code Details

[Same format as non-endorsement fields - separate lines, no bullets]
```

---

## Formatting Standards (MANDATORY)

### 1. Markdown Hierarchy

- **Major Sections:** ## (X.0 UPPERCASE)
- **Items:** ### (X.X Title Case)  
- **Subsections:** #### (X.XX Title Case)
- **STOP at ####** - Do not use ##### (X.XXX depth)

### 2. Bold Quote Formatting (CRITICAL)

**ALL user-visible text MUST use bold quotes**:

✅ **CORRECT**:
- Error messages: **"Missing Name"**
- Alert text: **"Are you sure you want to delete this coverage?"**
- Guidance content: **"Sole Proprietors must provide written proof..."**
- Confirmation dialogs: **"Changes have been saved"**

❌ **INCORRECT**:
- "Missing Name" (not bold)
- Missing Name (no quotes or bold)
- **Missing Name** (no quotes)

### 3. Source Code Details Formatting

**EXACT format** (separate lines, NO bullets):

```markdown
**Primary Location:** ctl_WCP_Coverages.ascx Lines 19-30 (dropdown definition)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 450-465 (data loading), Lines 890-895 (save method)

**External Dependencies:** DiamondStaticData.xml for option loading
```

**NOT** (bullets - incorrect):
```markdown
**Primary Location:**
- ctl_WCP_Coverages.ascx Lines 19-30
```

### 4. Paragraph vs Bullet Formatting

**Use Paragraphs with Bullets For**:
- User Selections/User Interactions (dash `-` at start of each paragraph)

**Use Paragraphs For**:
- Data Storage
- Conditional descriptions
- Narrative explanations

**Use Bullets For**:
- Field Specifications components
- Complete Option Set options
- Selection Impact Analysis
- UI Alert Messages components
- Validation Requirements

**Use Numbered Lists For**:
- Field Enablement Logic steps
- Informational Guidance items
- Multi-step user workflows

---

## Content Requirements

### Prohibited Content (DO NOT INCLUDE)

❌ **Executive Summaries**  
❌ **Business Purpose explanations**  
❌ **Insurance Compliance frameworks**  
❌ **Modernization Recommendations**  
❌ **Agent Involvement explanations**  
❌ **Business Impact analysis**  
❌ **Technical Implementation Details sections**  
❌ **Quality Assurance sections**  
❌ **Testing Guidance sections**

### Required Content (MUST INCLUDE)

✅ **Field Specifications for every field**  
✅ **Complete Option Set for every dropdown** (ALL options or mark unverifiable)  
✅ **User Selections/User Interactions** (paragraph narrative)  
✅ **Source Code Details for every item** (evidence trail)  
✅ **UI Alert Messages** (even if "No specific alerts")  
✅ **Application Page Requirements** (for endorsements with downstream impacts)  
✅ **Evidence Audit Trail section** (4.0)

### Business Language Requirements

**Remove Technical Elements**:
- ❌ Method calls: CheckWaiverOfSubro(), ValidateControl()
- ❌ Properties: govStateQuote.HasWaiver, INQuote.ExpMod
- ❌ Event handlers: lnkNew_Click, txtExpMod_TextChanged
- ❌ Technical jargon: polymorphism, dependency injection, validators

**Use Business Language**:
- ✅ "When the endorsement checkbox is selected"
- ✅ "The system stores the selection"
- ✅ "The Application page displays"
- ✅ "Users must add individual records"
- ✅ "System validates each entry"

### Evidence Requirements

**Every Statement Requires**:
- File reference with line numbers
- Code quote or description of code implementing behavior
- OR marked as UNVERIFIED if no source evidence

**Example**: "Lines 370-380 (CheckWaiverOfSubro method)" ← Acceptable reference format

---

## Section-Specific Standards

### Field Specifications (X.X1)

**Bullet format with bold labels**:
```markdown
- **Field Type:** [Checkbox/Dropdown/Text Input/etc. with modifiers]
- **Business Label:** "[Exact UI label]" (include asterisk if required: *Label)
- **Position:** [Section name], [Page name]
- **Required Status:** [Required/Optional with business explanation]
- **State Availability:** [If state-specific - list specific states]
- **Progressive Field:** [If checkbox triggers field appearance]
- **Character Limit:** [If applicable]
- **Default Value:** [If applicable]
```

**For Endorsements Add**:
- **State Availability:** Indiana (IN), Illinois (IL) - [If state-specific]
- **Progressive Field:** "Number of Waivers" text input appears when checked

### Complete Option Set (X.X2 for fields, varies for endorsements)

**MANDATORY for dropdowns/selections**:

```markdown
**Available Options ([X] total user-accessible options):**
- **[Display Text]** (Value: [code value]) - [Context if default or special]
- **[Display Text]** (Value: [code value])
- **[Display Text]** (Value: [code value])

**Selection Impact Analysis:**
- **Default Selection:** [What system defaults to -- NO ANALYSIS. NO ASSUMPTIONS]
- **Field Validation:** [Validation rules for this field]
- **Data Storage:** [Basic storage note if needed]
- **Business Rules Triggered:** [What happens when each option selected - if significant and **ONLY IF SOURCE-CODE VERIFIABLE**]
```

**CRITICAL**:
- List ALL options (complete enumeration)
- Include value codes in parentheses: (Value: 311)
- Note total count: ([X] total user-accessible options)
- OR if unverifiable: Mark with reason (DATABASE-DEPENDENT, EXTERNAL SERVICE)

**Data Exclusion**: Do NOT include options marked `IgnoreForLists="Yes"` in source

### Application Page Requirements (X.X2 for endorsements)

**MANDATORY for endorsements with downstream impacts**:

```markdown
#### X.X2 Application Page Requirements

When the [Endorsement Name] endorsement has been selected, the Application page displays the "[Section Name]" section for data entry.

Users must add individual records equal to the number specified on the coverage page, each containing:
- **[Field Name]** (Required) - [Description]
- **[Field Name]** (Required) - [Dropdown/input type]

**Dropdown Options** (if applicable):
- [Option 1]
- [Option 2]
- [Option 3]

**Validation Requirements:**
- If [field] is blank, validation error displays: **"[Error Text]"**
- If [condition], validation error displays: **"[Error Text]"**

**Additional Requirements:**
[Any other application page requirements]
```

**Pattern**:
- Opening paragraph (what displays when endorsement selected)
- Bullet list of required fields
- Dropdown options if applicable (sub-bullets)
- **Validation Requirements:** subsection with error messages
- Error messages in **bold quotes**

### Conditional Validation Behavior (X.X3 or X.X4)

**MANDATORY when field has conditional enablement/validation**:

```markdown
#### X.X3 Conditional Validation Behavior

**Business Rule Enforced:**
- **Condition:** When [Field A] = [value] → [Field B] [behavior]
- **Condition:** When [Field A] ≠ [value] → [Field B] [different behavior]

**Field Enablement Logic:**
1. User enters [field] value
2. System checks if value [condition]
3. System enables/disables [related field] accordingly
4. If enabled, field becomes required for form submission
```

**Pattern**:
- "Business Rule Enforced:" with bullet conditions
- Optional "Field Enablement Logic:" with numbered steps
- Business language describing if/then relationships

### Conditional Visibility (X.X3 or X.X4)

**MANDATORY for state-dependent or conditionally visible fields**:

```markdown
#### X.X3 Conditional Visibility

**Visible When:** [Condition for field to display]
**Hidden When:** [Condition for field to hide]
**State Dependency:** [If state-specific - explain]
**Display Logic:** [Business explanation of visibility behavior]
```

**Pattern**:
- Bold labels for each component
- Clear conditions (no ambiguity)
- Business explanation

### User Selections/User Interactions (X.X5 for fields, X.X4 for endorsements)

**MANDATORY for all items** - Paragraph narrative format:

```markdown
#### X.X5 User Selections/User Interactions

When users access the Policy Level Coverages page, the [field name] defaults to [default value] selection.

Users can change the selection to any of the [X] available options which stores the selected value in the quote system.

The field cannot be left blank - form validation prevents saving without a selection, displaying error message **"[Error Text]"** if user attempts to save without selection.

During save operations, the system validates the selection and stores the value for use in rating and policy generation processes.
```

**Pattern**:
- Multiple paragraphs (typically 2-5 paragraphs)
- Narrative flow (reads like user guide)
- Business language (user-focused)
- Describes: Initial state → User actions → System responses → Validation → Save behavior

### Data Storage (X.X6 for fields, X.X5 for endorsements)

**Include when storage is not obvious from User Selections**:

```markdown
#### X.X6 Data Storage

The selected [field name] value is stored [business description of storage location and scope].
```

**Example**: "The selected Employer's Liability value is stored on each state quote object for all states included on the quote."

**Pattern**: Single paragraph, business terms (no technical table/field names)

### UI Alert Messages (X.X7 for fields, X.X6 for endorsements)

**MANDATORY SECTION** (even if no alerts):

**When NO alerts**:
```markdown
#### X.X7 UI Alert Messages

No specific alerts for this field - form validation messages appear during form submission if validation fails.
```

**When alerts EXIST**:
```markdown
#### X.X7 UI Alert Messages

**Alert 1: [Alert Type/Name]**
- **Location:** [Page/section where alert appears]
- **Trigger:** [User action or condition that causes alert]
- **Alert Text:** **"[Exact alert message text]"**

**Alert 2: [Alert Type/Name]**
- **Location:** [Page/section]
- **Trigger:** [Cause]
- **Alert Text:** **"[Exact message]"**
```

**Alert Types to Document**:
- JavaScript popup alerts
- Validation error messages (if inline alerts)
- Informational text displays
- Confirmation dialogs
- Deselection warnings (common for endorsements)
- System notifications

**Endorsement Pattern**: Most endorsements have deselection confirmation: **"Are you sure you want to delete this coverage?"**

### Informational Guidance (X.X7 for endorsements - if applicable)

**OPTIONAL - Only when system provides user guidance**:

```markdown
#### X.X7 Informational Guidance

**Guidance 1: [Guidance Name]**
- **Display Trigger:** [When guidance appears - endorsement selected, field enabled, etc.]
- **Content:** **"[Exact guidance text]"**
- **Purpose:** [Why this guidance provided - instruction, regulatory requirement, etc.]
- **Source:** [File reference if verifiable]
```

**Pattern**:
- Numbered guidance items
- Display Trigger, Content (bold quoted), Purpose, Source
- Bullet format

### Source Code Details (X.X8 for fields, X.X7 or X.X8 for endorsements)

**MANDATORY for all items** - EXACT format:

```markdown
#### X.X8 Source Code Details

**Primary Location:** [File path] Lines [range] ([description]), Lines [range] ([description])

**Secondary Location:** [File path] Lines [range] ([description]) OR "NA"

**External Dependencies:** [External system/file/service] OR "NA"
```

**CRITICAL Formatting**:
- Each location on separate line (NO bullets)
- Multiple line ranges within same file separated by commas
- Description in parentheses after line range
- Blank line between each location type
- "NA" when Secondary or External don't apply

**Example**:
```markdown
**Primary Location:** ctl_WCP_Coverages.ascx Lines 19-30 (dropdown definition)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 450-465 (data loading method), Lines 890-895 (save method assignment)

**External Dependencies:** DiamondStaticData.xml for option loading
```

---

## Integrated Components Section (3.0)

**Purpose**: Document shared components used across multiple endorsements (e.g., dropdowns used by many endorsements)

```markdown
## 3.0 INTEGRATED COMPONENTS

### 3.1 [Component Name]

#### 3.11 Field Specifications

[Standard format]

#### 3.12 Complete Option Set

[All options - since used by multiple endorsements, completeness critical]

#### 3.13 Usage Context

**Used By Endorsements:**
- [Endorsement 1] (Section X.X)
- [Endorsement 2] (Section X.X)
- [Endorsement 3] (Section X.X)

**Business Purpose:** [What this component does across endorsements]

#### 3.14 Source Code Details

[Evidence]
```

**Pattern**: Document once, reference from endorsement sections

---

## Evidence Audit Trail Section (4.0)

**MANDATORY final section**:

```markdown
## 4.0 EVIDENCE AUDIT TRAIL

### 4.1 Analysis Methodology

This requirements specification was created through systematic reverse engineering of the VelociRater [LOB] Policy Level Coverages implementation. Every documented behavior, field specification, validation rule, and user interaction is verified against source code with file and line references provided.

### 4.2 Cross-System Integration Verification Summary

**Verified Integrations:**
- Application Module integration (downstream endorsement data entry requirements)
- [Other verified integrations]

**Not Independently Verified:**
- External rating engine API specifications (noted where integration points identified)
- [Other out-of-scope integrations]

### 4.3 Source Evidence Locations

**Primary Source Code Files:**
- ctl_WCP_Coverages.ascx / ctl_WCP_Coverages.ascx.vb (main coverage page)
- ctl_WCP_NamedIndividual.ascx / ctl_WCP_NamedIndividual.ascx.vb (application module)
- [Other key files]

**Configuration Files:**
- DiamondStaticData.xml (option configuration)
- [Other config files]

### 4.4 Analysis Completeness Status

**Verification Level:** 100% source code verified for documented functionality

**Scope Limitations:** Analysis limited to VelociRater UI behavior, data storage, and field validation. External system integrations noted where identifiable in source code but not independently verified.

**Quality Assurance:** All documented behaviors verified in source code. No assumptions or speculative content included. Items that could not be verified marked as UNVERIFIED (if any).
```

**Pattern**: Demonstrates analysis rigor and builds stakeholder confidence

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
- [ ] All statements backed by source code evidence
- [ ] No prohibited content (summaries, recommendations, etc.)
- [ ] Business-friendly language throughout (no method calls, properties)

### Section Completeness
- [ ] Field Specifications for all items
- [ ] Complete Option Set for all dropdowns (or unverifiable marking)
- [ ] User Selections/User Interactions for all items (paragraph format)
- [ ] UI Alert Messages for all items (even if "No specific alerts")
- [ ] Source Code Details for all items (separate lines, no bullets)
- [ ] Application Page Requirements for endorsements (if applicable)
- [ ] Data Storage sections (when needed for clarity)

### Option Completeness (CRITICAL)
- [ ] Every dropdown lists ALL options with value codes
- [ ] Total count noted: "([X] total user-accessible options)"
- [ ] Selection Impact Analysis included (**ONLY IF** source code verifiable)
- [ ] No "various options available" summaries
- [ ] IgnoreForLists="Yes" options excluded

### Formatting Consistency
- [ ] Source Code Details on separate lines (NO bullets)
- [ ] Paragraphs for User Selections (NOT bullets)
- [ ] Bold quotes for all UI text
- [ ] Consistent bullet formatting where bullets used
- [ ] Proper markdown header hierarchy

---

## Success Criteria

**A document following this standard will**:
- ✅ Match WCP structure and formatting EXACTLY
- ✅ Use WCP numbering system (X.0, X.X, X.XX max)
- ✅ Follow WCP section sequences precisely
- ✅ Include WCP-specific sections (Data Storage, Informational Guidance, Evidence Audit Trail)
- ✅ Use WCP formatting patterns (paragraphs vs bullets, bold quotes, Source Code Details)
- ✅ Meet stakeholder expectations for professional requirements documentation
- ✅ Provide complete evidence traceability for technical teams
- ✅ Enable accurate modernization planning with zero assumptions

---

**End of Standard**
