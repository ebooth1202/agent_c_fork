# CAP Requirements Transformation Guide
## Converting Extracted Requirements to Client-Friendly Format

**Version:** 1.0  
**Date:** 2024-12-19  
**Purpose:** Reusable guide for transforming technical requirements documentation into client-friendly, page-organized format with consistent ID system and business language.

---

## Table of Contents

1. [Overview & Goals](#overview--goals)
2. [Source & Output Documents](#source--output-documents)
3. [Document Structure](#document-structure)
4. [ID Assignment System](#id-assignment-system)
5. [Field Component Template](#field-component-template)
6. [Formatting Rules](#formatting-rules)
7. [Mapping from Source Document](#mapping-from-source-document)
8. [Transformation Process](#transformation-process)
9. [Complete Examples](#complete-examples)
10. [Quality Checklist](#quality-checklist)
11. [HTML Generation](#html-generation)

---

## Overview & Goals

### Purpose
This guide provides detailed instructions for transforming extracted requirements documentation into a client-deliverable format that:
- Organizes by page workflow (Coverage → Vehicles → Drivers → Application)
- Uses consistent ID system with meaningful prefixes
- Employs business-friendly language (no technical jargon)
- Shows clear parent/child dependencies
- Traces downstream impacts across pages
- Consolidates rules in dedicated section

### Target Audience
- Client stakeholders who need to understand system behavior
- Business analysts reviewing requirements
- Implementation teams using requirements for development
- QA teams creating test scenarios

### Key Principles
- **Business Language Only:** No CSS classes, helper methods, technical implementation details
- **ID-First Referencing:** Always use `ID-XXX: Name` format, never `Name (ID-XXX)`
- **Clear Dependencies:** Show parent/child relationships with IDs only in dependency section, details in impacts section
- **Page Organization:** Group by workflow page, not by technical module
- **Traceability:** Every requirement has unique ID, source code references preserved

---

## Source & Output Documents

### Source Document
**File:** `//ifi/final_requirements/cap_policy_level_coverages_requirements.md`

**Current Structure:**
- Section 1.0: GENERAL INFORMATION FIELDS
- Section 2.0: POLICY LEVEL COVERAGES
- Section 3.0: INTEGRATED COMPONENTS
- Section 4.0: EVIDENCE AUDIT TRAIL

**Characteristics:**
- Organized by technical section, not workflow page
- Uses X.X numbering system (2.1, 2.2, 2.3, etc.)
- Contains technical details (CSS classes, helper methods)
- Parent/child relationships not clearly highlighted
- Downstream impacts scattered across sections

### Output Document
**File:** `cap_requirements_viewer.md` (for HTML generation)

**Target Structure:**
- Overview & ID Key
- Coverage Page (COV-XXX)
- Vehicles Page (VEH-XXX)
- Drivers Page (DRV-XXX)
- Application Page (APP-XXX)
- Rules (RUL-XXX, RAT-XXX, INT-XXX, NAV-XXX)

**Characteristics:**
- Organized by page workflow
- Uses meaningful prefix-based IDs (COV-001, VEH-001, etc.)
- Business-friendly language only
- Clear parent/child dependencies
- Downstream impacts consolidated per requirement
- All validation/rating/integration rules in dedicated section

---

## Document Structure

### HTML TOC Structure

```
Overview
├─ Purpose & Workflow
├─ ID Key (All Prefixes Explained)
└─ Dependency Types

Coverage Page
├─ COV-001: [Field Name]
├─ COV-002: [Field Name]
├─ COV-003: [Field Name] (child of COV-002)
├─ COV-004: [Field Name] (child of COV-003)
└─ [etc.]

Vehicles Page
├─ VEH-001: [Field Name]
├─ VEH-002: [Field Name]
└─ [etc.]

Drivers Page
├─ DRV-001: [Field Name]
├─ DRV-002: [Field Name]
└─ [etc.]

Application Page
├─ APP-001: [Field Name]
├─ APP-020: [Field Name]
└─ [etc.]

Rules
├─ Validation Rules (RUL-XXX)
│  ├─ RUL-001: [Rule Name]
│  └─ [etc.]
├─ Rating Rules (RAT-XXX)
│  ├─ RAT-010: [Rule Name]
│  └─ [etc.]
├─ Integration Points (INT-XXX)
│  └─ INT-010: [Integration Name]
└─ Navigation Rules (NAV-XXX)
   └─ NAV-001: [Navigation Rule]
```

### Page Organization Logic

**Coverage Page:** All fields visible on the Policy Level Coverages page where users configure policy-level coverage selections, endorsements, and specialized coverages.

**Vehicles Page:** All fields on the Quote Vehicle page where users add vehicles, enter VIN numbers, configure class codes, and set vehicle-level coverages.

**Drivers Page:** All fields where users add drivers and enter driver information (name, birth date, license details).

**Application Page:** All fields on the Application page where final validation occurs, VIN lookup executes, ISO symbols are configured, and quote finalizes before rating.

**Rules:** Consolidated section for all validation rules (RUL-XXX), rating/calculation logic (RAT-XXX), integration points (INT-XXX), and navigation/workflow rules (NAV-XXX).

---

## ID Assignment System

### Page-Based Prefixes

| Prefix | Page | Description | ID Range |
|--------|------|-------------|----------|
| **COV-XXX** | Coverage Page | Policy-level coverages, endorsements, specialized coverages | COV-001 onwards |
| **VEH-XXX** | Vehicles Page | Vehicle entry, VIN, class codes, vehicle-level coverages | VEH-001 onwards |
| **DRV-XXX** | Drivers Page | Driver information, license details | DRV-001 onwards |
| **APP-XXX** | Application Page | Final consolidation, VIN lookup, ISO symbols, validation | APP-001 onwards |

### Cross-Cutting Prefixes

| Prefix | Category | Description | ID Range |
|--------|----------|-------------|----------|
| **RUL-XXX** | Validation Rules | Cross-field validation, business rule enforcement | RUL-001 onwards |
| **RAT-XXX** | Rating/Calculation | Premium calculations, deductible minimums, rating logic | RAT-001 onwards |
| **INT-XXX** | Integration | VIN lookup, RACA symbols, external API calls | INT-001 onwards |
| **NAV-XXX** | Navigation/Workflow | Page transitions, button behavior, workflow routing | NAV-001 onwards |

---

### ID Assignment Rules

#### Rule 1: Sequential Assignment Within Prefix
Assign IDs sequentially within each prefix category in the order fields appear in the source document.

**Example:**
- COV-001: First field on Coverage Page
- COV-002: Second field on Coverage Page
- COV-003: Third field on Coverage Page
- ...and so on

#### Rule 2: Parent-Child Immediate Grouping
When a field has progressive disclosure children (checkbox reveals sub-fields, dropdown shows dependent fields), assign child IDs IMMEDIATELY after the parent ID.

**Example - Parent with Children:**
```
COV-010: Enhancement Endorsement (parent checkbox)
COV-011: Blanket Waiver of Subrogation (child - depends on COV-010)
COV-012: Next independent field (not related to COV-010)
```

**Example - Parent with Multiple Children:**
```
COV-020: Hired/Borrowed/Non-Owned (parent checkbox)
COV-021: Non-Ownership Liability (child - revealed by COV-020)
COV-022: Number of Employees (child - revealed by COV-021)
COV-023: Extended Non-Owned Liability (child - revealed by COV-021)
COV-024: Hired/Borrowed Liability (child - revealed by COV-020)
COV-025: Hired Car Physical Damage (child - revealed by COV-024)
COV-026: Comprehensive Dropdown (child - revealed by COV-025)
COV-027: Collision Dropdown (child - revealed by COV-025)
COV-028: Next independent field (not related to COV-020)
```

**Why:** ID proximity visually indicates parent-child hierarchy. COV-021, COV-022, COV-023 immediately following COV-020 shows they are children of COV-020.

#### Rule 3: No Reserved ID Blocks
DO NOT reserve ID ranges for specific feature types. Assign IDs strictly in sequential order as fields are encountered.

**❌ WRONG (Reserved Blocks):**
```
COV-001 to COV-009: Reserved for Liability fields
COV-010 to COV-019: Reserved for UMPD fields
COV-020 to COV-029: Reserved for Medical Payments
```

**✅ CORRECT (Sequential with Parent-Child Grouping):**
```
COV-001: Liability/UM/UIM (Combined) - encountered first
COV-002: Liability (Separate) - encountered second
COV-003: UM Limit (child of COV-002)
COV-004: UIM Display (child of COV-003)
COV-005: UMPD Illinois - encountered next
COV-006: UMPD Indiana (parent)
COV-007: UMPD Deductible Options (child of COV-006)
COV-008: Medical Payments (parent) - encountered next
COV-009: Medical Payments Limit (child of COV-008)
```

#### Rule 4: Cross-Cutting IDs Assigned During Consolidation
Validation rules (RUL-XXX), rating rules (RAT-XXX), integration points (INT-XXX), and navigation rules (NAV-XXX) are assigned IDs when consolidating the Rules section at the end of transformation.

**Process:**
1. Transform all page-based fields first (COV, VEH, DRV, APP)
2. Extract all validation logic referenced across fields
3. Assign RUL-XXX IDs sequentially (RUL-001, RUL-002, etc.)
4. Extract all rating/calculation logic
5. Assign RAT-XXX IDs sequentially
6. Extract all integration points
7. Assign INT-XXX IDs sequentially
8. Extract all navigation/workflow logic
9. Assign NAV-XXX IDs sequentially

---

### ID Assignment Examples

#### Example 1: Simple Sequential Fields (No Children)
```
Source Field Order:
1. Farm Pollution Liability (checkbox)
2. Ohio Business Type Question 1 (checkbox)
3. Ohio Business Type Question 2 (checkbox)

ID Assignment:
COV-080: Farm Pollution Liability
COV-081: Ohio Business Type - Sale of Vehicles
COV-082: Ohio Business Type - Repair Shops
```

#### Example 2: Parent with Single Child
```
Source Field Order:
1. UMPD Coverage Indiana (checkbox)
2. UMPD Deductible Options (dropdown - revealed by checkbox)

ID Assignment:
COV-006: UMPD Coverage (Indiana) - Parent checkbox
COV-007: UMPD Deductible Options (Indiana) - Child dropdown, IMMEDIATELY after
```

#### Example 3: Parent with Multiple Nested Children
```
Source Field Order:
1. Hired/Borrowed/Non-Owned (parent checkbox)
   - Reveals 2 sub-sections:
     A. Non-Ownership Liability (checkbox)
        - Reveals: Number of Employees (textbox)
        - Reveals: Extended Non-Owned Liability (dropdown)
     B. Hired/Borrowed Liability (checkbox)
        - Reveals: Hired Car Physical Damage (checkbox)
          - Reveals: Comprehensive (dropdown)
          - Reveals: Collision (dropdown)

ID Assignment:
COV-020: Hired/Borrowed/Non-Owned (parent)
COV-021: Non-Ownership Liability (child of COV-020)
COV-022: Number of Employees (child of COV-021)
COV-023: Extended Non-Owned Liability (child of COV-021)
COV-024: Hired/Borrowed Liability (child of COV-020)
COV-025: Hired Car Physical Damage (child of COV-024)
COV-026: Comprehensive Dropdown (child of COV-025)
COV-027: Collision Dropdown (child of COV-025)
```

**Rationale:** All children follow immediately after their parent, preserving hierarchy through ID proximity.

---

## Field Component Template

### Complete Template Structure

```markdown
# [ID-XXX]: [Field Name]

**Page:** [Coverage Page | Vehicles Page | Drivers Page | Application Page]  
**Section:** [Section name on page]  
**Field Type:** [Dropdown | Checkbox | Text Field | etc.]  
**Control ID:** `[controlId]`  
**Required:** [Yes | No | Conditional]  
**Display Mode:** [If applicable - Combined/Separate, etc.]

---

## Field Specifications

**Business Label:** "[Label as shown to user]"

**Available Options:** [If dropdown/radio - list all options]
- Option 1
- Option 2
- Option 3

**Default Value:** [Default selection or "No default - user must select"]

**Description:**  
[1-2 sentence plain language description of what this field is and why it exists]

**Display Condition:** [If applicable]  
[Describe when field is visible vs. hidden - use business language, not technical method names]

---

## Parent Dependencies

**Intra-Page ([Page Name]):**
- [ID-XXX]: [Field Name]
- [ID-XXX]: [Field Name]
- OR: None - This is a root-level field

**Inter-Page (Prior Pages):**
- [ID-XXX]: [Field Name]
- OR: None - No prior page dependencies

---

## Child Dependencies

**Intra-Page ([Page Name]):**
- [ID-XXX]: [Field Name]
- [ID-XXX]: [Field Name]
- OR: None - This field does not reveal other fields

**Inter-Page (Downstream Pages):**
- [ID-XXX]: [Field Name]
- [ID-XXX]: [Field Name]
- OR: None - No downstream field dependencies

---

## Immediate Impacts ([Current Page Name])

### [Impact Category 1]
**Trigger:** [When does this happen]  
**Action:** [What the system does]  
**User Must:** [What user action is required]  
**Rule Reference:** [RUL-XXX if applicable]

### [Impact Category 2]
**Behavior:** [Describe the behavior]  
**Logic:** [How it works in business terms]

### [Impact Category 3]
**When Visible:** [Condition]  
**When Hidden:** [Condition]  
**Determination:** [How system decides - business language]

---

## Downstream Impacts

### [Next Page Name]
**Impact:** [Description of impact on this page, or "None" if no impact]

---

### [Another Page Name]

#### [ID-XXX]: [Related Field/Function Name]
**Impact:** [Full description of impact]  
**[Additional Context]:** [Details specific to this impact - symbols, messages, validation type, etc.]  
**User Action:** [What user does in response]  
**Logic:** [How it works]  
**Trigger:** [When it occurs]

#### [ID-XXX]: [Another Related Field/Function Name]
**Impact:** [Full description]  
**[Additional Context]:** [Details]

---

### Rating & Calculation

#### [RAT-XXX]: [Calculation Name]
**Impact:** [Description of calculation impact]  
**Rating Logic:** [How calculation works in business terms]  
**Critical for:** [Why this matters]

---

### Policy Documents
**Impact:** [Description of how field appears on dec page, policy jacket, etc.]  
**Display:** [What gets printed/shown]

---

## Alerts & Messages

### Alert 1: [Alert Name]
**Type:** [Validation Error | Informational | Warning]  
**Location:** [Page - Section]  
**Trigger:** [When alert displays]  
**Message:** *"[Exact message text in quotes and italics]"*  
**User Action Required:** [What user must do]  
**Related Rule:** [RUL-XXX if applicable]

### Alert 2: [Another Alert Name]
**Type:** [Type]  
**Location:** [Location]  
**Trigger:** [Trigger]  
**Message:** *"[Message text]"*  
**User Action Required:** [Action]  
**Related Rule:** [Rule ID]

---

## State-Specific Variations

### [State 1] ([Abbreviation])
[Description of state-specific behavior]

### [State 2] ([Abbreviation])
[Description of state-specific behavior]

### [State 3] ([Abbreviation])
[Description of state-specific behavior]

**OR:** None - Behavior is universal across all states

---

## Business Rules

### BR-XXX: [Rule Name]
**Rule:** [Statement of business rule]  
**Purpose:** [Why this rule exists]  
**When Applied:** [Conditions when rule applies]  
**Enforcement:** [How system enforces - validation error, informational, auto-correction, etc.]

### BR-XXX: [Another Rule Name]
**Rule:** [Statement]  
**Purpose:** [Purpose]  
**When Applied:** [Conditions]

---

## Data Storage

**Property Name:** `[PropertyName]`  
**Storage Level:** [Quote object | Vehicle object | Driver object | Policy-level]  
**Data Type:** [String | Numeric | Boolean | Date]

**On Save:**  
[Description of what happens when field value is saved]

**On Page Load:**  
[Description of how field value is retrieved and displayed]

---

## Source Code References

**Primary Location:**  
File: `[filename]` Lines [X-Y]  
Description: [Brief description of what's in this location]

**Secondary Location:**  
File: `[filename]` Lines [X-Y]  
Description: [Brief description]

**Configuration:**  
File: `[filename]` Lines [X-Y]  
Description: [Brief description]

**OR:** External Dependencies: [Note about helpers, integrations, etc.]
```

---

### Required Sections (Always Include)
1. Header (ID and Field Name)
2. Metadata Block (Page, Section, Type, Control ID, Required)
3. Field Specifications
4. Parent Dependencies
5. Child Dependencies
6. Immediate Impacts
7. Downstream Impacts
8. Alerts & Messages
9. State-Specific Variations (or "None")
10. Business Rules
11. Data Storage
12. Source Code References

### Optional Sections (Include If Applicable)
- Display Mode (for fields with mode variations)
- Display Condition (for conditionally visible fields)

### Sections to EXCLUDE (Never Include)
- ❌ CSS Classes
- ❌ Technical helper method names (use business description instead)
- ❌ "Related Requirements" section
- ❌ "Testing Considerations" section
- ❌ Detailed code implementation logic

---

## Formatting Rules

### Rule 1: ID-First Format (CRITICAL!)

**Always use:** `ID-XXX: Name`  
**Never use:** `Name (ID-XXX)`

**Apply everywhere:**

#### Section Headers
```markdown
✅ CORRECT:
#### APP-020: ISO Symbol Matrix Configuration

❌ WRONG:
#### ISO Symbol Matrix Configuration (APP-020)
```

#### Dependency Lists
```markdown
✅ CORRECT:
**Child Dependencies:**
- COV-011: Blanket Waiver of Subrogation
- APP-020: ISO Symbol Matrix Configuration

❌ WRONG:
**Child Dependencies:**
- Blanket Waiver of Subrogation (COV-011)
- ISO Symbol Matrix Configuration (APP-020)
```

#### Inline References in Narrative Text
```markdown
✅ CORRECT:
For quotes with multistate-capable effective dates, see COV-002: Liability Limit (Separate Mode) for details.

❌ WRONG:
For quotes with multistate-capable effective dates, see Liability Limit (Separate Mode - COV-002) for details.
```

#### Alert References
```markdown
✅ CORRECT:
**Related Rule:** RUL-001: Required Field Validation

❌ WRONG:
**Related Rule:** Required Field Validation (RUL-001)
```

#### In Downstream Impacts Section
```markdown
✅ CORRECT:
#### RAT-010: Liability Premium Calculation
**Impact:** The selected limit determines...

❌ WRONG:
#### Liability Premium Calculation (RAT-010)
**Impact:** The selected limit determines...
```

**Exception:** In conversational sentences where the ID is parenthetical clarification, ID-first may be awkward. In these cases, use natural language with ID at end:
```markdown
✅ ACCEPTABLE:
The system displays an umbrella eligibility message (see APP-025: Umbrella Eligibility Validation) when applicable.
```

But prefer restructuring to use ID-first when possible:
```markdown
✅ BETTER:
See APP-025: Umbrella Eligibility Validation for umbrella eligibility message details.
```

---

### Rule 2: Business-Friendly Language Only

**Remove technical implementation details and replace with business descriptions.**

#### Technical Method Names
```markdown
❌ WRONG:
Display Condition: Uses IFM.VR.Common.Helpers.MultiState.General.IsMultistateCapableEffectiveDate() method to determine display mode

✅ CORRECT:
Display Condition: The system automatically determines display mode based on quote effective date and state configuration.
```

#### CSS Classes and Control Styling
```markdown
❌ WRONG:
**CSS Class:** CAPCOVMediumControl (width: 60%)
**Background Color:** Light gray (#F0F0F0) when read-only

✅ CORRECT:
[Omit CSS details entirely, or if styling is relevant to user experience:]
**Display:** Read-only fields appear with gray background to indicate no user input required
```

#### AutoPostBack Events
```markdown
❌ WRONG:
**Control fires AutoPostBack event handler txtExpMod_TextChanged on value change**

✅ CORRECT:
**Behavior:** When user changes Experience Modification value, system immediately updates dependent fields
```

#### Validation Method Calls
```markdown
❌ WRONG:
Validation executed via CAPDriverListHelper.GetDriversFromForm() which removes incomplete drivers

✅ CORRECT:
**Driver Validation:** System automatically removes incomplete drivers before rating. Drivers must have First Name, Last Name, Birth Date, License Number, and License State to be included.
```

---

### Rule 3: Dependencies Section - IDs and Names Only

**The Parent Dependencies and Child Dependencies sections list IDs and names ONLY. Do NOT include:**
- Relationship descriptions
- Impact details
- Validation logic
- Messages
- Trigger conditions

**Those details go in Downstream Impacts section.**

#### Parent Dependencies Example
```markdown
✅ CORRECT:
## Parent Dependencies

**Intra-Page (Coverage Page):**
- COV-010: Enhancement Endorsement

**Inter-Page (Prior Pages):**
- None

---

❌ WRONG:
## Parent Dependencies

**Intra-Page (Coverage Page):**
- COV-010: Enhancement Endorsement
  - Relationship: Must be checked before this field can be selected
  - Validation: System displays error if this is checked without COV-010
  - Message: "Blanket Waiver cannot be selected unless Enhancement is selected"
```

**Why:** Relationship details belong in "Immediate Impacts" or "Downstream Impacts" sections with full context.

#### Child Dependencies Example
```markdown
✅ CORRECT:
## Child Dependencies

**Intra-Page (Coverage Page):**
- COV-021: Non-Ownership Liability
- COV-024: Hired/Borrowed Liability

**Inter-Page (Downstream Pages):**
- APP-020: ISO Symbol Matrix Configuration
- RAT-015: Hired/Non-Owned Premium Calculation

---

❌ WRONG:
## Child Dependencies

**Intra-Page (Coverage Page):**
- COV-021: Non-Ownership Liability - Checkbox reveals Number of Employees field which is required
- COV-024: Hired/Borrowed Liability - Checkbox reveals Hired Car Physical Damage sub-section

**Inter-Page (Downstream Pages):**
- APP-020: ISO Symbol Matrix Configuration - Symbol 1 informational message displays
- RAT-015: Hired/Non-Owned Premium Calculation - Uses Number of Employees value for premium
```

**Keep it simple:** Just ID and name. Details go in impact sections.

---

### Rule 4: Downstream Impacts - All Details Here

**This is where ALL the details go:**
- Full descriptions of impacts
- Validation logic
- Messages and alerts
- Trigger conditions
- User actions required
- Business logic explanations
- Coverage symbols
- Rating calculations

**Organization:**
1. By destination page (Vehicles Page, Drivers Page, Application Page)
2. Then by functional category (Rating & Calculation, Policy Documents)
3. Each subsection uses ID-first header for specific impact

#### Structure Example
```markdown
## Downstream Impacts

### Vehicles Page
**Impact:** None - Vehicle page selections are independent of this coverage selection

---

### Drivers Page
**Impact:** None - Driver page selections are independent of this coverage selection

---

### Application Page

#### APP-020: ISO Symbol Matrix Configuration
**Impact:** The selected liability limit determines the applicability of the Liability coverage row in the ISO Symbol Matrix.

**Coverage Symbols Available:** Symbols 1, 2, 3, 4, 7, 8, 9

**User Action:** On the Application page, user selects which ISO symbols apply to Liability coverage based on which vehicles/autos should be covered.

**Symbol Definitions:**
- Symbol 1: Any Auto (owned, hired, non-owned)
- Symbol 2: Owned Autos Only
- Symbol 3: Owned Private Passenger Autos Only
- Symbol 4: Owned Autos Other Than Private Passenger Autos
- Symbol 7: Specifically Described Autos
- Symbol 8: Hired Autos Only
- Symbol 9: Non-Owned Autos Only

#### APP-025: Umbrella Eligibility Validation
**Impact:** If the quote includes Farm Umbrella or Commercial Umbrella coverage, the system displays minimum liability limit requirements on the Application page.

**Informational Message Displayed:**  
*"We require a minimum combined single liability limit of: $300,000 when quoting a farm umbrella and $500,000 when quoting a commercial umbrella."*

**Validation Type:** Informational guidance only - no hard validation error

**User Action:** Review guidance to ensure selected limit meets umbrella requirements

**Farm Umbrella Minimum:** $300,000  
**Commercial Umbrella Minimum:** $500,000

---

### Rating & Calculation

#### RAT-010: Liability Premium Calculation
**Impact:** The selected limit determines which liability premium tier applies to the quote.

**Rating Logic:**  
System uses the selected limit value to look up the appropriate premium rate from the rating tables. Higher limits result in higher liability premiums.

**Critical for:** Premium calculation, quote pricing, policy issuance

---

### Policy Documents
**Impact:** The selected limit appears on the policy declarations page for all three coverage types.

**Dec Page Display:**
- Liability Limit: [Selected Value]
- Uninsured Motorist (UM): [Selected Value]
- Underinsured Motorist (UIM): [Selected Value]
```

---

### Rule 5: State-Specific Variations Format

**List variations by state abbreviation with clear descriptions.**

#### When States Differ
```markdown
## State-Specific Variations

### Indiana (IN)
Combined mode display (non-multistate quotes). UMPD coverage handled via separate checkbox mode with $0 or $300 deductible options (see COV-006: UMPD Coverage Indiana).

### Illinois (IL)
Combined mode display (non-multistate quotes). UMPD coverage fixed at $15,000 limit with no user selection required. Illinois automatically includes UM/UIM with Hired/Borrowed/Non-Owned coverage per state statute.

### Ohio (OH)
Combined mode display (non-multistate quotes). Standard behavior with no state-specific variations. Business type disclosure questions apply separately (see COV-090: Ohio Business Type Questions).

### Multistate-Capable Quotes
For quotes with multistate-capable effective dates, see separate mode requirements: COV-002: Liability Limit (Separate Mode), COV-003: UM Limit (Separate Mode), COV-004: UIM Display (Separate Mode).
```

#### When No State Variations
```markdown
## State-Specific Variations

None - Behavior is universal across all states (Indiana, Illinois, Ohio)
```

---

### Rule 6: Business Rules Format

**Each business rule gets BR-XXX identifier and structured description.**

```markdown
## Business Rules

### BR-001: Combined Limit Application
**Rule:** A single user selection sets Liability, UM, and UIM to the same value.

**Purpose:** Simplifies coverage selection for single-state quotes by eliminating the need for three separate dropdown selections.

**When Applied:** Non-multistate quotes only

**Enforcement:** System automatically applies selected limit to all three coverage types upon save

### BR-002: Multistate Display Logic
**Rule:** The system automatically determines whether to display combined mode or separate mode based on the quote's effective date.

**Display Combined Mode When:** Effective date is NOT multistate-capable

**Display Separate Mode When:** Effective date IS multistate-capable (Indiana, Illinois, Ohio quotes with qualifying dates)

**Purpose:** Provides appropriate UI for single-state vs. multi-state quote scenarios

**Determination Method:** System evaluates effective date against multistate configuration rules
```

---

### Rule 7: No Duplication Between Immediate Impacts and Alerts & Messages (CRITICAL!)

**If validation details are documented in Alerts & Messages section, DO NOT repeat them in Immediate Impacts section.**

#### The Rule:

**Immediate Impacts section should contain ONLY:**
- Progressive disclosure behavior (checkbox reveals fields)
- Display logic (when field is visible/hidden)
- Cross-field interactions that are NOT validation errors
- Auto-population behavior
- Calculation triggers
- System behavior changes

**Immediate Impacts should NOT contain:**
- ❌ Validation error details (these go in Alerts & Messages)
- ❌ Alert messages (these go in Alerts & Messages)
- ❌ User action required to fix errors (these go in Alerts & Messages)
- ❌ Exact trigger conditions for validation (these go in Alerts & Messages)

**If validation exists, use this format in Immediate Impacts:**
```markdown
## Immediate Impacts (Page Name)

See Alerts & Messages below for validation details.

### [Other Non-Validation Impact]
**Behavior:** [Description]
```

#### Example - WRONG (Duplication):

```markdown
## Immediate Impacts (Vehicles Page)

### Required Field Validation
**Trigger:** User attempts to save vehicle without entering VIN  
**Action:** Validation error prevents save  
**User Must:** Enter 17-character VIN  
**Rule Reference:** RUL-007: VIN Number Required

### Format Validation
**Trigger:** User enters VIN with incorrect length (not 17 characters)  
**Action:** Format validation error displays  
**User Must:** Correct VIN to exactly 17 alphanumeric characters  
**Rule Reference:** RUL-007: VIN Number Required

---

## Alerts & Messages

### Alert 1: Required Field Validation
**Type:** Validation Error  
**Location:** Vehicles Page - Vehicle Information section  
**Trigger:** User attempts to save vehicle without entering VIN  
**Message:** *"VIN Number is required"*  
**User Action Required:** Enter 17-character VIN  
**Related Rule:** RUL-007: VIN Number Required

### Alert 2: VIN Format Validation
**Type:** Validation Error  
**Location:** Vehicles Page - Vehicle Information section  
**Trigger:** User enters VIN with length ≠ 17 characters  
**Message:** *"VIN must be exactly 17 characters"*  
**User Action Required:** Correct VIN to proper length  
**Related Rule:** RUL-007: VIN Number Required
```

**WHY THIS IS WRONG:** Validation details appear in BOTH sections - complete duplication.

---

#### Example - CORRECT (No Duplication):

```markdown
## Immediate Impacts (Vehicles Page)

See Alerts & Messages below for validation details.

---

## Alerts & Messages

### Alert 1: Required Field Validation
**Type:** Validation Error  
**Location:** Vehicles Page - Vehicle Information section  
**Trigger:** User attempts to save vehicle without entering VIN  
**Message:** *"VIN Number is required"*  
**User Action Required:** Enter 17-character VIN  
**Related Rule:** RUL-007: VIN Number Required

### Alert 2: VIN Format Validation
**Type:** Validation Error  
**Location:** Vehicles Page - Vehicle Information section  
**Trigger:** User enters VIN with length ≠ 17 characters  
**Message:** *"VIN must be exactly 17 characters"*  
**User Action Required:** Correct VIN to proper length  
**Related Rule:** RUL-007: VIN Number Required
```

**WHY THIS IS CORRECT:** Validation details appear ONLY in Alerts & Messages. Immediate Impacts simply references that section.

---

#### Example - CORRECT with Non-Validation Impacts:

```markdown
## Immediate Impacts (Coverage Page)

### Progressive Disclosure
**Trigger:** User checks UMPD checkbox  
**Action:** System reveals COV-007: UMPD Deductible Options dropdown  
**User Must:** Select deductible option ($0 or $300) when checkbox checked  

### Unchecking Behavior
**Trigger:** User unchecks UMPD checkbox  
**Action:** System hides deductible dropdown and clears any selected deductible value  
**Result:** UMPD coverage not included on quote

See Alerts & Messages below for validation details.

---

## Alerts & Messages

### Alert 1: Missing Deductible Selection
**Type:** Validation Error  
**Location:** Coverage Page - UMPD section  
**Trigger:** User checks UMPD checkbox but does not select deductible option, then attempts to save  
**Message:** *"UMPD Deductible selection required when UMPD coverage is selected"*  
**User Action Required:** Select deductible option from dropdown (COV-007)  
**Related Rule:** RUL-003: UMPD Deductible Required
```

**WHY THIS IS CORRECT:** 
- Progressive disclosure behavior is NOT a validation error → documented in Immediate Impacts
- Validation error about missing deductible → documented in Alerts & Messages only
- No duplication

---

### Rule 8: Alerts & Messages Format

**Each alert gets structured breakdown with all details.**

**Critical: Always include BOTH Validation Rule and Business Rule references to show the complete relationship.**

```markdown
## Alerts & Messages

### Alert 1: Required Field Validation
**Type:** Validation Error  
**Location:** Coverage Page - Validation Summary  
**Trigger:** User attempts to save with blank dropdown selection  
**Message:** *"Missing Liability / UM / UIM Limit"*  
**User Action Required:** Select a limit from the dropdown  
**Validation Rule:** RUL-001: Required Field Validation  
**Business Rule:** BR-001: Combined Limit Application

### Alert 2: Cross-Field Validation Error
**Type:** Validation Error  
**Location:** Coverage Page - UM dropdown highlighted  
**Trigger:** User attempts to save with UM limit greater than Liability limit  
**Message:** *"UM limit selected is higher than the Liability limit, it must be equal or less."*  
**User Action Required:** Reduce UM limit to be equal to or less than Liability limit  
**Validation Rule:** RUL-002: UM Cross-Field Validation  
**Business Rule:** BR-004: UM Limit Cannot Exceed Liability

### Informational Message 1: Umbrella Minimum Requirements
**Type:** Informational Guidance  
**Location:** Application Page - below Liability section  
**Trigger:** Farm Umbrella OR Commercial Umbrella coverage selected on quote  
**Message:** *"We require a minimum combined single liability limit of: $300,000 when quoting a farm umbrella and $500,000 when quoting a commercial umbrella."*  
**User Action Required:** None - informational only (no hard validation blocks progression)  
**Related Field:** APP-025: Umbrella Eligibility Validation  
**Business Rule:** BR-003: Umbrella Minimum Requirements
```

---

### Rule 9: Business Rules (BR-XXX) vs. Validation Rules (RUL-XXX) Relationship

**Keep both BR-XXX and RUL-XXX, but make their relationship explicit.**

#### The Distinction:

**Business Rules (BR-XXX):**
- **What:** The business policy/requirement (the "WHY")
- **Purpose:** Business rationale for the rule
- **Scope:** Business decision/policy level
- **Example:** "Every vehicle must have a VIN" - this is the business requirement

**Validation Rules (RUL-XXX):**
- **What:** The technical enforcement of business rules (the "HOW")
- **Purpose:** System validation logic that enforces business rules
- **Scope:** Technical implementation level
- **Example:** "System validates VIN field is not blank" - this is how the business rule is enforced

#### The Relationship Chain:

```
Business Rule (BR-XXX) → defines business requirement
    ↓ enforced by
Validation Rule (RUL-XXX) → technical validation logic
    ↓ triggers
Alert/Message → user-facing error or guidance
```

#### Example:

**Business Rule:**
```markdown
### BR-020: VIN Required for All Vehicles
**Rule:** Every vehicle added to a CAP quote must have a VIN number entered.

**Purpose:** VIN is essential for vehicle identification, rating, and policy issuance. VIN lookup provides accurate vehicle details and rating information.

**When Applied:** All CAP quotes, all states

**Enforcement:** RUL-007: VIN Number Required (required field validation prevents saving vehicle without VIN)
```

**Validation Rule:**
```markdown
### RUL-007: VIN Number Required

**Rule Type:** Validation

**Business Rule:** BR-020: VIN Required for All Vehicles

**Trigger:** User attempts to save vehicle without entering VIN

**Validation Logic:** System checks if VIN field is blank. If blank, validation error displays and save is blocked. System also validates VIN is exactly 17 characters.

**Error Condition:** VIN field blank OR VIN length ≠ 17 characters

**User Action Required:** Enter valid 17-character VIN

**Alert Message:** *"VIN Number is required"* (for blank) or *"VIN must be exactly 17 characters"* (for format)

**Applied To:**
- VEH-001: VIN Number Entry

**Source Code Reference:** ctl_CAP_Vehicle.ascx.vb Lines [TBD]
```

**Alert (within field VEH-001):**
```markdown
### Alert 1: Required Field Validation
**Type:** Validation Error  
**Location:** Vehicles Page - Vehicle Information section  
**Trigger:** User attempts to save vehicle without entering VIN  
**Message:** *"VIN Number is required"*  
**User Action Required:** Enter 17-character VIN  
**Validation Rule:** RUL-007: VIN Number Required  
**Business Rule:** BR-020: VIN Required for All Vehicles
```

#### Cross-Referencing Rules:

**In Business Rules section:**
- Reference the validation rule(s) that enforce it
- Use "Enforcement:" field to link to RUL-XXX

**In Validation Rules section:**
- Reference the business rule being enforced
- Use "Business Rule:" field to link to BR-XXX
- Include technical details about validation logic

**In Alerts & Messages section:**
- Reference BOTH validation rule and business rule
- Use "Validation Rule:" field for RUL-XXX
- Use "Business Rule:" field for BR-XXX

**This provides complete traceability:**
- Business stakeholders see the "why" (BR-XXX)
- Technical team sees the "how" (RUL-XXX)
- Everyone sees the connection

---

## Mapping from Source Document

### Source Document Organization

**Current CAP Requirements Document Structure:**

```
1.0 GENERAL INFORMATION FIELDS
├─ 1.1 Experience Modification (WCP field, not in CAP)
├─ 1.2 Vehicle Entry System
│  ├─ VIN Number
│  ├─ 8-Dropdown Class Code Calculation Method
│  └─ Vehicle Coverage Selections
├─ 1.3 Driver Management System
│  └─ Driver Entry Fields
└─ 1.4 Other general fields

2.0 POLICY LEVEL COVERAGES
├─ 2.1 Combined Mode: Liability/UM/UIM Dropdown
├─ 2.2 Separate Mode: Liability Dropdown
├─ 2.3 Separate Mode: UM Dropdown
├─ 2.4 Separate Mode: UIM Display (Read-only)
├─ 2.5 UMPD Illinois (Fixed $15,000)
├─ 2.6 UMPD Indiana (Checkbox + Deductible Options)
├─ 2.7 Medical Payments
├─ 2.8 Enhancement Endorsement
├─ 2.9 Blanket Waiver of Subrogation
├─ 2.10-2.14 Hired/Borrowed/Non-Owned (parent + children)
├─ 2.15-2.19 Garage Keepers (parent + children)
├─ 2.20 Farm Pollution Liability
└─ 2.21 Ohio Business Type Questions

3.0 INTEGRATED COMPONENTS
├─ 3.1 Workflow Navigation
├─ 3.2 VIN Lookup Integration
├─ 3.3 ISO Commercial Auto Symbols Configuration
├─ 3.4 Class Code Calculation System
├─ 3.5 UM_UIM_UMPDHelper Integration
├─ 3.6 CompCollDeductibleHelper Integration
└─ 3.7 Driver Validation (CAPDriverListHelper)

4.0 EVIDENCE AUDIT TRAIL
└─ Source code references consolidated
```

---

### Mapping Strategy

#### Coverage Page Fields (COV-XXX)

Map from **Section 2.0 POLICY LEVEL COVERAGES** in sequential order:

| Source Section | Source Field | Target ID | Target Name |
|----------------|--------------|-----------|-------------|
| 2.1 | Combined Mode Liability/UM/UIM | COV-001 | Liability / UM / UIM Limit (Combined Mode) |
| 2.2 | Separate Mode Liability | COV-002 | Liability Limit (Separate Mode) |
| 2.3 | Separate Mode UM | COV-003 | UM Limit (Separate Mode) |
| 2.4 | Separate Mode UIM | COV-004 | UIM Display (Separate Mode) |
| 2.5 | UMPD Illinois | COV-005 | UMPD Coverage (Illinois) |
| 2.6 (parent) | UMPD Indiana Checkbox | COV-006 | UMPD Coverage (Indiana) |
| 2.6 (child) | UMPD Deductible Options | COV-007 | UMPD Deductible Options (Indiana) |
| 2.7 (parent) | Medical Payments Checkbox | COV-008 | Medical Payments |
| 2.7 (child) | Medical Payments Limit | COV-009 | Medical Payments Limit |
| 2.8 | Enhancement Endorsement | COV-010 | Enhancement Endorsement |
| 2.9 | Blanket Waiver | COV-011 | Blanket Waiver of Subrogation |
| 2.10 (parent) | Hired/Borrowed/Non-Owned | COV-012 | Hired/Borrowed/Non-Owned Coverage |
| 2.10 (child 1) | Non-Ownership Liability | COV-013 | Non-Ownership Liability |
| 2.10 (child 1a) | Number of Employees | COV-014 | Number of Employees |
| 2.10 (child 1b) | Extended Non-Owned Liability | COV-015 | Extended Non-Owned Liability |
| 2.10 (child 2) | Hired/Borrowed Liability | COV-016 | Hired/Borrowed Liability |
| 2.10 (child 2a) | Hired Car Physical Damage | COV-017 | Hired Car Physical Damage |
| 2.10 (child 2a-i) | Comprehensive | COV-018 | Hired Car Comprehensive |
| 2.10 (child 2a-ii) | Collision | COV-019 | Hired Car Collision |
| 2.15 (parent) | Garage Keepers | COV-020 | Garage Keepers Coverage |
| 2.15 (child 1) | Basis Type | COV-021 | Garage Keepers Basis Type |
| 2.15 (child 2) | Comprehensive Limit | COV-022 | Garage Keepers Comprehensive Limit |
| 2.15 (child 3) | Comprehensive Deductible | COV-023 | Garage Keepers Comprehensive Deductible |
| 2.15 (child 4) | Collision Limit | COV-024 | Garage Keepers Collision Limit |
| 2.15 (child 5) | Collision Deductible | COV-025 | Garage Keepers Collision Deductible |
| 2.20 | Farm Pollution Liability | COV-026 | Farm Pollution Liability |
| 2.21 (field 1) | Ohio - Sale of Vehicles | COV-027 | Ohio Business Type - Sale of Vehicles |
| 2.21 (field 2) | Ohio - Repair Shops | COV-028 | Ohio Business Type - Repair Shops |
| 2.21 (field 3) | Ohio - Public Parking | COV-029 | Ohio Business Type - Public Parking |

**Note:** IDs assigned sequentially with parent-child immediate grouping. All children of a parent follow immediately after the parent ID.

---

#### Vehicle Page Fields (VEH-XXX)

Map from **Section 1.2 Vehicle Entry System**:

| Source Section | Source Field | Target ID | Target Name |
|----------------|--------------|-----------|-------------|
| 1.2 | VIN Number | VEH-001 | VIN Number Entry |
| 1.2 | Vehicle Rating Type | VEH-002 | Vehicle Rating Type |
| 1.2 | Use Code | VEH-003 | Use Code |
| 1.2 | Operator | VEH-004 | Operator |
| 1.2 | Operator Type | VEH-005 | Operator Type |
| 1.2 | Trailer Type | VEH-006 | Trailer Type |
| 1.2 | Radius | VEH-007 | Radius |
| 1.2 | Secondary Class | VEH-008 | Secondary Class |
| 1.2 | Secondary Class Type | VEH-009 | Secondary Class Type |
| 1.2 | Comprehensive Coverage | VEH-010 | Comprehensive Coverage |
| 1.2 | Comprehensive Deductible | VEH-011 | Comprehensive Deductible |
| 1.2 | Collision Coverage | VEH-012 | Collision Coverage |
| 1.2 | Collision Deductible | VEH-013 | Collision Deductible |
| 1.2 | Garaging Address | VEH-014 | Vehicle Garaging Address |
| 1.2 | Loss Payee | VEH-015 | Loss Payee Information |

**Note:** 8-dropdown class code system components (VEH-002 through VEH-009) form the class code calculation method.

---

#### Driver Page Fields (DRV-XXX)

Map from **Section 1.3 Driver Management System**:

| Source Section | Source Field | Target ID | Target Name |
|----------------|--------------|-----------|-------------|
| 1.3 | Driver First Name | DRV-001 | Driver First Name |
| 1.3 | Driver Last Name | DRV-002 | Driver Last Name |
| 1.3 | Driver Birth Date | DRV-003 | Driver Birth Date |
| 1.3 | Driver License Number | DRV-004 | Driver License Number |
| 1.3 | Driver License State | DRV-005 | Driver License State |

**Note:** Additional driver fields may exist in source document. Assign sequentially (DRV-006, DRV-007, etc.) as encountered.

---

#### Application Page Fields (APP-XXX)

Map from **Section 3.0 INTEGRATED COMPONENTS**:

| Source Section | Component | Target ID | Target Name |
|----------------|-----------|-----------|-------------|
| 3.3 | ISO Symbols Matrix | APP-001 | ISO Symbol Matrix |
| 3.1 | Umbrella Eligibility Message | APP-002 | Umbrella Eligibility Validation |
| 3.2 | VIN Lookup Integration | APP-003 | VIN Lookup Integration |
| 3.2 (output 1) | Vehicle Year | APP-004 | Vehicle Year (Auto-Populated) |
| 3.2 (output 2) | Vehicle Make | APP-005 | Vehicle Make (Auto-Populated) |
| 3.2 (output 3) | Vehicle Model | APP-006 | Vehicle Model (Auto-Populated) |
| 3.2 (output 4) | Vehicle Size | APP-007 | Vehicle Size (Auto-Populated) |
| 3.2 (output 5) | Cost New | APP-008 | Cost New (Auto-Populated) |
| 3.2 (output 6) | Class Code | APP-009 | Class Code (Auto-Populated) |
| 3.2 (output 7) | Rate Type | APP-010 | Rate Type (Auto-Populated) |
| 3.2 (output 8) | Use Code | APP-011 | Use Code (Auto-Populated) |
| 3.2 (output 9) | Operator | APP-012 | Operator (Auto-Populated) |
| 3.2 (output 10) | Operator Type | APP-013 | Operator Type (Auto-Populated) |
| 3.2 (output 11) | Trailer Type | APP-014 | Trailer Type (Auto-Populated) |
| 3.2 (output 12) | Radius | APP-015 | Radius (Auto-Populated) |
| 3.2 (output 13) | Secondary Class | APP-016 | Secondary Class (Auto-Populated) |
| 3.2 (output 14) | Secondary Class Type | APP-017 | Secondary Class Type (Auto-Populated) |
| 3.2 (output 15) | RACA Comp Symbol | APP-018 | RACA Comprehensive Symbol |
| 3.2 (output 16) | RACA Coll Symbol | APP-019 | RACA Collision Symbol |
| 3.2 (output 17) | RACA Liab Symbol | APP-020 | RACA Liability Symbol |
| 3.7 | Driver Validation | APP-021 | Driver Completeness Validation |

**Note:** VIN Lookup auto-populates many fields (APP-004 through APP-020). Group these immediately after APP-003: VIN Lookup Integration.

---

#### Rules - Assigned During Consolidation

**Validation Rules (RUL-XXX)** - Extract from validation sections across source document:

| Source Reference | Validation Logic | Target ID | Target Name |
|------------------|------------------|-----------|-------------|
| Coverage Page | Required field validation | RUL-001 | Required Field Validation |
| 2.2, 2.3 | UM ≤ Liability validation | RUL-002 | UM Cross-Field Validation |
| 2.6 | UMPD deductible required when checkbox checked | RUL-003 | UMPD Deductible Required |
| 2.9 | Blanket Waiver requires Enhancement | RUL-004 | Blanket Waiver Dependency Validation |
| 2.10 | Number of Employees required when Non-Ownership checked | RUL-005 | Number of Employees Required |
| 2.15 | Garage Keepers deductible required when limit entered | RUL-006 | Garage Keepers Deductible Required |
| 3.2 | Invalid class code from VIN lookup | RUL-007 | Class Code Validation |
| 3.7 | Driver completeness validation | RUL-008 | Driver Completeness Validation |
| [etc.] | Additional validation rules | RUL-009+ | [Rule Names] |

**Rating Rules (RAT-XXX)** - Extract from calculation/rating references:

| Source Reference | Calculation Logic | Target ID | Target Name |
|------------------|-------------------|-----------|-------------|
| 2.1, 2.2 | Liability premium calculation | RAT-001 | Liability Premium Calculation |
| 2.1, 2.3 | UM premium calculation | RAT-002 | UM Premium Calculation |
| 2.1, 2.4 | UIM premium calculation | RAT-003 | UIM Premium Calculation |
| 2.5, 2.6 | UMPD premium calculation | RAT-004 | UMPD Premium Calculation |
| 2.7 | Medical Payments premium | RAT-005 | Medical Payments Premium Calculation |
| 2.8 | Enhancement Endorsement charge | RAT-006 | Enhancement Endorsement Premium |
| 2.9 | Blanket Waiver charge | RAT-007 | Blanket Waiver Premium |
| 2.10 | Hired/Non-Owned premium (employee-based) | RAT-008 | Hired/Non-Owned Premium Calculation |
| 2.15 | Garage Keepers premium | RAT-009 | Garage Keepers Premium Calculation |
| 3.4 | Vehicle premium using class code | RAT-010 | Vehicle Premium Calculation |
| 3.2 | Physical damage premium using RACA symbols | RAT-011 | Physical Damage Premium Calculation |
| 3.6 | Deductible minimum enforcement | RAT-012 | Deductible Minimum Enforcement |
| [etc.] | Additional rating rules | RAT-013+ | [Rule Names] |

**Integration Points (INT-XXX)** - Extract from integration sections:

| Source Reference | Integration | Target ID | Target Name |
|------------------|-------------|-----------|-------------|
| 3.2 | VIN lookup external call | INT-001 | VIN Lookup Integration |
| 3.3 | ISO Symbols configuration | INT-002 | ISO Symbols Configuration |
| [etc.] | Additional integrations | INT-003+ | [Integration Names] |

**Navigation Rules (NAV-XXX)** - Extract from workflow sections:

| Source Reference | Workflow | Target ID | Target Name |
|------------------|----------|-----------|-------------|
| 3.1 | Coverage → Vehicles button | NAV-001 | Coverage to Vehicles Navigation |
| 3.1 | Vehicles → Drivers | NAV-002 | Vehicles to Drivers Navigation |
| 3.1 | Drivers → Application | NAV-003 | Drivers to Application Navigation |
| 3.1 | Endorsement workflow | NAV-004 | Endorsement Workflow |
| 3.1 | "Make a Change" button | NAV-005 | Endorsement Initiation |
| [etc.] | Additional workflow rules | NAV-006+ | [Workflow Names] |

---

## Transformation Process

### Step-by-Step Workflow

#### Phase 1: Preparation

**Step 1.1: Read Source Document**
- Load `//ifi/final_requirements/cap_policy_level_coverages_requirements.md`
- Understand current structure (Sections 1.0, 2.0, 3.0, 4.0)
- Identify all fields across all sections

**Step 1.2: Create Output Document Structure**
- Create `cap_requirements_viewer.md`
- Add document header and metadata
- Create placeholder sections:
  - Overview
  - Coverage Page
  - Vehicles Page
  - Drivers Page
  - Application Page
  - Rules

---

#### Phase 2: Create Overview Section

**Step 2.1: Write Purpose & Workflow**
```markdown
# CAP (Commercial Auto Policy) Requirements Documentation

**Line of Business:** CAP  
**Document Type:** Complete Requirements Specification  
**Version:** 2.0  
**Date:** [Date]

---

## Overview

### Purpose
This document provides complete requirements for the CAP Line of Business, organized by page workflow. Each requirement is assigned a unique identifier for traceability and cross-referencing.

### Page Workflow
New quote workflow follows this sequence:
```
Coverage Page → Vehicles Page → Drivers Page → Application Page
```

Users start on the Coverage Page to configure policy-level coverages, endorsements, and specialized coverages. After completing coverage selections, users navigate to the Vehicles Page to add vehicles and configure vehicle-level details. Next, users proceed to the Drivers Page to add drivers. Finally, users reach the Application Page where final validation occurs, VIN lookup executes, ISO symbols are configured, and the quote is ready for rating.
```

**Step 2.2: Create ID Key Table**
Copy the ID Key table from this guide's "ID Assignment System" section.

**Step 2.3: Explain Dependency Types**
Copy the Dependency Types explanation from this guide.

---

#### Phase 3: Transform Coverage Page Fields (COV-XXX)

**For each field in Section 2.0 of source document:**

**Step 3.1: Assign ID**
- Start with COV-001 for first field
- Increment sequentially (COV-002, COV-003, etc.)
- When field has children (progressive disclosure), assign child IDs IMMEDIATELY after parent:
  - Parent: COV-010
  - Child 1: COV-011
  - Child 2: COV-012
  - Next independent field: COV-013

**Step 3.2: Create Field Header**
```markdown
# COV-XXX: [Field Name from source]
```

**Step 3.3: Add Metadata Block**
Extract from source:
- Page: Coverage Page
- Section: [Section name from source]
- Field Type: [Dropdown/Checkbox/Text/etc. from source]
- Control ID: [From source code references]
- Required: [Yes/No/Conditional from source]
- Display Mode: [If applicable]

**Step 3.4: Field Specifications**
Extract from source Section "Field Specifications":
- Business Label (remove asterisks from source)
- Available Options (from "Complete Option Set" in source)
- Default Value (from source)
- Description: Write 1-2 sentence business description
- Display Condition: Convert technical method names to business language

**BEFORE (from source):**
```
Conditional Visibility: Field visibility controlled by IsMultistateCapableEffectiveDate() helper method
```

**AFTER (business language):**
```
Display Condition: The system automatically determines display mode based on quote effective date. Non-multistate quotes display combined mode; multistate-capable quotes display separate mode.
```

**Step 3.5: Parent Dependencies**
Identify parent fields that must exist before this field:
- Same page progressive disclosure parents (checkbox that reveals this field)
- Prior page fields that affect this field (rarely applicable for Coverage Page)
- List IDs and names only, no descriptions

**Step 3.6: Child Dependencies**
Identify child fields revealed/affected by this field:
- Same page children (sub-fields this field reveals)
- Downstream page fields this affects (APP-XXX, RAT-XXX, etc.)
- List IDs and names only, no descriptions

**Step 3.7: Immediate Impacts**
Extract from source sections:
- "Conditional Validation Behavior"
- "User Selections/User Interactions"
- "Progressive Disclosure" patterns

Convert to business language:
- Validation triggers and actions
- Progressive disclosure behavior
- Display logic
- Cross-field interactions on same page

**Step 3.8: Downstream Impacts**
This is the detailed section. Extract from:
- Source "Business Rules Triggered"
- Source "Selection Impact Analysis"
- Section 3.0 INTEGRATED COMPONENTS references

Organize by destination:
1. **Vehicles Page:** Usually "None" for Coverage Page fields
2. **Drivers Page:** Usually "None" for Coverage Page fields
3. **Application Page:** 
   - ISO Symbol impacts
   - Umbrella validation
   - Other Application page effects
4. **Rating & Calculation:**
   - Premium calculations
   - Rating table lookups
5. **Policy Documents:**
   - Dec page display
   - Policy jacket content

For each downstream impact, create subsection with ID-first header and full details.

**Step 3.9: Alerts & Messages**
Extract from source "UI Alert Messages" section:
- Convert each alert to structured format
- Include: Type, Location, Trigger, Message (exact text), User Action, Related Rule

**Step 3.10: State-Specific Variations**
Extract from source:
- State-specific behaviors
- Multistate notes
- Convert to business language

**Step 3.11: Business Rules**
Extract business logic from source:
- Conditional logic
- Validation rules (business perspective)
- Auto-population rules
- Create BR-XXX identifiers (assign sequentially within each field)

**Step 3.12: Data Storage**
Extract from source "Data Storage" section:
- Property name
- Storage level
- Data type
- Simplify descriptions (remove technical details)

**Step 3.13: Source Code References**
Extract from source "Source Code Details":
- Primary Location
- Secondary Location
- Configuration files
- Simplify descriptions to brief summaries

**Step 3.14: Quality Check**
Run through quality checklist (see Quality Checklist section below) before moving to next field.

**Step 3.15: Repeat for All Coverage Page Fields**
Process all fields from Section 2.0 in sequential order, ensuring parent-child grouping via immediate ID assignment.

---

#### Phase 4: Transform Vehicle Page Fields (VEH-XXX)

**For each field in Section 1.2 Vehicle Entry System:**

Follow same process as Phase 3, but adjust for Vehicle Page context:

**Key Differences:**
- Page: Vehicles Page (not Coverage Page)
- Parent Dependencies → Inter-Page: Usually "None" (Vehicle Page independent from Coverage Page)
- Child Dependencies → Inter-Page: Often links to APP-XXX (VIN lookup triggers Application page population)
- Downstream Impacts:
  - Coverage Page: None (no reverse flow)
  - Drivers Page: None
  - Application Page: VIN lookup, class code validation, RACA symbols
  - Rating & Calculation: Vehicle premium, class code determines tier

Start with VEH-001 and increment sequentially.

---

#### Phase 5: Transform Driver Page Fields (DRV-XXX)

**For each field in Section 1.3 Driver Management System:**

Follow same process as Phase 3, but adjust for Driver Page context:

**Key Differences:**
- Page: Drivers Page
- Parent Dependencies: Usually "None" (independent entry)
- Child Dependencies → Inter-Page: APP-021 (Driver validation)
- Downstream Impacts:
  - Coverage Page: None
  - Vehicles Page: None
  - Application Page: Driver completeness validation
  - Rating: Birth date affects premium (not name fields)

Start with DRV-001 and increment sequentially.

---

#### Phase 6: Transform Application Page Fields (APP-XXX)

**For each component in Section 3.0 INTEGRATED COMPONENTS:**

Follow same process as Phase 3, but adjust for Application Page context:

**Key Differences:**
- Page: Application Page
- Parent Dependencies → Inter-Page: Multiple parents from COV-XXX, VEH-XXX, DRV-XXX (this is convergence point)
- Child Dependencies: Often RAT-XXX (rating calculations)
- Downstream Impacts:
  - No further pages (Application is final before rating)
  - Focus on Rating & Calculation section
  - Policy Documents section

**Special Cases:**

**APP-003: VIN Lookup Integration**
- This is INT-001 (integration point)
- Has 17+ child fields (APP-004 through APP-020) auto-populated
- Assign all auto-populated fields IMMEDIATELY after APP-003

**APP-001: ISO Symbol Matrix**
- Complex component with 56 checkboxes (7 symbols × 8 coverage types)
- Parent dependencies from multiple Coverage Page fields (COV-001, COV-003, COV-008, etc.)
- Document matrix structure, symbol definitions, and coverage row conditions

Start with APP-001 and increment sequentially.

---

#### Phase 7: Consolidate Rules Section

**After all page-based fields transformed, create Rules section.**

**Step 7.1: Extract All Validation Rules (RUL-XXX)**
- Review all COV, VEH, DRV, APP fields
- Identify distinct validation rules referenced
- Create standalone RUL-XXX entries
- Start with RUL-001 and increment sequentially

**RUL Entry Template:**
```markdown
### RUL-XXX: [Rule Name]

**Rule Type:** Validation

**Trigger:** [When validation executes]

**Validation Logic:** [Business description of validation]

**Error Condition:** [What constitutes failure]

**User Action Required:** [What user must do to resolve]

**Alert Message:** *"[Exact message text]"*

**Applied To:**
- [COV-XXX]: [Field Name]
- [VEH-XXX]: [Field Name]
- [etc.]

**Source Code Reference:** [File, Lines]
```

**Step 7.2: Extract All Rating Rules (RAT-XXX)**
- Review all COV, VEH, DRV, APP fields
- Identify distinct rating/calculation logic
- Create standalone RAT-XXX entries
- Start with RAT-001 and increment sequentially

**RAT Entry Template:**
```markdown
### RAT-XXX: [Rule Name]

**Rule Type:** Rating/Calculation

**Purpose:** [Why this calculation exists]

**Calculation Logic:** [Business description of how calculation works]

**Inputs:**
- [COV-XXX]: [Field Name] - [What it provides]
- [VEH-XXX]: [Field Name] - [What it provides]

**Output:** [What calculation produces]

**Impact on Premium:** [How it affects quote total]

**Applied To:**
- [Coverage/Vehicle/Driver context]

**Source Code Reference:** [File, Lines if available]
```

**Step 7.3: Extract Integration Points (INT-XXX)**
- Usually limited (INT-001: VIN Lookup is primary)
- Create standalone INT-XXX entries
- Start with INT-001

**INT Entry Template:**
```markdown
### INT-XXX: [Integration Name]

**Integration Type:** External Service | Internal Helper | API Call

**Trigger:** [What triggers integration]

**Input Parameters:**
- [Parameter 1]: [Description]

**Output/Response:**
- [Field 1]: [Auto-populated value]
- [Field 2]: [Auto-populated value]

**Failure Handling:** [What happens if integration fails]

**Applied To:**
- [APP-XXX]: [Field Name] - [Relationship]

**Source Code Reference:** [File, Lines]
```

**Step 7.4: Extract Navigation Rules (NAV-XXX)**
- Extract from Section 3.1 Workflow Navigation in source
- Create standalone NAV-XXX entries
- Start with NAV-001

**NAV Entry Template:**
```markdown
### NAV-XXX: [Navigation Rule Name]

**Navigation Type:** Page Transition | Workflow Routing | Button Behavior

**From Page:** [Source page]

**To Page:** [Destination page]

**Trigger:** [User action that triggers navigation]

**Validation Before Navigation:** [Any validation that must pass]

**Conditional Routing:** [If different routes based on conditions]

**Applied To:**
- New Quote workflow
- Endorsement workflow
- [etc.]

**Source Code Reference:** [File, Lines]
```

---

#### Phase 8: Final Review & Quality Check

**Step 8.1: Verify ID Consistency**
- All IDs assigned sequentially within prefix
- Parent-child immediate grouping maintained
- No skipped IDs
- No duplicate IDs

**Step 8.2: Verify ID-First Format**
- All cross-references use `ID-XXX: Name` format
- No instances of `Name (ID-XXX)`
- Section headers use ID-first format

**Step 8.3: Verify Business Language**
- No CSS classes
- No technical helper method names
- No code implementation details
- All descriptions in business-friendly language

**Step 8.4: Verify Dependencies Format**
- Parent/Child Dependencies sections have IDs and names only
- No descriptions in Dependencies sections
- All details in Downstream Impacts sections

**Step 8.5: Verify Completeness**
- All source fields mapped
- All validation rules extracted to Rules section
- All rating logic extracted to Rules section
- All integrations documented
- All navigation workflows documented

**Step 8.6: Run Complete Quality Checklist**
See "Quality Checklist" section below.

---

## Complete Examples

### Example 1: COV-001 (Root-Level Field)

[INSERT FULL COV-001 EXAMPLE FROM EARLIER - THE CORRECTED VERSION WITH ID-FIRST FORMAT]

---

### Example 2: COV-006 and COV-007 (Parent-Child Pair)

```markdown
# COV-006: UMPD Coverage (Indiana)

**Page:** Coverage Page  
**Section:** Policy Level Coverages  
**Field Type:** Checkbox  
**Control ID:** `chkUMPD_IN`  
**Required:** No (Optional)  
**Display Mode:** Indiana Only

---

## Field Specifications

**Business Label:** "UMPD"

**Description:**  
Uninsured Motorist Property Damage (UMPD) coverage for Indiana policies. Checking this box reveals deductible options for UMPD coverage.

**Display Condition:**  
Visible only for Indiana (IN) quotes. Illinois and Ohio have different UMPD configurations.

---

## Parent Dependencies

**Intra-Page (Coverage Page):**
- None - This is a root-level field for Indiana UMPD

**Inter-Page (Prior Pages):**
- None

---

## Child Dependencies

**Intra-Page (Coverage Page):**
- COV-007: UMPD Deductible Options (Indiana)

**Inter-Page (Downstream Pages):**
- RAT-004: UMPD Premium Calculation

---

## Immediate Impacts (Coverage Page)

### Progressive Disclosure
**Trigger:** User checks UMPD checkbox  
**Action:** System reveals COV-007: UMPD Deductible Options dropdown  
**User Must:** Select deductible option ($0 or $300) when checkbox checked  
**Rule Reference:** RUL-003: UMPD Deductible Required

### Unchecking Behavior
**Trigger:** User unchecks UMPD checkbox  
**Action:** System hides deductible dropdown and clears any selected deductible value  
**Result:** UMPD coverage not included on quote

---

## Downstream Impacts

### Vehicles Page
**Impact:** None - Vehicle page selections are independent of UMPD coverage

---

### Drivers Page
**Impact:** None - Driver page selections are independent of UMPD coverage

---

### Application Page
**Impact:** UMPD coverage selection affects ISO Symbol Matrix configuration if applicable, though UMPD is primarily property damage coverage with limited symbol interaction.

---

### Rating & Calculation

#### RAT-004: UMPD Premium Calculation
**Impact:** When UMPD checkbox is checked and deductible selected, UMPD premium is calculated and added to quote total.

**Rating Logic:**  
Premium varies based on selected deductible option:
- $0 deductible (No Deductible): Higher premium
- $300 deductible: Lower premium

System uses deductible value from COV-007: UMPD Deductible Options to determine premium tier.

**Critical for:** Total quote premium calculation for Indiana policies

---

### Policy Documents
**Impact:** UMPD coverage and selected deductible appear on Indiana policy declarations page.

**Dec Page Display:**
- UMPD Coverage: Yes
- UMPD Deductible: $0 or $300 (based on selection)

---

## Alerts & Messages

### Alert 1: Missing Deductible Selection
**Type:** Validation Error  
**Location:** Coverage Page - UMPD section  
**Trigger:** User checks UMPD checkbox but does not select deductible option, then attempts to save  
**Message:** *"UMPD Deductible selection required when UMPD coverage is selected"*  
**User Action Required:** Select deductible option from dropdown (COV-007)  
**Related Rule:** RUL-003: UMPD Deductible Required

---

## State-Specific Variations

### Indiana (IN)
This is the Indiana-specific UMPD configuration. Checkbox reveals deductible options ($0 or $300).

### Illinois (IL)
Illinois uses different UMPD configuration (see COV-005: UMPD Coverage Illinois). Fixed $15,000 limit with no deductible selection.

### Ohio (OH)
Ohio does not have UMPD coverage option in CAP.

---

## Business Rules

### BR-010: UMPD Progressive Disclosure (Indiana)
**Rule:** UMPD deductible options are only visible when UMPD checkbox is checked.

**Purpose:** Simplifies UI by hiding irrelevant fields when UMPD coverage not selected.

**When Applied:** Indiana quotes only

**Enforcement:** System automatically shows/hides deductible dropdown based on checkbox state

### BR-011: UMPD Deductible Required When Coverage Selected
**Rule:** If UMPD checkbox is checked, deductible must be selected.

**Purpose:** Ensures complete UMPD configuration before quote proceeds to rating.

**When Applied:** Indiana quotes where UMPD checkbox is checked

**Enforcement:** Validation error on save if checkbox checked but deductible not selected (RUL-003)

---

## Data Storage

**Property Name:** `UMPD_Coverage_IN` (boolean)  
**Storage Level:** Quote object (policy-level)  
**Data Type:** Boolean (true/false)

**On Save:**  
Checkbox state (checked/unchecked) saved to quote object. If checked, deductible value from COV-007 also saved.

**On Page Load:**  
System reads checkbox state from quote object. If checked, deductible dropdown displays and pre-selects saved deductible value.

---

## Source Code References

**Primary Location:**  
File: `ctl_CAP_Coverages.ascx` Lines 92-98  
Description: Indiana UMPD checkbox and progressive disclosure logic

**Secondary Location:**  
File: `ctl_CAP_Coverages.ascx.vb` Lines 580-595  
Description: Validation logic for required deductible selection

---

# COV-007: UMPD Deductible Options (Indiana)

**Page:** Coverage Page  
**Section:** Policy Level Coverages  
**Field Type:** Dropdown  
**Control ID:** `ddlUMPD_Deductible_IN`  
**Required:** Conditional (Required when COV-006 checkbox checked)  
**Display Mode:** Indiana Only - Conditionally Visible

---

## Field Specifications

**Business Label:** "UMPD Deductible Options"

**Available Options:** 2 user-selectable deductibles
- $0 (No Deductible)
- $300

**Default Value:** No default - user must select when UMPD coverage checked

**Description:**  
Deductible selection for Indiana UMPD coverage. User chooses between $0 deductible (no deductible applied) or $300 deductible (lower premium).

**Display Condition:**  
Visible only when COV-006: UMPD Coverage (Indiana) checkbox is checked. Hidden when checkbox unchecked.

---

## Parent Dependencies

**Intra-Page (Coverage Page):**
- COV-006: UMPD Coverage (Indiana)

**Inter-Page (Prior Pages):**
- None

---

## Child Dependencies

**Intra-Page (Coverage Page):**
- None - This is a leaf field (no children)

**Inter-Page (Downstream Pages):**
- RAT-004: UMPD Premium Calculation

---

## Immediate Impacts (Coverage Page)

### Conditional Visibility
**Trigger:** COV-006: UMPD Coverage (Indiana) checkbox checked  
**Action:** System displays this dropdown  
**User Must:** Select deductible option ($0 or $300)  
**Rule Reference:** RUL-003: UMPD Deductible Required

### Required Field Validation
**Trigger:** COV-006 checkbox checked + this dropdown blank + save attempt  
**Action:** Validation error prevents save  
**User Must:** Select deductible option

### Hidden Behavior
**Trigger:** COV-006 checkbox unchecked  
**Action:** System hides this dropdown and clears any selected value  
**Result:** Deductible selection not saved when UMPD coverage not selected

---

## Downstream Impacts

### Vehicles Page
**Impact:** None

---

### Drivers Page
**Impact:** None

---

### Application Page
**Impact:** None directly (UMPD deductible affects premium calculation only)

---

### Rating & Calculation

#### RAT-004: UMPD Premium Calculation
**Impact:** Selected deductible option determines UMPD premium tier.

**Rating Logic:**  
- $0 Deductible (No Deductible): Higher premium - full coverage with no out-of-pocket deductible
- $300 Deductible: Lower premium - policyholder pays first $300 of claim

System uses selected deductible value to look up appropriate UMPD premium rate from rating tables.

**Critical for:** Accurate UMPD premium calculation for Indiana policies

---

### Policy Documents
**Impact:** Selected deductible appears on policy declarations page.

**Dec Page Display:**
- UMPD Coverage: Yes (from COV-006)
- UMPD Deductible: $0 or $300 (from this field)

---

## Alerts & Messages

### Alert 1: Missing Deductible Selection
**Type:** Validation Error  
**Location:** Coverage Page - UMPD section  
**Trigger:** COV-006 checkbox checked + this dropdown blank + save attempt  
**Message:** *"UMPD Deductible selection required when UMPD coverage is selected"*  
**User Action Required:** Select deductible option ($0 or $300)  
**Related Rule:** RUL-003: UMPD Deductible Required

---

## State-Specific Variations

### Indiana (IN)
This is the Indiana-specific UMPD deductible dropdown. Two options: $0 or $300.

### Illinois (IL)
Illinois does not use deductible dropdown. UMPD fixed at $15,000 limit (see COV-005).

### Ohio (OH)
Ohio does not have UMPD coverage option in CAP.

---

## Business Rules

### BR-012: Deductible Options Limited to Two Choices
**Rule:** Indiana UMPD deductible has only two options: $0 (No Deductible) or $300.

**Purpose:** Matches Indiana regulatory requirements and underwriting guidelines for UMPD coverage.

**When Applied:** Indiana quotes only

**Enforcement:** Dropdown populated with exactly 2 options from configuration

---

## Data Storage

**Property Name:** `UMPD_Deductible_IN`  
**Storage Level:** Quote object (policy-level)  
**Data Type:** Numeric (0 or 300)

**On Save:**  
Selected deductible value (0 or 300) saved to quote object. Only saved if COV-006 checkbox is checked.

**On Page Load:**  
System reads deductible value from quote object and sets dropdown selection accordingly. Dropdown only visible if COV-006 checkbox is checked.

---

## Source Code References

**Primary Location:**  
File: `ctl_CAP_Coverages.ascx` Lines 99-105  
Description: Deductible dropdown definition and option binding

**Secondary Location:**  
File: `ctl_CAP_Coverages.ascx.vb` Lines 580-595  
Description: Validation logic requiring deductible when checkbox checked

**Configuration:**  
File: `DiamondStaticData.xml` Lines [TBD]  
Description: UMPD deductible options configuration (2 options: 0, 300)
```

---

### Example 3: VEH-001 (Vehicle Page Field with Downstream VIN Lookup)

```markdown
# VEH-001: VIN Number Entry

**Page:** Vehicles Page (Quote Vehicle)  
**Section:** Vehicle Information  
**Field Type:** Text Field  
**Control ID:** `txtVIN`  
**Required:** Yes

---

## Field Specifications

**Business Label:** "*VIN Number" (asterisk indicates required)

**Input Format:** 17-character alphanumeric VIN (Vehicle Identification Number)

**Description:**  
Vehicle Identification Number uniquely identifies the vehicle. User enters 17-character VIN on the Vehicles Page. This VIN is later used on the Application Page to trigger an automatic lookup that populates vehicle details and rating information.

**Display Condition:**  
Always visible when adding or editing a vehicle.

---

## Parent Dependencies

**Intra-Page (Vehicles Page):**
- None - This is an independent vehicle entry field

**Inter-Page (Prior Pages):**
- None - Coverage Page selections do not affect VIN entry

---

## Child Dependencies

**Intra-Page (Vehicles Page):**
- None - VIN entry does not reveal other fields on Vehicles Page

**Inter-Page (Downstream Pages):**
- APP-003: VIN Lookup Integration
- APP-004: Vehicle Year (Auto-Populated)
- APP-005: Vehicle Make (Auto-Populated)
- APP-006: Vehicle Model (Auto-Populated)
- APP-007: Vehicle Size (Auto-Populated)
- APP-008: Cost New (Auto-Populated)
- APP-009: Class Code (Auto-Populated)
- APP-010: Rate Type (Auto-Populated)
- APP-011: Use Code (Auto-Populated)
- APP-012: Operator (Auto-Populated)
- APP-013: Operator Type (Auto-Populated)
- APP-014: Trailer Type (Auto-Populated)
- APP-015: Radius (Auto-Populated)
- APP-016: Secondary Class (Auto-Populated)
- APP-017: Secondary Class Type (Auto-Populated)
- APP-018: RACA Comprehensive Symbol (Auto-Populated)
- APP-019: RACA Collision Symbol (Auto-Populated)
- APP-020: RACA Liability Symbol (Auto-Populated)
- RAT-010: Vehicle Premium Calculation
- RAT-011: Physical Damage Premium Calculation

---

## Immediate Impacts (Vehicles Page)

### Required Field Validation
**Trigger:** User attempts to save vehicle without entering VIN  
**Action:** Validation error prevents save  
**User Must:** Enter 17-character VIN  
**Rule Reference:** RUL-007: VIN Number Required

### Format Validation
**Trigger:** User enters VIN with incorrect length (not 17 characters)  
**Action:** Format validation error displays  
**User Must:** Correct VIN to exactly 17 alphanumeric characters  
**Rule Reference:** RUL-007: VIN Number Required

---

## Downstream Impacts

### Coverage Page
**Impact:** None - VIN entry does not affect Coverage Page (no reverse flow)

---

### Drivers Page
**Impact:** None - VIN entry does not directly affect Drivers Page

---

### Application Page

#### APP-003: VIN Lookup Integration
**Impact:** VIN entered on Vehicles Page triggers automatic VIN lookup on the Application Page.

**Trigger:** When user navigates to Application Page and Application Vehicle section loads, system executes VIN lookup using the VIN entered here.

**Process:**  
System sends VIN to external VIN lookup service. Service returns vehicle details, class code components, and RACA rating symbols.

**Auto-Population:** VIN lookup automatically populates 17 fields (APP-004 through APP-020) with returned data, eliminating need for manual entry.

**Failure Handling:** If VIN lookup fails to retrieve data or returns incomplete information, validation error displays (see RUL-008: Class Code Validation). User must verify VIN accuracy or manually enter vehicle details.

---

#### APP-004 through APP-020: Auto-Populated Fields
**Impact:** The following fields are automatically populated from VIN lookup results:

**Vehicle Identification:**
- APP-004: Vehicle Year
- APP-005: Vehicle Make
- APP-006: Vehicle Model
- APP-007: Vehicle Size (body type)
- APP-008: Cost New (replacement value)

**Class Code Calculation Components:**
- APP-009: Class Code (final calculated code)
- APP-010: Rate Type
- APP-011: Use Code
- APP-012: Operator
- APP-013: Operator Type
- APP-014: Trailer Type
- APP-015: Radius
- APP-016: Secondary Class
- APP-017: Secondary Class Type

**RACA Rating Symbols:**
- APP-018: RACA Comprehensive Symbol (determines Comp premium factor)
- APP-019: RACA Collision Symbol (determines Collision premium factor)
- APP-020: RACA Liability Symbol (determines Liability premium factor)

**User Experience:** User sees these fields populate automatically within seconds of Application Page load. No manual data entry required if lookup succeeds.

---

### Rating & Calculation

#### RAT-010: Vehicle Premium Calculation
**Impact:** VIN-derived class code is CRITICAL for vehicle premium calculation.

**Rating Logic:**  
- APP-009: Class Code (auto-populated from VIN lookup) determines which rate tier applies to this vehicle
- Class code is the primary rating factor for commercial auto vehicles
- Different class codes have significantly different premium rates based on vehicle use, operator type, and other factors

**Critical Dependency:** Without valid class code from VIN lookup, system cannot rate the vehicle. Invalid or missing class code blocks quote progression to rating.

---

#### RAT-011: Physical Damage Premium Calculation
**Impact:** VIN-derived RACA symbols determine Comprehensive and Collision premium factors.

**Rating Logic:**  
- APP-018: RACA Comprehensive Symbol determines Comprehensive coverage premium factor
- APP-019: RACA Collision Symbol determines Collision coverage premium factor
- Higher symbol numbers indicate higher risk vehicles, resulting in higher premiums
- Symbols range from 1 (lowest risk) to higher numbers (higher risk)

**Example:** A vehicle with RACA Comprehensive Symbol 5 and Collision Symbol 8 will have higher physical damage premiums than a vehicle with symbols 2 and 3.

---

### Policy Documents
**Impact:** VIN appears on policy declarations page in Schedule of Vehicles section.

**Dec Page Display:**
- VIN Number: [17-character VIN entered here]
- Vehicle Year/Make/Model: [From VIN lookup]
- Listed for each vehicle on policy

---

## Alerts & Messages

### Alert 1: Required Field Validation
**Type:** Validation Error  
**Location:** Vehicles Page - Vehicle Information section  
**Trigger:** User attempts to save vehicle without entering VIN  
**Message:** *"VIN Number is required"*  
**User Action Required:** Enter 17-character VIN  
**Related Rule:** RUL-007: VIN Number Required

### Alert 2: VIN Format Validation
**Type:** Validation Error  
**Location:** Vehicles Page - Vehicle Information section  
**Trigger:** User enters VIN with length ≠ 17 characters  
**Message:** *"VIN must be exactly 17 characters"*  
**User Action Required:** Correct VIN to proper length  
**Related Rule:** RUL-007: VIN Number Required

### Alert 3: VIN Lookup Failure - Invalid Class Code (Downstream)
**Type:** Validation Error  
**Location:** Application Page - Vehicle section  
**Trigger:** VIN lookup fails to retrieve complete data, resulting in empty class code field  
**Message:** *"Invalid class code due to VIN Lookup"*  
**User Action Required:** Verify VIN accuracy or manually enter vehicle details (year, make, model, class code components)  
**Related Rule:** RUL-008: Class Code Validation

---

## State-Specific Variations

None - VIN entry is universal across all states (Indiana, Illinois, Ohio)

---

## Business Rules

### BR-020: VIN Required for All Vehicles
**Rule:** Every vehicle added to a CAP quote must have a VIN number entered.

**Purpose:** VIN is essential for vehicle identification, rating, and policy issuance. VIN lookup provides accurate vehicle details and rating information.

**When Applied:** All CAP quotes, all states

**Enforcement:** Required field validation prevents saving vehicle without VIN (RUL-007)

### BR-021: VIN Lookup Executes on Application Page
**Rule:** VIN entered on Vehicles Page is used to trigger VIN lookup on Application Page (not on Vehicles Page).

**Purpose:** Separates vehicle entry workflow (Vehicles Page) from final data validation and lookup (Application Page). Allows users to quickly add multiple vehicles before lookup overhead.

**When Applied:** All CAP quotes with vehicles

**Process Flow:**
1. User enters VIN on Vehicles Page
2. VIN stored with vehicle record
3. User navigates to Application Page
4. Application Page loads vehicle section
5. VIN lookup executes automatically
6. 17+ fields auto-populate from lookup results

### BR-022: Class Code Essential for Rating
**Rule:** Vehicle cannot be rated without a valid class code.

**Purpose:** Class code is the primary commercial auto rating factor. Missing or invalid class code blocks premium calculation.

**When Applied:** All CAP quotes

**Enforcement:** If VIN lookup fails to provide class code, validation error displays (RUL-008). User must resolve before quote can proceed to rating.

---

## Data Storage

**Property Name:** `Vehicle.VINNumber`  
**Storage Level:** Vehicle object (one VIN per vehicle on quote)  
**Data Type:** String (17 characters)

**On Save:**  
VIN entered by user is saved to the Vehicle object associated with this vehicle record. VIN persists throughout quote lifecycle.

**On Page Load:**  
When editing existing vehicle, system reads VIN from Vehicle object and displays in text field. User can modify VIN if needed.

**On Application Page:**  
VIN is read from Vehicle object and used as input parameter for VIN lookup integration (APP-003: VIN Lookup Integration).

---

## Source Code References

**Primary Location:**  
File: `ctl_CAP_Vehicle.ascx` Lines [TBD]  
Description: VIN text field definition on Quote Vehicle page

**Secondary Location:**  
File: `ctl_CAP_App_Vehicle.ascx` Lines 1733-1826  
Description: VIN field on Application Vehicle page, VIN lookup trigger

**Integration Logic:**  
File: `ctl_CAP_App_Vehicle.ascx.vb` Lines 87-95  
Description: VIN lookup integration binding (triggers APP-003: VIN Lookup Integration)

**Validation Logic:**  
File: `ctl_CAP_App_Vehicle.ascx.vb` Lines 390-416  
Description: Class code validation logic (RUL-008) for VIN lookup failure handling
```

---

## Quality Checklist

**Before finalizing any field transformation, verify all items:**

### ID Assignment
- ✅ ID assigned correctly per prefix system (COV, VEH, DRV, APP, RUL, RAT, INT, NAV)
- ✅ IDs sequential within prefix category
- ✅ Parent-child immediate grouping maintained (children follow parent immediately)
- ✅ No skipped IDs
- ✅ No duplicate IDs
- ✅ No reserved ID blocks (IDs assigned as encountered)

### Formatting
- ✅ All cross-references use ID-first format: `ID-XXX: Name`
- ✅ No instances of `Name (ID-XXX)` format
- ✅ Section headers use ID-first: `#### APP-020: ISO Symbol Matrix`
- ✅ Dependency lists use ID-first format
- ✅ Inline references use ID-first format

### Business Language
- ✅ No CSS classes included
- ✅ No technical helper method names (e.g., no `IsMultistateCapableEffectiveDate()`)
- ✅ No code implementation details
- ✅ All descriptions use business-friendly language
- ✅ Technical concepts translated to business terms

### Dependencies Section
- ✅ Parent Dependencies section lists IDs and names only
- ✅ Child Dependencies section lists IDs and names only
- ✅ No relationship descriptions in Dependencies sections
- ✅ No validation logic in Dependencies sections
- ✅ No messages or triggers in Dependencies sections
- ✅ "None" explicitly stated if no dependencies exist

### Downstream Impacts Section
- ✅ Organized by destination page first (Vehicles, Drivers, Application)
- ✅ Then organized by functional category (Rating & Calculation, Policy Documents)
- ✅ Each impact uses ID-first header (#### RAT-010: ...)
- ✅ All relationship details in this section (not in Dependencies)
- ✅ All validation logic described here
- ✅ All messages and triggers included here
- ✅ "None" explicitly stated if no impact on a particular page

### Alerts & Messages Section
- ✅ Each alert has structured format: Type, Location, Trigger, Message, User Action, Related Rule
- ✅ Message text in quotes and italics: *"Message text"*
- ✅ Related Rule uses ID-first format: RUL-001: Required Field Validation
- ✅ All alerts from source document included

### State-Specific Variations
- ✅ Variations listed by state abbreviation (IN, IL, OH)
- ✅ "None" explicitly stated if no state variations
- ✅ Multistate notes included if applicable

### Business Rules
- ✅ Each rule has BR-XXX identifier (assigned sequentially within field)
- ✅ Structured format: Rule, Purpose, When Applied, Enforcement
- ✅ Business perspective (not technical implementation)

### Data Storage
- ✅ Property name included
- ✅ Storage level specified (Quote/Vehicle/Driver/Policy)
- ✅ Data type noted
- ✅ On Save and On Page Load behaviors described (business terms)
- ✅ Technical details simplified

### Source Code References
- ✅ Primary Location included (File, Lines)
- ✅ Secondary Location included if applicable
- ✅ Configuration file references included
- ✅ Descriptions brief and clear
- ✅ "External Dependencies" noted if applicable

### Required Sections Present
- ✅ Field Specifications
- ✅ Parent Dependencies
- ✅ Child Dependencies
- ✅ Immediate Impacts
- ✅ Downstream Impacts
- ✅ Alerts & Messages
- ✅ State-Specific Variations
- ✅ Business Rules
- ✅ Data Storage
- ✅ Source Code References

### Excluded Sections Removed
- ✅ No "Related Requirements" section
- ✅ No "Testing Considerations" section
- ✅ No CSS Classes in any section
- ✅ No technical implementation details

### Content Quality
- ✅ Field description clear and concise (1-2 sentences)
- ✅ Downstream impacts fully detailed (not just IDs)
- ✅ Validation logic explained in business terms
- ✅ User actions clearly stated
- ✅ Business rules provide context and rationale
- ✅ Examples provided where helpful

---

## HTML Generation

### Step 1: Organize Markdown Files

Once all fields are transformed, organize into folder structure:

```
//ifi/cap_requirements_output/
├── overview.md (Overview & ID Key)
├── coverage_page/
│   ├── cov_001.md
│   ├── cov_002.md
│   ├── cov_003.md
│   └── [etc.]
├── vehicles_page/
│   ├── veh_001.md
│   ├── veh_002.md
│   └── [etc.]
├── drivers_page/
│   ├── drv_001.md
│   ├── drv_002.md
│   └── [etc.]
├── application_page/
│   ├── app_001.md
│   ├── app_002.md
│   └── [etc.]
└── rules/
    ├── validation_rules.md
    ├── rating_rules.md
    ├── integration_points.md
    └── navigation_rules.md
```

---

### Step 2: Use generate_custom_md_viewer Tool

**Tool:** `generate_custom_md_viewer` from `//src/agent_c_tools/src/agent_c_tools/tools/markdown_to_html_report/tool.py`

**Custom Structure JSON:**

```json
{
  "items": [
    {
      "type": "file",
      "name": "Overview",
      "path": "overview.md"
    },
    {
      "type": "folder",
      "name": "Coverage Page",
      "children": [
        {"type": "file", "name": "COV-001: Liability/UM/UIM Limit (Combined)", "path": "coverage_page/cov_001.md"},
        {"type": "file", "name": "COV-002: Liability Limit (Separate)", "path": "coverage_page/cov_002.md"},
        {"type": "file", "name": "COV-003: UM Limit (Separate)", "path": "coverage_page/cov_003.md"},
        {"type": "file", "name": "COV-004: UIM Display (Separate)", "path": "coverage_page/cov_004.md"},
        {"type": "file", "name": "COV-005: UMPD Coverage (Illinois)", "path": "coverage_page/cov_005.md"},
        {"type": "file", "name": "COV-006: UMPD Coverage (Indiana)", "path": "coverage_page/cov_006.md"},
        {"type": "file", "name": "COV-007: UMPD Deductible Options (Indiana)", "path": "coverage_page/cov_007.md"}
      ]
    },
    {
      "type": "folder",
      "name": "Vehicles Page",
      "children": [
        {"type": "file", "name": "VEH-001: VIN Number Entry", "path": "vehicles_page/veh_001.md"},
        {"type": "file", "name": "VEH-002: Vehicle Rating Type", "path": "vehicles_page/veh_002.md"}
      ]
    },
    {
      "type": "folder",
      "name": "Drivers Page",
      "children": [
        {"type": "file", "name": "DRV-001: Driver First Name", "path": "drivers_page/drv_001.md"},
        {"type": "file", "name": "DRV-002: Driver Last Name", "path": "drivers_page/drv_002.md"}
      ]
    },
    {
      "type": "folder",
      "name": "Application Page",
      "children": [
        {"type": "file", "name": "APP-001: ISO Symbol Matrix", "path": "application_page/app_001.md"},
        {"type": "file", "name": "APP-002: Umbrella Eligibility Validation", "path": "application_page/app_002.md"},
        {"type": "file", "name": "APP-003: VIN Lookup Integration", "path": "application_page/app_003.md"}
      ]
    },
    {
      "type": "folder",
      "name": "Rules",
      "children": [
        {"type": "file", "name": "Validation Rules (RUL-XXX)", "path": "rules/validation_rules.md"},
        {"type": "file", "name": "Rating Rules (RAT-XXX)", "path": "rules/rating_rules.md"},
        {"type": "file", "name": "Integration Points (INT-XXX)", "path": "rules/integration_points.md"},
        {"type": "file", "name": "Navigation Rules (NAV-XXX)", "path": "rules/navigation_rules.md"}
      ]
    }
  ]
}
```

**Output:** `//ifi/cap_requirements_viewer.html`

---

### Step 3: Verify HTML Output

**Check:**
- TOC navigation works correctly
- All links between requirements functional
- ID-first format preserved in HTML
- Business language maintained
- No technical jargon visible
- Clean, professional appearance
- Mobile-responsive (if tool supports)

---

## End of Transformation Guide

This guide provides complete instructions for transforming CAP requirements from technical extraction format to client-friendly deliverable format. Follow each step systematically, use the quality checklist rigorously, and reference the complete examples for guidance.

**Key Success Factors:**
1. Sequential ID assignment with parent-child immediate grouping
2. Consistent ID-first format throughout
3. Business-friendly language (no technical details)
4. Dependencies sections minimal (IDs only), Downstream Impacts sections detailed
5. Complete quality checklist verification for every field

**Reusability:** This guide is LOB-agnostic and can be used for WCP, CGL, and future LOBs with minimal adjustments to page names and field specifics.
