# Lesson Learned: BOP Attribute-Based Configuration Filtering Pattern

**Date Identified:** 2025-11-19  
**Identified By:** Rita (Extraction Coordinator) during BOP Phase 1  
**Documented By:** Doug (Main Orchestrator)  
**LOB Context:** BOP (Business Owners Policy)  
**Pattern Type:** Configuration / Data Architecture

---

## Pattern Overview

BOP uses **attribute-based filtering** instead of dedicated XML sections for LOB-specific configuration. This represents a shared configuration architecture where:

1. Options are defined once in DiamondStaticData.xml
2. LOB availability controlled by `lobs="[LOB]"` attribute
3. Single option can be available to multiple LOBs (comma-separated list)
4. No dedicated `<BOP>` XML section (unlike dedicated `<WCP>` sections in some LOBs)

**Key Learning:** Not all LOBs have dedicated configuration sections. Attribute-based filtering enables configuration sharing across LOBs while maintaining LOB-specific availability control.

---

## BOP Configuration Architecture

### Attribute-Based Filtering

**Pattern in DiamondStaticData.xml:**
```xml
<Option id="123" lobs="BOP,CPP" states="ALL">
    <DisplayText>General Aggregate</DisplayText>
    <Value>GeneralAggregate</Value>
</Option>

<Option id="124" lobs="BOP" states="ALL">
    <DisplayText>Products/Completed Ops Aggregate</DisplayText>
    <Value>ProductsOpsAggregate</Value>
</Option>

<Option id="125" lobs="CGL,CPP" states="ALL">
    <DisplayText>Occurrence Limit</DisplayText>
    <Value>OccurrenceLimit</Value>
</Option>
```

**Key Attributes:**
- `lobs="BOP"` - Available ONLY to BOP
- `lobs="BOP,CPP"` - Available to BOTH BOP and CPP
- `lobs="CGL,CPP"` - Available to CGL and CPP, NOT to BOP
- `lobs="ALL"` - Available to ALL LOBs (rare)

**Filtering Logic:**
```vb
' Code-behind loads options filtered by LOB
Dim options As List(Of Option) = LoadOptionsForLOB("BOP")

' LoadOptionsForLOB implementation
Public Function LoadOptionsForLOB(lobCode As String) As List(Of Option)
    Dim filteredOptions As New List(Of Option)
    
    For Each option As Option In AllOptions
        If option.Lobs.Contains(lobCode) Or option.Lobs = "ALL" Then
            filteredOptions.Add(option)
        End If
    Next
    
    Return filteredOptions
End Function
```

---

## Contrast: Dedicated Section Architecture

### Dedicated Section Pattern (Example: WCP in Some Systems)

**Hypothetical Dedicated Section:**
```xml
<WCP>
    <Options>
        <Option id="201">
            <DisplayText>Employer's Liability 100/500/100</DisplayText>
            <Value>100500100</Value>
        </Option>
        <Option id="202">
            <DisplayText>Employer's Liability 500/500/500</DisplayText>
            <Value>500500500</Value>
        </Option>
    </Options>
</WCP>

<BOP>
    <Options>
        <Option id="301">
            <DisplayText>General Aggregate</DisplayText>
            <Value>GeneralAggregate</Value>
        </Option>
    </Options>
</BOP>
```

**Characteristics:**
- Each LOB has its own XML section (`<WCP>`, `<BOP>`, `<CGL>`)
- Options defined within LOB section are exclusive to that LOB
- No cross-LOB sharing (duplicate definitions needed for shared options)
- Clear LOB boundaries in XML structure

**BOP Does NOT Use This Pattern** - Uses attribute-based filtering instead.

---

## BOP Configuration Scope

### BOP-Specific Options (lobs="BOP")

**Configuration Sets:**
1. **Liability Limits** (13 BOP-specific options)
2. **Additional Insured Types** (10+ sub-options)
3. **EPLI Limits** (6 options)
4. **Cyber Liability Limits** (5 options)
5. **Crime Coverage Limits** (4 options)

**Example:**
```xml
<Option id="230" lobs="BOP" states="ALL">
    <DisplayText>$300,000 / $300,000</DisplayText>
    <Value>300000_300000</Value>
</Option>
```

### Shared Options (lobs="BOP,CPP" or lobs="BOP,CGL")

**Configuration Sets:**
1. **Equipment Breakdown Deductibles** (shared with CPP)
2. **Property Deductibles** (shared with CPP)
3. **Wind/Hail Deductibles** (shared with CPP, CGL)
4. **State Dropdowns** (shared with ALL commercial LOBs)

**Example:**
```xml
<Option id="450" lobs="BOP,CPP,CGL" states="ALL">
    <DisplayText>$500</DisplayText>
    <Value>500</Value>
</Option>
```

### BOP-Accessible but Not BOP-Exclusive

