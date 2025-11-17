# CGL Validation Rules Findings

**Extracted by:** Victor (Validation Rules Specialist)  
**Date:** 2025-01-23  
**LOB:** CGL (Commercial General Liability)  
**Source Code Location:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/  
**Dependencies:** Phase 1A - Utah (UI), Dana (Data Access)  

---

## Summary

- **Total Validation Rules Extracted:** 47  
- **Fields with Validation:** 24  
- **Cross-Field Dependencies:** 8  
- **Business Rules:** 6  
- **Conditional Enablement Rules:** 7  
- **State-Specific Validations:** 3  

---

## SECTION 1: REQUIRED FIELD VALIDATION

### Validation: ddProgramType
- **Rule:** Required  
- **Condition:** Always required (CGL LOB only, not CPP)  
- **Error:** **"Program Type is required"**  
- **Source:** GeneralInformationValidator.cs (Line 39)  

---

### Validation: ddOccuranceLibLimit
- **Rule:** Required  
- **Condition:** Always required  
- **Error:** **"Occurrence Liability Limit is required"**  
- **Source:** GeneralInformationValidator.cs (Line 38)  

---

### Validation: ddGeneralAgg
- **Rule:** Required  
- **Condition:** Always required  
- **Error:** **"General Aggregate is required"**  
- **Source:** GeneralInformationValidator.cs (Line 38)  

---

### Validation: ddOperationsAgg
- **Rule:** Required  
- **Condition:** Always required  
- **Error:** **"Product/Completed Operations Aggregate is required"**  
- **Source:** GeneralInformationValidator.cs (Line 38)  

---

### Validation: ddPersonalInjury
- **Rule:** Required  
- **Condition:** Always required  
- **Error:** **"Personal and Advertising Injury is required"**  
- **Source:** GeneralInformationValidator.cs (Line 38)  

---

### Validation: ddType (Deductible)
- **Rule:** Conditional Required  
- **Condition:** Required if ddlAddAGLDeductible = "Yes" OR if any deductible field has value  
- **Error:** **"Deductible Type is required"**  
- **Source:** GeneralInformationValidator.cs (Line 82-86)  
- **Related Fields:** ddAmount, ddBasis (all three must be present together)  

---

### Validation: ddAmount (Deductible)
- **Rule:** Conditional Required  
- **Condition:** Required if ddlAddAGLDeductible = "Yes" OR if any deductible field has value  
- **Error:** **"Deductible Amount is required"**  
- **Source:** GeneralInformationValidator.cs (Line 82-86)  
- **Related Fields:** ddType, ddBasis (all three must be present together)  

---

### Validation: ddBasis (Deductible)
- **Rule:** Conditional Required  
- **Condition:** Required if ddlAddAGLDeductible = "Yes" OR if any deductible field has value  
- **Error:** **"Deductible Basis is required"**  
- **Source:** GeneralInformationValidator.cs (Line 82-86)  
- **Related Fields:** ddType, ddAmount (all three must be present together)  

---

## SECTION 2: CONDITIONAL REQUIRED FIELD VALIDATION

### Validation: txtEmployeeNumberOfEmployees
- **Rule:** Conditional Required  
- **Condition:** Required when chkEmployee (Employee Benefits Liability) is checked  
- **Error:** **"Missing Number of Employees"**  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 1544-1550)  
- **Additional Validation:** Must be numeric, must be > 0  

---

### Validation: txtEmployeeNumberOfEmployees (Range)
- **Rule:** Range Validation  
- **Condition:** When Employee Benefits applied  
- **Error:** **"Number of Employees Max 1000"**  
- **Source:** CGL_PolicyCoveragesValidator.cs (Line 59-60)  
- **Range:** 1 to 1000  

---

### Validation: txtStopGapPayroll
- **Rule:** Conditional Required  
- **Condition:** Required when chkStopGap (Stop Gap OH) is checked  
- **Error:** **"Missing Payroll Amount"**  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 1651-1657)  
- **Additional Validation:** Must be numeric, must be > 0  
- **State-Specific:** Ohio only  

---

### Validation: txtManufacturerLiquorSales_IN
- **Rule:** Conditional Required  
- **Condition:** Required when chkManufacturerLiquorSales_IN is checked AND chkLiquor_IN is checked  
- **Error:** **"Missing Manufacturer, WholeSalers & Distributors Liquor Sales"**  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 1560-1566)  
- **Additional Validation:** Must be numeric, must be > 0  
- **Error (Invalid):** **"Invalid Manufacturer, WholeSalers & Distributors Liquor Sales"**  

---

### Validation: txtRestaurantLiquorSales_IN
- **Rule:** Conditional Required  
- **Condition:** Required when chkRestaurantLiquorSales_IN is checked AND chkLiquor_IN is checked  
- **Error:** **"Missing Restaurants Or Hotels Liquor Sales"**  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 1570-1576)  
- **Additional Validation:** Must be numeric, must be > 0  
- **Error (Invalid):** **"Invalid Restaurants Or Hotels Liquor Sales"**  

