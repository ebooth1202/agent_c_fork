# Policy Level Coverage Analysis Template

**Reference Template for Individual Component Documentation Structure**
**Used By:** All IFI Analysis Agents (Rex, Mason, Aria, Rita)  
**Applies To:** All LOBs with Policy Level Coverage functionality
**Structure Pattern:** Based on proven individual component documentation format

---

## Template Structure Overview

**CRITICAL PRINCIPLE:** Each individual component (field, dropdown, checkbox, endorsement) receives its own complete numbered section with ALL applicable subsections.

**Numbering Pattern:**
- **Major Sections**: 1.0 GENERAL INFORMATION FIELDS, 2.0 ENDORSEMENT COVERAGES, 3.0 INTEGRATED COMPONENTS
- **Individual Components**: 1.1, 1.2, 2.1, 2.2, 2.3 (each component gets own section)  
- **Component Subsections**: 1.11, 1.12, 1.13 (subsections within each component)

---

## Component Template Structure

```markdown
## X.X {COMPONENT_NAME}

### X.X1 Field Specifications

- **Field Type:** [Dropdown/Text Input/Checkbox/etc.]
- **Business Label:** "[Exact label text]" (include asterisk for required fields)
- **Position:** [Location in interface]
- **Required Status:** [Required/Optional with conditions]
- **[Additional Specifications]:** [State availability, progressive disclosure, etc.]

### X.X2 Complete Option Set

## MANDATORY: Complete Option Extraction Protocol (BLOCKING REQUIREMENT)

**For ALL dropdown fields, selection lists, and enumerated options:**

#### Source Verification Requirements (BLOCKING)
- **MUST extract ALL user-accessible options** from source (DiamondStaticData.xml, enum, database)
- **MUST exclude options marked** `ignoreForLists="Yes"`, `Inactive="True"`, or similar exclusion flags
- **MUST document exact option count** in format: "({X} total user-accessible options)"
- **MUST include option values/IDs** when present: `OptionText (Value: ID)`
- **CANNOT use phrases** like "various options available", "multiple options", "several choices"

#### Verification Protocol Steps (BLOCKING)
1. **Locate primary source** (DiamondStaticData.xml, enum definitions, database lookups)
2. **Extract complete option set** excluding marked inactive/ignored options
3. **Count verified options** and document exact number
4. **Cross-reference multiple sources** if options span multiple locations
5. **Verify default selection** against source configuration

#### Quality Self-Check (BLOCKING)
- [ ] Every dropdown shows exact option count: "({X} total user-accessible options)"
- [ ] All options include source values/IDs when available
- [ ] No "various options" or similar vague descriptions
- [ ] Default selection verified against source configuration
- [ ] Exclusion criteria applied consistently (ignoreForLists, inactive flags)

**[For Dropdown Fields]:**
- **[Option 1]:** [Value/Description] - [Additional details if applicable]
- **[Option 2]:** [Value/Description] - [Additional details if applicable]
- **[Default Selection]:** [Which option is default]

**[For Text Fields]:**
- **Acceptable Range:** [Value range or format requirements]
- **Default Value:** [If applicable]
- **Format Requirements:** [Input restrictions]

**Selection Impact Analysis:**
- **[Selection Scenario 1]:** [Impact description]
- **[Selection Scenario 2]:** [Impact description]

### X.X3 User Selections/User Interactions

When users [action description], [system response in business terms].

[Additional interaction scenarios - each major user action documented]

The system [validation/processing behavior] during [user action].

### X.X4 Data Storage

The [selection/value] is stored in [storage location description in business terms].

[Additional data storage details if applicable]

### X.X5 UI Alert Messages

**Alert 1: [Alert Type]**
- **Location:** [Where alert appears]
- **Trigger:** [What causes the alert]
- **Alert Text:** **"[Exact alert message text]"**

[Repeat for additional alerts]

### X.X6 Source Code Details
**Primary Location:** [Main file/control] Lines [XX-XX] ([description])

**Secondary Location:** [Supporting files] Lines [XX-XX] ([description])

**External Dependencies:** [External systems/controls] for [purpose]
```

---

## Advanced Component Template (For Complex Components)

```markdown
## X.X {COMPLEX_COMPONENT_NAME}

### X.X1 Field Specifications
[Standard field specifications - same as basic template]

### X.X2 Complete Option Set
[Standard option documentation - same as basic template]

### X.X3 Conditional Visibility

**Visible When:** [Conditions for component visibility]
**Hidden When:** [Conditions for component hiding]

### X.X4 User Selections/User Interactions
[Standard user interaction documentation]

### X.X5 Application Page Requirements
[For endorsements that trigger additional data collection on the Application page]

When the [endorsement] checkbox is selected, the Application page displays a "[Section Name]" section where users must add individual records.

Each [record type] requires:
- **[Field 1]** ([Required/Optional]) - [Description and validation requirements]
- **[Field 2]** ([Required/Optional]) - [Description and validation requirements]

**Validation Requirements:**
- If [field] is blank, validation error displays: **"Missing [Field Name]"**
- [Additional validation rules as applicable]

### X.X6 Data Storage
[Standard data storage documentation]

### X.X7 Conditional Validation Behavior

**Business Rule Enforced:**
- **Condition:** [Trigger condition]
- **System Response:** [Automatic system behavior]

**[Validation Type] Logic:**
1. [Step 1]
2. [Step 2]
3. [Step 3]

### X.X8 UI Alert Messages
[Standard alert documentation]

### X.X9 Source Code Details
[Standard source code documentation]
```

