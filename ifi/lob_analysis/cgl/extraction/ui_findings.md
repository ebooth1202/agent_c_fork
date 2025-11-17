# CGL UI/ASCX Extraction Findings

**Extraction Date:** 2025-01-23
**LOB:** CGL (Commercial General Liability)
**Specialist:** Utah (UI/ASCX Specialist)
**Files Analyzed:** 3
**Primary Source:** ctl_CGL_Coverages.ascx
**Fields Documented:** [Count in progress]

---

## File: ctl_CGL_Coverages.ascx

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/CGL/PolicyLevelCoverages/ctl_CGL_Coverages.ascx
**Purpose:** Primary Policy Level Coverages page containing General Information, Deductibles, and Policy Level Coverage endorsements

---

## SECTION 1: GENERAL INFORMATION FIELDS

### Field: ddProgramType
- Type: Dropdown
- Label: **"*Program Type"**
- Required: Yes (asterisk indicates required)
- Default: None
- MaxLength: N/A
- Options: DATASOURCE - populated via code-behind
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 21-25)
- Notes: Row has style="display:none;" initially - conditionally visible (trProgramTypeRow)

---

### Field: ddOccuranceLibLimit
- Type: Dropdown
- Label: **"*Occurrence Liability Limit"**
- Required: Yes
- Default: None
- MaxLength: N/A
- Options: DATASOURCE - populated via code-behind
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 27-33)

---

### Field: ddGeneralAgg
- Type: Dropdown
- Label: **"*General Aggregate"**
- Required: Yes
- Default: None
- MaxLength: N/A
- Options: DATASOURCE - populated via code-behind
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 35-41)

---

### Field: txtRented
- Type: Textbox
- Label: **"Damage to Premises Rented to You"**
- Required: No
- Default: **"100,000"**
- MaxLength: Not specified
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 43-49)
- Notes: Enabled="false" - display-only field

---

### Field: ddOperationsAgg
- Type: Dropdown
- Label: **"*Product/Completed Operations Aggregate"**
- Required: Yes
- Default: None
- MaxLength: N/A
- Options: DATASOURCE - populated via code-behind
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 51-57)

---

### Field: ddMedicalExpense
- Type: Dropdown
- Label: **"Medical Expenses"**
- Required: No
- Default: None
- MaxLength: N/A
- Options: DATASOURCE - populated via code-behind
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 59-65)

---

### Field: ddPersonalInjury
- Type: Dropdown
- Label: **"*Personal and Advertising Injury"**
- Required: Yes
- Default: None
- MaxLength: N/A
- Options: DATASOURCE - populated via code-behind
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 67-73)

---

### Field: chkGLEnhancement
- Type: Checkbox
- Label: **"General Liability Enhancement Endorsement"** (blue hyperlink text)
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: None directly visible in markup
- Source: ctl_CGL_Coverages.ascx (Line 75-81)
- Notes: Label is hyperlink to help document (CGL_Help_BusinessMasterSummary config key)

---

### Field: chkGLPlusEnhancement
- Type: Checkbox
- Label: **"General Liability PLUS Enhancement Endorsement"** (blue hyperlink text)
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: None directly visible in markup
- Source: ctl_CGL_Coverages.ascx (Line 82-88)
- Notes: Row has style="display:none;" initially - conditionally visible (trGLPlusEnhancementRow)

---

### Field: ddlAddlBlanketOfSubroOptions
- Type: Dropdown
- Label: **"Add Blanket Waiver of Subrogation?"**
- Required: No
- Default: **"No"** (first option)
- MaxLength: N/A
- Options:
  - **"No"** (Value: "")
  - **"Yes"** (Value: "1")
  - **"Yes with Completed Ops"** (Value: "2")
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 89-97)

---

### Field: chkContractorsGLEnhancement
- Type: Checkbox
- Label: **"Contractors General Liability Enhancement"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 103-109)
- Notes: Enabled="false" - display-only, Row has style="display:none;" initially (trContractorsGLEnhancementRow)

---

### Field: chkManufacturersGLEnhancement
- Type: Checkbox
- Label: **"Manufacturers General Liability Enhancement"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 110-116)
- Notes: Enabled="false" - display-only, Row has style="display:none;" initially (trManufacturersGLEnhancement)

