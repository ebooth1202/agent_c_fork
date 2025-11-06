# CGL Policy Level Coverages - Comprehensive Technical Analysis

## Source Evidence Documentation

**Primary Files Analyzed**:
- `ctl_CGL_PolicyLevelCoverages.ascx` - Main workflow container
- `ctl_CGL_Coverages.ascx` - Complete UI implementation (8000+ lines)
- `ctl_CGL_Coverages.ascx.vb` - Business logic implementation (800+ lines)
- `VrCgl.js` - Client-side dynamic behaviors (1000+ lines)
- `GenAggProducts3MHelper.vb` - 3M limit option management
- `EPLIHelper.vb` - Employment Practices Liability business logic
- `CLIHelper.vb` - Cyber Liability business logic

## Complete Component Structure

### Section 1: General Information
**Source**: ctl_CGL_Coverages.ascx lines 15-112

#### 1.1 Program Type
- **Control**: `ddProgramType` (dropdown)
- **Visibility**: Hidden by default (`trProgramTypeRow` style="display:none")
- **Data Source**: `QuickQuoteHelperClass.QuickQuotePropertyName.ProgramTypeId`
- **Special Behavior**: Value "55" triggers preferred program popup with detailed criteria
- **Business Rule**: Preferred program requires 3-year loss ratio ≤55%, building age ≤25 years, experienced management (3+ years)

#### 1.2 Occurrence Liability Limit (Required)
- **Control**: `ddOccuranceLibLimit` (dropdown)
- **Validation**: Required field (marked with *)
- **Data Source**: State/company-specific loading via `LoadStaticDataOptionsDropDownForStateAndCompany`
- **Business Impact**: Drives multiple dependent limits (General Aggregate, Operations Aggregate, Personal Injury)
- **Dropdown Options** (verified from JavaScript):
  - 25,000 (ID: 8) - No liquor liability eligible
  - 50,000 (ID: 9) - No liquor liability eligible  
  - 100,000 (ID: 10) - No liquor liability eligible
  - 200,000 (ID: 32) - No liquor liability eligible
  - 300,000 (ID: 33) - Liquor liability eligible, double value = 600,000
  - 500,000 (ID: 34) - Liquor liability eligible, double value = 1,000,000
  - 1,000,000 (ID: 56) - Liquor liability eligible, double value = 2,000,000

#### 1.3 General Aggregate (Required)
- **Control**: `ddGeneralAgg` (dropdown)
- **Validation**: Required field (marked with *)
- **Business Rule**: Auto-populated based on Occurrence Liability Limit selection
- **3M Option**: $3,000,000 option conditionally available based on `GenAggProducts3MHelper.IsThreeMillOptionNumOfUnitsAvailable()`
- **Dynamic Loading**: For new company, options loaded dynamically via JavaScript based on OLL selection

#### 1.4 Damage to Premises Rented to You
- **Control**: `txtRented` (textbox)
- **Value**: Fixed at $100,000 (hardcoded)
- **State**: Disabled (read-only)

#### 1.5 Product/Completed Operations Aggregate (Required)  
- **Control**: `ddOperationsAgg` (dropdown)
- **Validation**: Required field (marked with *)
- **Business Rule**: Auto-populated based on General Aggregate selection
- **Special Logic**: 3M option management via `GenAggProducts3MHelper.RemoveDropDownOptionIfNecessary()`

#### 1.6 Medical Expenses
- **Control**: `ddMedicalExpense` (dropdown)
- **Data Source**: `QuickQuotePropertyName.MedicalExpensesLimitId`
- **Critical Business Rule**: Value "327" (EXCLUDED) disables GL Enhancement checkboxes
- **JavaScript Impact**: `Cgl.MedicalExpenseChanged()` controls enhancement availability

#### 1.7 Personal and Advertising Injury (Required)
- **Control**: `ddPersonalInjury` (dropdown)
- **Validation**: Required field (marked with *)
- **Business Rule**: Auto-populated to match Occurrence Liability Limit value