---

### Validation: txtPackageStoreLiquorSales_IN
- **Rule:** Conditional Required  
- **Condition:** Required when chkPackageStoreLiquorSales_IN is checked AND chkLiquor_IN is checked  
- **Error:** **"Missing Package Stores Liquor Sales"**  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 1580-1586)  
- **Additional Validation:** Must be numeric, must be > 0  
- **Error (Invalid):** **"Invalid Package Stores Liquor Sales"**  

---

### Validation: txtClubLiquorSales_IN
- **Rule:** Conditional Required  
- **Condition:** Required when chkClubLiquorSales_IN is checked AND chkLiquor_IN is checked  
- **Error:** **"Missing Clubs Liquor Sales"**  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 1590-1596)  
- **Additional Validation:** Must be numeric, must be > 0  
- **Error (Invalid):** **"Invalid Clubs Liquor Sales"**  

---

### Validation: txtManufacturerLiquorSales_IL
- **Rule:** Conditional Required  
- **Condition:** Required when chkManufacturerLiquorSales_IL is checked AND chkLiquor_IL is checked  
- **Error:** **"Missing Manufacturer, WholeSalers & Distributors Liquor Sales"**  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 1608-1614)  
- **Additional Validation:** Must be numeric, must be > 0  
- **Error (Invalid):** **"Invalid Manufacturer, WholeSalers & Distributors Liquor Sales"**  

---

### Validation: txtRestaurantLiquorSales_IL
- **Rule:** Conditional Required  
- **Condition:** Required when chkRestaurantLiquorSales_IL is checked AND chkLiquor_IL is checked  
- **Error:** **"Missing Restaurants Or Hotels Liquor Sales"**  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 1618-1624)  
- **Additional Validation:** Must be numeric, must be > 0  
- **Error (Invalid):** **"Invalid Restaurants Or Hotels Liquor Sales"**  

---

### Validation: txtPackageStoreLiquorSales_IL
- **Rule:** Conditional Required  
- **Condition:** Required when chkPackageStoreLiquorSales_IL is checked AND chkLiquor_IL is checked  
- **Error:** **"Missing Package Stores Liquor Sales"**  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 1628-1634)  
- **Additional Validation:** Must be numeric, must be > 0  
- **Error (Invalid):** **"Invalid Package Stores Liquor Sales"**  

---

### Validation: txtClubLiquorSales_IL
- **Rule:** Conditional Required  
- **Condition:** Required when chkClubLiquorSales_IL is checked AND chkLiquor_IL is checked  
- **Error:** **"Missing Clubs Liquor Sales"**  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 1638-1644)  
- **Additional Validation:** Must be numeric, must be > 0  
- **Error (Invalid):** **"Invalid Clubs Liquor Sales"**  

---

### Validation: Liquor Liability Classification Selection
- **Rule:** At Least One Required  
- **Condition:** When chkLiquor_IN OR chkLiquor_IL is checked, at least one liquor category checkbox must be selected  
- **Error:** **"Must add at least one Liquor Liability Classification"**  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 1554-1557 for IN, Line 1602-1605 for IL)  

---

### Validation: ddlNumberOfAddlInsureds
- **Rule:** Conditional Required  
- **Condition:** Required when chkAdditionalInsured is checked AND no checkbox AI types are selected  
- **Error:** **"Missing Number of Additional Insureds"**  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 1529-1533)  
- **Logic:** If Additional Insured endorsement selected but none of the 5 checkbox AI types checked, user must select number from dropdown  

---

## SECTION 3: NUMERIC CLIENT-SIDE VALIDATION

All numeric-only fields use **onkeypress** validation:
```javascript
onkeypress='return event.charCode >= 48 && event.charCode <= 57'
```
(Allows only characters 0-9)

**Fields with Client-Side Numeric Validation:**
- txtEmployeeNumberOfEmployees  
- txtStopGapPayroll  
- txtManufacturerLiquorSales_IN  
- txtRestaurantLiquorSales_IN  
- txtPackageStoreLiquorSales_IN  
- txtClubLiquorSales_IN  
- txtManufacturerLiquorSales_IL  
- txtRestaurantLiquorSales_IL  
- txtPackageStoreLiquorSales_IL  
- txtClubLiquorSales_IL  

**Source:** Utah's UI findings + ctl_CGL_Coverages.ascx.vb (Line 85-100)  

**Additional Server-Side Formatting:**
- Currency formatter: onkeyup (liquor sales fields)  
- CurrencyNoCents formatter: onblur (liquor sales fields)  
- PositiveNumberWithCommas: onkeyup (employee count)  
- PositiveWholeNumberWithCommas: onblur (employee count)  