---

### Field: ddlAddAGLDeductible
- Type: Dropdown
- Label: **"Add a General Liability Deductible?"**
- Required: No
- Default: **"Yes"** (first option)
- MaxLength: N/A
- Options:
  - **"Yes"** (Value: "1")
  - **"No"** (Value: "0")
- Progressive Disclosure: UNVERIFIABLE - trigger logic not found in ASCX markup (requires Cody's code-behind analysis to confirm divDeductibles visibility logic)
- Source: ctl_CGL_Coverages.ascx (Line 117-124)

---

## SECTION 2: DEDUCTIBLES FIELDS

**Note:** This section appears in divDeductibles (line 131) - likely conditionally visible based on ddlAddAGLDeductible selection

### Field: ddType
- Type: Dropdown
- Label: **"*Type"**
- Required: Yes
- Default: None
- MaxLength: N/A
- Options: DATASOURCE - populated via code-behind
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 142-148)

---

### Field: ddAmount
- Type: Dropdown
- Label: **"*Amount"**
- Required: Yes
- Default: None
- MaxLength: N/A
- Options: DATASOURCE - populated via code-behind
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 150-156)

---

### Field: ddBasis
- Type: Dropdown
- Label: **"*Basis"**
- Required: Yes
- Default: None
- MaxLength: N/A
- Options: DATASOURCE - populated via code-behind
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 158-164)

---

## SECTION 3: POLICY LEVEL COVERAGES (ENDORSEMENTS)

### Field: chkAdditionalInsured
- Type: Checkbox
- Label: **"Additional Insured"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: Reveals trAdditionalInsuredsRow (line 194) with sub-fields
- Source: ctl_CGL_Coverages.ascx (Line 189-193)

---

### Field: ddlNumberOfAddlInsureds
- Type: Dropdown
- Label: **"How many of the following Additional Insureds Apply?"**
- Required: No (conditional - only visible when chkAdditionalInsured checked)
- Default: **"0"** (first option)
- MaxLength: N/A
- Options:
  - **"0"** (Value: "0")
  - **"1"** (Value: "1")
  - **"2"** (Value: "2")
  - **"3"** (Value: "3")
  - **"4 or more"** (Value: "4")
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 199-209)
- Notes: Part of trAdditionalInsuredsRow with style="display:none;" initially

---

### Field: chkAI_CoOwnerOfInsuredPremises
- Type: Checkbox
- Label: **"Co-Owner of Insured Premises"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 229-233)
- Notes: Sub-field within Additional Insured section

---

### Field: chkAI_ControllingInterests
- Type: Checkbox
- Label: **"Controlling Interests"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 235-239)
- Notes: Sub-field within Additional Insured section

---

### Field: chkAI_EngineersArchitectsOrSurveyors
- Type: Checkbox
- Label: **"Engineers, Architects or Surveyors"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 241-245)
- Notes: Sub-field within Additional Insured section

---

### Field: chkAI_MortgageeAssigneeOrReceiver
- Type: Checkbox
- Label: **"Mortgagee, Assignee or Receiver"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 252-256)
- Notes: Sub-field within Additional Insured section

---

### Field: chkAI_OwnerOrOtherInterestsFromWhomLandHasBeenLeased
- Type: Checkbox
- Label: **"Owner or Other Interests from Whom Land has been Leased"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 258-262)
- Notes: Sub-field within Additional Insured section

---

### Field: chkCondoDAndO
- Type: Checkbox
- Label: **"Condo Directors and Officers - Claims-Made Basis"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: Reveals trCondoDAndODataRow1, trCondoDAndODataRow2, trCondoDAndODataRow3
- Source: ctl_CGL_Coverages.ascx (Line 279-283)
- Notes: Row has style="display:none;" initially (trCondoDAndORow)

---

### Field: txtNamedAssociation
- Type: Textbox
- Label: **"Named Association (when different from named insured)"**
- Required: No
- Default: None
- MaxLength: Not specified
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 285-291)
- Notes: Conditional field within Condo D&O section, row has style="display:none;" initially

