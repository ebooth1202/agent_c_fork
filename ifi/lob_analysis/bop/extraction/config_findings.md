# BOP Configuration Findings

**LOB:** BOP (Business Owners Policy)  
**Extraction Date:** 2024-12-19  
**Specialist:** Connie (Configuration Specialist)  
**Source File:** DiamondStaticData.xml  
**Configuration Architecture:** Attribute-based filtering (`lobs="BOP"`) - NO dedicated `<BOP>` XML section

---

## Executive Summary

**Total Configuration Sets Documented:** 6  
**BOP-Specific Options:** 10 options (PropertyDeductibleId: 7, ProgramTypeId: 2, StopGapLimitId: 1)  
**Shared Multi-LOB Options:** 60+ options (TypeOfLossId, EntityTypeId, BillingPayPlanId)  
**State Overrides Found:** NONE (Verified IN, OH, IL, KY, Company2 override files - no BOP-specific overrides)

**Key Finding:** BOP uses attribute-based LOB filtering rather than dedicated XML sections. Many configuration options are shared with CPP (Commercial Package Policy), CGL (Commercial General Liability), and CPR.

---

## Configuration Set 1: PropertyDeductibleId

**LOB Scope:** BOP-specific  
**Source:** DiamondStaticData.xml (Lines 8347-8377)  
**isLobSpecific:** Yes  
**User-Accessible Options:** 7

### Options:
- **"250"** (value: 21)
- **"500"** (value: 22)
- **"1000"** (value: 24)
- **"2500"** (value: 75)
- **"5000"** (value: 76)
- **"7500"** (value: 333)
- **"10000"** (value: 157)

**Total Options:** 7

### XML Snippet:
```xml
<PropertyDeductibleId isLobSpecific="Yes">
  <!--added node and values 7/10/2024-->
  <Option lobs="BOP">
    <Text>250</Text>
    <Value>21</Value>
  </Option>
  <Option lobs="BOP">
    <Text>500</Text>
    <Value>22</Value>
  </Option>
  <Option lobs="BOP">
    <Text>1000</Text>
    <Value>24</Value>
  </Option>
  <Option lobs="BOP">
    <Text>2500</Text>
    <Value>75</Value>
  </Option>
  <Option lobs="BOP">
    <Text>5000</Text>
    <Value>76</Value>
  </Option>
  <Option lobs="BOP">
    <Text>7500</Text>
    <Value>333</Value>
  </Option>
  <Option lobs="BOP">
    <Text>10000</Text>
    <Value>157</Value>
  </Option>
</PropertyDeductibleId>
```

---

## Configuration Set 2: ProgramTypeId

**LOB Scope:** BOP-specific options within shared configuration  
**Source:** DiamondStaticData.xml (Lines 14264-14271)  
**User-Accessible Options:** 2

### Options:
- **"BOP - Standard"** (value: 61)
- **"BOP - Preferred"** (value: 62)

**Total Options:** 2

### XML Snippet:
```xml
<Option lobs="BOP">
  <Text>BOP - Standard</Text>
  <Value>61</Value>
</Option>
<Option lobs="BOP">
  <Text>BOP - Preferred</Text>
  <Value>62</Value>
</Option>
```

---

## Configuration Set 3: StopGapLimitId

**LOB Scope:** BOP-specific option within shared configuration  
**Source:** DiamondStaticData.xml (Lines 19750-19771)  
**isLobSpecific:** Yes  
**User-Accessible Options:** 1 (BOP-specific), plus 2 shared options

### BOP-Specific Option:
- **"100/500/100"** (value: 430)

### Shared Options (All LOBs):
- **"500/500/500"** (value: 313)
- **"1,000/1,000/1,000"** (value: 314)

**Total BOP-Accessible Options:** 3

### XML Snippet:
```xml
<StopGapLimitId isLobSpecific="Yes">
  <Option ignoreForLists="Yes">
    <Text>N/A</Text>
    <Value>0</Value>
  </Option>
  <Option lobs="FAR,CGL,CPP">
    <Text>100/500/100</Text>
    <Value>311</Value>
  </Option>
  <Option lobs="BOP">
    <Text>100/500/100</Text>
    <Value>430</Value>
  </Option>
  <Option>
    <Text>500/500/500</Text>
    <Value>313</Value>
  </Option>
  <Option>
    <Text>1,000/1,000/1,000</Text>
    <Value>314</Value>
  </Option>
</StopGapLimitId>
```

