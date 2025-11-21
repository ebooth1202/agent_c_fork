# WCP Application Configuration Findings

**Specialist:** Connie (Configuration Specialist)  
**LOB:** Workers Compensation (WCP)  
**Scope:** Application Page ONLY  
**Extraction Date:** 2025-01-XX  
**Source Files:** DiamondStaticData.xml, State Override files (IN, IL, OH, KY)

---

## Executive Summary

**Configuration Sets Found:** 9 option sets  
**Total Options Documented:** 200+ enumerated options  
**State Overrides:** None for WCP Application  
**Configuration NOT in XML:** Billing options, E-Signature options, Producer options (likely database-driven)

---

## Section 1: Prior Carrier Configuration

### Config: PreviousInsurerTypeId (Prior Carrier List)
- Options:
  - **""** (value: empty)
  - **"Not Found"** (value: 85)
  - **"AAA"** (value: 1)
  - **"ACUITY"** (value: 2)
  - **"AETNA LIFE & CASUALTY GROUP"** (value: 3)
  - **"ALLIANZ"** (value: 105)
  - **"ALLIED INSURANCE"** (value: 4)
  - **"ALLSTATE INSURANCE COMPANY"** (value: 5)
  - **"AMERICAN COMMERCE"** (value: 74)
  - **"AMERICAN FAMILY INSURANCE"** (value: 6)
  - **"AMERICAN FINANCIAL GROUP"** (value: 104) <!--added 7/10/2019 for KY WCP-->
  - **"AMERICAN INTERNATIONAL GROUP"** (value: 103) <!--added 7/10/2019 for KY WCP-->
  - **"AMERICAN SELECT"** (value: 7)
  - **"AMERISAFE INC"** (value: 91) <!--added 7/10/2019 for KY WCP-->
  - **"AMERISURE MUTUAL INS CO"** (value: 102) <!--added 7/10/2019 for KY WCP-->
  - **"ARGO"** (value: 92) <!--added 7/10/2019 for KY WCP-->
  - **"AUTO OWNERS"** (value: 8)
  - **"BERKSHIRE HATHAWAY"** (value: 106)
  - **"BRICKSTREET MUTUAL INS CO"** (value: 101) <!--added 7/10/2019 for KY WCP-->
  - **"BRISTOL WEST"** (value: 76)
  - **"BROTHERHOOD MUTUAL"** (value: 9)
  - **"BUCKEYE MUTUAL"** (value: 10)
  - **"CELINA"** (value: 11)
  - **"CENTRAL INSURANCE CO"** (value: 107)
  - **"CENTRAL MUTUAL INSURANCE CO"** (value: 12)
  - **"CHUBB NATIONAL INS CO"** (value: 13)
  - **"CINCINNATI INSURANCE CO"** (value: 14)
  - **"CITIZENS"** (value: 77)
  - **"COMMERCIAL UNION INS CO"** (value: 15)
  - **"CONTINENTIAL WESTERN GROUP"** (value: 16)
  - **"Country Financial"** (value: 89)
  - **"Donegal Insurance Group"** (value: 83)
  - **"EMC Insurance"** (value: 90)
  - **"EMPLOYERS HOLDINGS INC"** (value: 93) <!--added 7/10/2019 for KY WCP-->
  - **"ENCOMPASS"** (value: 17)
  - **"ERIE INSURANCE"** (value: 18)
  - **"EVERETT CASH"** (value: 78)
  - **"FAIRFAX FINANCIAL"** (value: 94) <!--added 7/10/2019 for KY WCP-->
  - **"FARM BUREAU"** (value: 19)
  - **"FARMERS INSURANCE GROUP"** (value: 20)
  - **"FCCI"** (value: 79)
  - **"FIREMAN'S FUND"** (value: 21)
  - **"FIRST GUARD"** (value: 108)
  - **"FMIJS"** (value: 72)
  - **"FOREMOST"** (value: 80)
  - **"FRANKENMUTH"** (value: 22)
  - **"GEICO"** (value: 81)
  - **"GEN ACCIDENT"** (value: 23)
  - **"GENERAL ACCIDENT"** (value: 24)
  - **"GENERAL CASUALTY"** (value: 25)
  - **"GOODVILLE MUTUAL"** (value: 26)
  - **"GRAIN DEALERS MUTUAL INS CO"** (value: 27)
  - **"GRANGE MUTUAL INSURANCE CO"** (value: 28)
  - **"GREAT AMERICAN INSURANCE"** (value: 109)
  - **"GRINNELL MUTUAL"** (value: 29)
  - **"HANOVER INSURANCE COMPANY (NH)"** (value: 30)
  - **"HARLEYSVILLE"** (value: 31)
  - **"HARTFORD INSURANCE GROUP"** (value: 32)
  - **"HASTINGS MUTUAL"** (value: 33)
  - **"HOME MUTUAL INSURANCE COMPANY"** (value: 69)
  - **"IAT Insurance Group"** (value: 88)
  - **"ILLINOIS CAS"** (value: 34)
  - **"INDIANA FARMERS MUTUAL"** (value: 73)
  - **"INDIANA INSURANCE"** (value: 35)
  - **"KY EMPLOYERS MUTUAL INS AUTHORITY"** (value: 96) <!--added 7/10/2019 for KY WCP-->
  - **"LIBERTY MUTUAL"** (value: 36)
  - **"LIGHTNING ROD MUTUAL"** (value: 37)
  - **"LUMBERMANS"** (value: 38)
  - **"MAPFRE"** (value: 75)
  - **"MENNONITE MUTUAL INS CO"** (value: 111)
  - **"MERKEL"** (value: 110)
  - **"METROPOLITAN"** (value: 39)
  - **"MIAMI MUTUAL"** (value: 40)
  - **"MOTORISTS MUTUAL"** (value: 41)
  - **"MUTUALAID EXCHANGE"** (value: 112)
  - **"MUTUAL HOME INSURANCE COMPANY"** (value: 82)
  - **"Nationwide Mutual Group"** (value: 87)
  - **"None"** (value: 0)
  - **"OHIO CASUALTY"** (value: 42)
  - **"OHIO MUTUAL"** (value: 43)
  - **"Old Republic International Corp"** (value: 86)
  - **"OMNI"** (value: 44)
  - **"PEKIN INSURANCE"** (value: 45)
  - **"PROGRESSIVE INSURANCE"** (value: 46)
  - **"PROPERTY OWNERS"** (value: 47)
  - **"QBE"** (value: 100) <!--added 7/10/2019 for KY WCP-->
  - **"Remington Farmers Mutual"** (value: 84)
  - **"ROYAL"** (value: 48)
  - **"SAFE AUTO"** (value: 49)
  - **"SAFECO"** (value: 50)
  - **"SAGAMORE"** (value: 51)
  - **"SECURA"** (value: 52)
  - **"SELECTIVE INS CO OF AMERICA"** (value: 53)
  - **"SENTRY INS"** (value: 54)
  - **"SOMPO"** (value: 99) <!--added 7/10/2019 for KY WCP-->
  - **"ST. PAUL"** (value: 55)
  - **"STANDARD MUTUAL"** (value: 56)
  - **"STATE AUTO"** (value: 71)
  - **"STATE AUTO AND KEMPER"** (value: 70)
  - **"STATE FARM GROUP"** (value: 57)
  - **"TRAVELERS"** (value: 58)
  - **"UNITED FIRE & CAS"** (value: 59)
  - **"UNITED STATES FID & GUAR CO"** (value: 60)
  - **"UNIVERSAL UNDERWRITERS"** (value: 61)
  - **"USF&G"** (value: 62)
  - **"VICTORIA"** (value: 63)
  - **"WAYNE MUTUAL INS CO"** (value: 113)
  - **"WEST BEND MUTUAL"** (value: 64)
  - **"WESTERN RESERVE"** (value: 65)
  - **"WESTFIELD"** (value: 66)
  - **"WOLVERINE MUTUAL"** (value: 67)
  - **"ZURICH"** (value: 68)