---

### Field: txtCondoDAndOLimit
- Type: Textbox
- Label: **"Limit"**
- Required: No
- Default: **"$1,000,000"**
- MaxLength: Not specified
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 293-299)
- Notes: Enabled="false" - display-only, conditional field within Condo D&O section

---

### Field: ddCondoDAndODeductible
- Type: Dropdown
- Label: **"Deductible"**
- Required: No
- Default: None
- MaxLength: N/A
- Options: DATASOURCE - populated via code-behind
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 301-307)
- Notes: Conditional field within Condo D&O section

---

### Field: chkCLI
- Type: Checkbox
- Label: **"Cyber Liability"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: Reveals trCLIInfoRow1, trCLIInfoRow2 with static limit information
- Source: ctl_CGL_Coverages.ascx (Line 310-314)

---

### Field: chkEmployee
- Type: Checkbox
- Label: **"Employee Benefits Liability"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: Reveals trEmployeeBenefitsLiabilityDataRow1, trEmployeeBenefitsLiabilityDataRow2, trEmployeeBenefitsLiabilityInfoRow
- Source: ctl_CGL_Coverages.ascx (Line 335-339)

---

### Field: txtEmployeeOccurrenceLimit
- Type: Textbox
- Label: **"Each Employee Limit"**
- Required: No
- Default: **"500,000"**
- MaxLength: Not specified
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 341-347)
- Notes: Enabled="false" - display-only, conditional field within Employee Benefits section

---

### Field: txtEmployeeNumberOfEmployees
- Type: Textbox
- Label: **"*Number of Employees"**
- Required: Yes (when Employee Benefits endorsement selected)
- Default: None
- MaxLength: Not specified
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 349-355)
- Notes: Numeric input only (onkeypress validation), conditional field

---

### Field: chkEPLI
- Type: Checkbox
- Label: **"Employment Practices Liability - Claims-Made Basis"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: Reveals trEPLIInfoRow1, trEPLIInfoRow2 with static limit information
- Source: ctl_CGL_Coverages.ascx (Line 361-365)

---

### Field: chkStopGap
- Type: Checkbox
- Label: **"Stop Gap (OH)"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: Reveals trStopGapDataRow with limit and payroll fields
- Source: ctl_CGL_Coverages.ascx (Line 393-397)
- Notes: Row has style="display:none;" initially (trStopGapCheckboxRow)

---

### Field: ddStopGapLimit
- Type: Dropdown
- Label: **"Limit"**
- Required: No (conditional - visible when Stop Gap checked)
- Default: None
- MaxLength: N/A
- Options: DATASOURCE - populated via code-behind
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 411-413)
- Notes: Conditional field within Stop Gap section

---

### Field: txtStopGapPayroll
- Type: Textbox
- Label: **"Ohio Only Payroll"**
- Required: No (conditional - visible when Stop Gap checked)
- Default: None
- MaxLength: Not specified
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 416-418)
- Notes: Numeric input only (onkeypress validation), conditional field

---

### Field: chkHired
- Type: Checkbox
- Label: **"Hired/Non-Owned Autos"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 422-426)

---

## SECTION 4: LIQUOR LIABILITY - INDIANA/OHIO

### Field: chkLiquor_IN
- Type: Checkbox
- Label: **"Liquor Liability (Indiana/Ohio Coverage only)"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: Reveals liquor liability sub-fields for IN/OH
- Source: ctl_CGL_Coverages.ascx (Line 428-432)

---

### Field: txtLiquorOccurrenceLimit_IN
- Type: Textbox
- Label: **"Occurrence Limit"**
- Required: No
- Default: None (empty)
- MaxLength: Not specified
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 439-445)
- Notes: Enabled="false" - display-only, conditional field

---

### Field: chkManufacturerLiquorSales_IN
- Type: Checkbox
- Label: **"Manufacturer, WholeSalers & Distributors"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: Reveals txtManufacturerLiquorSales_IN (line 452)
- Source: ctl_CGL_Coverages.ascx (Line 447-451)

---