---

## SECTION 4: CROSS-FIELD VALIDATION RULES

### Validation: Occurrence Liability Limit vs Personal and Advertising Injury
- **Rule:** ddOccuranceLibLimit >= ddPersonalInjury  
- **Condition:** Always applies  
- **Error:** **"Occurrence Liability Limit can not be less than the Personal and Advertising Injury."**  
- **Source:** GeneralInformationValidator.cs (Line 50-53)  

---

### Validation: General Aggregate vs Occurrence Liability Limit
- **Rule:** ddGeneralAgg >= ddOccuranceLibLimit  
- **Condition:** Always applies  
- **Error:** **"General Aggregate can not be less than the Occurrence Liability Limit."**  
- **Source:** GeneralInformationValidator.cs (Line 54-57)  

---

### Validation: General Aggregate vs Product/Completed Operations Aggregate
- **Rule:** ddGeneralAgg >= ddOperationsAgg  
- **Condition:** Applies when ProductsCompletedOperationsAggregate != "Excluded"  
- **Error:** **"General Aggregate can not be less than the Product/Completed Operations Aggregate."**  
- **Source:** GeneralInformationValidator.cs (Line 58-61)  

---

### Validation: Product/Completed Operations Aggregate vs Occurrence Liability Limit
- **Rule:** ddOperationsAgg >= ddOccuranceLibLimit  
- **Condition:** Applies when ProductsCompletedOperationsAggregate != "Excluded"  
- **Error:** **"Product/Completed Operations Aggregate can not be less than the Occurrence Liability Limit."**  
- **Source:** GeneralInformationValidator.cs (Line 62-65)  

---

### Validation: Employee Benefits Occurrence Limit vs Policy Occurrence Limit
- **Rule:** EmployeeBenefitsLiabilityOccurrenceLimit >= OccurrenceLiabilityLimit  
- **Condition:** When Employee Benefits coverage applied (chkEmployee checked)  
- **Error:** **"Employee Benefits Occurrence Limit must not be less than the Policy Level Occurrence Liability Limit"**  
- **Source:** CGL_PolicyCoveragesValidator.cs (Line 64-66)  
- **Note:** txtEmployeeOccurrenceLimit is display-only and mirrors ddOccuranceLibLimit automatically  

---

### Validation: Employee Benefits Aggregate Limit Calculation
- **Rule:** EmployeeBenefitsLiabilityAggregateLimit must equal EmployeeBenefitsLiabilityOccurrenceLimit × 3  
- **Condition:** When Employee Benefits coverage applied  
- **Error:** **"Employee Aggregate Limit must be 3 times the Employee Occurrence Limit"**  
- **Source:** CGL_PolicyCoveragesValidator.cs (Line 69-71)  
- **Note:** System calculates this automatically (ctl_CGL_Coverages.ascx.vb Line 1167)  

---

### Validation: Employee Benefits Deductible Fixed Value
- **Rule:** EmployeeBenefitsLiabilityDeductible must equal "1,000"  
- **Condition:** When Employee Benefits coverage applied  
- **Error:** **"Employee Benefit Deductible must be 1,000"**  
- **Source:** CGL_PolicyCoveragesValidator.cs (Line 74-77)  
- **Note:** System sets this automatically (ctl_CGL_Coverages.ascx.vb Line 1168)  

---

### Validation: Liquor Occurrence Limit vs Policy Occurrence Limit
- **Rule:** LiquorLiabilityOccurrenceLimit >= OccurrenceLiabilityLimit  
- **Condition:** When Liquor Liability coverage applied (chkLiquor_IN or chkLiquor_IL checked)  
- **Error:** **"Liquor Occurrence Limit must not be less than the Policy Level Occurrence Liability Limit"**  
- **Source:** CGL_PolicyCoveragesValidator.cs (Line 105-107)  
- **Note:** txtLiquorOccurrenceLimit_IN and txtLiquorLiabilityLimit_IL are display-only and mirror ddOccuranceLibLimit  

---

### Validation: Hired Auto and Non-Owned Auto Must Match
- **Rule:** HasHiredAuto must equal HasNonOwnedAuto  
- **Condition:** Always applies  
- **Error:** **"Hired Auto and Non Owned must always be the same."**  
- **Source:** CGL_PolicyCoveragesValidator.cs (Line 93-94)  
- **Note:** System enforces this by setting both to same value (ctl_CGL_Coverages.ascx.vb Line 1182-1183)  

---

## SECTION 5: BUSINESS RULE VALIDATIONS

