# WCP Configuration Extraction Findings

**LOB:** WCP (Workers Compensation)  
**Extraction Date:** 2024  
**Specialist:** Connie (Configuration Specialist)  
**Source Files Analyzed:**
- DiamondStaticData.xml (Primary configuration)
- ctl_WCP_Coverages.ascx (UI reference)
- ctl_WCP_Coverages.ascx.vb (Configuration loading patterns)
- State override files: IN, IL, KY (checked - no WCP-specific overrides found)

---

## Configuration Overview

WCP Policy Level Coverages uses XML-based static configuration for dropdown option lists. The primary configurable field identified is **Employer's Liability Limits**, which loads options from DiamondStaticData.xml.

**Configuration Loading Pattern:**
The code-behind uses `QQHelper.LoadStaticDataOptionsDropDown` method to populate dropdowns from XML:
```vb
QQHelper.LoadStaticDataOptionsDropDown(ddlEmployersLiability, 
    QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuoteClassName.QuickQuoteObject, 
    QuickQuote.CommonMethods.QuickQuoteHelperClass.QuickQuotePropertyName.EmployersLiabilityId, , 
    Quote.LobType)
```

This method:
- Reads from DiamondStaticData.xml
- Filters by LOB type (WCP)
- Loads options for the specified property (EmployersLiabilityId)
- Excludes options marked with `ignoreForLists="Yes"` attribute

---

## Configuration Item: Employer's Liability Limits

### Field Context
- **UI Control:** ddlEmployersLiability (Dropdown)
- **Business Label:** "*Employer's Liability" (required field indicator)
- **Page Location:** Policy Level Coverages page, General Information section
- **Property Name:** EmployersLiabilityId
- **Data Class:** QuickQuoteObject

### Complete Option Set

**Available Options (4 total user-accessible options):**

- **"100/500/100"** (Value: 311)
- **"500/500/500"** (Value: 313) - Default selection
- **"500/1,000/500"** (Value: 312)
- **"1,000/1,000/1,000"** (Value: 314)

**Total User-Accessible Options:** 4

**System-Only Options (Hidden from Users):**
The following options exist in the XML with `ignoreForLists="Yes"` attribute, meaning they are NOT displayed in the dropdown but may be used for data processing or legacy quotes:

- **"2,000/2,000/2,000"** (Value: 315) - Hidden
- **"3,000/3,000/3,000"** (Value: 316) - Hidden
- **"4,000/4,000/4,000"** (Value: 317) - Hidden
- **"5,000/5,000/5,000"** (Value: 318) - Hidden
- **"6,000/6,000/6,000"** (Value: 319) - Hidden
- **"7,000/7,000/7,000"** (Value: 320) - Hidden
- **"8,000/8,000/8,000"** (Value: 321) - Hidden
- **"9,000/9,000/9,000"** (Value: 322) - Hidden
- **"10,000/10,000/10,000"** (Value: 323) - Hidden

**Data Exclusion Note:** Per PLC documentation standard, options marked `ignoreForLists="Yes"` are excluded from user-accessible option counts.

### Default Selection

**Default Value:** **"500/500/500"** (Value: 313)

**Default Selection Logic:**
The code-behind programmatically sets the default by searching loaded options for exact text match "500/500/500":

```vb
' SET DDL DEFAULTS
' Employers Liability - 100/500/100
' New Default 500/500/500 - CAH 10/11/2013 WS-1775
For Each li As ListItem In ddlEmployersLiability.Items
    If li.Text.Trim <> "" Then
        If li.Text = "500/500/500" Then
            li.Selected = True
            Exit For
        End If
    End If
Next
```

**Previous Default:** **"100/500/100"** (Value: 311) - Changed to 500/500/500 on 10/11/2013 per WS-1775

**Business Context:** Code comment indicates: "We require minimum limits of 500/500/500 when quoting an umbrella."

### Special Business Rules

**Umbrella Requirement:**
- When a quote includes Umbrella coverage, minimum Employer's Liability limit is 500/500/500
- Code contains logic to auto-upgrade from 100/500/100 to 500/500/500 for umbrella quotes
- Alert displays to user when auto-upgrade occurs: **"The Employers Liability limit defaulted to 500/500/500, which is the minimum limit required to quote an umbrella."**