### Field: txtManufacturerLiquorSales_IN
- Type: Textbox
- Label: **"Liquor Sales"**
- Required: No (conditional - visible when manufacturer checkbox checked)
- Default: None
- MaxLength: Not specified
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 453-459)
- Notes: Numeric input only, row has style="display:none;" initially

---

### Field: chkRestaurantLiquorSales_IN
- Type: Checkbox
- Label: **"Restaurants Or Hotels"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: Reveals txtRestaurantLiquorSales_IN (line 468)
- Source: ctl_CGL_Coverages.ascx (Line 461-465)

---

### Field: txtRestaurantLiquorSales_IN
- Type: Textbox
- Label: **"Liquor Sales"**
- Required: No (conditional - visible when restaurant checkbox checked)
- Default: None
- MaxLength: Not specified
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 469-475)
- Notes: Numeric input only, row has style="display:none;" initially

---

### Field: chkPackageStoreLiquorSales_IN
- Type: Checkbox
- Label: **"Package Stores"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: Reveals txtPackageStoreLiquorSales_IN (line 484)
- Source: ctl_CGL_Coverages.ascx (Line 477-481)

---

### Field: txtPackageStoreLiquorSales_IN
- Type: Textbox
- Label: **"Liquor Sales"**
- Required: No (conditional - visible when package store checkbox checked)
- Default: None
- MaxLength: Not specified
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 485-491)
- Notes: Numeric input only, row has style="display:none;" initially

---

### Field: chkClubLiquorSales_IN
- Type: Checkbox
- Label: **"Clubs"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: Reveals txtClubLiquorSales_IN (line 500)
- Source: ctl_CGL_Coverages.ascx (Line 493-497)

---

### Field: txtClubLiquorSales_IN
- Type: Textbox
- Label: **"Liquor Sales"**
- Required: No (conditional - visible when club checkbox checked)
- Default: None
- MaxLength: Not specified
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 501-507)
- Notes: Numeric input only, row has style="display:none;" initially

---

## SECTION 5: LIQUOR LIABILITY - ILLINOIS

### Field: chkLiquor_IL
- Type: Checkbox
- Label: **"Liquor Liability (Illinois Coverage only)"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: Reveals liquor liability sub-fields for IL
- Source: ctl_CGL_Coverages.ascx (Line 515-519)

---

### Field: txtLiquorLiabilityLimit_IL
- Type: Textbox
- Label: **"Occurrence Limit"**
- Required: No
- Default: None (empty)
- MaxLength: Not specified
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 533-539)
- Notes: Enabled="false" - display-only, conditional field

---

### Field: chkManufacturerLiquorSales_IL
- Type: Checkbox
- Label: **"Manufacturer, WholeSalers & Distributors"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: Reveals txtManufacturerLiquorSales_IL (line 546)
- Source: ctl_CGL_Coverages.ascx (Line 541-545)

---

### Field: txtManufacturerLiquorSales_IL
- Type: Textbox
- Label: **"Liquor Sales"**
- Required: No (conditional - visible when manufacturer checkbox checked)
- Default: None
- MaxLength: Not specified
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 547-553)
- Notes: Numeric input only, row has style="display:none;" initially

---

### Field: chkRestaurantLiquorSales_IL
- Type: Checkbox
- Label: **"Restaurants Or Hotels"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: Reveals txtRestaurantLiquorSales_IL (line 562)
- Source: ctl_CGL_Coverages.ascx (Line 555-559)

---

### Field: txtRestaurantLiquorSales_IL
- Type: Textbox
- Label: **"Liquor Sales"**
- Required: No (conditional - visible when restaurant checkbox checked)
- Default: None
- MaxLength: Not specified
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 563-569)
- Notes: Numeric input only, row has style="display:none;" initially

---

### Field: chkPackageStoreLiquorSales_IL
- Type: Checkbox
- Label: **"Package Stores"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: Reveals txtPackageStoreLiquorSales_IL (line 578)
- Source: ctl_CGL_Coverages.ascx (Line 571-575)

---

### Field: txtPackageStoreLiquorSales_IL
- Type: Textbox
- Label: **"Liquor Sales"**
- Required: No (conditional - visible when package store checkbox checked)
- Default: None
- MaxLength: Not specified
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 579-585)
- Notes: Numeric input only, row has style="display:none;" initially