**Total Options:** 88+
- **BOP-Specific:** 13 options (`lobs="BOP"`)
- **Shared:** 75+ options (`lobs="BOP,CPP"` or `lobs="BOP,CGL"` or `lobs="BOP,CPP,CGL"`)

**Key Insight:** Majority of BOP configuration is SHARED with other LOBs, not exclusive to BOP.

---

## Extraction Implications

### For Connie (Configuration Specialist)

**Challenge with Attribute-Based Filtering:**
- Cannot search for `<BOP>` section (doesn't exist)
- Must search for `lobs="BOP"` or `lobs` attributes containing "BOP"
- Must identify both BOP-specific AND BOP-accessible shared options

**Search Strategy:**
```xpath
/* Search for BOP-specific options */
//Option[@lobs='BOP']

/* Search for BOP-accessible options (includes shared) */
//Option[contains(@lobs, 'BOP')]

/* This captures:
   - lobs="BOP"
   - lobs="BOP,CPP"
   - lobs="CGL,BOP"
   - etc.
*/
```

**Documentation Approach:**

**BOP-Specific Options:**
```
OPTION SET: Liability Limits (BOP-Specific)
OPTIONS:
- "$300,000 / $300,000" (Value ID: 230) - lobs="BOP"
- "$500,000 / $500,000" (Value ID: 231) - lobs="BOP"
```

**Shared Options:**
```
OPTION SET: Equipment Breakdown Deductibles (Shared with CPP)
OPTIONS:
- "$500" (Value ID: 450) - lobs="BOP,CPP"
- "$1,000" (Value ID: 451) - lobs="BOP,CPP"
- "$2,500" (Value ID: 452) - lobs="BOP,CPP"
```

**Key Documentation Elements:**
- Note in extraction findings: "BOP uses attribute-based filtering, not dedicated XML section"
- Distinguish BOP-specific vs BOP-accessible shared options
- Document `lobs` attribute value for each option (shows sharing scope)

### For Utah (UI Specialist)

**No Direct Impact** - Utah analyzes ASCX controls, not XML configuration

**Indirect Impact:**
- Dropdown options populated from configuration
- When dropdown documented, Connie provides option list
- Utah documents dropdown, Connie documents options

### For Mason (Consolidator)

**Format Challenge:**
- Complete Option Set must include ALL BOP-accessible options (specific + shared)
- Don't filter out shared options (user sees them in dropdown)
- Optional: Note shared options in Source Code Details if relevant

**Example:**
```
#### 2.71 Complete Option Set

- "$500" (Value ID: 450) - Shared with CPP
- "$1,000" (Value ID: 451) - (Default) - Shared with CPP
- "$2,500" (Value ID: 452) - Shared with CPP
```

**Or (Simpler, Preferred):**
```
#### 2.71 Complete Option Set

- "$500" (Value ID: 450)
- "$1,000" (Value ID: 451) - (Default)
- "$2,500" (Value ID: 452)

#### 2.75 Source Code Details

**External Dependencies:** DiamondStaticData.xml Lines 8350-8365 (options shared with CPP via lobs="BOP,CPP" attribute)
```

---

## Differences from Dedicated Section Architecture

### Dedicated Section Architecture

**Pros:**
- Clear LOB boundaries in XML
- Easy to find all LOB-specific configuration (search for `<LOB>` section)
- No ambiguity about option availability

**Cons:**
- Configuration duplication for shared options
- Maintenance burden (update shared option in multiple sections)
- XML file grows larger with duplication

### Attribute-Based Filtering (BOP Pattern)

**Pros:**
- Configuration reuse (define once, share across LOBs)
- Smaller XML file (no duplication)
- Easy to add LOB to existing option (add to `lobs` attribute)

**Cons:**
- Harder to find all LOB-specific configuration (must search attributes)
- Requires attribute-aware XML parsing
- Less obvious LOB boundaries in XML structure

---

## Similar Patterns in Other LOBs

### Attribute-Based Filtering (Expected)

**LOBs Likely Using This Pattern:**
- **CPP (Commercial Package Policy):** Shares many options with BOP (Equipment Breakdown, Property Deductibles)
- **CGL (Commercial General Liability):** Shares some options with BOP (Wind/Hail Deductibles)
- **CAP (Commercial Auto Policy):** Unknown - needs verification

**Shared Option Examples:**
- State dropdowns (ALL commercial LOBs)
- Common deductible values ($500, $1,000, $2,500)
- Yes/No options
- Common coverage limits

### Dedicated Section Architecture (Possible)

**LOBs Possibly Using This Pattern:**
- **WCP (Workers Compensation):** May have dedicated `<WCP>` section for state-specific options
- **Garage:** Unique options may warrant dedicated section
- **Liquor:** Unique options may warrant dedicated section

**Verification Needed:**
- Check DiamondStaticData.xml structure for each LOB
- Document whether dedicated sections exist or attribute-based filtering used
- Update this lesson learned with findings

---

## Application to Future LOBs

### Phase 1A: Connie Configuration Extraction

**Step 1: Determine Configuration Architecture**

**Check for Dedicated Section:**
```xpath
/* Search for dedicated LOB section */
//[LOB]

/* Example: */
//CPP
//GL
//Garage
```

**If Not Found, Check for Attribute-Based Filtering:**
```xpath
/* Search for lobs attribute containing LOB code */
//Option[contains(@lobs, '[LOB]')]

/* Example: */
//Option[contains(@lobs, 'CPP')]
//Option[contains(@lobs, 'GL')]
```

**Step 2: Document Architecture in Extraction Findings**

**If Dedicated Section Found:**
```
CONFIGURATION ARCHITECTURE: Dedicated XML Section
SECTION: <CPP> (Lines 5000-7000)
OPTIONS: 45 CPP-specific options defined within dedicated section
```

**If Attribute-Based Filtering Found:**
```
CONFIGURATION ARCHITECTURE: Attribute-Based Filtering
PATTERN: lobs="[LOB]" or lobs="[LOB],[OTHER_LOB]"
OPTIONS: 
  - BOP-Specific: 13 options (lobs="BOP")
  - BOP-Accessible Shared: 75 options (lobs="BOP,CPP" or similar)
  - Total BOP-Accessible: 88 options
```

**Step 3: Extract Options Based on Architecture**

**Dedicated Section:**
- Extract all options within `<LOB>` section
- No ambiguity about availability

**Attribute-Based Filtering:**
- Extract options where `lobs` attribute contains LOB code
- Distinguish specific vs shared options
- Document sharing scope (which other LOBs share each option)

---

## Success Criteria

**For future LOB configuration extractions:**

✅ **Architecture Identified:**
- [ ] Configuration architecture determined (dedicated section vs attribute-based filtering)
- [ ] Documentation includes architecture note in extraction findings

✅ **If Attribute-Based Filtering:**
- [ ] Search pattern used: `lobs="[LOB]"` or `contains(@lobs, '[LOB]')`
- [ ] LOB-specific options identified (lobs="[LOB]" only)
- [ ] Shared options identified (lobs="[LOB],[OTHER_LOB]")
- [ ] Sharing scope documented (which LOBs share each option)

✅ **If Dedicated Section:**
- [ ] Section location documented (line range)
- [ ] All options within section extracted
- [ ] Note: "Dedicated XML section used" in extraction findings

✅ **Complete Option Sets Accurate:**
- [ ] All LOB-accessible options included (specific + shared)
- [ ] No filtering out of shared options (user sees them in dropdown)

---

## Red Flags: Configuration Architecture Misunderstood

**Symptoms of Incomplete Extraction:**
- Connie reports "No BOP configuration found" (searched for `<BOP>` section, didn't check attributes)
- Connie documents only BOP-specific options (missed shared options with `lobs="BOP,CPP"`)
- Complete Option Sets incomplete (shared options filtered out incorrectly)
- Confusion about option availability (doesn't understand attribute-based filtering)

**Prevention:**
- Always check BOTH dedicated section AND attribute-based filtering
- If dedicated section not found, explicitly check for attribute-based pattern
- Document architecture in extraction findings (helps Mason understand option sources)
- Include sharing scope for shared options (helps understand cross-LOB configuration)

---

## BOP Configuration Summary

**Architecture:** Attribute-Based Filtering (NO dedicated `<BOP>` XML section)

**Pattern:** `lobs="BOP"` or `lobs="BOP,[OTHER_LOB]"`

**Configuration Scope:**
- **BOP-Specific:** 13 options (`lobs="BOP"`)
- **BOP-Accessible Shared:** 75+ options (`lobs="BOP,CPP"` or `lobs="BOP,CGL"` or `lobs="BOP,CPP,CGL"`)
- **Total BOP-Accessible:** 88+ options

**Shared with:**
- **CPP:** Equipment Breakdown Deductibles, Property Deductibles, some Liability Limits
- **CGL:** Wind/Hail Deductibles, some Liability Limits
- **ALL Commercial LOBs:** State dropdowns, Yes/No options

**XML Location:** DiamondStaticData.xml Lines 8350-19760 (approximate - options interspersed with other LOB options)

---

**Pattern Status:** DOCUMENTED - Ready for application to future LOB cycles  
**Priority:** HIGH - Prevents "configuration not found" extraction failures  
**Complexity:** INTERMEDIATE - Requires XML attribute parsing and filtering logic understanding  
**Estimated Impact:** Prevents incomplete configuration extraction, clarifies shared option architecture

---

**Identified By:** Rita (Extraction Coordinator)  
**Documented By:** Doug (Main Orchestrator)  
**Date:** 2025-11-19  
**Source LOB:** BOP (Business Owners Policy)  
**Applied To:** Future LOB cycles with attribute-based filtering (CPP expected, CGL possible, CAP needs verification)