---

## Configuration Set 4: TypeOfLossId (Loss Type Classifications)

**LOB Scope:** Shared across multiple LOBs with BOP-specific and BOP-included options  
**Source:** DiamondStaticData.xml (Lines 9179-10204)  
**isLobSpecific:** Yes  
**Total Options:** 170+ options (60+ include BOP)  
**Note:** Updated for BOP 5-4-2017 per XML comment

### BOP-Included Options (Shared with Other LOBs):

#### Property/Peril Options:
- **""** (empty) (value: -1) | Shared: PPA, HOM, DFR, BOP, CAP, WCP, CGL, CPR, CPP
- **"Theft"** (value: 7) | Shared: PPA, HOM, DFR, BOP, CPR, CPP
- **"Backup of Sewer or Drain"** (value: 31) | Shared: HOM, DFR, BOP, CPR, CPP
- **"Debris Removal"** (value: 135) | Shared: HOM, DFR, BOP
- **"Fire"** (value: 12) | Shared: HOM, DFR, BOP, CPR, CPP
- **"Freezing"** (value: 132) | Shared: HOM, DFR, BOP
- **"Glass Breakage"** (value: 73) | Shared: HOM, DFR, BOP
- **"Hail"** (value: 74) | Shared: HOM, DFR, BOP
- **"Identity Theft"** (value: 75) | Shared: HOM, DFR, BOP
- **"Lightning"** (value: 101) | Shared: HOM, DFR, BOP
- **"Mysterious Disappearance"** (value: 105) | Shared: HOM, DFR, BOP
- **"Other - NOC"** (value: 128) | Shared: HOM, DFR, BOP
- **"Power Interruption"** (value: 129) | Shared: HOM, DFR, BOP
- **"Smoke"** (value: 110) | Shared: HOM, DFR, BOP
- **"Vandalism and Malicious Mischief"** (value: 118) | Shared: HOM, BOP
- **"Water Damage"** (value: 120) | Shared: HOM, DFR, BOP
- **"Weight of Ice, Snow, Sleet"** (value: 134) | Shared: HOM, DFR, BOP
- **"Wind/Tornado"** (value: 121) | Shared: HOM, DFR, BOP