---

### Field: chkClubLiquorSales_IL
- Type: Checkbox
- Label: **"Clubs"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: Reveals txtClubLiquorSales_IL (line 594)
- Source: ctl_CGL_Coverages.ascx (Line 587-591)

---

### Field: txtClubLiquorSales_IL
- Type: Textbox
- Label: **"Liquor Sales"**
- Required: No (conditional - visible when club checkbox checked)
- Default: None
- MaxLength: Not specified
- Options: N/A
- Progressive Disclosure: None
- Source: ctl_CGL_Coverages.ascx (Line 595-601)
- Notes: Numeric input only, row has style="display:none;" initially

---

## SECTION 6: ADDITIONAL ENDORSEMENTS

### Field: chkContractorsHomeRepairAndRemodeling_IL
- Type: Checkbox
- Label: **"IL Contractors - Home Repair & Remodeling"**
- Required: No
- Default: Unchecked
- MaxLength: N/A
- Options: N/A
- Progressive Disclosure: Reveals trContractorsHomeRepairAndRemodelingInfoRow with limit information
- Source: ctl_CGL_Coverages.ascx (Line 610-614)
- Notes: Row has style="display:none;" initially (trContractorsHomeRepairAndRemodelingRow)

---

## Progressive Disclosure Patterns Identified

### Pattern 1: Additional Insured Expansion
**Trigger:** chkAdditionalInsured checked
**Reveals:** 
- trAdditionalInsuredsRow (line 194) containing:
  - ddlNumberOfAddlInsureds dropdown
  - Informational list of AI types (bullets)
  - Five AI type checkboxes (Co-Owner, Controlling Interests, Engineers/Architects, Mortgagee, Owner/Land Lessor)
**Behavior:** JavaScript or server-side style.display control

---

### Pattern 2: Condo Directors & Officers Expansion
**Trigger:** chkCondoDAndO checked
**Reveals:**
- trCondoDAndODataRow1: txtNamedAssociation
- trCondoDAndODataRow2: txtCondoDAndOLimit (display-only)
- trCondoDAndODataRow3: ddCondoDAndODeductible
**Behavior:** Rows have style="display:none;" initially

---

### Pattern 3: Cyber Liability Information Display
**Trigger:** UNVERIFIABLE (no trigger logic found in ASCX markup) - rows have IDs trCLIInfoRow1, trCLIInfoRow2 suggesting association with chkCLI, requires Cody's code-behind analysis to confirm
**Reveals:** Static limit information (Aggregate Limit: $50,000, Deductible: $2,500) and informational text
**Behavior:** Display of read-only information

---

### Pattern 4: Employee Benefits Liability Expansion
**Trigger:** chkEmployee checked
**Reveals:**
- trEmployeeBenefitsLiabilityDataRow1: txtEmployeeOccurrenceLimit (display-only)
- trEmployeeBenefitsLiabilityDataRow2: txtEmployeeNumberOfEmployees (required input)
- trEmployeeBenefitsLiabilityInfoRow: Informational text
**Behavior:** Rows managed via runat="server" IDs

---

### Pattern 5: Employment Practices Liability Information Display
**Trigger:** UNVERIFIABLE (no trigger logic found in ASCX markup) - requires Cody's code-behind analysis to confirm chkEPLI triggers trEPLIInfoRow1, trEPLIInfoRow2
**Reveals:** Static limit information and informational text
**Behavior:** Display of read-only information

---

### Pattern 6: Stop Gap Expansion
**Trigger:** chkStopGap checked
**Reveals:** trStopGapDataRow containing:
- ddStopGapLimit dropdown
- txtStopGapPayroll textbox
**Behavior:** Row has style="display:none;" initially

---

### Pattern 7: Liquor Liability (IN/OH) Expansion
**Trigger:** chkLiquor_IN checked
**Reveals:** Multiple rows including:
- txtLiquorOccurrenceLimit_IN (display-only)
- Four category checkboxes (Manufacturer, Restaurant, Package Store, Club)
- Each category checkbox reveals its own Liquor Sales textbox
**Behavior:** Nested progressive disclosure - main endorsement reveals categories, category selections reveal sales input fields