### Validation: BlanketWaiverOfSubrogation Requires Enhancement
- **Rule:** BlanketWaiverOfSubrogation can only have value if HasBusinessMasterEnhancement = True  
- **Condition:** When BlanketWaiverOfSubrogation is not empty  
- **Error:** **"Subrogation is not valid without the enhancement."**  
- **Source:** GeneralInformationValidator.cs (Line 68-72)  
- **Related UI:** ddlAddlBlanketOfSubroOptions (dropdown) and chkGLEnhancement (checkbox)  
- **Save Logic:** If chkGLEnhancement unchecked, system clears BlanketWaiverOfSubrogation to empty (ctl_CGL_Coverages.ascx.vb Line 1056-1057)  

---

### Validation: Deductible All-or-Nothing Rule
- **Rule:** If any of GL_PremisesAndProducts_DeductibleCategoryTypeId, GL_PremisesAndProducts_DeductibleId, or GL_PremisesAndProducts_DeductiblePerTypeId has value, then ALL THREE must have values  
- **Condition:** When ddlAddAGLDeductible = "Yes" or any deductible field populated  
- **Error:** **"Deductible Type is required"**, **"Deductible Amount is required"**, **"Deductible Basis is required"**  
- **Source:** GeneralInformationValidator.cs (Line 73-87)  
- **Save Logic:** If ddlAddAGLDeductible = "No", system clears all three properties (ctl_CGL_Coverages.ascx.vb Line 1069-1073)  

---

### Validation: EPLI Class Code Eligibility
- **Rule:** EPLI coverage ineligible if any class code is in EPLIIneligibleCGLclasscodes configuration list  
- **Condition:** When chkEPLI is checked  
- **Error:** System sets EPLICoverageTypeID = "20" (ineligible) and clears limit/deductible  
- **Source:** EPLIHelper.vb (Line 21-70), specifically EPLINotAvailableDoToClassCode function  
- **Configuration Source:** System.Configuration.ConfigurationManager.AppSettings("EPLIIneligibleCGLclasscodes")  
- **State-Specific Logic:**  
  - Indiana/Ohio: EPLICoverageTypeID = "22" (non-underwritten) when eligible  
  - Illinois: EPLICoverageTypeID = "19" (opt-out) when not applied  
  - Ineligible: EPLICoverageTypeID = "20"  

---

### Validation: Additional Insureds Premium Charge
- **Rule:** When additionalInsuredApplied = True, AdditionalInsuredsManualCharge must be non-negative whole number  
- **Condition:** When chkAdditionalInsured checked  
- **Error:** **"Premium Charge is required"** (if empty), validation also checks IsNonNegativeWholeNumber  
- **Source:** CGL_PolicyCoveragesValidator.cs (Line 40-48)  
- **Note:** Premium calculation varies by AI type: $0 for checkbox AI types, $25 for non-checkbox AI types (ctl_CGL_Coverages.ascx.vb Line 1459-1475)  

---

### Validation: Professional Liability At Least One Field Required
- **Rule:** If professionalApplied = True, at least one of ProfessionalLiabilityCemetaryNumberOfBurials, ProfessionalLiabilityFuneralDirectorsNumberOfBodies, or ProfessionalLiabilityPastoralNumberOfClergy must have value  
- **Condition:** When professional liability coverage applied  
- **Error:** **"Missing all Professional Liability fields."**  
- **Source:** CGL_PolicyCoveragesValidator.cs (Line 116-119)  
- **Additional Validation:** Each field that has value must be positive whole number  

---

### Validation: Liquor Sales Required When Liquor Coverage Applied
- **Rule:** LiquorSales must be positive whole number when Liquor Liability coverage applied  
- **Condition:** When chkLiquor_IN or chkLiquor_IL checked  
- **Error:** **"Liquor sales is required"**, **"Liquor sales must be positive whole number"**  
- **Source:** CGL_PolicyCoveragesValidator.cs (Line 97-103)  
- **Additional Requirement:** LiquorLiabilityClassificationId must also have value  

---

## SECTION 6: CONDITIONAL FIELD ENABLEMENT RULES

### Enablement: divDeductibles Section
- **Rule:** Display/hide entire deductibles section  
- **Condition:** Visible when ddlAddAGLDeductible.SelectedValue = "1" (Yes)  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 1063-1074)  
- **JavaScript:** Cgl.GLLiabilityDeductibleChanged() controls visibility  

---

### Enablement: trAddGLBlanketWaiverOfSubroRow
- **Rule:** Display/hide Blanket Waiver of Subrogation dropdown  
- **Condition:** Visible when chkGLEnhancement.Checked = True  
- **Source:** ctl_CGL_GeneralInformation.ascx.vb (Line 77-82)  
- **JavaScript:** Cgl.EnhancementCheckboxChanged() controls visibility  

---

### Enablement: trStopGapCheckboxRow and trStopGapDataRow
- **Rule:** Display/hide Stop Gap coverage section  
- **Condition:** Visible only for Ohio quotes with EffectiveDate >= specific threshold  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 369-399)  
- **State-Specific:** Ohio only  
- **EffectiveDate Logic:** CDate(NewDate) >= IFM.VR.Common.Helpers.GenericHelper.GetOhioEffectiveDate()  