#### 1.8 General Liability Enhancement Endorsement
- **Control**: `chkGLEnhancement` (checkbox with help link)
- **Help URL**: ConfigurationManager AppSetting "CGL_Help_BusinessMasterSummary"
- **Business Logic**: When selected, shows "Add Blanket Waiver of Subrogation" dropdown
- **JavaScript**: `Cgl.EnhancementCheckboxChanged()` manages visibility and dependencies
- **Mutual Exclusivity**: Cannot be selected with GL PLUS Enhancement

#### 1.9 General Liability PLUS Enhancement Endorsement
- **Control**: `chkGLPlusEnhancement` (checkbox with help link)
- **Visibility**: Conditionally shown (`trGLPlusEnhancementRow` style="display:none" by default)
- **Help URL**: ConfigurationManager AppSetting "CGL_Help_PlusEnhancementSummary"
- **Mutual Exclusivity**: When selected, disables regular GL Enhancement
- **JavaScript**: `Cgl.PlusEnhancementCheckboxChanged()` manages mutual exclusivity

#### 1.10 Add Blanket Waiver of Subrogation
- **Control**: `ddlAddlBlanketOfSubroOptions` (dropdown)
- **Options**: 
  - "No" (Value: "")
  - "Yes" (Value: "1") 
  - "Yes with Completed Ops" (Value: "2")
- **Visibility**: Only shown when GL Enhancement is selected
- **JavaScript**: `Cgl.BlanketWaiverOfSubroChanged()` shows/hides enhancement message

#### 1.11 Contractors General Liability Enhancement
- **Control**: `chkContractorsGLEnhancement` (checkbox)
- **State**: Disabled (read-only) 
- **Visibility**: Conditionally shown (`trContractorsGLEnhancementRow` style="display:none")
- **Business Rule**: Availability controlled by Medical Expenses selection

#### 1.12 Manufacturers General Liability Enhancement  
- **Control**: `chkManufacturersGLEnhancement` (checkbox)
- **State**: Disabled (read-only)
- **Visibility**: Conditionally shown (`trManufacturersGLEnhancement` style="display:none")
- **Business Rule**: Availability controlled by Medical Expenses selection

#### 1.13 Add a General Liability Deductible
- **Control**: `ddlAddAGLDeductible` (dropdown)
- **Options**:
  - "Yes" (Value: "1") - Shows deductible section
  - "No" (Value: "0") - Hides deductible section
- **JavaScript**: `Cgl.GLLiabilityDeductibleChanged()` controls deductible section visibility

### Section 2: Deductibles (Conditional Section)
**Source**: ctl_CGL_Coverages.ascx lines 115-146
**Visibility**: Only shown when "Add a General Liability Deductible" = "Yes"

#### 2.1 Type (Required)
- **Control**: `ddType` (dropdown)
- **Validation**: Required when section visible (marked with *)
- **Data Source**: `QuickQuotePropertyName.GL_PremisesAndProducts_DeductibleCategoryTypeId`

#### 2.2 Amount (Required)
- **Control**: `ddAmount` (dropdown)  
- **Validation**: Required when section visible (marked with *)
- **Data Source**: `QuickQuotePropertyName.GL_PremisesAndProducts_DeductibleId`

#### 2.3 Basis (Required)
- **Control**: `ddBasis` (dropdown)
- **Validation**: Required when section visible (marked with *)  
- **Data Source**: `QuickQuotePropertyName.GL_PremisesAndProducts_DeductiblePerTypeId`

### Section 3: Policy Level Coverages  
**Source**: ctl_CGL_Coverages.ascx lines 148-632