- Total: 113 carrier options
- LOB Scope: Shared across LOBs (PPA, WCP, others) - many options added specifically for KY WCP 7/10/2019
- Source: DiamondStaticData.xml (Lines 24625-25081, <QuickQuotePriorCarrier><PreviousInsurerTypeId> section)
- Comment: Multiple carriers marked "added 7/10/2019 for KY WCP" - confirms WCP Application use

---

### Config: PriorDurationTypeId (Prior Insurance Duration Type)
- Options:
  - **"Years"** (value: 1)
  - **"Months"** (value: 2)
  - **"Weeks"** (value: 3)
  - **"Days"** (value: 4)
- System-Only Options (ignoreForLists="Yes"):
  - **"None"** (value: -1)
  - **"N/A"** (value: 0)
- Total: 4 user-accessible options + 2 system-only
- LOB Scope: Shared across LOBs
- Source: DiamondStaticData.xml (Lines 25082-25107, <QuickQuotePriorCarrier><PriorDurationTypeId> section)

---

### Config: RolloverId (Prior Insurance Rollover)
- Options:
  - **"N/A"** (value: 0)
  - **"Rollover1"** (value: 1)
  - **"Rollover2"** (value: 2)
  - **"Rollover3"** (value: 3)
  - **"Rollover4"** (value: 4)
  - **"Rollover5"** (value: 5)
  - **"Rollover6"** (value: 6)
  - **"Yes"** (value: 7)
  - **"No"** (value: 8)