**Auto-Upgrade Logic:**
```vb
If SubQuoteFirst.EmployersLiabilityId = "311" Then '100/500/100
    ddlEmployersLiability.SelectedValue = "313" '500/500/500
    If requireReset Then
        VRScript.AddScriptLine("alert('The Employers Liability limit defaulted to 500/500/500, which is the minimum limit required to quote an umbrella.');")
    End If
End If
```

### LOB Scope

**LOB-Specific Configuration:** WCP Only

**Evidence:**
- XML comment states: "Added 8-7-17 for WCP MGB"
- Configuration loading uses LOB filter parameter: `Quote.LobType`
- No shared usage identified in code analysis

### State Overrides

**State Override Analysis:**
State-specific override files checked for WCP modifications:
- DiamondStaticData_Overrides_IN.xml - No EmployersLiabilityId overrides found
- DiamondStaticData_Overrides_IL.xml - No EmployersLiabilityId overrides found
- DiamondStaticData_Overrides_KY.xml - No EmployersLiabilityId overrides found

**Conclusion:** Employer's Liability options are consistent across all WCP states (Indiana, Illinois, Kentucky). No state-specific variations in option availability.

### XML Source Evidence

**Primary Source:** DiamondStaticData.xml Lines 12110-12164

**XML Structure:**
```xml
<QuickQuoteObject>
    <EmployersLiabilityId>
      <!-- Added 8-7-17 for WCP MGB -->
      <Option>
        <Text>100/500/100</Text>
        <Value>311</Value>
      </Option>
      <Option>
        <Text>500/500/500</Text>
        <Value>313</Value>
      </Option>
      <Option>
        <Text>500/1,000/500</Text>
        <Value>312</Value>
      </Option>
      <Option>
        <Text>1,000/1,000/1,000</Text>
        <Value>314</Value>
      </Option>
      <Option ignoreForLists="Yes">
        <Text>2,000/2,000/2,000</Text>
        <Value>315</Value>
      </Option>
      <Option ignoreForLists="Yes">
        <Text>3,000/3,000/3,000</Text>
        <Value>316</Value>
      </Option>
      <Option ignoreForLists="Yes">
        <Text>4,000/4,000/4,000</Text>
        <Value>317</Value>
      </Option>
      <Option ignoreForLists="Yes">
        <Text>5,000/5,000/5,000</Text>
        <Value>318</Value>
      </Option>
      <Option ignoreForLists="Yes">
        <Text>6,000/6,000/6,000</Text>
        <Value>319</Value>
      </Option>
      <Option ignoreForLists="Yes">
        <Text>7,000/7,000/7,000</Text>
        <Value>320</Value>
      </Option>
      <Option ignoreForLists="Yes">
        <Text>8,000/8,000/8,000</Text>
        <Value>321</Value>
      </Option>
      <Option ignoreForLists="Yes">
        <Text>9,000/9,000/9,000</Text>
        <Value>322</Value>
      </Option>
      <Option ignoreForLists="Yes">
        <Text>10,000/10,000/10,000</Text>
        <Value>323</Value>
      </Option>
    </EmployersLiabilityId>
</QuickQuoteObject>
```

**XML Path:** `<LookupLists>` → `<QuickQuoteObject>` → `<EmployersLiabilityId>`

**Code-Behind Reference:**
- File: ctl_WCP_Coverages.ascx.vb
- Method: LoadStaticData() (Lines ~240-270)
- Loading call: `QQHelper.LoadStaticDataOptionsDropDown(ddlEmployersLiability, QuickQuoteHelperClass.QuickQuoteClassName.QuickQuoteObject, QuickQuoteHelperClass.QuickQuotePropertyName.EmployersLiabilityId, , Quote.LobType)`
- Default selection logic: Lines ~260-270

---

## Other WCP Policy Level Coverage Fields

The following fields on the WCP Policy Level Coverages page do NOT use XML static configuration:

### Non-Configurable Fields

**Experience Modification (txtExpMod)**
- **Field Type:** Text input with numeric validation
- **Validation:** Must be numeric value > 0
- **Default Value:** "1" (set programmatically)
- **Data Source:** User input, not XML configuration