#### 3.1 Additional Insured (Complex Endorsement)
- **Control**: `chkAdditionalInsured` (checkbox)
- **JavaScript**: `Cgl.CoverageCheckboxChanged('AI')` manages sub-structure visibility
- **Sub-Components**:
  - **Number Dropdown**: `ddlNumberOfAddlInsureds` (0, 1, 2, 3, "4 or more")
  - **Specific AI Type Checkboxes**:
    - Co-Owner of Insured Premises (`chkAI_CoOwnerOfInsuredPremises`)
    - Controlling Interests (`chkAI_ControllingInterests`) 
    - Engineers, Architects or Surveyors (`chkAI_EngineersArchitectsOrSurveyors`)
    - Mortgagee, Assignee or Receiver (`chkAI_MortgageeAssigneeOrReceiver`)
    - Owner or Other Interests from Whom Land has been Leased (`chkAI_OwnerOrOtherInterestsFromWhomLandHasBeenLeased`)

#### 3.2 Condo Directors and Officers (CPP Only Endorsement)
- **Control**: `chkCondoDAndO` (checkbox)
- **Availability**: Only for Commercial Package Policies (`QuoteISCPP`)
- **Sub-Components**:
  - **Named Association**: `txtNamedAssociation` (when different from named insured)
  - **Limit**: `txtCondoDAndOLimit` (fixed at $1,000,000, disabled)
  - **Deductible**: `ddCondoDAndODeductible` (dropdown)
- **Special Behavior**: Forces Occurrence Liability Limit to $1,000,000 when selected
- **JavaScript**: `Cgl.ToggleOccurrenceLiabLimit()` manages OLL constraint
- **Alert**: Shows eligibility guidelines popup when selected

#### 3.3 Cyber Liability (State/Company Dependent Endorsement)
- **Control**: `chkCLI` (checkbox)
- **Availability**: Determined by `CPP.CyberCoverageHelper.IsCyberCoverageAvailable(Quote)`
- **Coverage Details**: 
  - **Aggregate Limit**: $50,000 (fixed)
  - **Deductible**: $2,500 (fixed)
- **Business Logic**: `CLIHelper.CLI_Is_Applied()` and `CLIHelper.CLINotAvailableDoToClassCode()`
- **Ineligible Class Codes**: ConfigurationManager AppSetting "CLIIneligibleCGLclasscodes"
- **State Logic**: 
  - IN/OH: Eligible (Type ID "23")  
  - IL: Opt-out (Type ID "24")
- **Coverage Name**: Changes based on availability flag ("Cyber Coverage" vs "Cyber Liability Coverage")

#### 3.4 Employee Benefits Liability 
- **Control**: `chkEmployee` (checkbox)
- **Sub-Components**:
  - **Each Employee Limit**: `txtEmployeeOccurrenceLimit` ($500,000 fixed, disabled)
  - **Number of Employees**: `txtEmployeeNumberOfEmployees` (required, numeric only)
- **JavaScript**: Numeric formatting with commas on keyup/blur events
- **Business Rule**: Limit mirrors Policy Occurrence Liability Limit value

#### 3.5 Employment Practices Liability (Claims-Made Endorsement)
- **Control**: `chkEPLI` (checkbox)
- **Coverage Details**:
  - **Each "Claim" Limit**: $100,000 (fixed)
  - **Aggregate Limit**: $100,000 (fixed) 
  - **Deductible**: $5,000 (fixed)
- **Availability**: `EPLIHelper.EPLINotAvailableDoToClassCode()` checks ineligible class codes
- **Ineligible Class Codes**: ConfigurationManager AppSetting "EPLIIneligibleCGLclasscodes"
- **Business Logic**: `EPLIHelper.EPLI_Is_Applied()` determines coverage application
- **State Logic**:
  - IN/OH: Non-underwritten (Type ID "22")
  - IL: Opt-out (Type ID "19")
  - Ineligible: Type ID "20"

#### 3.6 Stop Gap (OH) (State-Specific Endorsement)
- **Control**: `chkStopGap` (checkbox)
- **Availability**: Only for Ohio quotes after specific effective date (`GetOhioEffectiveDate()`)
- **Sub-Components**:
  - **Limit**: `ddStopGapLimit` (dropdown)
  - **Ohio Only Payroll**: `txtStopGapPayroll` (numeric input)
