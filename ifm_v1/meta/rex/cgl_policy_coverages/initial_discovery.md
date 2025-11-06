# CGL Policy Level Coverages - Initial Discovery

## Source File Analysis

**Primary Control**: `ctl_CGL_PolicyLevelCoverages.ascx`
- Location: //project/ifm/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/CGL/PolicyLevelCoverages/
- Contains main Policy Level Coverages workflow
- Includes single primary control: `ctl_CGL_Coverages`

**Main Implementation**: `ctl_CGL_Coverages.ascx/.vb`
- Location: //project/ifm/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/CGL/PolicyLevelCoverages/
- Contains complete Policy Level Coverages functionality
- Organized in 3 main sections: General Information, Deductibles, Policy Level Coverages

## Component Structure Discovered

### Section 1: General Information
1. **Program Type** (dropdown - hidden by default)
2. **Occurrence Liability Limit** (dropdown - required)
3. **General Aggregate** (dropdown - required)
4. **Damage to Premises Rented to You** (textbox - hardcoded $100,000)
5. **Product/Completed Operations Aggregate** (dropdown - required)
6. **Medical Expenses** (dropdown)
7. **Personal and Advertising Injury** (dropdown - required)
8. **General Liability Enhancement Endorsement** (checkbox with help link)
9. **General Liability PLUS Enhancement Endorsement** (checkbox with help link - conditionally shown)
10. **Add Blanket Waiver of Subrogation** (dropdown: No/Yes/Yes with Completed Ops)
11. **Contractors General Liability Enhancement** (checkbox - conditionally shown)
12. **Manufacturers General Liability Enhancement** (checkbox - conditionally shown)
13. **Add a General Liability Deductible** (dropdown: Yes/No)

### Section 2: Deductibles (Conditional Section)
- Shown when "Add a General Liability Deductible" = Yes
1. **Type** (dropdown - required)
2. **Amount** (dropdown - required)
3. **Basis** (dropdown - required)

### Section 3: Policy Level Coverages
1. **Additional Insured** (checkbox with complex sub-structure)
   - Number of Additional Insureds (dropdown: 0-4+)
   - Multiple specific AI type checkboxes
2. **Condo Directors and Officers** (checkbox - CPP only)
   - Named Association field
   - Fixed $1,000,000 limit
   - Deductible dropdown
3. **Cyber Liability** (checkbox - state/company dependent)
   - Fixed $50,000 aggregate, $2,500 deductible
4. **Employee Benefits Liability** (checkbox)
   - Fixed $500,000 limit
   - Number of Employees field (required)
5. **Employment Practices Liability** (checkbox)
   - Fixed $100,000 limits, $5,000 deductible
6. **Stop Gap (OH)** (checkbox - Ohio only)
   - Limit dropdown
   - Ohio Only Payroll field
7. **Hired/Non-Owned Autos** (checkbox)
8. **Liquor Liability** (checkbox - state-specific)
   - Different sections for Indiana/Ohio vs Illinois
   - Multiple business type options (Manufacturers, Restaurants, Package Stores, Clubs)
   - Liquor sales fields for each type
9. **IL Contractors - Home Repair & Remodeling** (checkbox - Illinois only)
   - Fixed $10,000 limit

## Key Business Logic Patterns

### State-Specific Logic
- **Ohio**: Stop Gap coverage available after specific effective date
- **Indiana/Ohio**: Uses one liquor liability format
- **Illinois**: Uses different liquor liability format and contractors coverage
- **Cyber Liability**: Availability depends on state/company combination

### Dynamic Field Interactions
- Program Type triggers popup for "Preferred" selection (value "55")
- General Liability Enhancement affects multiple fields
- Occurrence Liability Limit drives multiple dependent limits
- Checkbox selections show/hide related data entry fields
- Liquor liability sub-types show specific sales fields

### Validation Requirements
- Required fields marked with asterisk (*)
- Numeric-only fields for employee counts, payroll, sales
- Currency formatting for sales fields
- Cross-field dependencies (enhancement selections affect availability)

## Integration Points
- Uses QuickQuoteHelperClass for dropdown population
- Integrates with CGL-specific helper classes
- Connects to JavaScript functions in VrCgl.js
- Links to external help documents via configuration

## Endorsement Candidates
Based on checkbox patterns and complexity, these appear to be endorsement-type coverages:
1. General Liability Enhancement Endorsement
2. General Liability PLUS Enhancement Endorsement  
3. Contractors General Liability Enhancement
4. Manufacturers General Liability Enhancement
5. Cyber Liability
6. Employment Practices Liability
7. Condo Directors and Officers
8. Stop Gap (OH)
9. Liquor Liability (various types)
10. IL Contractors - Home Repair & Remodeling

## Analysis Status
- ✅ UI structure discovered
- ✅ Main business logic patterns identified
- ✅ State-specific variations documented
- 🔄 Need to extract complete dropdown options
- 🔄 Need to analyze helper class logic
- 🔄 Need to identify cross-module dependencies