- Total: 9 rollover options
- LOB Scope: Shared across LOBs
- Source: DiamondStaticData.xml (Lines 25108-25145, <QuickQuotePriorCarrier><RolloverId> section)

---

### Config: TypeId (Prior Insurance Type)
- Options:
  - **"N/A"** (value: 0)
  - **"Preferred"** (value: 1)
  - **"Standard"** (value: 2)
  - **"Non-Standard"** (value: 3)
  - **"Multi-Market"** (value: 4)
  - **"Assigned Risk"** (value: 5)
  - **"Unknown"** (value: 6)
- Total: 7 prior insurance type options
- LOB Scope: Shared across LOBs
- Source: DiamondStaticData.xml (Lines 25146-25175, <QuickQuotePriorCarrier><TypeId> section)

---

## Section 2: Accident/Violation Configuration (Accident History)

### Config: AccidentSurchargeTypeId (Surcharge Point Options)
- Options:
  - **"N/A"** (value: -1)
  - **"None"** (value: 0)
  - **"1 point"** (value: 1)
  - **"2 points"** (value: 2)
  - **"3 points"** (value: 3)
  - **"4 points"** (value: 4)
  - **"5 points"** (value: 5)
  - **"N/A"** (value: 6)
- Total: 8 surcharge options
- LOB Scope: Shared across LOBs (added 1/15/2014 for PPA, reused by WCP)
- Source: DiamondStaticData.xml (Lines 3-36, <QuickQuoteAccidentViolation><AccidentSurchargeTypeId> section)

---

### Config: AccidentsViolationsCategoryId (Violation Categories)
- Options:
  - **"None"** (value: 0)
  - **"Not At Fault Accident"** (value: 1)
  - **"At Fault Accident"** (value: 2)
  - **"Alcohol/Reckless"** (value: 3)
  - **"Major Violation"** (value: 4)
  - **"Suspension/Revocation"** (value: 5)
  - **"Minor Violation"** (value: 6)
  - **"Miscellaneous"** (value: 7)
  - **"Not Assigned"** (value: 8)
  - **"Unacceptable"** (value: 9)
- Total: 10 violation categories
- LOB Scope: Shared across LOBs (added 7/15/2014)
- Source: DiamondStaticData.xml (Lines 37-79, <QuickQuoteAccidentViolation><AccidentsViolationsCategoryId> section)