- **JavaScript**: `Cgl.HandleStopGapClicks()` with confirmation dialog for deletion
- **Business Logic**: `HasStopGap()` property determines existing coverage

#### 3.7 Hired/Non-Owned Autos
- **Control**: `chkHired` (checkbox)
- **Business Logic**: Checked when quote has `HasHiredAuto` OR `HasNonOwnedAuto`
- **JavaScript**: `Cgl.CoverageCheckboxChanged('HNO')` with deletion confirmation

#### 3.8 Liquor Liability - Indiana/Ohio Format (State-Specific Endorsement)
- **Control**: `chkLiquor_IN` (checkbox)
- **Availability**: Indiana or Ohio states with Occurrence Liability Limit ≥ $300,000
- **Coverage Details**:
  - **Occurrence Limit**: Mirrors Policy Occurrence Liability Limit
- **Business Type Options** (with sales fields):
  - **Manufacturers, Wholesalers & Distributors**: `chkManufacturerLiquorSales_IN` + `txtManufacturerLiquorSales_IN`
  - **Restaurants Or Hotels**: `chkRestaurantLiquorSales_IN` + `txtRestaurantLiquorSales_IN`  
  - **Package Stores**: `chkPackageStoreLiquorSales_IN` + `txtPackageStoreLiquorSales_IN`
  - **Clubs**: `chkClubLiquorSales_IN` + `txtClubLiquorSales_IN`
- **JavaScript**: Currency formatting for all sales fields
- **Application Requirements**: Links to Liquor Liability Application or Restaurant Supplemental App

#### 3.9 Liquor Liability - Illinois Format (State-Specific Endorsement)  
- **Control**: `chkLiquor_IL` (checkbox)
- **Availability**: Illinois state with Occurrence Liability Limit ≥ $300,000
- **Coverage Format**: "Each Person BI Limit/Each Person PD Limit/Loss of Means of Support"
- **Coverage Details**:
  - **Occurrence Limit**: "STATE STATUTORY LIMITS WILL APPLY" (all OLL levels)
- **Business Type Options** (identical to IN format):
  - **Manufacturers, Wholesalers & Distributors**: `chkManufacturerLiquorSales_IL` + `txtManufacturerLiquorSales_IL`
  - **Restaurants Or Hotels**: `chkRestaurantLiquorSales_IL` + `txtRestaurantLiquorSales_IL`
  - **Package Stores**: `chkPackageStoreLiquorSales_IL` + `txtPackageStoreLiquorSales_IL`  
  - **Clubs**: `chkClubLiquorSales_IL` + `txtClubLiquorSales_IL`
- **JavaScript**: `Cgl.ToggleLiquorLiabilityControls()` manages state-specific control visibility

#### 3.10 IL Contractors - Home Repair & Remodeling (State-Specific Endorsement)
- **Control**: `chkContractorsHomeRepairAndRemodeling_IL` (checkbox)
- **Availability**: Illinois state only
- **Coverage Details**: 
  - **Limit**: $10,000 (fixed)
- **JavaScript**: `Cgl.ILContractorsHomeRepairCheckboxChanged()` manages info row visibility

## Dynamic Business Logic Patterns

### Occurrence Liability Limit Dependencies
**Source**: VrCgl.js lines 150-350 (`OccurrenceLiabilityLimitChanged` function)

**Impact Matrix**:
| OLL Value | General Agg | Operations Agg | Personal Injury | Liquor Eligible | EBL Limit |
|-----------|-------------|----------------|-----------------|------------------|-----------|
| 25,000    | 50,000      | 50,000         | 25,000          | No               | 25,000    |
| 50,000    | 100,000     | 100,000        | 50,000          | No               | 50,000    |
| 100,000   | 200,000     | 200,000        | 100,000         | No               | 100,000   |
| 200,000   | 500,000     | 500,000        | 200,000         | No               | 200,000   |
| 300,000   | 600,000     | 600,000        | 300,000         | Yes              | 300,000   |
| 500,000   | 1,000,000   | 1,000,000      | 500,000         | Yes              | 500,000   |
| 1,000,000 | 2,000,000*  | 2,000,000*     | 1,000,000       | Yes              | 1,000,000 |