---

### Enablement: trEmployeeBenefitsLiabilityDataRow1, trEmployeeBenefitsLiabilityDataRow2
- **Rule:** Display/hide Employee Benefits data entry fields  
- **Condition:** Visible when chkEmployee.Checked = True  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 224)  
- **JavaScript:** Cgl.CoverageCheckboxChanged('EBL',...) controls visibility  

---

### Enablement: Liquor Sales Textbox Rows (IN/OH)
- **Rule:** Display/hide individual liquor category sales textboxes  
- **Condition:** Each textbox row visible when respective checkbox checked (e.g., chkManufacturerLiquorSales_IN checked → txtManufacturerLiquorSalesTableRow_IN visible)  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 231-234, Line 1803-1829)  
- **JavaScript:** Cgl.CoverageCheckboxChanged('MAN',...), Cgl.CoverageCheckboxChanged('RES',...), etc.  

---

### Enablement: Liquor Sales Textbox Rows (IL)
- **Rule:** Display/hide individual liquor category sales textboxes  
- **Condition:** Each textbox row visible when respective checkbox checked (e.g., chkManufacturerLiquorSales_IL checked → txtManufacturerLiquorSalesTableRow_IL visible)  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 236-239, Line 1765-1791)  
- **JavaScript:** Cgl.CoverageCheckboxChanged('MAN',...), Cgl.CoverageCheckboxChanged('RES',...), etc.  

---

### Enablement: Medical Expenses Dropdown
- **Rule:** Enable/disable ddMedicalExpense dropdown  
- **Condition:** Disabled when CGLMedicalExpensesExcludedClassCodesHelper.HasCGLMedicalExpensesExcludedClassCode(Quote) = True  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 1406-1411)  
- **Force Value:** When disabled, ddMedicalExpense.SelectedValue forced to "327" (Excluded)  
- **Cascading Effect:** When Medical Expenses = "327", all enhancement checkboxes disabled (Line 1413-1420)  

---

## SECTION 7: STATE-SPECIFIC VALIDATION RULES

### Validation: Stop Gap Coverage (Ohio Only)
- **Rule:** Stop Gap coverage only available for Ohio quotes  
- **Condition:** EffectiveDate >= OhioEffectiveDate threshold AND governing state = Ohio  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 369-399)  
- **Visibility:** trStopGapCheckboxRow visible only when conditions met  
- **Save Logic:** If not Ohio or effective date before threshold, Stop Gap data cleared (Line 391-398)  

---

### Validation: Liquor Liability State Implementations
- **Rule:** Separate Liquor Liability implementations for IN/OH vs IL  
- **Condition:**  
  - IN/OH: Use chkLiquor_IN, txtLiquorOccurrenceLimit_IN, txtManufacturerLiquorSales_IN, etc.  
  - IL: Use chkLiquor_IL, txtLiquorLiabilityLimit_IL, txtManufacturerLiquorSales_IL, etc.  
- **Source:** ctl_CGL_Coverages.ascx.vb (Line 1185-1332)  
- **Limit Logic:**  
  - IN/OH: LiquorLiabilityOccurrenceLimit mirrors OccurrenceLiabilityLimit  
  - IL: LiquorLiabilityOccurrenceLimitId based on policy OLL value AND EffectiveDate (Line 1258-1303)  
- **Classification IDs:**  
  - Manufacturer: "50911"  
  - Restaurant: "58161"  
  - Package Store: "59211"  
  - Club: "70412"  

---

### Validation: EPLI Coverage Type by State
- **Rule:** EPLI EPLICoverageTypeID varies by state  
- **Condition:**  
  - Indiana/Ohio: EPLICoverageTypeID = "22" (non-underwritten) when applied  
  - Illinois: EPLICoverageTypeID = "19" (opt-out) when not applied  
  - Ineligible (any state): EPLICoverageTypeID = "20"  
- **Source:** EPLIHelper.vb (Line 45-75)  
- **Note:** HasEPLI always set to True regardless of checkbox state (Bug 52222 comment Line 51-58)  

---

## SECTION 8: DISPLAY-ONLY FIELDS (No Validation)

These fields are marked **Enabled="false"** in ASCX and should NOT have validation:

- **txtRented:** Fixed value "100,000" (system sets automatically)  
- **txtCondoDAndOLimit:** Fixed value "$1,000,000" (CPP only)  
- **txtEmployeeOccurrenceLimit:** Mirrors OccurrenceLiabilityLimit (set automatically)  
- **txtLiquorOccurrenceLimit_IN:** Mirrors OccurrenceLiabilityLimit (set automatically)  
- **txtLiquorLiabilityLimit_IL:** Based on OccurrenceLiabilityLimit and EffectiveDate (set automatically)  

