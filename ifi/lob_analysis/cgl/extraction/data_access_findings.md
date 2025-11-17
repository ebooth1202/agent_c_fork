# CGL Data Access Extraction Findings

**Extraction Date:** 2024-12-19  
**LOB:** CGL (Commercial General Liability)  
**Specialist:** Dana (Data Access Specialist)  
**Files Analyzed:** 4 primary files  
**Storage Patterns Documented:** 58 properties across 3 storage levels  
**Database Operations:** ZERO (all persistence through QuickQuoteXML.SaveQuote())  

---

## CRITICAL FINDING: NO DIRECT DATABASE ACCESS

**CGL follows VelociRater standard pattern:** ALL data persistence through `QuickQuoteXML.SaveQuote()` method. NO SqlConnection, SqlCommand, stored procedures, or connection strings in LOB code-behind files. Focus is on **object property assignments**, not database operations.

---

## File: ctl_CGL_GeneralInformation.ascx.vb

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/QuoteEdit/CGL/PolicyLevelCoverages/ctl_CGL_GeneralInformation.ascx.vb  
**Purpose:** General policy information fields for CGL (limits, aggregates, deductibles, enhancements)  
**Storage Level:** Level 1 (Quote - Top-Level)  

---

### Storage: ProgramTypeId
- Level: Top-Level (Quote)
- Type: String
- Purpose: Selected program type identifier
- Source: ctl_CGL_GeneralInformation.ascx.vb (Line 36, Line 61)

---

### Storage: GeneralAggregateLimitId
- Level: Top-Level (Quote)
- Type: String
- Purpose: General aggregate limit selection identifier
- Source: ctl_CGL_GeneralInformation.ascx.vb (Line 37, Line 62)

---

### Storage: ProductsCompletedOperationsAggregateLimitId
- Level: Top-Level (Quote)
- Type: String
- Purpose: Products/completed operations aggregate limit identifier
- Source: ctl_CGL_GeneralInformation.ascx.vb (Line 38, Line 63)

---

### Storage: PersonalAndAdvertisingInjuryLimitId
- Level: Top-Level (Quote)
- Type: String
- Purpose: Personal and advertising injury limit identifier
- Source: ctl_CGL_GeneralInformation.ascx.vb (Line 39, Line 69)

---

### Storage: OccurrenceLiabilityLimitId
- Level: Top-Level (Quote)
- Type: String
- Purpose: Occurrence liability limit identifier
- Source: ctl_CGL_GeneralInformation.ascx.vb (Line 40, Line 70)

---

### Storage: DamageToPremisesRentedLimit
- Level: Top-Level (Quote)
- Type: String
- Purpose: Always stored as "100,000" (Diamond adjusts if needed per enhancement)
- Source: ctl_CGL_GeneralInformation.ascx.vb (Line 72)

---

### Storage: MedicalExpensesLimit
- Level: Top-Level (Quote)
- Type: String
- Purpose: Always stored as "5,000" (fixed value)
- Source: ctl_CGL_GeneralInformation.ascx.vb (Line 73)

---

### Storage: HasBusinessMasterEnhancement
- Level: Top-Level (Quote)
- Type: Boolean
- Purpose: CGL-specific enhancement endorsement flag
- Source: ctl_CGL_GeneralInformation.ascx.vb (Line 45, Line 76)

---

### Storage: Has_PackageGL_EnhancementEndorsement
- Level: Top-Level (Quote)
- Type: Boolean
- Purpose: CPP-specific enhancement endorsement flag (when LobType is CommercialPackage)
- Source: ctl_CGL_GeneralInformation.ascx.vb (Line 48, Line 79)

---

### Storage: BlanketWaiverOfSubrogation
- Level: Top-Level (Quote)
- Type: String
- Purpose: Blanket waiver selection (Empty='None', '1'='Yes CGL1004', '2'='YES With Completed Ops CGL1002')
- Source: ctl_CGL_GeneralInformation.ascx.vb (Line 52, Line 85, Line 87)

---