**Experience Mod Effective Date (bdpExpModEffDate)**
- **Field Type:** Date picker control
- **Validation:** Required when Experience Modification > 1
- **Default Value:** Today's date (set programmatically)
- **Data Source:** User input, not XML configuration

**Number of Waivers (txtNumberOfWaivers)**
- **Field Type:** Text input with numeric validation
- **Progressive Disclosure:** Only visible when "Waiver of Subrogation" endorsement checkbox is checked
- **Validation:** Required when visible, must be numeric > 0
- **Data Source:** User input, not XML configuration

### Endorsement Checkboxes

WCP endorsements are simple checkbox controls with state-specific visibility logic but NO dropdown option lists:

**Endorsements (Checkbox Only - No Configuration Data):**
- Inclusion of Sole Proprietors, Partners, and LLC Members (IN/IL/KY)
- Blanket Waiver of Subrogation (IN/IL)
- Waiver of Subrogation (IN/IL) - triggers "Number of Waivers" text input
- Exclusion of Amish Workers (IN only)
- Exclusion of Executive Officer (IN/KY)
- Exclusion of Sole Proprietors, Partners, Officers, LLC Members & others (IL only)
- Rejection of Coverage Endorsement (KY only)

**State-Specific Visibility:** Controlled by code-behind logic based on quote states, not XML configuration.

---

## Configuration Pattern Analysis

### Loading Pattern: QQHelper.LoadStaticDataOptionsDropDown

**Pattern Observed:**
WCP uses a centralized helper method to load dropdown options from XML:

```vb
QQHelper.LoadStaticDataOptionsDropDown(
    dropdownControl,          ' The ASP.NET dropdown control to populate
    className,                ' QuickQuoteObject, QuickQuoteCoverage, etc.
    propertyName,            ' EmployersLiabilityId, etc.
    [optional parameters],   
    lobType                  ' Filters options by LOB (WCP)
)
```

**This pattern:**
1. Reads DiamondStaticData.xml
2. Navigates to `<className>` element (e.g., `<QuickQuoteObject>`)
3. Finds `<propertyName>` child element (e.g., `<EmployersLiabilityId>`)
4. Filters by LOB if lobType parameter provided
5. Loads all `<Option>` elements EXCEPT those with `ignoreForLists="Yes"`
6. Populates dropdown with `<Text>` values and `<Value>` codes

### XML Structure Pattern

**Standard Option Element Structure:**
```xml
<PropertyName>
    <Option [ignoreForLists="Yes"]>
        <Text>Display Text</Text>
        <Value>CodeValue</Value>
    </Option>
    <!-- More options -->
</PropertyName>
```

**Attributes:**
- `ignoreForLists="Yes"` - Excludes option from dropdown display (used for legacy/system values)
- `classToUse` - Can appear on property element to redirect to different class
- `propertyToUse` - Can appear to redirect to different property

### LOB Filtering

**LOB Scope Determination:**
- Configuration sections can be LOB-specific without XML attributes
- LOB filtering happens in code via `Quote.LobType` parameter
- Comment-based documentation indicates LOB association: "Added 8-7-17 for WCP MGB"
- No shared QuickQuoteObject.EmployersLiabilityId usage found across other LOBs

### Default Value Pattern

