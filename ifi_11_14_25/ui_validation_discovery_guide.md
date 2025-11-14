# UI Field Validation Discovery Guide
## Systematic Methodology for Identifying Hidden Validation Requirements

**Document Purpose**: This guide provides a systematic approach to discovering complex UI field validation patterns that may not be apparent from visual inspection alone, particularly in legacy VB.NET applications with LOB-specific conditional logic.

**Critical Context**: UI fields may appear optional (no asterisk indicator) but contain hidden validation requirements based on Line of Business (LOB), state selection, business entity type, or conditional visibility. Missing these validations during requirements extraction leads to incomplete modernization requirements.

---

## 🎯 CONDITIONS TO IDENTIFY ERROR VALIDATIONS

### 1. CODE SEARCH PATTERNS (High Priority)

#### LOB-Specific Validation Override Patterns:
```vb
' Primary pattern that caught the SSN validation
OrElse Me.Quote.LobType = QuickQuoteLobType.[LOB]
OrElse Quote.LobType = QuickQuoteLobType.[LOB]
OrElse govStateQuote.LobType = QuickQuoteLobType.[LOB]

' Alternative LOB check patterns
If Me.Quote.LobType = QuickQuoteLobType.[LOB] Then
Select Case Me.Quote.LobType
When Quote.LobType = QuickQuoteLobType.[LOB]
```

#### Validation Method Binding Patterns:
```vb
' Validation helper calls that might have LOB conditions
ValidationHelper.Val_BindValidationItemToControl
Me.ValidationHelper.Val_
.Val_IsValid[FieldType]
.Val_IsRequired
```

#### Error Message Generation Patterns:
```csharp
ValidationItem("Invalid " + fieldName
ValidationItem("Missing " + fieldName
valList.Add(new ValidationItem(
hasError = true
```

---

### 2. LOGICAL CONDITIONS FOR IDENTIFICATION

#### Condition A: UI vs. Validation Mismatch
**TRIGGER**: Field appears optional in UI (no asterisk) but shows validation errors

**SEARCH**: 
- Field has no * in label
- BUT field shows "Missing [FieldName]" or "Invalid [FieldName]" errors
- ACTION: Check for LOB-specific validation overrides

**Example**:
```
UI Display: "SSN" (no asterisk)
Error Message: "Missing SSN"
Source: OrElse Me.Quote.LobType = QuickQuoteLobType.WC
```

---

#### Condition B: Conditional Field Validation
**TRIGGER**: Field visibility is conditional (dropdown selection reveals field)

**SEARCH**:
- Field has `style="display: none"` initially
- Field becomes visible based on dropdown/checkbox selection
- ACTION: Check if visible field has validation requirements

**Example**:
```html
<div id="additionalInsuredSection" style="display: none">
    <asp:TextBox ID="txtAdditionalInsuredName" runat="server" />
</div>
```

---

#### Condition C: LOB-Specific Field Behavior
**TRIGGER**: Same field behaves differently across LOBs

**SEARCH**:
- Field exists in multiple LOB forms
- Field shows different validation behaviors in testing
- ACTION: Search for LOB type conditionals in validation logic

**Example**:
Workers Comp requires SSN, but Commercial General Liability does not.

---

#### Condition D: Complex Validation Logic
**TRIGGER**: Validation method contains complex conditional statements

**SEARCH**:
- Validation methods with multiple If/OrElse/AndAlso conditions
- Methods checking multiple properties before applying validation
- ACTION: Trace through all conditional branches

**Example**:
```vb
If Not String.IsNullOrEmpty(txtSSN.Text) OrElse 
   Me.Quote.LobType = QuickQuoteLobType.WC OrElse
   Me.Quote.EntityType = EntityType.Individual Then
    ' Validation applies
End If
```

---

### 3. SYSTEMATIC DISCOVERY PROCESS

#### Step 1: Field Inventory
```
FOR EACH field on page:
  1. Note UI appearance (required asterisk or not)
  2. Test field with empty/invalid/valid input
  3. Record any error messages that appear
  4. Flag mismatches between UI appearance and error behavior
```

**Output**: Spreadsheet or table with columns:
- Field ID
- Field Label
- UI Appearance (Required * or Optional)
- Test Result (Error message or Success)
- Mismatch Flag (Yes/No)

---

