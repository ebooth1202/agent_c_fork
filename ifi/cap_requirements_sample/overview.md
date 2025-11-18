# CAP (Commercial Auto Policy) Requirements Documentation

**Line of Business:** CAP  
**Document Type:** Complete Requirements Specification  
**Version:** 2.0 (Sample)  
**Date:** 2024-12-19

---

## Overview

### Purpose
This document provides complete requirements for the CAP Line of Business, organized by page workflow. Each requirement is assigned a unique identifier for traceability and cross-referencing.

**Note:** This is a sample document containing 4 example requirements to demonstrate the format and structure. The complete CAP requirements document will include all Coverage Page, Vehicles Page, Drivers Page, and Application Page fields.

### Page Workflow
New quote workflow follows this sequence:

```
Coverage Page → Vehicles Page → Drivers Page → Application Page
```

Users start on the **Coverage Page** to configure policy-level coverages, endorsements, and specialized coverages. After completing coverage selections, users navigate to the **Vehicles Page** to add vehicles and configure vehicle-level details. Next, users proceed to the **Drivers Page** to add drivers. Finally, users reach the **Application Page** where final validation occurs, VIN lookup executes, ISO symbols are configured, and the quote is ready for rating.

---

## ID Key (All Prefixes Explained)

### Page-Based Prefixes

| Prefix | Page | Description |
|--------|------|-------------|
| **COV-XXX** | Coverage Page | Policy-level coverages, endorsements, specialized coverages |
| **VEH-XXX** | Vehicles Page | Vehicle entry, VIN number, class code calculation, vehicle-level coverages |
| **DRV-XXX** | Drivers Page | Driver information, license details |
| **APP-XXX** | Application Page | Final consolidation, VIN lookup, ISO symbols, validation |

### Cross-Cutting Prefixes

| Prefix | Category | Description |
|--------|----------|-------------|
| **RUL-XXX** | Validation Rules | Cross-field validation, business rule enforcement |
| **RAT-XXX** | Rating/Calculation | Premium calculations, deductible minimums, rating logic |
| **INT-XXX** | Integration | VIN lookup, RACA symbols, external API calls |
| **NAV-XXX** | Navigation/Workflow | Page transitions, button behavior, workflow routing |

---

## Dependency Types

### Parent Dependencies
**Parent dependencies** are fields or conditions that must exist or be satisfied BEFORE this field can function properly.

- **Intra-Page:** Field on the same page that must be set first (e.g., Enhancement Endorsement checkbox must be checked before Blanket Waiver can be selected)
- **Inter-Page:** Field on a prior page that affects this field (e.g., Coverage Page selection affects Application Page validation)

### Child Dependencies
**Child dependencies** are fields or functions that are affected BY this field.

- **Intra-Page:** Fields on the same page that this field reveals or affects (e.g., checking a parent checkbox reveals sub-fields)
- **Inter-Page:** Fields on later pages that this field affects (downstream impacts)

---

## How to Read This Document

### ID-First Format
All requirement references use **ID-first format**: `ID-XXX: Requirement Name`

**Examples:**
- COV-001: Liability / UM / UIM Limit (Combined Mode)
- VEH-001: VIN Number Entry
- APP-003: VIN Lookup Integration
- RUL-001: Required Field Validation
- RAT-010: Vehicle Premium Calculation

### Document Organization
Requirements are organized by the page where they appear in the quote workflow:

1. **Coverage Page** - Policy-level coverage configurations
2. **Vehicles Page** - Vehicle entry and vehicle-level settings
3. **Drivers Page** - Driver information entry
4. **Application Page** - Final validation, lookups, and quote completion
5. **Rules** - Consolidated validation, rating, integration, and navigation rules

### Parent-Child Grouping
When a field has progressive disclosure children (checkbox reveals sub-fields), the child IDs immediately follow the parent ID:

- COV-006: UMPD Coverage (Indiana) - Parent checkbox
- COV-007: UMPD Deductible Options (Indiana) - Child revealed by COV-006

This ID proximity makes parent-child relationships visually clear.

---

## Sample Contents

This sample document includes:

### Coverage Page Examples
- **COV-001:** Liability / UM / UIM Limit (Combined Mode) - Root-level field with downstream impacts
- **COV-006:** UMPD Coverage (Indiana) - Parent checkbox with progressive disclosure
- **COV-007:** UMPD Deductible Options (Indiana) - Child field revealed by COV-006

### Vehicles Page Example
- **VEH-001:** VIN Number Entry - Vehicle field with extensive downstream VIN lookup impacts

These examples demonstrate:
- Root-level fields with no parents
- Parent-child progressive disclosure relationships
- Downstream impacts across multiple pages
- Validation rules and alerts
- State-specific variations
- Business rules
- Rating and calculation impacts
- Integration points (VIN lookup)

---

## Complete Document

The full CAP requirements document will include all fields from:
- Coverage Page (~30 requirements)
- Vehicles Page (~15 requirements)
- Drivers Page (~5 requirements)
- Application Page (~20 requirements)
- Rules section with consolidated RUL-XXX, RAT-XXX, INT-XXX, and NAV-XXX entries