#### Liability/Coverage Options:
- **"Completed Operations Liability"** (value: 19) | Shared: BOP, CGL
- **"Inland Marine"** (value: 24) | Shared: BOP, CPR, CPP
- **"Aircraft"** (value: 29) | Shared: DFR, BOP, CPR, CPP
- **"Animal Damage"** (value: 30) | Shared: DFR, BOP, CPR, CPP
- **"Collapse"** (value: 33) | Shared: DFR, BOP, CPR, CPP
- **"Contamination"** (value: 57) | Shared: BOP, CPR, CPP
- **"Conversion"** (value: 58) | Shared: BOP, CPP
- **"Earthquake"** (value: 61) | Shared: BOP, CAP, CPR, CPP
- **"Environmental"** (value: 63) | Shared: DFR, BOP, CPR, CPP
- **"Environmental-Mold"** (value: 65) | Shared: BOP, CPR, CPP
- **"Environmental-Other"** (value: 66) | Shared: BOP, CPR, CPP
- **"Environmental-Petroleum"** (value: 67) | Shared: BOP, CPR, CPP
- **"Equipment Breakdown"** (value: 68) | Shared: DFR, BOP, CPR, CPP
- **"Explosion"** (value: 69) | Shared: DFR, BOP, CAP, CPR, CPP
- **"Flood"** (value: 70) | Shared: DFR, BOP, CPR, CPP
- **"Liability - Bodily Injury"** (value: 76) | Shared: DFR, BOP, CGL, CPP
- **"Liability - Crime"** (value: 77) | Shared: DFR, BOP, CGL, CPP
- **"Liability - Completed Ops"** (value: 82) | Shared: BOP, CGL, CPP
- **"Liability - Dogs"** (value: 85) | Shared: DFR, BOP, CGL, CPP
- **"Liability - Horses"** (value: 90) | Shared: DFR, BOP, CGL, CPP
- **"Liability - Miscellaneous"** (value: 92) | Shared: BOP, CGL, CPP
- **"Liability - Personal Theft"** (value: 96) | Shared: BOP, CGL, CPP
- **"Liability - Property Damage"** (value: 97) | Shared: DFR, BOP, CGL, CPP
- **"Liability - Slip and Fall"** (value: 98) | Shared: DFR, BOP, CGL, CPP
- **"Sprinkler Leakage"** (value: 111) | Shared: BOP, CPR, CPP
- **"Theft - Other"** (value: 112) | Shared: BOP, CPR, CPP
- **"Theft of Money"** (value: 113) | Shared: BOP, CPR, CPP
- **"Vehicle Damage"** (value: 119) | Shared: DFR, BOP, CPR
- **"Falling Objects"** (value: 133) | Shared: BOP, CPR
- **"Collision, Upset, Overturn"** (value: 161) | Shared: BOP, CPR
- **"Flood - Machinery & Implements"** (value: 162) | Shared: BOP, CPR
- **"Livestock - Other"** (value: 164) | Shared: BOP, CPR (Note: Uses LOBS attribute)
- **"Livestock Collision"** (value: 165) | Shared: BOP, CPR
- **"Roadbed Collision"** (value: 166) | Shared: BOP, CPR
- **"Liability - Loading/Unloading"** (value: 181) | Shared: BOP, CGL
- **"Liability - Intellectual Property"** (value: 183) | Shared: BOP, CGL
- **"Liability - Falling Objects"** (value: 184) | Shared: BOP, CGL

#### BOP-Specific Only Options:
- **"Robbery"** (value: 185)
- **"Burglary"** (value: 186)
- **"Employee Dishonesty"** (value: 187)

#### BOP + CGL Shared:
- **"Liability - Misc. Vehicle"** (value: 136) | Shared: DFR, BOP, CGL
- **"Liability - NOC"** (value: 137) | Shared: DFR, BOP, CGL
- **"Liability - Serving of Alcohol"** (value: 139) | Shared: DFR, BOP, CGL
- **"Liability - Personal Injury"** (value: 140) | Shared: DFR, BOP, CGL
- **"Product Liability"** (value: 603) | Shared: BOP, CGL

**Total BOP-Accessible Loss Types:** 60+ options

### XML Snippet (Sample):
```xml
<TypeOfLossId isLobSpecific="Yes">
  <!-- Updated for BOP 5-4-2017 MGB -->
  <Option lobs="PPA,HOM,DFR,BOP,CAP,WCP,CGL,CPR,CPP">
    <Text></Text>
    <Value>-1</Value>
  </Option>
  <Option lobs="HOM,DFR,BOP">
    <Text>Debris Removal</Text>
    <Value>135</Value>
  </Option>
  <Option lobs="BOP, CGL">
    <Text>Completed Operations Liability</Text>
    <Value>19</Value>
  </Option>
  <Option lobs="BOP">
    <Text>Robbery</Text>
    <Value>185</Value>
  </Option>
  <Option lobs="BOP">
    <Text>Burglary</Text>
    <Value>186</Value>
  </Option>
  <Option lobs="BOP">
    <Text>Employee Dishonesty</Text>
    <Value>187</Value>
  </Option>
</TypeOfLossId>
```

---

## Configuration Set 5: EntityTypeId (Business Entity Types)

**LOB Scope:** Shared across all LOBs including BOP  
**Source:** DiamondStaticData.xml (Lines 10466-10515)  
**isLobSpecific:** Yes  
**User-Accessible Options:** 6 (BOP-accessible)