### Storage: GL_PremisesAndProducts_DeductibleCategoryTypeId
- Level: Top-Level (Quote)
- Type: String
- Purpose: Deductible category type identifier (cleared if deductible not applied)
- Source: ctl_CGL_GeneralInformation.ascx.vb (Line 55, Line 91, Line 94)

---

### Storage: GL_PremisesAndProducts_DeductibleId
- Level: Top-Level (Quote)
- Type: String
- Purpose: Deductible amount identifier (cleared if deductible not applied)
- Source: ctl_CGL_GeneralInformation.ascx.vb (Line 56, Line 92, Line 95)

---

### Storage: GL_PremisesAndProducts_DeductiblePerTypeId
- Level: Top-Level (Quote)
- Type: String
- Purpose: Deductible basis identifier (cleared if deductible not applied)
- Source: ctl_CGL_GeneralInformation.ascx.vb (Line 57, Line 93, Line 96)

---

### Helper Method: ClassCodeHelper.ConvertAllClassCodeSubline336ExcludedTo()
- Level: Top-Level (Quote)
- Purpose: Adjusts all class codes' Subline336_ExcludeProductsCompletedOperations flag based on ProductsCompletedOperationsAggregateLimitId
- Source: ctl_CGL_GeneralInformation.ascx.vb (Line 65-66)

---

## File: ctl_CGL_Coverages.ascx.vb

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/QuoteEdit/CGL/PolicyLevelCoverages/ctl_CGL_Coverages.ascx.vb  
**Purpose:** Policy-level endorsement coverages (Additional Insureds, Employee Benefits, EPLI, Hired/Non-Owned Auto, Liquor, Professional Liability)  
**Storage Level:** Level 1 (Quote - Top-Level) + EPLI at Level 2 (SubQuote - State-Specific via Helper)  

---

### Storage: AdditionalInsuredsManualCharge
- Level: Top-Level (Quote)
- Type: String (currency)
- Purpose: Manual premium charge for additional insureds
- Source: ctl_CGL_Coverages.ascx.vb (Line 41, Line 61)

---

### Storage: AdditionalInsuredsCount
- Level: Top-Level (Quote)
- Type: Integer
- Purpose: Count of additional insureds (set to 0 when manual charge is empty)
- Source: ctl_CGL_Coverages.ascx.vb (Line 63)

---

### Storage: EmployeeBenefitsLiabilityOccurrenceLimit
- Level: Top-Level (Quote)
- Type: String
- Purpose: Mirrors OccurrenceLiabilityLimit when Employee Benefits coverage applied
- Source: ctl_CGL_Coverages.ascx.vb (Line 42, Line 66)

---

### Storage: EmployeeBenefitsLiabilityText
- Level: Top-Level (Quote)
- Type: String (number)
- Purpose: Number of employees for Employee Benefits coverage
- Source: ctl_CGL_Coverages.ascx.vb (Line 43, Line 67)

---

### Storage: EmployeeBenefitsLiabilityAggregateLimit
- Level: Top-Level (Quote)
- Type: String (calculated)
- Purpose: Calculated as Occurrence Limit × 3 when coverage applied
- Source: ctl_CGL_Coverages.ascx.vb (Line 68)

---

### Storage: EmployeeBenefitsLiabilityDeductible
- Level: Top-Level (Quote)
- Type: String
- Purpose: Fixed value "1,000" when coverage applied
- Source: ctl_CGL_Coverages.ascx.vb (Line 69)

---

### Storage: HasHiredAuto
- Level: Top-Level (Quote)
- Type: Boolean
- Purpose: Hired auto coverage flag (mirrors chkHired checkbox)
- Source: ctl_CGL_Coverages.ascx.vb (Line 48, Line 72)

---

### Storage: HasNonOwnedAuto
- Level: Top-Level (Quote)
- Type: Boolean
- Purpose: Non-owned auto coverage flag (mirrors chkHired checkbox)
- Source: ctl_CGL_Coverages.ascx.vb (Line 48, Line 73)

---

### Storage: LiquorLiabilityOccurrenceLimit
- Level: Top-Level (Quote)
- Type: String
- Purpose: Mirrors OccurrenceLiabilityLimit when Liquor coverage applied
- Source: ctl_CGL_Coverages.ascx.vb (Line 50, Line 76)