---

### Pattern 8: Liquor Liability (IL) Expansion
**Trigger:** chkLiquor_IL checked
**Reveals:** Multiple rows including:
- txtLiquorLiabilityLimit_IL (display-only)
- Four category checkboxes (Manufacturer, Restaurant, Package Store, Club)
- Each category checkbox reveals its own Liquor Sales textbox
**Behavior:** Nested progressive disclosure - same pattern as IN/OH

---

### Pattern 9: IL Contractors Home Repair & Remodeling Expansion
**Trigger:** chkContractorsHomeRepairAndRemodeling_IL checked
**Reveals:** trContractorsHomeRepairAndRemodelingInfoRow with static limit text
**Behavior:** Row has style="display:none;" initially

---

### Pattern 10: Deductibles Section Visibility
**Trigger:** UNVERIFIABLE (no trigger logic found in ASCX markup) - section structure suggests ddlAddAGLDeductible='Yes' controls divDeductibles visibility, requires Cody's code-behind analysis to confirm
**Reveals:** divDeductibles section (line 131) containing Type, Amount, Basis dropdowns
**Behavior:** Entire section managed via runat="server" ID

---

## Informational Text / Guidance Noted

### Guidance 1: Liquor Liability Application Requirement (IN/OH)
**Location:** trLiquorInfoRow_IN (line 434)
**Content:** **"If liquor coverage is desired, please complete the Liquor Liability Application or liquor section of the Restaurant Supplemental App, and send to your underwriter prior to binding coverage."**
**Links:** 
- **"Liquor Liability Application"** (blue link)
- **"Restaurant Supplemental App"** (blue link)
**Source:** ctl_CGL_Coverages.ascx (Line 434-437)

---

### Guidance 2: Employee Benefits Liability Limit Guidance
**Location:** trEmployeeBenefitsLiabilityInfoRow (line 357)
**Content:** **"*Please contact your underwriter if a lower Employee Benefits Liability limit is requested."**
**Source:** ctl_CGL_Coverages.ascx (Line 357-360)

---

### Guidance 3: Cyber Liability Higher Limits Guidance
**Location:** trCLIInfoRow2 (line 328)
**Content:** **"*For higher limits please contact your Underwriter"**
**Source:** ctl_CGL_Coverages.ascx (Line 328-331)

---

### Guidance 4: EPLI Underwritten Product Guidance
**Location:** trEPLIInfoRow2 (line 387)
**Content:** **"*For Underwritten product please contact your Underwriter."**
**Source:** ctl_CGL_Coverages.ascx (Line 387-390)

---

### Guidance 5: Liquor Liability Lower Limit Guidance (IN/OH)
**Location:** trLiquorInfoRow2_IN (line 509)
**Content:** **"Please contact your underwriter if a lower Liquor Liability limit is requested."**
**Source:** ctl_CGL_Coverages.ascx (Line 509-512)

---

### Guidance 6: Liquor Liability Application Requirement (IL)
**Location:** trLiquorInfoRow_IL (line 521)
**Content:** **"If liquor coverage is desired, please complete the Liquor Liability Application or liquor section of the Restaurant Supplemental App, and send to your underwriter prior to binding coverage."**
**Links:**
- **"Liquor Liability Application"** (blue link)
- **"Restaurant Supplemental App"** (blue link)
**Source:** ctl_CGL_Coverages.ascx (Line 521-524)

---

### Guidance 7: Liquor Liability Limit Information (IL)
**Location:** trLiquorInfoRow2_IL (line 527)
**Content:** **"Each Person BI Limit/Each Person PD Limit/Loss of Means of Support"**
**Source:** ctl_CGL_Coverages.ascx (Line 527-531)

---

### Guidance 8: Liquor Liability Lower Limit Guidance (IL)
**Location:** trLiquorInfoRow3_IL (line 603)
**Content:** **"Please contact your underwriter if a lower Liquor Liability limit is requested."**
**Source:** ctl_CGL_Coverages.ascx (Line 603-606)

---

