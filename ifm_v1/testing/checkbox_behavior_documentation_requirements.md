# CHECKBOX BEHAVIOR DOCUMENTATION REQUIREMENTS

**Purpose:** Ensure ALL verifiable source code behaviors of checkboxes are documented
**Context:** Preparing for comprehensive endorsement audit in WCP document
**Requirement:** Zero assumptions - only verifiable checkbox behaviors from source code

---

## COMPLETE CHECKBOX BEHAVIOR CHECKLIST

For EVERY checkbox in the system, the following behaviors MUST be verified and documented if they exist in source code:

### 1. BASIC CHECKBOX PROPERTIES
- [ ] **Field Label:** Exact text label from ASCX markup
- [ ] **Field ID:** Control ID from ASCX markup
- [ ] **Position:** Where checkbox appears on page
- [ ] **Required Status:** Optional vs. Required
- [ ] **Default State:** Checked or unchecked on page load

### 2. CONDITIONAL VISIBILITY
- [ ] **Visibility Triggers:** What conditions make checkbox visible/hidden
- [ ] **State Dependencies:** Which states must be present for visibility
- [ ] **Date Dependencies:** Any effective date thresholds affecting visibility
- [ ] **Other Field Dependencies:** Other selections that control visibility

### 3. SELECTION BEHAVIORS (When Checked)
- [ ] **JavaScript Alert:** Any popup alerts triggered on check
- [ ] **Informational Text Display:** Any conditional help text that appears
- [ ] **Progressive Disclosure:** Fields that become visible when checked
- [ ] **Field Enabling:** Fields that become enabled when checked
- [ ] **Field Validation Changes:** Required fields that appear when checked
- [ ] **Data Storage:** Exact field/flag set when checked (field name and value)

### 4. DESELECTION BEHAVIORS (When Unchecked)
- [ ] **Confirmation Dialog:** Any "Are you sure?" dialogs on uncheck
- [ ] **Data Clearing:** What data gets cleared when unchecked
- [ ] **Field Hiding:** Progressive disclosure fields that hide
- [ ] **Field Disabling:** Fields that become disabled when unchecked
- [ ] **Data Storage:** Exact field/flag cleared when unchecked

### 5. VALIDATION BEHAVIORS
- [ ] **Form Submission Validation:** Any validation that prevents save
- [ ] **Error Messages:** Exact text of validation error messages
- [ ] **Missing Data Alerts:** Alerts for incomplete related data
- [ ] **Cross-Field Validation:** Dependencies with other field values

### 6. DOWNSTREAM DATA REQUIREMENTS
- [ ] **Application Page Impact:** Does checking this require data entry elsewhere?
- [ ] **Required Name Fields:** Must users add named records? (verify in Application module code)
- [ ] **Document Upload Requirements:** Are documents required? (verify upload validation)
- [ ] **Count Requirements:** Must user add X number of records?

### 7. CONDITIONAL INFORMATIONAL TEXT
- [ ] **Help Text Display:** Any informational text that appears near checkbox
- [ ] **State-Specific Guidance:** Text that changes based on states
- [ ] **Form Submission Instructions:** Links to forms or submission guidance
- [ ] **Regulatory Requirements:** Compliance instruction text

### 8. MULTI-STATE COORDINATION
- [ ] **State Quote Assignment:** Which state SubQuote gets the flag?
- [ ] **Governing State Logic:** Does it go to governing state only?
- [ ] **Multi-State Distribution:** Does it apply to all state quotes?
- [ ] **State-Specific Variations:** Different behavior per state?

### 9. JAVASCRIPT EVENT HANDLERS
- [ ] **OnClick Events:** What JavaScript fires when clicked
- [ ] **OnChange Events:** What happens when state changes
- [ ] **Confirmation Dialogs:** JavaScript confirm() calls
- [ ] **Alert Dialogs:** JavaScript alert() calls
- [ ] **Field Manipulation:** JavaScript that enables/disables/shows/hides fields

### 10. CODE-BEHIND LOGIC
- [ ] **Save Method Handling:** How checkbox state is processed on save
- [ ] **Load Method Handling:** How checkbox state is set on page load
- [ ] **Validation Method Logic:** Server-side validation for checkbox
- [ ] **Conditional Logic:** If/Then statements based on checkbox state

---

## MANDATORY SOURCE CODE VERIFICATION LOCATIONS

For each checkbox, verify behavior in these source locations:

### ASCX Markup File (.ascx)
- [ ] Checkbox control definition with ID and label
- [ ] Conditional informational text elements (class="informationalText")
- [ ] Progressive disclosure field containers (visibility logic)
- [ ] Conditional row/section visibility (runat="server" with ID)

### Code-Behind File (.ascx.vb)
- [ ] Page Load method - checkbox state initialization
- [ ] Save method - checkbox state storage logic
- [ ] Validation method - checkbox-related validation
- [ ] Event handlers - checkbox change events

### JavaScript File (.js)
- [ ] Checkbox change event handlers
- [ ] Alert/confirm dialog triggers
- [ ] Progressive disclosure show/hide logic
- [ ] Field enabling/disabling logic
- [ ] Validation logic