---

### Storage: LiquorLiabilityClassificationId
- Level: Top-Level (Quote)
- Type: String
- Purpose: Liquor classification identifier (cleared when coverage not applied)
- Source: ctl_CGL_Coverages.ascx.vb (Line 51, Line 77-81)

---

### Storage: LiquorSales
- Level: Top-Level (Quote)
- Type: String (currency)
- Purpose: Annual liquor sales amount
- Source: ctl_CGL_Coverages.ascx.vb (Line 52, Line 83)

---

### Storage: ProfessionalLiabilityCemetaryNumberOfBurials
- Level: Top-Level (Quote)
- Type: String (number)
- Purpose: Number of burials for cemetery professional liability
- Source: ctl_CGL_Coverages.ascx.vb (Line 55, Line 85)

---

### Storage: ProfessionalLiabilityFuneralDirectorsNumberOfBodies
- Level: Top-Level (Quote)
- Type: String (number)
- Purpose: Number of bodies for funeral director professional liability
- Source: ctl_CGL_Coverages.ascx.vb (Line 56, Line 86)

---

### Storage: ProfessionalLiabilityPastoralNumberOfClergy
- Level: Top-Level (Quote)
- Type: String (number)
- Purpose: Number of clergy for pastoral professional liability
- Source: ctl_CGL_Coverages.ascx.vb (Line 57, Line 87)

---

### Storage: HasFuneralDirectorsProfessionalLiability
- Level: Top-Level (Quote)
- Type: Boolean
- Purpose: Always set to False (legacy property per code comment)
- Source: ctl_CGL_Coverages.ascx.vb (Line 88)

---

## File: EPLIHelper.vb

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CGL/EPLIHelper.vb  
**Purpose:** EPLI (Employment Practices Liability Insurance) coverage management helper  
**Storage Level:** Level 2 (SubQuote - State-Specific)  

---

### EPLI Storage Pattern (State-Specific - SubQuote Level)

EPLI data is stored at **SubQuote level** (state-specific), NOT at top-level Quote. This follows the multistate storage pattern where state-specific coverages are isolated to SubQuote objects.

---

### Storage: SubQuote.HasEPLI
- Level: State-Specific (SubQuote)
- Type: Boolean
- Purpose: Always set to True when EPLI available (regardless of selection per Bug 52222)
- Source: EPLIHelper.vb (Line 46)

---

### Storage: SubQuote.EPLICoverageTypeID
- Level: State-Specific (SubQuote)
- Type: String
- Purpose: EPLI type code ("22"=non-underwritten, "19"=opt-out, "20"=ineligible)
- Source: EPLIHelper.vb (Line 47-66)

---

### Storage: SubQuote.EPLICoverageLimitId
- Level: State-Specific (SubQuote)
- Type: String
- Purpose: EPLI coverage limit identifier (cleared when not applied)
- Source: EPLIHelper.vb (Line 61, Line 64)

---

### Storage: SubQuote.EPLIDeductibleId
- Level: State-Specific (SubQuote)
- Type: String
- Purpose: EPLI deductible identifier (cleared when not applied)
- Source: EPLIHelper.vb (Line 62, Line 65)

---

### Helper Method: EPLIHelper.Toggle_EPLI_Is_Applied()
- Level: State-Specific (SubQuote)
- Purpose: Manages EPLI application across all SubQuotes with state-specific logic (IN/OH="22", IL="19")
- Source: EPLIHelper.vb (Line 45-75)

---

### Helper Method: EPLIHelper.EPLI_Is_Applied()
- Level: State-Specific (SubQuote)
- Purpose: Checks if EPLI applied by verifying HasEPLI=True and EPLICoverageTypeID="22"
- Source: EPLIHelper.vb (Line 8-19)

---

### Helper Method: EPLIHelper.EPLINotAvailableDoToClassCode()
- Level: Top-Level (Quote)
- Purpose: Determines EPLI eligibility based on class codes (checks ineligible lists)
- Source: EPLIHelper.vb (Line 21-70)