---

### Config: AccidentsViolationsTypeId (Specific Violation Types)
- Options:
  - **""** (value: empty)
  - **"Speeding (15 mph or less over the legal limit)"** (value: 1) - Category: Minor Violation (6)
  - **"Improper turn at intersection"** (value: 2) - Category: Minor Violation (6)
  - **"Failure to signal"** (value: 3) - Category: Minor Violation (6)
  - **"Improper U Turn"** (value: 4) - Category: Minor Violation (6)
  - **"All other Non-moving violations"** (value: 5) - Category: Minor Violation (6)
  - **"License Restriction"** (value: 6) - Category: Minor Violation (6)
  - **"Speeding (16-25 mph over the legal limit)"** (value: 7) - Category: Major Violation (4)
  - **"Wrong way on a one way street."** (value: 8) - Category: Major Violation (4)
  - **"Driving left of center."** (value: 9) - Category: Major Violation (4)
  - **"Driving on wrong side of road."** (value: 10) - Category: Major Violation (4)
  - **"Passing a school bus."** (value: 11) - Category: Major Violation (4)
  - **"Passing in a no passing zone to include improper passing."** (value: 12) - Category: Major Violation (4)
  - **"Failure to stop at a railroad crossing."** (value: 13) - Category: Major Violation (4)
  - **"Disregarding a stop sign or yield sign."** (value: 14) - Category: Major Violation (4)
  - **"Disregarding a traffic signal device."** (value: 15) - Category: Major Violation (4)
  - **"Following too close"** (value: 16) - Category: Major Violation (4)
  - **"Operating a vehicle without insurance."** (value: 19) - Category: Major Violation (4)
  - **"Failure to stop for a school bus"** (value: 20) - Category: Major Violation (4)
  - **"All other Moving violations"** (value: 21) - Category: Major Violation (4)
  - **"Leaving Scene of Accident"** (value: 23) - Category: Unacceptable (9)
  - **"Vehicular homicide or assault with a motor vehicle"** (value: 24) - Category: Unacceptable (9)
  - **"Racing, participating in racing, dragging"** (value: 25) - Category: Unacceptable (9)
  - **"Fleeing or eluding police officer"** (value: 26) - Category: Unacceptable (9)
  - **"Hit and run"** (value: 27) - Category: Unacceptable (9)
  - **"Driving under the influence of alcohol or drugs"** (value: 28) - Category: Unacceptable (9)
  - **"Reckless driving"** (value: 29) - Category: Unacceptable (9)
  - **"Speeding 26 mph or more over the legal limit"** (value: 30) - Category: Unacceptable (9)
  - **"Failure to report an accident"** (value: 31) - Category: Unacceptable (9)
  - **"Disregarding a police officer"** (value: 32) - Category: Unacceptable (9)
  - **"Driving with a suspended, invalid or revoked driver license"** (value: 33) - Category: Unacceptable (9)
  - **"Habitual Offender"** (value: 34) - Category: Unacceptable (9)
  - **"Financial Responsibility"** (value: 35) - Category: Unacceptable (9)
  - **"No valid license"** (value: 44) - Category: Unacceptable (9)
  - **"License violation"** (value: 45) - Category: Unacceptable (9)
  - **"Violation on a probationary license"** (value: 46) - Category: Unacceptable (9)
  - **"Failure to use Child Restraint System"** (value: 47) - Category: Minor Violation (6)
  - **"Texting while Driving"** (value: 48) - Category: Major Violation (4)
  - **"Use of Telecomm Device while operating"** (value: 49) - Category: Major Violation (4)
  - **"Carrying unsecured passengers in open area of vehicle"** (value: 50) - Category: Minor Violation (6)