**Default Selection Methods:**
1. **Programmatic Selection:** Code loops through loaded options and selects by text match (WCP Employer's Liability uses this)
2. **First Option:** If no explicit default logic, first option typically selected
3. **Business Rule Defaults:** Defaults can change based on quote characteristics (e.g., umbrella requirement)

---

## Database-Dependent vs Static XML Options

### Static XML Options (WCP)

**Employer's Liability Limits:** STATIC XML
- Source: DiamondStaticData.xml
- Complete enumeration possible: YES
- Option count: 4 user-accessible options
- Changes require: XML file update and deployment

### Database-Dependent Options (Not Found in WCP Policy Level Coverages)

**None identified.** All dropdown configuration in WCP Policy Level Coverages is XML-based static data.

**Note:** WCP Classifications (on same page) use database-driven class code lookups, but those are handled by separate controls (ctl_WCP_Classification) and are outside the scope of Policy Level Coverage configuration extraction.

---

## State-Specific Configuration

### State Override File Analysis

**Files Checked:**
- DiamondStaticData_Overrides_IN.xml
- DiamondStaticData_Overrides_IL.xml
- DiamondStaticData_Overrides_KY.xml

**WCP-Specific Overrides Found:** None

**Conclusion:** WCP Policy Level Coverage configuration (Employer's Liability Limits) is consistent across all states. State-specific behavior for WCP is controlled through code-behind logic (endorsement visibility, validation rules) rather than XML configuration overrides.

### State-Specific Behavior (Code-Controlled)

**State-Dependent Endorsement Visibility:**
- Controlled by code-behind logic in ctl_WCP_Coverages.ascx.vb
- Uses `SubQuotesContainsState()` method to check state presence
- Dynamically shows/hides endorsement rows based on quote states
- NOT controlled by XML configuration

**Example (from code-behind):**
```vb
If SubQuotesContainsState("IN") Then
    trExclusionOfAmishWorkers_row.Attributes.Add("style", "display:''")
Else
    trExclusionOfAmishWorkers_row.Attributes.Add("style", "display:none")
End If
```

---

## Extraction Summary

### Configuration Items Documented: 1

**1. Employer's Liability Limits**
- Complete option set: 4 user-accessible options
- Default: 500/500/500
- Source: DiamondStaticData.xml Lines 12110-12164
- LOB Scope: WCP-specific
- State Overrides: None

### Total Options Documented: 4

**User-Accessible Options:** 4 (Employer's Liability Limits)

**System-Only Options (Hidden):** 9 (Higher limit options with ignoreForLists="Yes")

### Fields Analyzed: 8

**Configurable Fields:** 1 (Employer's Liability dropdown)

**Non-Configurable Fields:** 3 (Experience Mod, Experience Mod Date, Number of Waivers - all user input)

**Endorsement Checkboxes:** 7 (State-specific visibility, no option lists)

### State Overrides Analyzed: 3 states

- Indiana (IN) - No WCP config overrides
- Illinois (IL) - No WCP config overrides
- Kentucky (KY) - No WCP config overrides

### Completion Status

✅ **All WCP Policy Level Coverage configuration items extracted**
✅ **Complete option enumeration provided**
✅ **XML source evidence included**
✅ **State overrides checked**
✅ **Configuration patterns documented**
✅ **Database-dependent vs static analysis complete**

**No UNVERIFIED markers** - All configuration data verified in source code and XML files.

---

## Configuration Patterns for Future LOB Extractions

### Key Learnings from WCP Extraction

**1. QQHelper.LoadStaticDataOptionsDropDown Pattern**
- Common method for loading XML dropdown options
- Parameters: control, className, propertyName, lobType
- Automatically excludes `ignoreForLists="Yes"` options

**2. DiamondStaticData.xml Structure**
- Root: `<LookupLists>`
- Class-based organization: `<QuickQuoteObject>`, `<QuickQuoteCoverage>`, etc.
- Property elements contain option lists
- Standard option format: `<Option><Text></Text><Value></Value></Option>`

**3. Default Value Patterns**
- Defaults often set programmatically in code-behind (not in XML)
- Look for loops through dropdown items with text/value matching
- Comments often indicate default changes and business reasons

**4. LOB Filtering**
- LOB scope may be comment-based, not attribute-based
- `Quote.LobType` parameter provides runtime LOB filtering
- Check code comments for LOB association: "Added [date] for [LOB]"

**5. State Override Pattern**
- Override files follow naming: DiamondStaticData_Overrides_[STATE].xml
- Check each relevant state file for LOB-specific overrides
- WCP had no state-specific config overrides (common pattern)

**6. Hidden Options Pattern**
- `ignoreForLists="Yes"` hides options from user but preserves for system/legacy use
- Exclude from user-accessible option counts
- Document separately as "System-Only Options"

**7. Progressive Disclosure Fields**
- Text inputs/fields that appear based on checkbox state
- Not configuration-driven (handled by JavaScript/code-behind)
- Document as "Non-Configurable Fields"

---

**End of WCP Configuration Extraction Findings**