---

## Example: General Information Field

```markdown
## 1.1 {Primary Coverage Limit Field}

### 1.11 Field Specifications

- **Field Type:** Dropdown selection
- **Business Label:** "{Field Label Text}"
- **Position:** General Information section, Policy Level Coverages page
- **Required Status:** Required - cannot be left blank

### 1.12 Complete Option Set

**Available Options ({X} total user-accessible options):**
- **{Option 1}** (Value: {Value}) - {Description if applicable}
- **{Option 2}** (Value: {Value}) - Default selection
- **{Option 3}** (Value: {Value}) - {Description if applicable}
- **{Option 4}** (Value: {Value}) - {Description if applicable}

**EXTRACTION VERIFICATION:**
- **Source:** DiamondStaticData.xml, Lines {XX-XX} (or relevant source)
- **Excluded:** {N} options marked ignoreForLists="Yes"
- **Method:** Complete extraction verification applied
- **Count Verified:** {X} user-accessible options confirmed

**Selection Impact Analysis:**
- **Field Validation:** Required field validation prevents form submission if not selected
- **Data Storage:** Selected value is stored in {FieldName} field

### 1.13 {Special Validation Logic Section}

**Business Rule:** {Description of any special business rules that apply}

**Automatic Conversion Behavior:** (if applicable)
- **When {condition} is selected:** System automatically converts to {result} under {specific conditions}
- **Conversion Trigger:** When {trigger condition} is met
- **User Experience:** Selection changes automatically with alert notification

**Validation Alert:** (if applicable)
- **Alert Text:** **"{Exact alert message text}"**
- **Trigger:** When {specific trigger condition} occurs

### 1.14 User Selections/User Interactions

When users access the Policy Level Coverages page, the {field name} dropdown defaults to "{default selection}" selection.

Users can change the selection to any of the {X} available options which stores the selected {FieldName} value.

The field cannot be left blank - form validation prevents saving without a selection.

### 1.15 Data Storage

The selected {field description} value ({FieldName}) is stored on {storage location description}.

### 1.16 Source Code Details
**Primary Location:** {MainFile}.{extension} Lines {XX-XX} ({description}), {MainControl}.ascx.vb Lines {XX-XX} ({method description})

**Secondary Location:** {SupportingFile}.js {MethodName} method

**External Dependencies:** {ExternalSystem} for {purpose}
```

---

## Example: Endorsement Component

```markdown
## 2.1 {Endorsement Name} Endorsement

### 2.11 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** "{Endorsement Full Name} ({Form Code})({State Abbreviations})"
- **Position:** Endorsements section
- **Required Status:** Optional (user choice)
- **State Availability:** Available for {applicable states} states

### 2.12 User Selections/User Interactions

When the endorsement checkbox for "{Endorsement Name}" is selected, the system {describes system behavior in business terms}.

The checkbox selection is stored immediately and applies to the {storage target description}.

When the checkbox is unchecked, the system displays a deselection confirmation dialog before clearing any related data and removing the coverage from the policy.

### 2.13 UI Alert Messages

**Alert 1: {Alert Type}**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User selects {endorsement name} checkbox
- **Alert Text:** **"{Exact alert message text}"**

**Alert 2: Deselection Confirmation Dialog**
- **Location:** Policy Level Coverages page, Endorsements section
- **Trigger:** User unchecks {endorsement name} checkbox
- **Alert Text:** **"Are you sure you want to delete this coverage?"**

### 2.14 Data Storage

The checkbox selection stores {StorageFieldName} flag on the {StorageLocation}.

### 2.15 Source Code Details
**Primary Location:** {MainControl}.ascx.vb Lines {XX-XX} ({method description}), Lines {XX-XX} (Save method)

**Secondary Location:** {SupportingFile}.js {FunctionName} function Lines ~{XX-XX} (deselection confirmation dialog), {specific handling}

**External Dependencies:** {ExternalSystem} for {purpose}
```

---

## Section Organization Guidelines

### Major Section Patterns

**1.0 GENERAL INFORMATION FIELDS**
- Individual fields/dropdowns that configure basic policy parameters
- Examples: Liability Limits, Experience Modification, Effective Dates

**2.0 ENDORSEMENT COVERAGES**  
- Individual endorsement checkboxes and related fields
- Examples: Waivers, Exclusions, Additional Coverages