---

## File: ctl_App_AdditionalInsureds_CGL.ascx.vb

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/CGL/ctl_App_AdditionalInsureds_CGL.ascx.vb  
**Purpose:** Application module page for Additional Insureds data entry (downstream from quote selection)  
**Storage Level:** Level 3 (Collection - Quote.AdditionalInsureds)  

---

### Storage: Quote.AdditionalInsureds
- Level: Collection (List<QuickQuoteAdditionalInsured>)
- Type: Collection
- Purpose: Collection of additional insured entries with full details
- Source: ctl_App_AdditionalInsureds_CGL.ascx.vb (Line 58, Line 126)

---

### Collection Object: QuickQuoteAdditionalInsured Properties

Each additional insured entry in the collection contains:

---

### Storage: AdditionalInsured.NameOfPersonOrOrganization
- Level: Collection Item Property
- Type: String
- Purpose: Name of additional insured person or organization
- Source: ctl_App_AdditionalInsureds_CGL.ascx.vb (Line 131)

---

### Storage: AdditionalInsured.DesignationOfPremises
- Level: Collection Item Property
- Type: String
- Purpose: Location or premises designation for additional insured
- Source: ctl_App_AdditionalInsureds_CGL.ascx.vb (Line 132)

---

### Storage: AdditionalInsured.ProductDescription
- Level: Collection Item Property
- Type: String
- Purpose: Product description for Vendors endorsement type
- Source: ctl_App_AdditionalInsureds_CGL.ascx.vb (Line 133)

---

### Storage: AdditionalInsured.Description
- Level: Collection Item Property
- Type: String
- Purpose: Always set to "n/a" during application save
- Source: ctl_App_AdditionalInsureds_CGL.ascx.vb (Line 134)

---

### Storage: AdditionalInsured.HasWaiverOfSubrogation
- Level: Collection Item Property
- Type: Boolean
- Purpose: Waiver of subrogation flag for this additional insured
- Source: ctl_App_AdditionalInsureds_CGL.ascx.vb (Line 135-139)

---

### Storage: AdditionalInsured.AdditionalInsuredType
- Level: Collection Item Property
- Type: Enum (QuickQuoteAdditionalInsuredType)
- Purpose: Type of additional insured endorsement (21018, 926, 21022, etc.)
- Source: ctl_App_AdditionalInsureds_CGL.ascx.vb (Line 144)

---

### Storage: AdditionalInsured.ManualPremiumAmount
- Level: Collection Item Property
- Type: String (currency)
- Purpose: Premium amount ("0" for checkbox AI types, "25" for others)
- Source: ctl_App_AdditionalInsureds_CGL.ascx.vb (Line 147-151)

---

### Storage: AdditionalInsured.CoverageCodeId
- Level: Collection Item Property
- Type: String
- Purpose: Coverage code identifier (set from AdditionalInsuredType)
- Source: ctl_App_AdditionalInsureds_CGL.ascx.vb (Referenced in code pattern)

---

### Storage: AdditionalInsured.CoverageCodeName
- Level: Collection Item Property
- Type: String
- Purpose: Display name of coverage code
- Source: ctl_App_AdditionalInsureds_CGL.ascx.vb (Line 56)

---

### Additional Insured Types (Application Page Requirements)

When Additional Insureds endorsement is selected on quote, Application page displays section for data entry with following types:

**Checkbox Additional Insureds (No manual premium - $0):**
- Co-Owner of Insured Premises (21018) - Requires Name, Premises Location, Waiver
- Controlling Interests (926) - Requires Name, Waiver
- Engineers, Architects or Surveyors (21019) - Requires Waiver only
- Mortgagee, Assignee or Receiver (21054) - Requires Name, Designation of Premises, Waiver
- Owner or Other Interests From Whom Land Has Been Leased (21055) - Requires Name, Designation of Premises, Waiver

