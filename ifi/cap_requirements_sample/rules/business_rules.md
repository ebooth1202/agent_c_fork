# Business Rules (BR-XXX)

## Overview

Business rules define the policies, requirements, and business logic that govern the CAP Line of Business. These rules represent the "WHY" - the business rationale and requirements that must be met.

Each business rule references the validation rule(s) (RUL-XXX) or system logic that enforces it, providing complete traceability from business requirement to technical implementation.

---

## BR-001: Combined Limit Application

**Rule:** A single user selection on the Coverage Page sets Liability, Uninsured Motorist (UM), and Underinsured Motorist (UIM) coverages to the same limit value.

**Purpose:** Simplifies coverage selection for single-state (non-multistate) quotes by eliminating the need for three separate dropdown selections. This reduces user effort and minimizes data entry errors while ensuring consistent coverage limits across all three coverage types.

**When Applied:** Non-multistate CAP quotes only. Multistate-capable quotes use separate mode (see BR-002).

**Enforcement:** RUL-001: Required Field Validation (Liability/UM/UIM) ensures user selects a limit before proceeding. System automatically applies selected limit to all three coverages upon save.

**Applied To:**
- COV-001: Liability / UM / UIM Limit (Combined Mode)

---

## BR-004: UM Limit Cannot Exceed Liability

**Rule:** Uninsured Motorist (UM) limit selection cannot be higher than the Liability limit selection in separate mode quotes.

**Purpose:** Ensures compliance with underwriting guidelines and insurance regulations. UM coverage is designed to match or supplement Liability coverage, not exceed it. Allowing UM to exceed Liability would create inconsistent coverage structure and potential regulatory issues.

**When Applied:** Multistate-capable CAP quotes using separate mode for Liability, UM, and UIM selections.

**Enforcement:** RUL-002: UM Cross-Field Validation compares UM limit against Liability limit on save. If UM > Liability, validation error displays and UM dropdown is highlighted red. User must adjust UM limit to proceed.

**Applied To:**
- COV-002: Liability Limit (Separate Mode)
- COV-003: UM Limit (Separate Mode)

---

## BR-011: UMPD Deductible Required When Coverage Selected

**Rule:** If Indiana UMPD (Uninsured Motorist Property Damage) coverage checkbox is selected, user must select a deductible option ($0 or $300) before saving.

**Purpose:** Ensures complete UMPD configuration before quote proceeds to rating. UMPD coverage requires deductible selection to determine premium tier. Incomplete configuration would block rating calculation and create quote processing errors.

**When Applied:** Indiana CAP quotes only, when UMPD coverage checkbox is checked.

**Enforcement:** RUL-003: UMPD Deductible Required validates that deductible dropdown (COV-007) has a selected value when UMPD checkbox (COV-006) is checked. Validation error displays if checkbox checked but deductible blank.

**Applied To:**
- COV-006: UMPD Coverage (Indiana)
- COV-007: UMPD Deductible Options (Indiana)

---

## BR-020: VIN Required for All Vehicles

**Rule:** Every vehicle added to a CAP quote must have a Vehicle Identification Number (VIN) entered.

**Purpose:** VIN is essential for:
- Unique vehicle identification and tracking
- Accurate rating through VIN lookup (retrieves class code, RACA symbols, vehicle details)
- Policy issuance and documentation
- Claims processing and vehicle verification

Without VIN, system cannot accurately rate the vehicle, and policy cannot be issued.

**When Applied:** All CAP quotes, all states (Indiana, Illinois, Ohio), all vehicle types.

**Enforcement:** RUL-007: VIN Number Required validates VIN field is not blank and is exactly 17 characters before allowing vehicle save. User cannot proceed without entering valid VIN.

**Applied To:**
- VEH-001: VIN Number Entry

---

## BR-022: Class Code Essential for Rating

**Rule:** Every vehicle on a CAP quote must have a valid class code to proceed to rating and premium calculation.

**Purpose:** Class code is the primary rating factor for commercial auto vehicles. It determines:
- Rate tier and base premium
- Premium multipliers and factors
- Coverage eligibility and restrictions
- Underwriting guidelines application

Without valid class code, system cannot calculate premium, and quote cannot be rated or bound.

**When Applied:** All CAP quotes, all states, all vehicles.

**Enforcement:** RUL-008: Class Code Validation checks that class code field (APP-009) is populated after VIN lookup integration executes. If class code is empty due to VIN lookup failure, validation error displays. User must verify VIN accuracy or manually enter vehicle details.

**VIN Lookup Relationship:** BR-021: VIN Lookup Executes on Application Page triggers automatic class code population via VIN lookup integration (APP-003). If lookup succeeds, class code auto-populates and this validation passes. If lookup fails, validation error triggers and user must resolve.

**Applied To:**
- APP-009: Class Code (Auto-Populated)
- VEH-001: VIN Number Entry (source of VIN for lookup)

---

## Business Rule Summary

| Rule ID | Rule Name | Purpose | Enforcement | Applied To |
|---------|-----------|---------|-------------|------------|
| BR-001 | Combined Limit Application | Simplify coverage selection for non-multistate quotes | RUL-001 | COV-001 |
| BR-004 | UM Limit Cannot Exceed Liability | Regulatory compliance, underwriting guidelines | RUL-002 | COV-002, COV-003 |
| BR-011 | UMPD Deductible Required When Coverage Selected | Ensure complete UMPD configuration | RUL-003 | COV-006, COV-007 |
| BR-020 | VIN Required for All Vehicles | Vehicle identification, rating, policy issuance | RUL-007 | VEH-001 |
| BR-022 | Class Code Essential for Rating | Enable premium calculation, determine rate tier | RUL-008 | APP-009, VEH-001 |