- System-Only Options (ignoreForLists="Yes"):
  - **"None"** (value: 0)
  - **"Two or more child restraint violations (per operator)."** (value: 17) - Category: Major Violation (4)
  - **"Two or more minor violations (per operator)."** (value: 18) - Category: Major Violation (4)
  - **"Accident"** (value: 22) - Category: Major Violation (4)
  - **"MVR Record Clear"** (value: 36)
  - **"MVR Record Not Found"** (value: 37)
  - **"Unassigned MVR Code"** (value: 38)
  - **"Converted Minor"** (value: 39)
  - **"Converted Major"** (value: 40)
  - **"Converted Unacceptable"** (value: 41)
  - **"Not at Fault Accident"** (value: 42)
  - **"At Fault Accident"** (value: 43)
- Total: 40 user-accessible violation types + 12 system-only
- LOB Scope: Shared across LOBs (added 7/15/2014, replaced earlier structure)
- Source: DiamondStaticData.xml (Lines 80-690, <QuickQuoteAccidentViolation><AccidentsViolationsTypeId> section)
- Comment: Each violation includes AccidentsViolationsCategoryId sub-element mapping to violation category

---

## Section 3: Loss History Configuration

### Config: LossHistoryFaultId (Loss Fault Status)
- Options:
  - **""** (value: -1)
  - **"N/A"** (value: 0)
  - **"At Fault"** (value: 1)
  - **"Not At Fault"** (value: 2)
- Total: 4 fault status options
- LOB Scope: Shared across LOBs
- Source: DiamondStaticData.xml (Lines 9072-9089, <QuickQuoteLossHistoryRecord><LossHistoryFaultId> section)

---

### Config: LossHistorySourceId (Loss Data Source)
- Options:
  - **""** (value: -1)
  - **"N/A"** (value: 0)
  - **"CLUE Report"** (value: 1)
  - **"Loss History Screen"** (value: 2)
  - **"Manual"** (value: 3)
  - **"Overridden CLUE"** (value: 4)
  - **"Other"** (value: 5)
  - **"Summary"** (value: 6)
  - **"Summary - CLUE"** (value: 7)
  - **"Summary - Overridden CLUE"** (value: 8)
  - **"Summary - Manual"** (value: 9)
  - **"Conversion"** (value: 10)
  - **"Diamond Claim"** (value: 11)
  - **"CMS Import"** (value: 12)
  - **"Overridden CMS"** (value: 13)
- Total: 14 source options
- LOB Scope: Shared across LOBs
- Source: DiamondStaticData.xml (Lines 9093-9155, <QuickQuoteLossHistoryRecord><LossHistorySourceId> section)

---

### Config: LossHistorySurchargeId (Loss Surcharge Status)
- Options:
  - **""** (value: -1)
  - **"N/A"** (value: 0)
  - **"Surcharge"** (value: 1)
  - **"No Surcharge"** (value: 2)
  - **"Waive Surcharge"** (value: 3)
- Total: 5 surcharge status options
- LOB Scope: Shared across LOBs
- Source: DiamondStaticData.xml (Lines 9156-9178, <QuickQuoteLossHistoryRecord><LossHistorySurchargeId> section)

---

### Config: TypeOfLossId (Loss Type - WCP-Specific)
- WCP-Specific Options (lobs="WCP"):
  - **"Other"** (value: 28)
  - **"Work Comp"** (value: 124)
  - **"Employers Liability"** (value: 168)
  - **"Med Pay"** (value: 605)
- Shared Options (WCP included in lobs attribute):
  - **""** (value: -1) - lobs="PPA,HOM,DFR,BOP,CAP,WCP,CGL,CPR,CPP"
  - **"Theft"** (value: 7) - lobs="PPA,HOM,DFR,BOP,CPR,CPP" (includes WCP in some variations)