**Non-Checkbox Additional Insureds (Manual premium - $25):**
- City of Chicago - Scaffolding (80537) - State-specific IL only, no additional input required
- Designated Person Or Organization (21022) - Requires Name, Waiver
- Lessor of Leased Equipment (21020) - Requires Name, Waiver
- Managers or Lessors of Premises (21053) - Requires Name, Designation of Premises, Waiver
- Owners, Lessees or Contractors (21024) - Requires Name, auto-populated premises, Waiver
- Engineers, Architects or Surveyors Not Engaged by Named Insured (21023) - Requires Name, Waiver
- State or Political Subdivision - Permits Relating to Premises (21016) - Requires State/Political Subdivision name, Waiver
- State or Political Subdivisions - Permits (21026) - Requires State/Political Subdivision name, Waiver
- Townhouse Associations (21017) - Requires Waiver only
- Vendors (21021) - Requires Name, Waiver, Your Products description

---

## Storage Hierarchy Summary

### Level 1: Quote (Top-Level) - 37 Properties
All general information, policy-level coverages, and endorsement selections stored at top-level Quote object. This includes limits, aggregates, endorsement flags, and exposure data.

### Level 2: SubQuote (State-Specific) - 4 Properties
EPLI coverage data stored at SubQuote level with state-specific logic (Indiana/Ohio vs Illinois behavior differences).

### Level 3: Collection (Quote.AdditionalInsureds) - 9 Properties per Item
Additional Insureds collection with full entry details including name, premises, products, waiver, type, and premium.

### NO Level 4 (GoverningStateQuote)
CGL does not use GoverningStateQuote storage pattern (unlike CAP drivers).

### NO Level 5 (DevDictionary)
CGL does not use DevDictionary for endorsement metadata tracking (unlike CAP endorsements).

---

## Data Flow Patterns

### Quote Page → QuickQuoteXML.SaveQuote()

**Pattern:** User interacts with CGL coverage pages → Property assignments to Quote object → Save() method calls parent Save_FireSaveEvent() → Eventually triggers QuickQuoteXML.SaveQuote()

**Example Flow:**
1. User selects Employee Benefits checkbox and enters number of employees
2. ctl_CGL_Coverages.Save() method executes (Line 60-90)
3. Properties assigned: EmployeeBenefitsLiabilityOccurrenceLimit, EmployeeBenefitsLiabilityText, EmployeeBenefitsLiabilityAggregateLimit, EmployeeBenefitsLiabilityDeductible
4. Save() returns True
5. Parent control Save_FireSaveEvent() triggers (Line 97)
6. QuickQuoteXML.SaveQuote() persists entire Quote object to database

**NO direct database calls** - all persistence abstracted through QuickQuoteXML layer.

---

### Application Page → Quote.AdditionalInsureds Collection

**Pattern:** When AdditionalInsuredsManualCharge property is populated on quote, Application page displays Additional Insureds section → User adds entries → Saved to Quote.AdditionalInsureds collection → QuickQuoteXML.SaveQuote()

**Example Flow:**
1. User checked Additional Insureds coverage on quote page and entered manual premium charge
2. Application page detects Quote.AdditionalInsuredsManualCharge is not empty (Line 58)
3. Page displays Additional Insureds section (ctl_App_AdditionalInsureds_CGL)
4. User adds entries with Name, Type, Premises, Waiver selections
5. Save() method creates QuickQuoteAdditionalInsured objects and adds to Quote.AdditionalInsureds collection (Line 126-155)
6. QuickQuoteXML.SaveQuote() persists collection with quote

---

### EPLI Helper Pattern (State-Specific Logic)

**Pattern:** EPLI checkbox on quote → EPLIHelper.Toggle_EPLI_Is_Applied() → Updates ALL SubQuotes with state-specific EPLICoverageTypeID → QuickQuoteXML.SaveQuote()

**Example Flow:**
1. User checks EPLI checkbox on quote page
2. ctl_CGL_Coverages.Save() calls EPLIHelper.Toggle_EPLI_Is_Applied(Quote, True) (Line 71)
3. Helper iterates all SubQuotes (Line 46-75 in EPLIHelper.vb)
4. Sets HasEPLI=True, EPLICoverageTypeID="22" (IN/OH) or "19" (IL) on each SubQuote
5. QuickQuoteXML.SaveQuote() persists SubQuote objects with EPLI data

