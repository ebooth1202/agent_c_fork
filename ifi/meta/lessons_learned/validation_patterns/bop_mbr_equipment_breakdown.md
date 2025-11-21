# Lesson Learned: BOP MBR Equipment Breakdown - Mandatory Coverage with Version Logic

**Date Identified:** 2025-11-19  
**Identified By:** Rita (Extraction Coordinator) during BOP Phase 1  
**Documented By:** Doug (Main Orchestrator)  
**LOB Context:** BOP (Business Owners Policy)  
**Pattern Type:** Validation / Business Rules / Version-Specific Behavior

---

## Pattern Overview

BOP Equipment Breakdown coverage exhibits **version-specific mandatory behavior** based on whether the quote uses the MBR (Market-Based Rating) version. This pattern represents a complex business rule where:

1. **Pre-MBR Version:** Equipment Breakdown is OPTIONAL with user-selectable deductible
2. **MBR Version:** Equipment Breakdown is MANDATORY with fixed default deductible
3. Coverage always has location-level application (each location can have different options)

**Key Learning:** Same coverage behaves differently based on version/effective date, requiring careful documentation of conditional mandatory requirements and deductible selection logic.

---

## BOP Equipment Breakdown Detailed Behavior

### Pre-MBR Version (Before MBR Effective Date)

**User Selection:**
- Checkbox: **"Equipment Breakdown"** (per location)
- State: OPTIONAL - User can check or uncheck
- When unchecked: Coverage not included on quote

**When Checked:**
- Deductible dropdown: **"Deductible"** becomes visible/enabled
- Options: **"$500"**, **"$1,000"**, **"$2,500"** (from DiamondStaticData.xml)
- User MUST select deductible value
- No default deductible (dropdown starts blank or requires selection)

**Validation:**
```vb
If chkEquipmentBreakdown.Checked Then
    If ddEquipmentBreakdownDeductible.SelectedValue = "" Then
        AddError("Equipment Breakdown Deductible is required when coverage is selected")
    End If
End If
```

### MBR Version (After MBR Effective Date)

**User Selection:**
- Checkbox: **"Equipment Breakdown"** (per location)
- State: DISABLED (checked by default, cannot be unchecked)
- Coverage is MANDATORY - always included on quote

**Deductible Logic:**
- Deductible dropdown: Hidden or disabled
- Fixed default deductible: **"$1,000"** (hardcoded, not user-selectable)
- No user selection required (system assigns default)

**Informational Message:**
> **"Equipment Breakdown coverage is mandatory for MBR version. Deductible is set to $1,000."**

**Validation:**
```vb
If IsMBRVersion() Then
    ' Ensure coverage is always selected
    chkEquipmentBreakdown.Checked = True
    chkEquipmentBreakdown.Enabled = False
    
    ' Set fixed deductible
    EquipmentBreakdownDeductible = 1000
    ddEquipmentBreakdownDeductible.Visible = False
Else
    ' Optional coverage with user-selectable deductible
    chkEquipmentBreakdown.Enabled = True
    If chkEquipmentBreakdown.Checked Then
        ddEquipmentBreakdownDeductible.Visible = True
    End If
End If
```

---

## Version Detection Logic

### MBR Effective Date Check

**Code Pattern:**
```vb
Private Function IsMBRVersion() As Boolean
    Dim mbrEffectiveDate As Date = GetMBREffectiveDate()
    Return Quote.EffectiveDate >= mbrEffectiveDate
End Function

Private Function GetMBREffectiveDate() As Date
    ' MBR version effective date (example: January 1, 2024)
    Return New Date(2024, 1, 1)
End Function
```

**Business Rule:**
- MBR effective date is a configuration value (likely in database or config file)
- Quote effective date >= MBR effective date → MBR version behavior
- Quote effective date < MBR effective date → Pre-MBR version behavior

---

## Location-Level Application

**Equipment Breakdown is managed per location:**

**Scenario:** Quote with 3 locations

**Pre-MBR Version:**
- Location 1: User checks Equipment Breakdown, selects **"$500"** deductible
- Location 2: User leaves Equipment Breakdown unchecked (no coverage)
- Location 3: User checks Equipment Breakdown, selects **"$2,500"** deductible

**MBR Version:**
- Location 1: Equipment Breakdown checked (mandatory), deductible = $1,000 (fixed)
- Location 2: Equipment Breakdown checked (mandatory), deductible = $1,000 (fixed)
- Location 3: Equipment Breakdown checked (mandatory), deductible = $1,000 (fixed)