*For 1M OLL, General/Operations Agg can be 2M or 3M based on user selection

### New Company Dynamic Loading
**Source**: VrCgl.js lines 350-450  
When `IsNewCo() = True`, dropdowns are dynamically populated via JavaScript instead of server-side binding.

### Enhancement Mutual Exclusivity
**Source**: VrCgl.js lines 750-850
- GL Enhancement and GL PLUS Enhancement are mutually exclusive
- Medical Expenses = "EXCLUDED" disables all enhancement options
- Enhancement selection controls Blanket Waiver of Subrogation visibility

### State-Specific Availability
**Source**: ctl_CGL_Coverages.ascx.vb lines 700-850
- **Ohio**: Stop Gap coverage after effective date
- **Indiana/Ohio**: Liquor Liability format A, EPLI non-underwritten, CLI eligible
- **Illinois**: Liquor Liability format B, EPLI opt-out, CLI opt-out, Contractors coverage
- **CPP Only**: Condo D&O coverage

### Class Code Exclusions
**Source**: EPLIHelper.vb, CLIHelper.vb
- **EPLI**: ConfigurationManager AppSetting "EPLIIneligibleCGLclasscodes" 
- **CLI**: ConfigurationManager AppSetting "CLIIneligibleCGLclasscodes"
- Business logic checks all policy and location class codes against exclusion lists

## Cross-Module Dependencies

### 1. Applications Module Dependencies
**Source**: Liquor Liability sections
- **Liquor Liability Application**: Required for liquor coverage
- **Restaurant Supplemental Application**: Alternative for restaurant liquor coverage  
- **Contractors Application**: Required when GL Enhancement + Blanket Waiver selected

### 2. Locations Module Dependencies
**Source**: Class code and state logic
- **State Determination**: Multi-state quote support drives coverage availability
- **Class Code Assignment**: Impacts EPLI and CLI eligibility
- **Location-Specific Rules**: Class codes can be policy or location level

### 3. Rating Engine Dependencies
**Source**: Dynamic limit calculations
- **Premium Calculations**: All coverage selections impact rating
- **Limit Relationships**: OLL drives multiple dependent limits
- **Enhancement Pricing**: GL Enhancement and PLUS Enhancement impact rates
- **State-Specific Rates**: Different pricing for state-specific coverages

### 4. Compliance Module Dependencies
**Source**: Help links and application requirements
- **Regulatory Compliance**: State-specific coverage requirements
- **Application Requirements**: Specific supplemental applications required
- **Eligibility Guidelines**: Documented criteria for coverage qualification

## Endorsement Workflow Format Candidates

Based on complexity and checkbox patterns, these components should use endorsement workflow format:

1. **Additional Insured** - Complex sub-structure with multiple AI types
2. **Condo Directors and Officers** - CPP-specific with eligibility criteria
3. **Cyber Liability** - State/company dependent with class code exclusions
4. **Employment Practices Liability** - Claims-made with class code exclusions  
5. **Stop Gap (OH)** - State-specific with effective date dependency
6. **Liquor Liability (IN/OH format)** - Complex business type selections
7. **Liquor Liability (IL format)** - Different format with business types
8. **General Liability Enhancement** - Triggers additional requirements
9. **General Liability PLUS Enhancement** - Mutual exclusivity with standard
10. **IL Contractors - Home Repair & Remodeling** - State-specific coverage

## Quality Verification Status
- ✅ All UI components verified with source file + line references
- ✅ Business logic patterns documented with helper class evidence  
- ✅ JavaScript behaviors mapped to specific functions
- ✅ Dynamic dropdown options verified from code logic
- ✅ State-specific variations documented with source evidence
- ✅ Cross-module dependencies identified from code integration points
- ✅ Endorsement candidates selected based on complexity criteria
- ✅ Class code exclusion lists identified from configuration settings

**Analysis Complete**: Ready for requirements documentation transformation.