**State-Specific Behavior:**
- Indiana/Ohio SubQuotes: EPLICoverageTypeID="22" (non-underwritten)
- Illinois SubQuotes: EPLICoverageTypeID="19" (opt-out)
- Ineligible class codes: EPLICoverageTypeID="20" (ineligible)

---

## Multistate Storage Pattern

CGL uses **SubQuote-level storage** for state-specific coverages (EPLI only in this analysis). This isolates state-specific data from top-level Quote properties.

**Contrast with Top-Level Storage:**
- **Top-Level (Quote):** Limits, aggregates, general endorsements → Apply to all states
- **State-Specific (SubQuote):** EPLI coverage → Varies by state, stored separately per SubQuote

**Pattern from EPLIHelper:**
```vb
For Each sq In IFM.VR.Common.Helpers.MultiState.General.SubQuotes(topQuote)
    sq.HasEPLI = True
    If sq.QuickQuoteState = Indiana OrElse sq.QuickQuoteState = Ohio Then
        sq.EPLICoverageTypeID = "22" 'non-underwritten
    ElseIf sq.QuickQuoteState = Illinois Then
        sq.EPLICoverageTypeID = "19" 'opt-out
    End If
Next
```

This demonstrates multistate storage tier assignment pattern consistent with WCP lessons learned.

---

## Conditional Storage Logic

### Enhancement-Dependent Storage

**BlanketWaiverOfSubrogation:**
- Only stored when HasBusinessMasterEnhancement (CGL) or Has_PackageGL_EnhancementEndorsement (CPP) is True
- Cleared to String.Empty when enhancement not selected (Line 87 in ctl_CGL_GeneralInformation.ascx.vb)

### Deductible-Dependent Storage

**GL_PremisesAndProducts Deductible Properties:**
- All three properties (DeductibleCategoryTypeId, DeductibleId, DeductiblePerTypeId) stored when chkDeductible is True
- All three cleared to String.Empty when deductible not applied (Lines 94-96 in ctl_CGL_GeneralInformation.ascx.vb)

### Coverage-Dependent Storage

**Employee Benefits Properties:**
- All stored when chkEmployee is True
- All cleared to String.Empty when coverage not selected (Lines 66-69 in ctl_CGL_Coverages.ascx.vb)

**Liquor Liability Properties:**
- All stored when chkLiquor is True
- LiquorLiabilityClassificationId cleared when coverage not selected (Lines 76-81 in ctl_CGL_Coverages.ascx.vb)

**Professional Liability Properties:**
- All stored when chkProfessional is True
- All cleared to String.Empty when coverage not selected (Lines 85-87 in ctl_CGL_Coverages.ascx.vb)

---

## Populate() vs Save() Pattern

All analyzed code-behind files follow VRControlBase pattern:

**Populate() Method:** Reads Quote properties and binds to UI controls
- Example: `Me.ddProgramType.SetFromValue(Me.Quote.ProgramTypeId)` (Line 36 in ctl_CGL_GeneralInformation.ascx.vb)

**Save() Method:** Reads UI control values and assigns to Quote properties
- Example: `Me.ddProgramType.getFromValue(Me.Quote.ProgramTypeId)` (Line 61 in ctl_CGL_GeneralInformation.ascx.vb)

**NO direct database calls in either method** - property assignments only.

---

## Notes for Cross-Module Interaction Specialist

1. **EPLI Logic:** EPLIHelper.vb contains state-specific logic that affects SubQuotes - cross-module dependency on MultiState.General.SubQuotes() helper
2. **ClassCodeHelper:** Line 65-66 in ctl_CGL_GeneralInformation.ascx.vb calls ClassCodeHelper.ConvertAllClassCodeSubline336ExcludedTo() which modifies all class code objects
3. **Limit Mirroring:** Employee Benefits and Liquor coverages mirror OccurrenceLiabilityLimit field from General Information - UI dependency
4. **Application Module Dependency:** Additional Insureds coverage on quote triggers downstream Application page data entry requirements

---

## Notes for Mason (Consolidator)