#### Step 2: Source Code Validation Tracing
```
FOR EACH field showing validation errors:
  1. Find field definition in .ascx file
  2. Search for field ID in .ascx.vb validation methods
  3. Look for ValidationHelper calls involving the field
  4. Search for LOB type conditionals in same methods
  5. Trace validation method calls to error message generation
```

**Key Files to Examine**:
- `[PageName].ascx` - UI field definition
- `[PageName].ascx.vb` - Page-level validation binding
- `*Validator.cs` - Business logic validation
- `ValidationHelper.cs` - Validation execution
- `VRGeneralValidations.cs` - Error message generation

---

#### Step 3: Cross-LOB Comparison
```
FOR EACH LOB using same field:
  1. Test same field behavior across different LOBs
  2. Compare validation error messages
  3. Note any differences in required vs. optional behavior
  4. Search source for LOB-specific conditional logic
```

**Example Matrix**:
| Field | Workers Comp | Commercial GL | Auto | Property |
|-------|--------------|---------------|------|----------|
| SSN   | Required     | Optional      | Optional | Optional |
| FEIN  | Optional     | Required      | Required | Required |

---

### 4. HIGH-RISK PATTERNS TO INVESTIGATE

#### Pattern 1: Optional-Looking Required Fields
**Characteristics**:
- Field has no asterisk in UI label
- Field is in conditional visibility section (dropdown reveals it)  
- Field is related to tax/identification information
- Field is in Workers Compensation or Commercial LOBs

**Action**: Search for LOB conditionals in validation logic

---

#### Pattern 2: Progressive Disclosure Fields
**Characteristics**:
- Checkbox selection reveals additional fields
- Dropdown selection reveals additional fields
- These revealed fields may have hidden validation requirements

**Example**:
```javascript
// Checkbox reveals endorsement section
if (chkAddEndorsement.checked) {
    divEndorsementDetails.style.display = "block";
    // Hidden fields now require validation
}
```

**Action**: Trace validation logic for dynamically revealed fields

---

#### Pattern 3: State-Dependent Validation
**Characteristics**:
- Fields that appear/disappear based on state selection
- Endorsement fields with state-specific requirements
- Named individual fields with state-specific validation

**Example**:
California may require additional insured information that other states do not.

**Action**: Check for state code conditionals in validation

---

#### Pattern 4: Business Entity Dependent Fields
**Characteristics**:
- Fields that change based on Legal Entity selection
- Tax ID fields that change based on business type
- Fields dependent on Individual vs. Commercial classification

**Example**:
- Individual entity requires SSN
- Corporation/LLC requires FEIN

**Action**: Search for EntityType conditionals

---

### 5. ERROR MESSAGE INVESTIGATION TRIGGERS

#### When to Deep-Dive into Validation:
1. **Error appears for "optional" field** → Search for LOB overrides
2. **Error text doesn't match field label** → Trace error generation source
3. **Same field behaves differently in different contexts** → Check conditional logic
4. **Field validation seems inconsistent** → Look for complex if/else conditions
5. **Required field has no UI asterisk** → Check for dynamic requirement logic

---

### 6. SPECIFIC CODE FILE INVESTIGATION PRIORITY

#### High Priority Files for Validation Discovery:
```
1. [Control].ascx.vb - Page-level validation binding
2. *Validator.cs files - Business logic validation
3. ValidationHelper classes - Validation execution
4. VRGeneralValidations.cs - Error message generation
5. CommonValidations.cs - Format validation rules
```

#### Search Order:
1. **Start with .ascx.vb file** (page-level validation binding)
   - Look for Page_Load, btnSubmit_Click, validation method calls
2. **Follow ValidationHelper calls** to business logic
   - Trace Val_BindValidationItemToControl calls
3. **Trace error message generation** to final display
   - Find where ValidationItem objects are created
4. **Check for LOB conditionals** at each level
   - Search for QuickQuoteLobType references

---

### 7. TESTING-BASED DISCOVERY

#### Required Test Scenarios for Each Field:

**Test 1: Empty field submission**
- Does error appear?
- What is exact error text?

**Test 2: Invalid format input (if applicable)**
- Does format validation trigger?
- What is exact error text?

**Test 3: Cross-LOB comparison (if applicable)**
- Same field behavior in different LOBs?
- Different error messages?

**Test 4: Conditional visibility testing**
- Field appears when expected?
- Validation applies when visible?

**Test 5: Entity type variation**
- Field behavior changes with Individual vs. Corporation?
- Different validation requirements?

---

