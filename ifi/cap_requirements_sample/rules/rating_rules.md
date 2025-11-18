# Rating & Calculation Rules (RAT-XXX)

## Overview

Rating and calculation rules define how the system calculates premiums, applies rating factors, and determines quote pricing. These rules describe the rating logic, premium calculations, and calculation adjustments that affect the final quote total.

---

## RAT-004: UMPD Premium Calculation

**Rule Type:** Premium Calculation

**Business Context:** Indiana UMPD (Uninsured Motorist Property Damage) coverage premium varies based on selected deductible option.

**Purpose:** Calculate UMPD premium and add to total quote premium for Indiana policies when UMPD coverage is selected.

**Calculation Logic:**

**Input Fields:**
- COV-006: UMPD Coverage (Indiana) - Checkbox determines if UMPD is included
- COV-007: UMPD Deductible Options (Indiana) - Selected deductible ($0 or $300)

**Premium Determination:**
- **$0 Deductible (No Deductible):** Higher premium tier
  - Full UMPD coverage with no out-of-pocket deductible for policyholder
  - System applies higher premium rate from rating table
- **$300 Deductible:** Lower premium tier
  - Policyholder pays first $300 of property damage claim
  - System applies lower premium rate from rating table (reflects reduced risk to insurer)

**Rating Table Lookup:**
System uses deductible value (0 or 300) to look up appropriate UMPD premium rate from Indiana UMPD rating tables. Premium rate varies by:
- Selected deductible
- Vehicle class
- Other rating factors

**Output:** UMPD premium amount added to quote total premium

**Applied To:**
- COV-006: UMPD Coverage (Indiana)
- COV-007: UMPD Deductible Options (Indiana)

**Critical for:** Accurate total premium calculation for Indiana CAP quotes with UMPD coverage

---

## RAT-010: Vehicle Premium Calculation

**Rule Type:** Premium Calculation

**Business Context:** Each vehicle on a CAP quote requires individual premium calculation based on class code and coverage selections.

**Purpose:** Calculate base vehicle premium using class code as primary rating factor. This is the foundation for all vehicle-related premium charges.

**Calculation Logic:**

**Primary Input:**
- APP-009: Class Code (Auto-Populated from VIN lookup)

**Class Code Determination:**
- VIN lookup integration (APP-003) retrieves class code from external service
- Class code is derived from 8-dropdown class code calculation method (if VIN lookup fails):
  - VEH-002: Vehicle Rating Type
  - VEH-003: Use Code
  - VEH-004: Operator
  - VEH-005: Operator Type
  - VEH-006: Trailer Type
  - VEH-007: Radius
  - VEH-008: Secondary Class
  - VEH-009: Secondary Class Type

**Rating Process:**
1. System uses class code value to look up base rate from commercial auto rating tables
2. Different class codes have significantly different premium rates based on:
   - Vehicle use (Private Passenger, Service, Commercial, Retail, etc.)
   - Operator type (Individual, Employee, Other)
   - Radius of operation (Local, Intermediate, Long Distance)
   - Other classification factors

3. Base rate is multiplied by exposure factors (e.g., vehicle value, coverage limits)

**Output:** Base vehicle premium (before coverage-specific charges)

**Downstream Calculations:**
Base vehicle premium serves as foundation for:
- RAT-011: Physical Damage Premium Calculation (Comp/Collision)
- Other vehicle-specific premium charges
- Total vehicle premium (sum of all charges for this vehicle)

**Critical Dependency:** Without valid class code, vehicle cannot be rated. BR-022: Class Code Essential for Rating and RUL-008: Class Code Validation ensure class code exists before rating.

**Applied To:**
- APP-009: Class Code (Auto-Populated)
- VEH-001: VIN Number Entry (source of VIN for class code lookup)

**Impact on Quote:** Primary vehicle rating factor - class code change can significantly alter premium

---

## RAT-011: Physical Damage Premium Calculation

**Rule Type:** Premium Calculation

**Business Context:** Comprehensive and Collision coverage premiums are calculated using RACA (Research and Actuarial Association) symbols retrieved from VIN lookup.

**Purpose:** Calculate physical damage (Comprehensive and Collision) premiums based on vehicle risk factors represented by RACA symbols.

**Calculation Logic:**

**Input Fields:**
- APP-018: RACA Comprehensive Symbol (Auto-Populated from VIN lookup)
- APP-019: RACA Collision Symbol (Auto-Populated from VIN lookup)
- VEH-010: Comprehensive Coverage (user selection)
- VEH-011: Comprehensive Deductible (user selection)
- VEH-012: Collision Coverage (user selection)
- VEH-013: Collision Deductible (user selection)

**RACA Symbol Rating:**
- **Symbol Range:** Typically 1 (lowest risk) to higher numbers (higher risk)
- **Higher Symbol = Higher Premium:** Vehicles with higher RACA symbols have higher theft/damage risk, resulting in higher premiums
- **Symbol-Specific Rates:** Each symbol corresponds to specific premium factor in rating tables

**Comprehensive Premium Calculation:**
1. System uses RACA Comprehensive Symbol (APP-018) to look up Comp premium factor
2. Factor is adjusted based on selected Comprehensive Deductible (VEH-011):
   - Lower deductible = Higher premium (more coverage, less policyholder responsibility)
   - Higher deductible = Lower premium (less coverage, more policyholder responsibility)
3. Result: Comprehensive coverage premium for this vehicle

**Collision Premium Calculation:**
1. System uses RACA Collision Symbol (APP-019) to look up Collision premium factor
2. Factor is adjusted based on selected Collision Deductible (VEH-013):
   - Lower deductible = Higher premium
   - Higher deductible = Lower premium
3. Result: Collision coverage premium for this vehicle

**Example Impact:**
- Vehicle A: RACA Comp Symbol 2, Coll Symbol 3 → Lower physical damage premium
- Vehicle B: RACA Comp Symbol 5, Coll Symbol 8 → Higher physical damage premium (same deductibles)

**Output:** Combined Comprehensive + Collision premium for vehicle

**Critical Dependency:** RACA symbols must be populated via VIN lookup (APP-003) for accurate rating. If VIN lookup fails, symbols may be missing and physical damage premium calculation impacted.

**Applied To:**
- APP-018: RACA Comprehensive Symbol
- APP-019: RACA Collision Symbol
- VEH-001: VIN Number Entry (source of VIN for RACA symbol lookup)
- VEH-010 through VEH-013: Coverage and deductible selections

**Impact on Quote:** Physical damage premiums can be significant portion of total vehicle premium, especially for high-value or high-risk vehicles

---

## Rating Rule Summary

| Rule ID | Rule Name | Input Fields | Output | Impact |
|---------|-----------|--------------|--------|--------|
| RAT-004 | UMPD Premium Calculation | COV-006, COV-007 | UMPD premium | Added to total premium for IN quotes |
| RAT-010 | Vehicle Premium Calculation | APP-009 (Class Code) | Base vehicle premium | Foundation for all vehicle charges |
| RAT-011 | Physical Damage Premium Calculation | APP-018, APP-019, VEH-010-013 | Comp + Coll premium | Significant portion of vehicle premium |