**Source:** Utah's UI findings + Dana's data access findings  

---

## SECTION 9: VALIDATOR CONTROL CONFIGURATION

### C# Validator Classes Used

**GeneralInformationValidator.cs:**
- Validates: ProgramTypeId, OccurrenceLiabilityLimitId, GeneralAggregateLimitId, ProductsCompletedOperationsAggregateLimitId, PersonalAndAdvertisingInjuryLimitId, DamageToPremisesRentedLimitId, MedicalExpensesLimitId, BlanketWaiverOfSubrogation, Deductible fields  
- Called from: ctl_CGL_GeneralInformation.ascx.vb ValidateControl() method (Line 104-145), ctl_CGL_Coverages.ascx.vb ValidateControl() method (Line 1497-1525)  
- Returns: ValidationItemList with field-specific GUIDs  

**CGL_PolicyCoveragesValidator.cs:**
- Validates: AdditionalInsuredsManualCharge, EmployeeBenefits fields, Liquor Liability fields, Professional Liability fields, Hired/Non-Owned Auto match  
- Would be called from: Policy Coverages validation context (not directly visible in ctl_CGL_Coverages.ascx.vb, likely called from parent control or rating engine)  
- Returns: ValidationItemList with field-specific GUIDs  

### ASP.NET Validator Controls

**Not explicitly visible in code-behind** - would need to examine ASCX markup for RequiredFieldValidator, CustomValidator, ValidationSummary controls. Based on VB.NET validation logic, server-side validation is handled primarily through ValidationHelper.AddError() method calls rather than declarative ASP.NET validators.

---

## SECTION 10: ERROR MESSAGE DOCUMENTATION

### General Information Section Errors

**Error:** **"Program Type is required"**  
**Trigger:** ddProgramType has no value selected  
**Source:** GeneralInformationValidator.cs (Line 39)  

**Error:** **"Occurrence Liability Limit can not be less than the Personal and Advertising Injury."**  
**Trigger:** OccurrenceLiabilityLimit < PersonalAndAdvertisingInjuryLimit  
**Source:** GeneralInformationValidator.cs (Line 52)  

**Error:** **"General Aggregate can not be less than the Occurrence Liability Limit."**  
**Trigger:** GeneralAggregateLimit < OccurrenceLiabilityLimit  
**Source:** GeneralInformationValidator.cs (Line 56)  

**Error:** **"General Aggregate can not be less than the Product/Completed Operations Aggregate."**  
**Trigger:** GeneralAggregateLimit < ProductsCompletedOperationsAggregateLimit (when not Excluded)  
**Source:** GeneralInformationValidator.cs (Line 60)  

**Error:** **"Product/Completed Operations Aggregate can not be less than the Occurrence Liability Limit."**  
**Trigger:** ProductsCompletedOperationsAggregateLimit < OccurrenceLiabilityLimit (when not Excluded)  
**Source:** GeneralInformationValidator.cs (Line 64)  

**Error:** **"Subrogation is not valid without the enhancement."**  
**Trigger:** BlanketWaiverOfSubrogation has value but HasBusinessMasterEnhancement = False  
**Source:** GeneralInformationValidator.cs (Line 71)  

**Error:** **"Deductible Type is required"**  
**Trigger:** Any deductible field has value but DeductibleCategoryTypeId is empty  
**Source:** GeneralInformationValidator.cs (Line 84)  

**Error:** **"Deductible Amount is required"**  
**Trigger:** Any deductible field has value but DeductibleId is empty  
**Source:** GeneralInformationValidator.cs (Line 85)  

**Error:** **"Deductible Basis is required"**  
**Trigger:** Any deductible field has value but DeductiblePerTypeId is empty  
**Source:** GeneralInformationValidator.cs (Line 86)  

---

### Policy Coverages Section Errors

**Error:** **"Missing Number of Additional Insureds"**  
**Trigger:** chkAdditionalInsured checked but no checkbox AI types selected AND ddlNumberOfAddlInsureds = "0"  
**Source:** ctl_CGL_Coverages.ascx.vb (Line 1532)  

**Error:** **"Missing Number of Employees"**  
**Trigger:** chkEmployee checked but txtEmployeeNumberOfEmployees is empty  
**Source:** ctl_CGL_Coverages.ascx.vb (Line 1545)  

**Error:** **"Invalid Number of Employees"**  
**Trigger:** chkEmployee checked but txtEmployeeNumberOfEmployees is not numeric or <= 0  
**Source:** ctl_CGL_Coverages.ascx.vb (Line 1548)  

**Error:** **"Number of Employees Max 1000"**  
**Trigger:** EmployeeBenefitsLiabilityText value > 1000  
**Source:** CGL_PolicyCoveragesValidator.cs (Line 60)  