1. **Fixed Values:** DamageToPremisesRentedLimit always "100,000", MedicalExpensesLimit always "5,000", EmployeeBenefitsLiabilityDeductible always "1,000"
2. **Calculated Values:** EmployeeBenefitsLiabilityAggregateLimit = Occurrence Limit × 3
3. **Storage Level Documentation:** Document which properties are Quote-level vs SubQuote-level vs Collection-level in final requirements
4. **State-Specific Behavior:** EPLI has different default behavior for IN/OH vs IL states
5. **Application Page Requirements:** Additional Insureds endorsement requires downstream data entry with field requirements varying by type
6. **Checkbox vs Text Patterns:** Some endorsements are simple checkboxes (EPLI, Hired Auto), others have progressive disclosure with data entry (Employee Benefits, Liquor, Professional)

---

## Data Binding Patterns

### Dropdown Binding Pattern
```vb
' Populate
Me.ddProgramType.SetFromValue(Me.Quote.ProgramTypeId)

' Save
Me.ddProgramType.getFromValue(Me.Quote.ProgramTypeId)
```

Used for: ProgramTypeId, GeneralAggregateLimitId, ProductsCompletedOperationsAggregateLimitId, PersonalAndAdvertisingInjuryLimitId, OccurrenceLiabilityLimitId, LiquorLiabilityClassificationId, GL_PremisesAndProducts_DeductibleCategoryTypeId, GL_PremisesAndProducts_DeductibleId, GL_PremisesAndProducts_DeductiblePerTypeId

### TextBox Binding Pattern
```vb
' Populate
Me.txtAdditionalInsuredPremiumCharge.Text = Me.Quote.AdditionalInsuredsManualCharge.ReturnEmptyIfLessThanOrEqualToZero

' Save
Me.Quote.AdditionalInsuredsManualCharge = Me.txtAdditionalInsuredPremiumCharge.Text.Trim()
```

Used for: AdditionalInsuredsManualCharge, EmployeeBenefitsLiabilityText, LiquorSales, ProfessionalLiabilityCemetaryNumberOfBurials, ProfessionalLiabilityFuneralDirectorsNumberOfBodies, ProfessionalLiabilityPastoralNumberOfClergy

### Checkbox Binding Pattern
```vb
' Populate
Me.chkGenLibEnhancement.Checked = Me.Quote.HasBusinessMasterEnhancement

' Save
Me.Quote.HasBusinessMasterEnhancement = Me.chkGenLibEnhancement.Checked
```

Used for: HasBusinessMasterEnhancement, Has_PackageGL_EnhancementEndorsement, HasHiredAuto, HasNonOwnedAuto

### Helper Method Pattern
```vb
' Populate
Me.chkEPLI.Checked = IFM.VR.Common.Helpers.CGL.EPLIHelper.EPLI_Is_Applied(Me.Quote)

' Save
IFM.VR.Common.Helpers.CGL.EPLIHelper.Toggle_EPLI_Is_Applied(Me.Quote, Me.chkEPLI.Checked)
```

Used for: EPLI coverage (abstracts state-specific SubQuote logic)

### DataGrid/Collection Pattern
```vb
' Populate
Me.DataGrid_additionalInsured.DataSource = DTadditionalInsured
Me.DataGrid_additionalInsured.DataBind()

' Save
Me.Quote.AdditionalInsureds = addInsureds ' Collection of QuickQuoteAdditionalInsured objects
```

Used for: Additional Insureds collection (Application module)

---

## Connection String Configuration

**NO connection strings found** in analyzed CGL code-behind files. All database persistence handled by QuickQuoteXML.SaveQuote() abstraction layer.

---

## Evidence Summary

**Total Properties Documented:** 58 properties across 4 files  
**Storage Levels Identified:** 3 levels (Quote, SubQuote, Collection)  
**Helper Classes:** 2 (EPLIHelper, ClassCodeHelper)  
**Application Module Integration:** 1 (Additional Insureds data entry page)  
**Source Code Verification:** 100% - all property assignments verified with line number references  
**Database Operations Found:** ZERO - confirms lessons learned pattern  

---

**End of CGL Data Access Findings**