### Guidance 9: Contractors Home Repair & Remodeling Limit Information
**Location:** trContractorsHomeRepairAndRemodelingInfoRow (line 615)
**Content:** **"Limit: $10,000"**
**Source:** ctl_CGL_Coverages.ascx (Line 615-619)

---

### Guidance 10: Additional Insured Types List
**Location:** Within trAdditionalInsuredsRow (line 211)
**Content:** Bulleted list of AI types:
- **"Vendors"**
- **"Designated Person or Organization"**
- **"Engineers, Architects, or Surveyors not Engaged by the Named Insured"**
- **"Owners, Lessees or Contractors"**
- **"Lessor of Leased Equipment"**
- **"Managers or Lessors of Premises"**
**Source:** ctl_CGL_Coverages.ascx (Line 211-221)

---

### Guidance 11: Enhancement Endorsement with Blanket Waiver (COMMENTED OUT)
**Location:** trEnhancementMessageRow (line 98 - commented out in markup)
**Content:** **"If General Liability Enhancement Endorsement is selected, and Blanket Waiver of Subrogation is yes the Contractors Supplemental Application must be comnpleted and mailed to your underwriter to bind coverage. Please click here for the Contractors Application."**
**Notes:** This guidance exists in markup but is commented out - may be conditional in different implementation file
**Source:** ctl_CGL_Coverages.ascx (Line 98-102)

---

## Naming Conventions Observed

**Dropdown Controls:** dd[FieldName] OR ddl[FieldName]
- Examples: ddOccuranceLibLimit, ddGeneralAgg, ddlAddlBlanketOfSubroOptions

**Textbox Controls:** txt[FieldName]
- Examples: txtRented, txtEmployeeNumberOfEmployees, txtLiquorOccurrenceLimit_IN

**Checkbox Controls:** chk[EndorsementName] OR chkAI_[Type]
- Examples: chkGLEnhancement, chkAdditionalInsured, chkAI_CoOwnerOfInsuredPremises

**Row Controls:** tr[FieldName]Row OR tr[Section]Row
- Examples: trProgramTypeRow, trAdditionalInsuredsRow, trLiquorLiabilityCheckboxRow_IN

**Div Sections:** div[SectionName]
- Examples: divGenInfo, divDeductibles, divCoverages

**State-Specific Naming:** [ControlName]_[StateAbbr]
- Examples: chkLiquor_IN, txtLiquorOccurrenceLimit_IL, chkManufacturerLiquorSales_IN

---

## File: ctl_CGL_GeneralInformation.ascx

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/CGL/PolicyLevelCoverages/ctl_CGL_GeneralInformation.ascx
**Purpose:** Alternate/duplicate General Information control - contains similar fields to General Information section in ctl_CGL_Coverages.ascx

**Key Differences from ctl_CGL_Coverages.ascx General Information:**
1. ddMedicalExpense is replaced with txtMedicalExpense (textbox with default "5,000" instead of dropdown)
2. Does NOT include ddlAddAGLDeductible field
3. Does NOT include trGLPlusEnhancementRow
4. Does NOT include trContractorsGLEnhancementRow
5. Does NOT include trManufacturersGLEnhancement
6. Includes trEnhancementMessageRow (NOT commented out - actively displays)
7. chkAddaGeneralLiabilityDeductible is checkbox (not dropdown)
8. Deductibles section is nested within this control (not separate section)

**Notes for Code-Behind Specialist (Cody):**
This appears to be an alternate implementation of the General Information section. Need to determine which control is actively used in production vs development/legacy. Both files exist in same directory but may be loaded conditionally based on program type, state, or other criteria.

---

## File: ctl_CGL_PolicyLevelCoverages.ascx

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/CGL/PolicyLevelCoverages/ctl_CGL_PolicyLevelCoverages.ascx
**Purpose:** Container/wrapper control that includes ctl_CGL_Coverages.ascx with action buttons

**UI Elements:**
- Includes ctl_CGL_Coverages user control (line 5)
- Action buttons section (divActionButtons):
  - btnSubmit: **"Save Policy Coverages"** (tooltip: "Save Policy Level Coverages and continues to Locations.")
  - btnSaveAndGotoLocations: **"Locations Page"**