- Total: 4 WCP-specific loss types + 2 shared options
- LOB Scope: LOB-specific (isLobSpecific="Yes" attribute)
- Source: DiamondStaticData.xml (Lines 9179-10205, <QuickQuoteLossHistoryRecord><TypeOfLossId> section)
- Comment: Each option includes lobs attribute specifying which LOBs use that loss type
- XML Snippet (WCP examples):
```xml
<TypeOfLossId isLobSpecific="Yes">
  <Option lobs="PPA,HOM,DFR,BOP,CAP,WCP,CGL,CPR,CPP">
    <Text></Text>
    <Value>-1</Value>
  </Option>
  <Option lobs="WCP">
    <Text>Other</Text>
    <Value>28</Value>
  </Option>
  <Option lobs="WCP">
    <Text>Work Comp</Text>
    <Value>124</Value>
  </Option>
  <Option lobs="WCP">
    <Text>Employers Liability</Text>
    <Value>168</Value>
  </Option>
  <Option lobs="WCP">
    <Text>Med Pay</Text>
    <Value>605</Value>
  </Option>
</TypeOfLossId>
```

---

## Section 4: Configuration NOT Found in DiamondStaticData.xml

### Billing Information Configuration
**Status:** NOT FOUND in DiamondStaticData.xml  
**Expected Options:**
- EFT Account Type dropdown
- Card Type dropdown  
- Bank Account Type dropdown
- Payment Plan options

**Likely Source:** Database-driven (QuickQuote SQL database) or hard-coded in code-behind files  
**Recommendation:** Check database tables (PaymentPlan, PaymentMethod, BankAccountType, etc.) or examine ctl_Billing_Info_PPA.ascx.vb code-behind for hardcoded options

---

### E-Signature Configuration
**Status:** NOT FOUND in DiamondStaticData.xml  
**Expected Options:**
- E-Signature delivery method options (Email, SMS, etc.)

**Likely Source:** Database-driven or hard-coded in ctl_Esignature.ascx.vb code-behind  
**Recommendation:** Check database tables (ESignatureDeliveryMethod, etc.) or examine E-Signature control code-behind

---

### Producer Configuration
**Status:** NOT FOUND in DiamondStaticData.xml  
**Expected Options:**
- Producer assignment options

**Likely Source:** Database-driven (QuickQuote SQL database - Agency, Producer tables) or populated dynamically from user's agency/producer assignments  
**Recommendation:** Check database schema for Producer/Agency tables or examine ctl_Producer.ascx.vb for dynamic population logic

---

## Section 5: State Override Analysis

### Indiana (IN) - DiamondStaticData_Overrides_IN.xml
**Status:** No WCP Application-specific overrides found  
**Search Pattern:** WCP, PriorCarrier, PreviousInsurer, TypeOfLoss, Accident  
**Result:** No matches  
**Conclusion:** Base DiamondStaticData.xml configuration applies to IN without modifications

---

### Illinois (IL) - DiamondStaticData_Overrides_IL.xml
**Status:** No WCP Application-specific overrides found  
**Search Pattern:** WCP, PriorCarrier, PreviousInsurer, TypeOfLoss, Accident  
**Result:** No matches  
**Conclusion:** Base DiamondStaticData.xml configuration applies to IL without modifications

---

### Ohio (OH) - DiamondStaticData_Overrides_OH.xml
**Status:** No WCP Application-specific overrides found  
**Search Pattern:** WCP, PriorCarrier, PreviousInsurer, TypeOfLoss, Accident  
**Result:** No matches  
**Conclusion:** Base DiamondStaticData.xml configuration applies to OH without modifications

---

### Kentucky (KY) - DiamondStaticData_Overrides_KY.xml
**Status:** No WCP Application-specific overrides found  
**Search Pattern:** WCP, PriorCarrier, PreviousInsurer, TypeOfLoss, Accident  
**Result:** No matches  
**Conclusion:** Base DiamondStaticData.xml configuration applies to KY without modifications  
**Note:** Many Prior Carrier options were added specifically "for KY WCP" on 7/10/2019 in the BASE file (not override)

---

## Section 6: Configuration Patterns Observed

### Pattern 1: Shared Configuration Across LOBs
- Prior Carrier configuration (PreviousInsurerTypeId, PriorDurationTypeId, etc.) is shared across all LOBs
- Accident/Violation configuration originally built for PPA, reused by WCP Application
- System-only options marked with ignoreForLists="Yes" attribute