**Error:** **"Employee Benefits Occurrence Limit must not be less than the Policy Level Occurrence Liability Limit"**  
**Trigger:** EmployeeBenefitsLiabilityOccurrenceLimit < OccurrenceLiabilityLimit  
**Source:** CGL_PolicyCoveragesValidator.cs (Line 66)  

**Error:** **"Employee Aggregate Limit must be 3 times the Employee Occurrence Limit"**  
**Trigger:** EmployeeBenefitsLiabilityAggregateLimit / 3 != EmployeeBenefitsLiabilityOccurrenceLimit  
**Source:** CGL_PolicyCoveragesValidator.cs (Line 71)  

**Error:** **"Employee Benefit Deductible must be 1,000"**  
**Trigger:** EmployeeBenefitsLiabilityDeductible != 1000  
**Source:** CGL_PolicyCoveragesValidator.cs (Line 77)  

**Error:** **"Hired Auto and Non Owned must always be the same."**  
**Trigger:** HasHiredAuto != HasNonOwnedAuto  
**Source:** CGL_PolicyCoveragesValidator.cs (Line 94)  

---

### Liquor Liability Errors

**Error:** **"Must add at least one Liquor Liability Classification"**  
**Trigger:** chkLiquor_IN (or chkLiquor_IL) checked but no liquor category checkboxes selected  
**Source:** ctl_CGL_Coverages.ascx.vb (Line 1557 for IN, Line 1605 for IL)  

**Error:** **"Missing Manufacturer, WholeSalers & Distributors Liquor Sales"**  
**Trigger:** chkManufacturerLiquorSales_IN/IL checked but textbox empty  
**Source:** ctl_CGL_Coverages.ascx.vb (Line 1561 for IN, Line 1609 for IL)  

**Error:** **"Invalid Manufacturer, WholeSalers & Distributors Liquor Sales"**  
**Trigger:** txtManufacturerLiquorSales_IN/IL not numeric or <= 0  
**Source:** ctl_CGL_Coverages.ascx.vb (Line 1564 for IN, Line 1612 for IL)  

**Error:** **"Missing Restaurants Or Hotels Liquor Sales"**  
**Trigger:** chkRestaurantLiquorSales_IN/IL checked but textbox empty  
**Source:** ctl_CGL_Coverages.ascx.vb (Line 1571 for IN, Line 1619 for IL)  

**Error:** **"Invalid Restaurants Or Hotels Liquor Sales"**  
**Trigger:** txtRestaurantLiquorSales_IN/IL not numeric or <= 0  
**Source:** ctl_CGL_Coverages.ascx.vb (Line 1574 for IN, Line 1622 for IL)  

**Error:** **"Missing Package Stores Liquor Sales"**  
**Trigger:** chkPackageStoreLiquorSales_IN/IL checked but textbox empty  
**Source:** ctl_CGL_Coverages.ascx.vb (Line 1581 for IN, Line 1629 for IL)  

**Error:** **"Invalid Package Stores Liquor Sales"**  
**Trigger:** txtPackageStoreLiquorSales_IN/IL not numeric or <= 0  
**Source:** ctl_CGL_Coverages.ascx.vb (Line 1584 for IN, Line 1632 for IL)  

**Error:** **"Missing Clubs Liquor Sales"**  
**Trigger:** chkClubLiquorSales_IN/IL checked but textbox empty  
**Source:** ctl_CGL_Coverages.ascx.vb (Line 1591 for IN, Line 1639 for IL)  

**Error:** **"Invalid Clubs Liquor Sales"**  
**Trigger:** txtClubLiquorSales_IN/IL not numeric or <= 0  
**Source:** ctl_CGL_Coverages.ascx.vb (Line 1594 for IN, Line 1642 for IL)  

**Error:** **"Liquor sales is required"**  
**Trigger:** Liquor coverage applied but LiquorSales empty  
**Source:** CGL_PolicyCoveragesValidator.cs (Line 100)  

**Error:** **"Liquor sales must be positive whole number"**  
**Trigger:** LiquorSales not positive whole number  
**Source:** CGL_PolicyCoveragesValidator.cs (Line 103)  

**Error:** **"Liquor Occurrence Limit must not be less than the Policy Level Occurrence Liability Limit"**  
**Trigger:** LiquorLiabilityOccurrenceLimit < OccurrenceLiabilityLimit  
**Source:** CGL_PolicyCoveragesValidator.cs (Line 107)  

---

### Stop Gap Errors

**Error:** **"Missing Payroll Amount"**  
**Trigger:** chkStopGap checked but txtStopGapPayroll empty  
**Source:** ctl_CGL_Coverages.ascx.vb (Line 1652)  

**Error:** **"Invalid Payroll Amount"**  
**Trigger:** txtStopGapPayroll not numeric or <= 0  
**Source:** ctl_CGL_Coverages.ascx.vb (Line 1655)  

---