**Key Difference:**
- Pre-MBR: Per-location user choice (optional, different deductibles)
- MBR: All locations must have coverage (mandatory, same deductible)

---

## UI Behavior Differences

### Pre-MBR Version UI

**Equipment Breakdown Section (per location):**
```
☐ Equipment Breakdown
    Deductible: [Dropdown: Select...] (hidden until checkbox checked)
```

**After Checking Checkbox:**
```
☑ Equipment Breakdown
    Deductible: [Dropdown: $500 / $1,000 / $2,500] (visible, required)
```

### MBR Version UI

**Equipment Breakdown Section (per location):**
```
☑ Equipment Breakdown (disabled, always checked)
    Deductible: $1,000 (displayed as text, not dropdown)
```

**Informational Message (displayed once per quote, not per location):**
```
ℹ️ Equipment Breakdown coverage is mandatory for MBR version. Deductible is set to $1,000.
```

---

## Extraction Implications

### For Utah (UI Specialist)

**Must Document BOTH Versions:**

**Pre-MBR Version:**
- Checkbox: **"Equipment Breakdown"** (per location) - OPTIONAL
- Progressive disclosure: Checkbox reveals deductible dropdown
- Dropdown: **"Deductible"** with options **"$500"**, **"$1,000"**, **"$2,500"**

**MBR Version:**
- Checkbox: **"Equipment Breakdown"** (per location) - MANDATORY (disabled, always checked)
- No deductible dropdown (fixed at $1,000)
- Informational message: **"Equipment Breakdown coverage is mandatory for MBR version. Deductible is set to $1,000."**

**Key Documentation:**
- Clearly state version-dependent behavior
- Document conditional progressive disclosure (Pre-MBR only)
- Document informational message (MBR only)

### For Victor (Validation Specialist)

**Must Document Conditional Validation:**

**Pre-MBR Version Validation:**
```
CONDITIONAL: IF Equipment Breakdown checkbox is checked
  THEN Deductible dropdown is REQUIRED
  ERROR: "Equipment Breakdown Deductible is required when coverage is selected"
```

**MBR Version Validation:**
```
MANDATORY: Equipment Breakdown checkbox is ALWAYS checked (enforced by system)
  NO user validation needed (coverage is forced)
  Deductible is fixed at $1,000 (no validation needed)
```

**Business Rule:**
```
IF Quote.EffectiveDate >= MBR Effective Date
  THEN Equipment Breakdown is MANDATORY for all locations
ELSE
  Equipment Breakdown is OPTIONAL per location
```

### For Cody (Code-Behind Specialist)

**Must Document:**
- Version detection logic: `IsMBRVersion()` method
- MBR effective date configuration source
- Pre-MBR checkbox/dropdown progressive disclosure logic
- MBR checkbox disable logic and fixed deductible assignment
- Location-level iteration (coverage managed per location)

### For Mary (Alert/Message Specialist)

**Must Document:**
- Informational message for MBR version (displayed at page load or coverage section load)
- Validation error for Pre-MBR version (deductible required when coverage selected)
- Message context: When message appears (MBR version only, triggered by effective date)

---

## Similar Patterns in Other LOBs

### Version-Specific Mandatory Coverage Pattern

**Characteristics:**
1. Coverage is optional in older version, mandatory in newer version
2. Version determined by effective date threshold
3. UI changes based on version (enabled vs disabled controls)
4. Default values may differ by version

**Expected in:**
- **CPP (Commercial Package Policy):** Equipment Breakdown likely follows same pattern
- **Other Commercial LOBs:** Regulatory changes may create version-specific mandatory coverages

### Effective Date Threshold Pattern

**Characteristics:**
1. Business rule changes at specific date
2. System checks: `Quote.EffectiveDate >= ThresholdDate`
3. Different behavior before/after threshold
4. Threshold date may be state-specific or LOB-wide

**Examples:**
- WCP Kentucky Rejection of Coverage: Only available for effective dates >= Kentucky WCP effective date
- WCP Multistate Capability: Different endorsements available based on multistate effective date threshold

---

## Application to Future LOBs

### Identifying Version-Specific Patterns

**Code Clues:**
```vb
' Effective date comparison
If Quote.EffectiveDate >= ConfigValue Then
    ' New version behavior
Else
    ' Old version behavior
End If
```