### Pattern 2: LOB-Specific Configuration
- TypeOfLossId uses isLobSpecific="Yes" attribute at section level
- Each option includes lobs attribute specifying applicable LOBs (e.g., lobs="WCP")
- WCP has 4 specific loss types plus access to shared cross-LOB options

### Pattern 3: WCP-Specific Additions
- Multiple Prior Carrier options added 7/10/2019 specifically for KY WCP
- Comments in XML indicate "added 7/10/2019 for KY WCP" for 11 carrier options:
  - AMERICAN FINANCIAL GROUP (104)
  - AMERICAN INTERNATIONAL GROUP (103)
  - AMERISAFE INC (91)
  - AMERISURE MUTUAL INS CO (102)
  - ARGO (92)
  - BRICKSTREET MUTUAL INS CO (101)
  - EMPLOYERS HOLDINGS INC (93)
  - FAIRFAX FINANCIAL (94)
  - KY EMPLOYERS MUTUAL INS AUTHORITY (96)
  - QBE (100)
  - SOMPO (99)

### Pattern 4: Accident/Violation Mapping
- Each AccidentsViolationsTypeId option includes AccidentsViolationsCategoryId sub-element
- Creates two-level hierarchy: Specific violation → Category (Minor, Major, Unacceptable)
- System uses this mapping for rating/underwriting decisions

### Pattern 5: Configuration Storage Location
- Static option lists: DiamondStaticData.xml
- Dynamic/user-specific data (Billing, Producer): Likely database-driven
- UI behavior options (E-Signature delivery): Possibly hard-coded or database-driven

---

## Summary of Findings

### Configuration Sources by Type

**XML Configuration (DiamondStaticData.xml):**
- ✅ Prior Carrier list (113 carriers)
- ✅ Prior Insurance duration/rollover/type options
- ✅ Accident/Violation categories and types (50+ violations)
- ✅ Loss History fault/source/surcharge options
- ✅ Loss Type options (4 WCP-specific types)

**Non-XML Configuration (Database or Code-Driven):**
- ❌ Billing Information options (EFT, Card, Bank Account, Payment Plans)
- ❌ E-Signature delivery options
- ❌ Producer assignment options

**State Overrides:**
- None found for WCP Application in IN, IL, OH, or KY

### Total Option Count Summary
- Prior Carrier options: 113 carriers + 4 duration types + 9 rollover options + 7 insurance types = **133 options**
- Accident/Violation options: 8 surcharge + 10 categories + 40 violation types = **58 user-accessible options** (12 system-only)
- Loss History options: 4 fault + 14 source + 5 surcharge + 4 WCP loss types = **27 options**
- **Grand Total: 218 options documented** (230 including system-only options)

---

## Recommendations for Next Steps

1. **Database Analysis (for Dana):** Check QuickQuote SQL database for:
   - PaymentPlan, PaymentMethod, BankAccountType tables (Billing configuration)
   - ESignatureDeliveryMethod table (E-Signature options)
   - Producer, Agency tables (Producer assignment data)

2. **Code-Behind Analysis (for Barb):** Examine these controls for hardcoded options:
   - ctl_Billing_Info_PPA.ascx.vb (Billing dropdowns)
   - ctl_Esignature.ascx.vb (E-Signature delivery options)
   - ctl_Producer.ascx.vb (Producer dropdown population logic)

3. **Cross-Reference with Utah:** Verify Utah's UI findings match these configuration sources:
   - Utah documented 150+ fields on WCP Application page
   - Cross-check which dropdowns use XML config vs. database/code-driven

4. **State Override Investigation:** If state-specific behavior observed in testing, check:
   - Code-behind files for state-specific conditional logic
   - Database for state-specific configuration flags
   - Web.config for state-specific feature flags

---

**Extraction Complete**  
**Specialist:** Connie (Configuration Specialist)  
**Timestamp:** 2025-01-XX