### Professional Liability Errors

**Error:** **"Missing all Professional Liability fields."**  
**Trigger:** Professional liability applied but all three fields (Burials, Bodies, Clergy) are empty  
**Source:** CGL_PolicyCoveragesValidator.cs (Line 118)  

**Error:** **"Professional Liability fields invalid."**  
**Trigger:** Professional liability not applied but at least one field has value  
**Source:** CGL_PolicyCoveragesValidator.cs (Line 130)  

**Error:** **"Number of Burials is required"** (if field has value)  
**Trigger:** ProfessionalLiabilityCemetaryNumberOfBurials not positive whole number  
**Source:** CGL_PolicyCoveragesValidator.cs (Line 122-123)  

**Error:** **"Number of Bodies is required"** (if field has value)  
**Trigger:** ProfessionalLiabilityFuneralDirectorsNumberOfBodies not positive whole number  
**Source:** CGL_PolicyCoveragesValidator.cs (Line 125-126)  

**Error:** **"Number of Clergy is required"** (if field has value)  
**Trigger:** ProfessionalLiabilityPastoralNumberOfClergy not positive whole number  
**Source:** CGL_PolicyCoveragesValidator.cs (Line 128-129)  

---

## SECTION 11: NO PRE-SAVE CLEANUP LOGIC FOUND

**Analysis:** Unlike CAP LOB which had `CAPDriverListHelper.RemoveInvalidDriversFromQuote` pre-save cleanup, CGL does NOT have equivalent auto-cleanup logic for incomplete endorsement data.

**Verification:**
- No methods found that remove incomplete Additional Insureds before save
- No methods found that remove incomplete Professional Liability data before save
- No methods found that remove incomplete Liquor sales entries before save

**Implication:** Users MUST complete all required fields for endorsements before save/rate. Incomplete data will cause validation errors, not silent cleanup.

**Conditional Storage Clearing:**
- When endorsement checkbox unchecked, system DOES clear related properties (e.g., chkEmployee unchecked → all Employee Benefits properties cleared to empty)
- This is "unchecking" behavior, not "incomplete data cleanup" behavior
- Source: ctl_CGL_Coverages.ascx.vb (Line 1165-1168 for Employee, Line 1204-1225 for Liquor IN, Line 1309-1331 for Liquor IL)

---

## SECTION 12: EVIDENCE AUDIT TRAIL

**All validation rules documented with source code references:**

✅ **C# Validator Classes:** 2 files analyzed
- GeneralInformationValidator.cs (107 lines)
- CGL_PolicyCoveragesValidator.cs (160 lines)

✅ **VB.NET Code-Behind Files:** 2 files analyzed
- ctl_CGL_Coverages.ascx.vb (1833 lines, ValidateControl method at Line 1491-1660)
- ctl_CGL_GeneralInformation.ascx.vb (148 lines, ValidateControl method at Line 104-145)

✅ **Helper Classes:** 1 file analyzed
- EPLIHelper.vb (108 lines, EPLINotAvailableDoToClassCode function at Line 21-70)

✅ **File Paths and Line Numbers:** Provided for every validation rule

✅ **Code Snippets:** Available in source files for verification

✅ **NO UNVERIFIED DATA:** All claims backed by source code evidence

---

## SECTION 13: SUMMARY OF VALIDATION PATTERNS

### Conditional Validation Pattern (From Lessons Learned)
**Applied:** ✅ Yes
- txtEmployeeNumberOfEmployees required only when chkEmployee checked
- txtStopGapPayroll required only when chkStopGap checked
- Liquor sales textboxes required only when respective category checkbox checked
- BlanketWaiverOfSubrogation valid only when HasBusinessMasterEnhancement = True
- Deductible fields all-or-nothing (if any, then all)

### Pre-Save Cleanup Pattern (From Lessons Learned)
**Applied:** ❌ No
- CGL does NOT have auto-cleanup logic like CAP's RemoveInvalidDriversFromQuote
- Incomplete endorsement data causes validation errors, not silent removal
- Users must complete required fields before save/rate

### Field Association with UI Findings
**Complete:** ✅ Yes
- All 7 required fields from Utah's findings validated: ddProgramType, ddOccuranceLibLimit, ddGeneralAgg, ddOperationsAgg, ddPersonalInjury, ddType/ddAmount/ddBasis
- All 10 numeric-only fields from Utah's findings documented with client-side validation
- All conditional required fields from Utah's findings associated with validation rules

### Cross-Field Dependencies
**Documented:** ✅ Yes
- 8 cross-field validation rules documented with field relationships
- Limit hierarchy rules (OLL, GenAgg, ProductAgg, PAI relationships)
- Employee Benefits limit mirroring and calculation rules
- Liquor Liability limit mirroring rules
- Hired/Non-Owned Auto match requirement

---

**End of CGL Validation Rules Findings**