**Configuration Clues:**
- Look for configuration keys: `[LOB]EffectiveDate`, `MBREffectiveDate`, `NewVersionDate`
- Check DiamondStaticData.xml for date-based rules
- Database configuration tables may store version thresholds

**UI Clues:**
- Checkbox disabled but checked (mandatory coverage)
- Informational message explaining mandatory behavior
- Dropdown hidden/disabled with fixed default value

### Documentation Requirements

**Utah Must Document:**
- [ ] Pre-version behavior (optional, user-selectable)
- [ ] Post-version behavior (mandatory, system-assigned)
- [ ] Version detection rule (effective date threshold)
- [ ] UI differences (enabled vs disabled controls)
- [ ] Informational messages (version-specific)

**Victor Must Document:**
- [ ] Conditional validation (pre-version: IF selected THEN required)
- [ ] Mandatory enforcement (post-version: always required)
- [ ] Version business rule (effective date threshold)

**Cody Must Document:**
- [ ] Version detection method (IsMBRVersion or similar)
- [ ] Threshold date configuration source
- [ ] Pre-version control logic (progressive disclosure)
- [ ] Post-version control logic (disable + assign default)

**Mary Must Document:**
- [ ] Informational message (post-version explanation)
- [ ] Validation error (pre-version required field)
- [ ] Message context (when displayed, version-dependent)

---

## Success Criteria

**For future LOB extractions with version-specific mandatory coverages:**

✅ **Behavior Documented:**
- [ ] Pre-version behavior (optional)
- [ ] Post-version behavior (mandatory)
- [ ] Version threshold documented (effective date)

✅ **UI Differences Documented:**
- [ ] Pre-version UI (checkbox enabled, dropdown visible)
- [ ] Post-version UI (checkbox disabled, dropdown hidden/fixed)
- [ ] Informational messages (post-version)

✅ **Validation Rules Documented:**
- [ ] Pre-version validation (conditional: IF selected THEN deductible required)
- [ ] Post-version validation (mandatory: coverage always included)
- [ ] Business rule (effective date threshold)

✅ **Code Logic Documented:**
- [ ] Version detection method
- [ ] Threshold date source
- [ ] Control enable/disable logic
- [ ] Default value assignment (post-version)

---

## Red Flags: Version-Specific Pattern Missed

**Symptoms of Incomplete Extraction:**
- Utah documents Equipment Breakdown as "optional" without mentioning MBR mandatory behavior
- Victor documents validation as "required when selected" without version context
- Cody documents progressive disclosure logic without MBR disable logic
- Mary documents validation error but misses informational message

**Prevention:**
- When checkbox appears disabled but checked, investigate version-specific logic
- When "mandatory" informational message found, investigate effective date threshold
- When dropdown is hidden but field has value, check for version-specific defaults
- Search code for: `EffectiveDate`, `>= threshold`, `MBR`, version detection methods

---

## BOP Equipment Breakdown Summary

**Coverage Name:** Equipment Breakdown (Location-Level)

**Pre-MBR Version (Effective Date < MBR Threshold):**
- Optional per location
- User-selectable deductible: **"$500"**, **"$1,000"**, **"$2,500"**
- Validation: Deductible required when coverage selected

**MBR Version (Effective Date >= MBR Threshold):**
- Mandatory for all locations
- Fixed deductible: $1,000 (not user-selectable)
- Informational message: **"Equipment Breakdown coverage is mandatory for MBR version. Deductible is set to $1,000."**
- No validation needed (coverage forced by system)

**Version Detection:**
- Compare Quote.EffectiveDate to MBR effective date configuration value
- MBR effective date likely stored in database or config file

---

**Pattern Status:** DOCUMENTED - Ready for application to future LOB cycles  
**Priority:** HIGH - Version-specific mandatory coverages likely exist in other LOBs  
**Complexity:** ADVANCED - Requires understanding of version detection, conditional UI, and business rule thresholds  
**Estimated Impact:** Prevents incomplete documentation of version-specific behavior

---

**Identified By:** Rita (Extraction Coordinator)  
**Documented By:** Doug (Main Orchestrator)  
**Date:** 2025-11-19  
**Source LOB:** BOP (Business Owners Policy)  
**Applied To:** Future LOB cycles with version-specific mandatory coverages (CPP Equipment Breakdown expected, other regulatory-driven mandatory coverages)