### Related Application Module Files
- [ ] Application page controls that appear when checkbox checked
- [ ] Validation for required name fields
- [ ] "Missing Name" or similar validation messages
- [ ] Record count validation

---

## DOCUMENTATION STANDARD FOR CHECKBOX BEHAVIORS

### Required Section Structure:

```markdown
## [X.X] [Endorsement/Feature Name]

### [X.X1] Field Specifications
- **Field Type:** Checkbox [with progressive disclosure if applicable]
- **Business Label:** "[Exact label text]"
- **Control ID:** [ASCX control ID]
- **Position:** [Section location]
- **Required Status:** Optional (user choice)
- **State Availability:** [Visibility conditions]
- **Default State:** [Checked/Unchecked on load]

### [X.X2] Conditional Visibility
**Visible When:** [Exact conditions from code]
**Hidden When:** [Exact conditions from code]
[If informational text displays conditionally, note trigger here]

### [X.X3] User Selections/User Interactions

**When Checkbox is Selected:**
- [Behavior 1 with source reference]
- [Behavior 2 with source reference]
- [Progressive disclosure behavior if applicable]
- [Alert/informational text display if applicable]

**When Checkbox is Unchecked:**
- [Behavior 1 with source reference]
- [Confirmation dialog if applicable]
- [Data clearing behavior if applicable]

### [X.X4] Progressive Disclosure Fields (if applicable)
[Document any fields that appear when checkbox is checked]
- **Field Name:** [Name and type]
- **Required Status:** [Required when visible]
- **Validation:** [Any validation behavior]

### [X.X5] Application Page Requirements (if applicable)
[ONLY if verified in Application module source code]
- **Section Displayed:** [Name of Application page section]
- **Required Fields:** [Name fields and other required data]
- **Validation Messages:** [Exact error text]

### [X.X6] Data Storage
- **Primary Storage:** [Exact field name and value when checked]
- **Storage Location:** [SubQuote assignment - Governing/Indiana/Illinois/Kentucky]
- **Value When Checked:** [Exact value stored]
- **Value When Unchecked:** [How data is cleared]

### [X.X7] Informational Guidance (if applicable)
**Guidance [N]: [Brief Description]**
- **Display Trigger:** [When informational text appears]
- **Content:** [Exact text with formatting]
- **Purpose:** [Instruction/regulatory requirement]
- **Source:** [ASCX file, lines X-Y]

### [X.X8] UI Alert Messages
**Alert [N]: [Description]**
- **Location:** [Where alert appears]
- **Trigger:** [User action that causes alert]
- **Alert Text:** **"[Exact alert text]"**
- **Alert Type:** [JavaScript popup / Validation error / Confirmation dialog]

### [X.X9] Source Code Details
**Primary Location:** [ASCX file lines, VB file lines]
**Secondary Location:** [JavaScript file methods]
**External Dependencies:** [Related Application module files if applicable]
```

---

## PROHIBITED DOCUMENTATION

**DO NOT document these without source code verification:**
- ❌ Application page behavior unless verified in Application module source
- ❌ Downstream rating/premium impacts unless verified in rating code
- ❌ Underwriting workflow triggers unless verified in workflow code
- ❌ Claims processing impacts unless verified in claims system code
- ❌ Document generation impacts unless verified in document generation code

**ONLY document what is directly verifiable in VelociRater source code.**

---

## AUDIT PROTOCOL FOR ENDORSEMENT CHECKBOXES

### Step 1: Identify All Checkboxes
Scan ASCX file for all `<asp:CheckBox>` controls in endorsement sections

### Step 2: For Each Checkbox, Verify:
1. Run through complete behavior checklist above
2. Check ASCX markup for informational text near checkbox
3. Check code-behind for Save/Load/Validation logic
4. Check JavaScript for event handlers and alerts
5. Check Application module IF checkbox name suggests application page impact

### Step 3: Document Only Verified Behaviors
Use the documentation standard structure above, including ONLY behaviors found in source code

### Step 4: Mark Application Page Requirements as Verified or Omitted
- IF Application module source verified: Document with source reference
- IF Application module NOT verified: OMIT section entirely (do not assume)

---

## QUALITY GATES FOR CHECKBOX DOCUMENTATION

**Vera MUST verify for each checkbox:**
- [ ] All JavaScript alerts documented with exact text
- [ ] All informational text documented with exact content
- [ ] All progressive disclosure behaviors documented
- [ ] All confirmation dialogs documented
- [ ] All data storage fields documented with exact names
- [ ] NO assumptions about Application page behavior without source verification
- [ ] NO assumptions about downstream rating/underwriting/claims impacts

**Rejection Criteria:**
- Missing informational text that exists in ASCX markup
- Missing JavaScript alert that exists in .js file
- Missing progressive disclosure that exists in code
- Assumptions about Application page without source verification
- Assumptions about downstream impacts without source verification

---

**This checklist ensures COMPLETE checkbox behavior documentation with ZERO assumptions for the comprehensive WCP endorsement audit.**