**3.0 INTEGRATED COMPONENTS**
- Complex multi-part components embedded in the page
- Examples: Location Management, Classification Management

**4.0 EVIDENCE AUDIT TRAIL**
- Summary section with methodology and scope documentation

---

## Mandatory Subsections by Component Type

### Simple Fields (Dropdowns, Text Inputs)
**Required Subsections:**
- Field Specifications
- Complete Option Set (for dropdowns) OR Input Requirements (for text)
- User Selections/User Interactions
- Data Storage
- UI Alert Messages (if applicable)
- Source Code Details

### Complex Fields (Conditional Behavior)
**Required Subsections:**
- Field Specifications
- Complete Option Set
- Conditional Validation Behavior (new section)
- User Selections/User Interactions
- Data Storage
- UI Alert Messages (if applicable)
- Source Code Details

### Endorsement Components
**Required Subsections:**
- Field Specifications
- User Selections/User Interactions
- Data Storage
- UI Alert Messages (if applicable)
- Informational Guidance (if applicable)
- Source Code Details

### Complex Endorsements (Progressive Disclosure)
**Required Subsections:**
- Field Specifications
- Conditional Visibility (if state-dependent)
- Complete Option Set (for progressive fields)
- User Selections/User Interactions
- **Cross-System Integration Analysis** (MANDATORY - verify complete workflow)
- Application Page Requirements (when integration analysis confirms Application page effects)
- Data Storage
- UI Alert Messages
- Source Code Details

### ALL Endorsement Components (MANDATORY VERIFICATION)
**Cross-System Integration Analysis Requirements:**
- **Save Method Coverage Flags**: Document all Has* properties set during save
- **Application Page Integration**: Verify ctl_AppSection_[LOB].ascx.vb logic for coverage flag usage
- **Named Individual Mapping**: Document enum values determining Application page behavior
- **Complete Workflow Evidence**: Provide source evidence for entire integration chain
- **Integration Impact**: Document what Application page sections appear based on endorsement selection

**MANDATORY APPLICATION PAGE INTEGRATION ANALYSIS:**

**SYSTEMATIC VERIFICATION PROTOCOL** (Apply to ALL endorsements):
1. **Save Logic Tracing**: Examine ctl_[LOB]_Coverages.ascx.vb Save() method for coverage flag assignments
2. **Integration Verification**: Check ctl_AppSection_[LOB].ascx.vb Populate() method for coverage flag usage
3. **Enum Mapping Analysis**: Document NIType_Enum or similar mappings for Named Individual types
4. **Complete Workflow Documentation**: Trace checkbox → save → flag → Application integration

**When to Include Application Page Requirements:**
- **ANY endorsement that sets coverage flags** (Has* properties) during save processing
- **ANY endorsement verified to trigger Application page sections** through ctl_AppSection_[LOB].ascx.vb logic
- **ANY endorsement that creates Named Individual requirements** via enum mappings
- **NEVER assume endorsement is "checkbox only" without complete integration verification**

**CRITICAL FAILURE PREVENTION:**
- If one endorsement triggers Application functionality, systematically verify ALL endorsements
- Apply identical analysis methodology to all checkbox components
- Document integration evidence for ALL endorsements, not assumptions
- Reject analysis that lacks complete cross-system workflow tracing

---

## Language Guidelines

### ✅ Business-Friendly Language
- "When users select the dropdown"
- "The system stores the selection"
- "The checkbox becomes visible"
- "Form validation prevents saving"
- "Users must enter a value"

### ❌ Technical Method Calls
- `CheckWaiverOfSubro()` method calls
- `govStateQuote.HasWaiverOfSubrogation` properties  
- `ValidateControl()` function references
- Technical property assignments

### Alert Text Format
- Always use: **"Exact alert message text"** (bold and quoted)

### Error Message Format
- Always use: **"Missing Field Name"** (bold and quoted)

---

## Quality Standards

### Component Completeness Requirements
- ✅ Each individual component receives its own numbered section
- ✅ All applicable subsections included per component type
- ✅ Components kept together as complete units
- ✅ No component information scattered across multiple sections

### Documentation Standards
- ✅ Business-friendly language throughout
- ✅ Source code evidence for all claims
- ✅ Complete option documentation (no "various options available")
- ✅ UI Alert Messages section when alerts exist
- ✅ Hierarchical numbering pattern (X.X1, X.X2, etc.)

### Source Code Format
- ✅ Primary Location/Secondary Location/External Dependencies (separate lines)
- ✅ Specific line references with descriptions
- ✅ File names with context descriptions

---

**Template Creation Date:** Current
**Based On:** Proven individual component documentation structure
**Purpose:** Standardize individual component organization pattern for all LOB policy level coverage analyses
**Template Version:** 1.0
**Cross-LOB Compatibility:** Designed for reuse across WCP, CGL, BOP, CPP, CA, and other LOBs