### Options:
- **""** (empty) (value: empty) | Shared: BOP, CAP, WCP, CGL, CPR, CPP, FAR, PPA, HOM, DFR, PUP
- **"Individual"** (value: 1) | Shared: BOP, CAP, WCP, CGL, CPR, CPP, PPA, HOM, DFR, FAR, PUP
- **"Partnership"** (value: 2) | Shared: BOP, CAP, WCP, CGL, CPR, CPP, FAR, PPA, HOM, DFR, PUP
- **"Corporation"** (value: 3) | Shared: BOP, CAP, WCP, CGL, CPR, CPP, FAR, PPA, HOM, DFR, PUP
- **"Joint Venture"** (value: 4) | Shared: BOP, CAP, WCP, CGL, CPR, CPP, PPA, HOM, DFR
- **"Other"** (value: 5) | Shared: BOP, CAP, WCP, CGL, CPR, CPP, PPA, HOM, DFR
- **"Estate or Trust"** (value: 6) | Shared: BOP, CAP, WCP, CGL, CPR, CPP, FAR, PPA, HOM, DFR, PUP
- **"LLC"** (value: 8) | Shared: BOP, CAP, WCP, CGL, CPR, CPP, FAR, PPA, HOM, DFR, PUP

**Total BOP-Accessible Options:** 8

### System-Only Options (IgnoreForLists="Yes"):
- **"N/A"** (value: -1)
- **"None"** (value: 0)

### XML Snippet:
```xml
<EntityTypeId isLobSpecific="Yes">
  <Option lobs="BOP, CAP, WCP, CGL, CPR, CPP, FAR, PPA, HOM, DFR, PUP">
    <Text></Text>
    <Value></Value>
  </Option>
  <Option lobs="BOP, CAP, WCP, CGL, CPR, CPP, PPA, HOM, DFR, FAR, PUP">
    <Text>Individual</Text>
    <Value>1</Value>
  </Option>
  <Option lobs="BOP, CAP, WCP, CGL, CPR, CPP, FAR, PPA, HOM, DFR, PUP">
    <Text>Partnership</Text>
    <Value>2</Value>
  </Option>
  <Option lobs="BOP, CAP, WCP, CGL, CPR, CPP, FAR, PPA, HOM, DFR, PUP">
    <Text>Corporation</Text>
    <Value>3</Value>
  </Option>
  <Option lobs="BOP, CAP, WCP, CGL, CPR, CPP, FAR, PPA, HOM, DFR, PUP">
    <Text>LLC</Text>
    <Value>8</Value>
  </Option>
</EntityTypeId>
```

---

## Configuration Set 6: BillingPayPlanId (Payment Plan Options)

**LOB Scope:** Shared across all LOBs including BOP  
**Source:** DiamondStaticData.xml (Lines 11262-11784)  
**isLobSpecific:** Yes  
**User-Accessible Options:** 6 primary payment plans (BOP-accessible)  
**Note:** Payment plans include date ranges, renewal logic, and bill method attributes

### Primary User-Accessible Options:
- **""** (empty) (value: 0) | PayPlanType: None | Shared: HOM, PPA, FAR, DFR, BOP, CAP, WCP, CGL, CPR, CPP, PUP, FUP
- **"Annual"** (value: 12) | PayPlanType: Annual | BillMethodId: 2 | Shared: HOM, PPA, FAR, DFR, BOP, CAP, WCP, CGL, CPR, CPP, PUP, FUP
- **"Semi Annual"** (value: 13) | PayPlanType: SemiAnnual | BillMethodId: 2 | Shared: HOM, PPA, FAR, DFR, BOP, CAP, WCP, CGL, CPR, CPP, PUP, FUP
- **"Quarterly"** (value: 14) | PayPlanType: Quarterly | BillMethodId: 2 | Shared: HOM, PPA, FAR, DFR, BOP, CAP, WCP, CGL, CPR, CPP, PUP, FUP
- **"Monthly"** (value: 15) | PayPlanType: Monthly | BillMethodId: 2 | Shared: HOM, PPA, FAR, DFR, BOP, CAP, WCP, CGL, CPR, CPP, PUP, FUP
- **"Renewal Credit Card Monthly"** (value: 18) | PayPlanType: RccMonthly | BillMethodId: 2 | Shared: PPA, BOP, CAP, WCP, CGL, CPR, CPP
- **"Renewal EFT Monthly"** (value: 19) | PayPlanType: EftMonthly | BillMethodId: 2 | Shared: HOM, PPA, FAR, DFR, BOP, CAP, WCP, CGL, CPR, CPP, PUP, FUP
- **"Annual MTG"** (value: 23) | PayPlanType: AnnualMTG | BillMethodId: 2 | Shared: HOM, FAR, DFR, BOP