### 8. VALIDATION RED FLAGS

#### Immediate Investigation Triggers:
- ⚠️ **Field shows error but has no asterisk in UI**
- ⚠️ **Error message mentions "Invalid [FieldName]" for empty field**
- ⚠️ **Field becomes visible conditionally and shows validation errors**
- ⚠️ **Same field works differently in different LOBs**
- ⚠️ **Complex if/else logic in validation methods**
- ⚠️ **ValidationHelper calls with OrElse conditions**
- ⚠️ **Tax/identification fields without clear required indicators**
- ⚠️ **State-specific field behavior differences**

---

## 🔍 PRACTICAL EXAMPLE: SSN Field Discovery

### Scenario:
SSN field in Workers Compensation quote entry page appears optional (no asterisk) but shows "Missing SSN" error on submission.

### Discovery Process:

**Step 1: Field Inventory**
- Field ID: `txtSSN`
- UI Label: "SSN" (no asterisk)
- Test Result: Shows "Missing SSN" error when empty
- Mismatch: YES ⚠️

**Step 2: Source Code Tracing**
```vb
' Found in QuoteEntry.ascx.vb
Private Sub BindValidations()
    ValidationHelper.Val_BindValidationItemToControl(
        txtSSN,
        Function() ValidateSSN()
    )
End Sub

Private Function ValidateSSN() As ValidationItem
    If String.IsNullOrEmpty(txtSSN.Text) AndAlso
       (Me.Quote.LobType = QuickQuoteLobType.WC OrElse
        Me.Quote.EntityType = EntityType.Individual) Then
        Return New ValidationItem("Missing SSN", txtSSN.ClientID)
    End If
    Return Nothing
End Function
```

**Step 3: Pattern Identified**
- LOB-specific validation override found
- SSN required for Workers Comp LOB
- SSN also required for Individual entity types

**Step 4: Requirement Documented**
```
REQ-UI-001: SSN Validation
- Field: SSN (txtSSN)
- UI Appearance: Optional (no asterisk)
- Actual Behavior: Required when LOB = Workers Comp OR EntityType = Individual
- Validation Logic: QuoteEntry.ascx.vb, ValidateSSN()
- Error Message: "Missing SSN"
- Business Rule: Workers Compensation policies require SSN for individuals
```

---

## 📋 CHECKLIST FOR REQUIREMENTS EXTRACTION

Use this checklist for each UI page/form:

### Pre-Analysis:
- [ ] Read this guide and ui_validation_patterns metadata
- [ ] Identify LOBs that use this page
- [ ] Note any conditional visibility sections

### Field-by-Field Analysis:
- [ ] Document UI appearance (required * or optional)
- [ ] Test with empty input, record error message
- [ ] Test with invalid input (if applicable)
- [ ] Search source for field validation binding
- [ ] Check for LOB/state/entity conditionals
- [ ] Cross-reference behavior across LOBs

### Validation Logic Tracing:
- [ ] Find .ascx.vb validation methods
- [ ] Trace ValidationHelper calls
- [ ] Follow error message generation
- [ ] Document all conditional branches

### Cross-Validation:
- [ ] Test same field across different LOBs
- [ ] Test with different entity types
- [ ] Test with different state selections
- [ ] Verify conditional visibility validation

### Documentation:
- [ ] Document actual validation requirements (not just UI appearance)
- [ ] Note LOB-specific overrides
- [ ] Document conditional validation logic
- [ ] Link to source code locations
- [ ] Flag any UI/validation mismatches for modernization

---

## 🎯 EXPECTED OUTCOMES

When this methodology is properly applied:

✅ **No missed validations** - All field validation requirements discovered
✅ **LOB-specific rules documented** - Conditional validation logic traced
✅ **UI/code mismatches identified** - Modernization improvements noted
✅ **Complete traceability** - Every requirement linked to source
✅ **Test coverage** - All validation scenarios documented

---

## 📚 RELATED REFERENCES

- Strategic Lessons Learned: `//IFI/meta/lessons_learned/by_category/ui_validation_patterns`
- VB.NET Gotchas: `//IFI/meta/lessons_learned/by_category/vb_net_gotchas`
- Requirements Gaps: `//IFI/meta/lessons_learned/by_category/requirements_gaps`

---

**Last Updated**: 2025-11-13  
**Author**: Requirements Engineering Team  
**Status**: Active - Apply to all UI-heavy legacy application analysis