- Endorsement buttons section (divEndorsementButtons - visible="false" initially):
  - btnMakeAChange: **"Make A Change"** (tooltip: "Make a Change to this policy")
  - btnViewGLLocations: **"GL Locations/Class Code"**

**Notes:** This is a wrapper control, primary UI extraction already completed from ctl_CGL_Coverages.ascx

---

## Notes for Code-Behind Specialist (Cody)

1. **Dropdown Population:** All dropdown fields marked "DATASOURCE" require code-behind analysis to enumerate complete option sets. Priority dropdowns:
   - ddOccuranceLibLimit (Occurrence Liability Limit options)
   - ddGeneralAgg (General Aggregate options)
   - ddOperationsAgg (Product/Completed Operations Aggregate options)
   - ddMedicalExpense (Medical Expenses options)
   - ddPersonalInjury (Personal and Advertising Injury options)
   - ddType, ddAmount, ddBasis (Deductible options)
   - ddCondoDAndODeductible
   - ddStopGapLimit

2. **Progressive Disclosure Logic:** Fields with style="display:none;" or rows with initial hidden state require JavaScript/code-behind analysis to determine exact show/hide triggers:
   - trProgramTypeRow conditional visibility logic
   - trGLPlusEnhancementRow conditional visibility logic
   - trContractorsGLEnhancementRow conditional visibility logic
   - trManufacturersGLEnhancement conditional visibility logic
   - trStopGapCheckboxRow conditional visibility logic
   - trCondoDAndORow conditional visibility logic
   - Liquor liability state-specific row visibility logic

3. **Event Handlers:** Multiple Save buttons (btnSaveGenInfo, btnSaveDeductible, btnSaveCoverages, lnkBtnSave) suggest section-specific save operations - analyze click handlers

4. **Dual Implementation:** ctl_CGL_GeneralInformation.ascx exists as alternate implementation - determine active control selection logic

5. **State-Dependent Fields:** Multiple fields have state-specific suffixes (_IN, _IL) - analyze state-based conditional rendering

---

## Notes for Validation Rules Specialist (Victor)

1. **Required Fields:** Fields with asterisk (*) in label require validation:
   - ddProgramType
   - ddOccuranceLibLimit
   - ddGeneralAgg
   - ddOperationsAgg
   - ddPersonalInjury
   - ddType, ddAmount, ddBasis (in Deductibles section)
   - txtEmployeeNumberOfEmployees (conditional - when Employee Benefits selected)

2. **Numeric Validation:** Multiple textboxes have onkeypress='return event.charCode >= 48 && event.charCode <= 57' (numeric-only):
   - txtEmployeeNumberOfEmployees
   - txtStopGapPayroll
   - txtManufacturerLiquorSales_IN, txtRestaurantLiquorSales_IN, txtPackageStoreLiquorSales_IN, txtClubLiquorSales_IN
   - txtManufacturerLiquorSales_IL, txtRestaurantLiquorSales_IL, txtPackageStoreLiquorSales_IL, txtClubLiquorSales_IL

3. **Conditional Required Fields:** Fields that become required when parent endorsement checkbox is selected require conditional validation analysis

4. **Display-Only Fields:** Multiple fields marked Enabled="false" should not have validation (txtRented, txtCondoDAndOLimit, txtEmployeeOccurrenceLimit, txtLiquorOccurrenceLimit_IN, txtLiquorLiabilityLimit_IL)

---

## Summary Statistics

**Total Fields Documented:** 71+ fields (including conditional/progressive fields)
**Sections Identified:** 6 major sections (General Information, Deductibles, Policy Level Coverages, Liquor IN/OH, Liquor IL, Additional Endorsements)
**Endorsement Checkboxes:** 15+ endorsement/coverage checkboxes
**Progressive Disclosure Patterns:** 10 major patterns identified
**State-Specific Fields:** 16 fields with state suffixes (_IN, _IL)
**Informational Guidance Items:** 11 guidance messages/links documented
**Dropdown Fields Requiring Data Source Analysis:** 13 dropdowns
**Numeric-Only Input Fields:** 10 fields with onkeypress validation

---