**Total Primary User-Accessible Options:** 8

**Additional Options:** 50+ system-managed payment plan variants with date ranges, renewal logic, and bill method IDs (IgnoreForLists="Yes" or internal use)

### XML Snippet:
```xml
<BillingPayPlanId isLobSpecific="Yes">
  <!--updated 9/27/2021-->
  <Option lobs="HOM,PPA,FAR,DFR,BOP,CAP,WCP,CGL,CPR,CPP,PUP,FUP" PayPlanType="None" active="True">
    <Text></Text>
    <Value>0</Value>
  </Option>
  <Option lobs="HOM,PPA,FAR,DFR,BOP,CAP,WCP,CGL,CPR,CPP,PUP,FUP" BillMethodId="2" PayPlanType="Annual" startDate="2018-01-01" endDate="2021-09-30" renewalStartDate="2018-01-01" renewalEndDate="2021-11-30" active="True">
    <NextBillingPayPlanId>27</NextBillingPayPlanId>
    <OtherBillMethodPayPlanId>20</OtherBillMethodPayPlanId>
    <Text>Annual</Text>
    <Value>12</Value>
  </Option>
  <Option lobs="HOM,PPA,FAR,DFR,BOP,CAP,WCP,CGL,CPR,CPP,PUP,FUP" BillMethodId="2" PayPlanType="SemiAnnual" startDate="2018-01-01" endDate="2021-09-30" renewalStartDate="2018-01-01" renewalEndDate="2021-11-30" active="True">
    <NextBillingPayPlanId>28</NextBillingPayPlanId>
    <OtherBillMethodPayPlanId>21</OtherBillMethodPayPlanId>
    <Text>Semi Annual</Text>
    <Value>13</Value>
  </Option>
  <Option lobs="HOM,FAR,DFR,BOP" BillMethodId="2" PayPlanType="AnnualMTG" startDate="2018-01-01" endDate="2021-09-30" renewalStartDate="2018-01-01" renewalEndDate="2021-11-30" active="True">
    <NextBillingPayPlanId>36</NextBillingPayPlanId>
    <Text>Annual MTG</Text>
    <Value>23</Value>
  </Option>
</BillingPayPlanId>
```

---

## State Override Analysis

**State Override Files Checked:**
- DiamondStaticData_Overrides_IN.xml
- DiamondStaticData_Overrides_OH.xml
- DiamondStaticData_Overrides_IL.xml
- DiamondStaticData_Overrides_KY.xml
- DiamondStaticData_Overrides_Company2.xml
- DiamondStaticData_Overrides_IN_Company2.xml
- DiamondStaticData_Overrides_OH_Company2.xml
- DiamondStaticData_Overrides_IL_Company2.xml
- DiamondStaticData_Overrides_KY_Company2.xml

**Finding:** NO BOP-specific configuration option overrides found in any state override file.

**References Found:** State override files contain LOB type references (e.g., `<LobType>CommercialBOP</LobType>`, LobId=25) and effective date ranges, but NO dropdown option overrides.

---

## Configuration Patterns Observed

### 1. Attribute-Based LOB Filtering
- BOP uses `lobs="BOP"` attribute on `<Option>` elements
- No dedicated `<BOP>` XML section structure
- Multi-LOB patterns common: `lobs="BOP,CGL,CPP"`, `lobs="BOP,CPR,CPP"`, `lobs="BOP,CAP,CPR,CPP"`

### 2. Shared Commercial Lines Config
- BOP shares significant configuration with CPP (Commercial Package Policy)
- Many options shared with CGL (Commercial General Liability)
- Property-related options often shared with DFR, HOM

### 3. System-Only vs User-Accessible Options
- User-accessible: No `IgnoreForLists` attribute or `IgnoreForLists="No"`
- System-only: `IgnoreForLists="Yes"` (not displayed in UI dropdowns)

### 4. LOB-Specific Marking
- Configuration sets marked with `isLobSpecific="Yes"` attribute
- Indicates LOB filtering logic applied at runtime

### 5. Date-Based Variants (BillingPayPlanId)
- Payment plan options include `startDate`, `endDate`, `renewalStartDate`, `renewalEndDate` attributes
- Different plan variants for different effective date ranges
- NextBillingPayPlanId chain for renewals

### 6. Mixed LOB Scope
- Some config sets have BOP-specific options mixed with shared options
- Example: StopGapLimitId has BOP-specific option (value: 430) plus shared options (values: 313, 314)

---

## Configuration Data Sources Summary

| Configuration Set | BOP-Specific Options | Shared Options (BOP-Accessible) | Total BOP-Accessible | Lines |
|---|---|---|---|---|
| PropertyDeductibleId | 7 | 0 | 7 | 8347-8377 |
| ProgramTypeId | 2 | 0 | 2 | 14264-14271 |
| StopGapLimitId | 1 | 2 | 3 | 19750-19771 |
| TypeOfLossId | 3 | 57+ | 60+ | 9179-10204 |
| EntityTypeId | 0 | 8 | 8 | 10466-10515 |
| BillingPayPlanId | 0 | 8+ | 8+ | 11262-11784 |
| **TOTALS** | **13** | **75+** | **88+** | - |

---

## Key Findings for Downstream Teams

### For Utah (UI Specialist):
- **PropertyDeductibleId:** 7 deductible options ($250-$10,000) likely populate property deductible dropdowns
- **ProgramTypeId:** "BOP - Standard" and "BOP - Preferred" likely control program-specific UI behavior
- **TypeOfLossId:** 60+ loss type options for loss history classification dropdowns
- **EntityTypeId:** 8 business entity type options for policyholder/applicant entity type dropdowns
- **BillingPayPlanId:** 8+ payment plan options for billing selection dropdowns

### For Dana (Data Access Specialist):
- TypeOfLossId maps to Loss History Record structures
- EntityTypeId maps to QuickQuoteName / Policyholder structures
- BillingPayPlanId maps to billing/payment plan structures with date-based logic
- PropertyDeductibleId values map to Coverage/Deductible structures

### For Code-Behind Specialists:
- Look for `QQHelper.LoadStaticDataOptionsDropDown()` or `LoadStaticDataOptionsDropDownWithMatchingAttributes()` methods
- LOB filtering uses `lobs="BOP"` attribute matching
- Multi-LOB shared options: System may filter by LOB at runtime
- BillingPayPlanId: Likely uses date-based logic to filter available payment plans

---

## Notes & Observations

1. **No NAICS Code Configuration:** While Ingrid's inventory noted NAICS code controls (`ctl_BOP_NaicsCode.ascx`, `ctl_BOP_NaicsCodeLookup.ascx`), NAICS codes are NOT stored in DiamondStaticData.xml. NAICS codes likely sourced from database tables.

2. **No Construction Type / Protection Class in Static Data:** These are likely database-driven, not XML-configured.

3. **Date-Crossing Pattern:** BillingPayPlanId uses date-based variants - UI may need to filter by effective date (learned from CAP LOB lessons).

4. **Case Sensitivity:** One instance of `LOBS="BOP,CPR"` (uppercase) found at line 10044 - potential inconsistency.

5. **Update History:** TypeOfLossId XML comment indicates "Updated for BOP 5-4-2017 MGB" - configuration has BOP-specific history.

---

## Metadata

**Configuration Sets Extracted:** 6  
**Total Lines Analyzed:** 11,000+ (lines 8347-19771)  
**BOP-Specific Options Documented:** 13  
**Shared Options Documented:** 75+  
**State Overrides Found:** 0  
**Extraction Status:** COMPLETE  
**Verification Status:** All options verified with XML source references

---

**Extraction Complete - Ready for Quality Gate 1 (Rita Review)**
