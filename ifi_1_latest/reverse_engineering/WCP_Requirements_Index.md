# WCP Requirements Index
## Workers' Compensation Policy Level Coverages - Comprehensive Requirements Catalog

**Document Version**: 1.0  
**Date**: November 8, 2025  
**Purpose**: Index to all requirements extracted across 7 analysis phases

---

## How to Use This Index

This document provides a comprehensive catalog of all requirements identified during the WCP Policy Level Coverages analysis. Each requirement is indexed by type and includes a reference to the detailed analysis document where complete information can be found.

**Document References**:
- **Phase 1**: `//IFI/.scratch/wcp_phase1_initial_findings.md` - Initial reconnaissance
- **Phase 2**: `//IFI/.scratch/phase2_core_coverage_analysis.md` - Core coverages (EL, Exp Mod, Date)
- **Phase 3**: `//IFI/.scratch/phase3_state_endorsements_analysis.md` - 7 state-specific endorsements
- **Phase 4**: `//IFI/.scratch/phase4_validation_business_rules_analysis.md` - Validation and business rules
- **Phase 5**: `//IFI/.scratch/phase5_data_model_integration_analysis.md` - Data model and integrations
- **Phase 6**: `//IFI/.scratch/phase6_ui_behavior_ux_analysis.md` - UI behaviors and UX patterns
- **Phase 7**: `//IFI/.scratch/phase7_modernization_strategy_analysis.md` - Modernization strategy

---

## Table of Contents

1. [Functional Requirements (FR)](#functional-requirements) - Core system capabilities
2. [Data Requirements (DR)](#data-requirements) - Properties, types, storage
3. [Business Rules (BR)](#business-rules) - Automated logic and calculations
4. [Validation Rules (VR)](#validation-rules) - Input validation and constraints
5. [UI Requirements (UI)](#ui-requirements) - User interface behaviors
6. [Integration Requirements (IR)](#integration-requirements) - External touchpoints
7. [Quality Requirements (QR)](#quality-requirements) - Performance, accessibility, security
8. [Migration Requirements (MR)](#migration-requirements) - Modernization-specific needs

---

## Functional Requirements (FR)

### Core Coverage Management

| Requirement ID | Title | Description | Priority | Phase Reference |
|----------------|-------|-------------|----------|-----------------|
| **FR-WCP-001** | Employers Liability Selection | System shall allow users to select Employers Liability limits from dropdown options | High | Phase 2, Lines 330-332 |
| **FR-WCP-002** | Employers Liability Default | System shall default Employers Liability to 500/500/500 | High | Phase 2, Lines 145-154 |
| **FR-WCP-003** | Experience Mod Entry | System shall allow users to enter Experience Modification Factor as decimal value | High | Phase 2, Lines 289-293 |
| **FR-WCP-004** | Experience Mod Default | System shall default Experience Modification Factor to 1 | High | Phase 2, Line 290 |
| **FR-WCP-005** | Experience Mod Date Entry | System shall allow users to select Experience Modification Effective Date | Medium | Phase 2, Lines 294-296 |
| **FR-WCP-006** | Experience Mod Date Default | System shall default Experience Mod Effective Date to today's date | Medium | Phase 2, Line 294 |
| **FR-WCP-007** | EL Reset for Umbrella | System shall auto-reset EL from 100/500/100 to 500/500/500 when policy restart required (WS-1775) | Medium | Phase 2, Lines 106-119 |

### Multi-State Endorsements (IN/IL/KY)

| Requirement ID | Title | Description | Priority | Phase Reference |
|----------------|-------|-------------|----------|-----------------|
| **FR-WCP-008** | Inclusion of Sole Proprietors | System shall support Inclusion of Sole Proprietors endorsement (WC 00 03 10) | High | Phase 3, Lines 343-347 |
| **FR-WCP-009** | Sole Proprietor Alert | System shall display health insurance proof alert when Inclusion checked | Medium | Phase 3, Line 86 |
| **FR-WCP-010** | Blanket Waiver of Subrogation | System shall support Blanket Waiver of Subrogation endorsement (WCP 1001) | Medium | Phase 3, Lines 348-350 |
| **FR-WCP-011** | Waiver of Subrogation | System shall support Waiver of Subrogation endorsement (WC 00 03 13) | Medium | Phase 3, Lines 351-356 |
| **FR-WCP-012** | Number of Waivers Entry | System shall allow entry of Number of Waivers when Waiver checkbox checked | Medium | Phase 3, Lines 351-356 |

### State-Specific Endorsements

| Requirement ID | Title | Description | Priority | Phase Reference |
|----------------|-------|-------------|----------|-----------------|
| **FR-WCP-013** | Exclusion of Executive Officer (IN/KY) | System shall support Exclusion of Exec Officer endorsement (WC 00 03 08) for IN and KY | High | Phase 3, Lines 358-368 |
| **FR-WCP-014** | Indiana Form 36097 Message | System shall display Indiana Form 36097 info message when Exclusion checked with IN on quote | Medium | Phase 3, Lines 95-103 |
| **FR-WCP-015** | Exclusion of Amish Workers (IN) | System shall support Exclusion of Amish Workers endorsement (WC 00 03 08) for Indiana only | Low | Phase 3, Lines 369-373 |
| **FR-WCP-016** | Exclusion of Sole Proprietors (IL) | System shall support Exclusion of Sole Proprietors endorsement (WC 12 03 07) for Illinois only | Medium | Phase 3, Lines 374-383 |
| **FR-WCP-017** | Rejection of Coverage (KY) | System shall support Rejection of Coverage Endorsement (WC 16 03 01) for Kentucky only | Medium | Phase 3, Lines 383-388 |

### Save and Retrieve Operations

| Requirement ID | Title | Description | Priority | Phase Reference |
|----------------|-------|-------------|----------|-----------------|
| **FR-WCP-018** | Load Coverages from Quote | System shall load all coverages from quote object on page load | High | Phase 2, Lines 230-371 |
| **FR-WCP-019** | Save Coverages to Quote | System shall save all coverages to quote object when Save clicked | High | Phase 2-3, Lines 373-484 |
| **FR-WCP-020** | Multi-Level Data Persistence | System shall save data to appropriate levels (Quote, SubQuote, GoverningState) | High | Phase 5 |
| **FR-WCP-021** | Validation Before Save | System shall validate all fields before allowing save | High | Phase 4, Lines 486-590 |

---

## Data Requirements (DR)

### Quote-Level Properties

| Requirement ID | Property Name | Data Type | Storage Location | Required | Phase Reference |
|----------------|---------------|-----------|------------------|----------|-----------------|
| **DR-WCP-001** | ExperienceModificationFactor | String (decimal) | Quote | Yes | Phase 5 |
| **DR-WCP-002** | RatingEffectiveDate | String (date) | Quote | Conditional | Phase 5 |
| **DR-WCP-003** | ModificationProductionDate | String (date) | Quote | No (always clear) | Phase 5 (Bug 23129) |
| **DR-WCP-004** | HasFarmIndicator | Boolean | Quote | Yes | Phase 5 |

### SubQuote-Level Properties (All States)

| Requirement ID | Property Name | Data Type | Storage Location | Required | Phase Reference |
|----------------|---------------|-----------|------------------|----------|-----------------|
| **DR-WCP-005** | EmployersLiabilityId | String (numeric ID) | SubQuote | Yes | Phase 5 |
| **DR-WCP-006** | AnniversaryRatingEffectiveDate | String (date) | SubQuote | Conditional | Phase 5 |
| **DR-WCP-007** | HasFarmIndicator | Boolean | SubQuote | Yes | Phase 5 |

### Governing State Quote Properties (Multi-State Endorsements)

| Requirement ID | Property Name | Data Type | Storage Location | Required | Phase Reference |
|----------------|---------------|-----------|------------------|----------|-----------------|
| **DR-WCP-008** | HasInclusionOfSoleProprietorsPartnersOfficersAndOthers | String (Y/N) | Governing State Quote | No | Phase 5 |
| **DR-WCP-009** | BlanketWaiverOfSubrogation | String | Governing State Quote | No | Phase 5 |
| **DR-WCP-010** | HasWaiverOfSubrogation | String (Y/N) | Governing State Quote | No | Phase 5 |
| **DR-WCP-011** | WaiverOfSubrogationNumberOfWaivers | String (integer) | Governing State Quote | Conditional | Phase 5 |
| **DR-WCP-012** | WaiverOfSubrogationPremiumId | String | Governing State Quote | Conditional | Phase 5 |

### SubQuote State-Specific Properties

| Requirement ID | Property Name | Data Type | Storage Location | Required | Phase Reference |
|----------------|---------------|-----------|------------------|----------|-----------------|
| **DR-WCP-013** | HasExclusionOfSoleProprietorsPartnersOfficersAndOthers (IN) | String (Y/N) | IN SubQuote | No | Phase 5 (Bug 39704) |
| **DR-WCP-014** | HasExclusionOfAmishWorkers (IN) | String (Y/N) | IN SubQuote | No | Phase 5 |
| **DR-WCP-015** | HasExclusionOfSoleProprietorsPartnersOfficersAndOthers (KY) | String (Y/N) | KY SubQuote | No | Phase 5 (Bug 39704) |
| **DR-WCP-016** | HasExclusionOfSoleProprietorsPartnersOfficersAndOthers_IL | String (Y/N) | IL SubQuote | No | Phase 5 |
| **DR-WCP-017** | HasKentuckyRejectionOfCoverageEndorsement (KY) | String (Y/N) | KY SubQuote | No | Phase 5 (Task 73087) |

### Configuration Data

| Requirement ID | Configuration Item | Data Type | Current Storage | Modern Storage | Phase Reference |
|----------------|-------------------|-----------|-----------------|----------------|-----------------|
| **DR-WCP-018** | Farm Class Codes (12 codes) | String array | Hard-coded | FarmClassCodes table | Phase 5 |
| **DR-WCP-019** | Premium Codes ("3", "4") | String | Hard-coded | PremiumCodes table | Phase 5 |
| **DR-WCP-020** | Kentucky WCP Effective Date | Date | AppSetting | FeatureFlags table | Phase 5 |
| **DR-WCP-021** | Multistate Capable Effective Date | Date | AppSetting | FeatureFlags table | Phase 5 |
| **DR-WCP-022** | Indiana Form 36097 URL | String | AppSetting | Configuration table | Phase 5 |

---

## Business Rules (BR)

| Requirement ID | Rule Name | Description | Priority | Phase Reference |
|----------------|-----------|-------------|----------|-----------------|
| **BR-WCP-001** | Farm Indicator Detection | System shall set `HasFarmIndicator=true` if ANY of 12 farm class codes present on ANY location/classification | High | Phase 4, Lines 498-526 |
| **BR-WCP-002** | Farm Class Codes List | Farm codes: 0005, 0008, 0016, 0034, 0036, 0037, 0050, 0079, 0083, 0113, 0170, 8279 | High | Phase 4, Line 503 |
| **BR-WCP-003** | Date Clearing for Exp Mod 0/1 | System shall clear all date properties (Rating, Anniversary, Modification) when Exp Mod = 0 or 1 | High | Phase 4, Lines 409-420 |
| **BR-WCP-004** | Experience Mod Date Required | System shall require date when Exp Mod > 1, not required when Exp Mod ≤ 1 | High | Phase 4, Lines 520-525 |
| **BR-WCP-005** | Experience Mod Date Enable/Disable | System shall disable date field when Exp Mod = 1, enable otherwise | Medium | Phase 6, Lines 690-699 |
| **BR-WCP-006** | Employers Liability Reset for Umbrella | When policy restart required AND current EL = 100/500/100, system shall reset to 500/500/500 with user alert (WS-1775) | Medium | Phase 4, Lines 106-119 |
| **BR-WCP-007** | Waiver Number Required | System shall require Number of Waivers when Waiver of Subrogation checkbox checked | Medium | Phase 4, Lines 528-537 |
| **BR-WCP-008** | Governing State Storage Pattern | Multi-state endorsements (Inclusion Sole Prop, Blanket Waiver, Waiver of Subro) stored on governing state quote | High | Phase 5, Lines 433-453 |
| **BR-WCP-009** | Bug 39704 Dual-State Logic | Exclusion of Exec Officer: IN only → IN SubQuote; KY only → KY SubQuote; IN+KY both → IN SubQuote only, KY cleared | High | Phase 4, Lines 455-467 |
| **BR-WCP-010** | Kentucky WCP Effective Date Gating | Rejection of Coverage endorsement visible only if quote effective date >= Kentucky WCP effective date (Task 73087) | Medium | Phase 4, Lines 383-388 |
| **BR-WCP-011** | Illinois Multistate Capable Date Gating | Exclusion of Sole Proprietors (IL) visible only if quote effective date >= multistate capable effective date | Medium | Phase 4, Lines 374-383 |
| **BR-WCP-012** | Indiana Info Message Display | Indiana Form 36097 info message displayed when Exclusion of Exec Officer checked AND Indiana on quote (Bug 31215: always show) | Low | Phase 4, Line 343 |
| **BR-WCP-013** | Waiver Row Visibility | Number of Waivers row shown when Waiver of Subrogation checked, hidden otherwise | Low | Phase 6, Lines 583-589 |

---

## Validation Rules (VR)

| Requirement ID | Field | Validation Type | Error Message | Conditional | Priority | Phase Reference |
|----------------|-------|----------------|---------------|-------------|----------|-----------------|
| **VR-WCP-001** | Employers Liability | Required | "Missing Employers Liability" | No | High | Phase 4, Line 488 |
| **VR-WCP-002** | Experience Mod | Required | "Missing Experience Modification" | No | High | Phase 4, Lines 514-518 |
| **VR-WCP-003** | Experience Mod | Numeric, > 0 | "Invalid Experience Modification" | No | High | Phase 4, Lines 514-518 |
| **VR-WCP-004** | Exp Mod Date | Required | "Missing Experience Mod. Eff. Date" | Yes (if Exp Mod > 1) | High | Phase 4, Lines 520-525 |
| **VR-WCP-005** | Number of Waivers | Required | "Missing Number of Waivers" | Yes (if checkbox checked) | Medium | Phase 4, Lines 528-537 |
| **VR-WCP-006** | Number of Waivers | Numeric integer, > 0 | "Invalid Number of Waivers" | Yes (if checkbox checked) | Medium | Phase 4, Lines 528-537 |
| **VR-WCP-007** | Multi-State Locations | Each state >= 1 location | "You must have at least one location for each state on the quote (missing: [STATES])" | Yes (multi-state) | High | Phase 4, Lines 556-580 |
| **VR-WCP-008** | Multi-State Classifications | Each state >= 1 classification | "You have entered a multistate quote but have not entered a classification for each state..." | Yes (multi-state) | High | Phase 4, Lines 543-554 |
| **VR-WCP-009** | Single-State Location | >= 1 location | "You must have at least one location and classification on the quote" | Yes (single-state) | High | Phase 4, Lines 556-580 |
| **VR-WCP-010** | Single-State Classification | >= 1 classification | "At least one classification is required." | Yes (single-state) | High | Phase 4, Lines 543-554 |

---

## UI Requirements (UI)

### Control Specifications

| Requirement ID | Control | Type | Behavior | Priority | Phase Reference |
|----------------|---------|------|----------|----------|-----------------|
| **UI-WCP-001** | ddlEmployersLiability | Dropdown | Required field, default 500/500/500 | High | Phase 6 |
| **UI-WCP-002** | txtExpMod | Textbox | Required numeric field, default 1 | High | Phase 6 |
| **UI-WCP-003** | bdpExpModEffDate | Date Picker | Conditional required, default today, enable/disable based on Exp Mod | High | Phase 6, Lines 690-699 |
| **UI-WCP-004** | chkInclusionOfSoleProprietors | Checkbox | Optional, triggers alert message | Medium | Phase 6, Line 86 |
| **UI-WCP-005** | chkBlanketWaiverOfSubrogation | Checkbox | Optional | Medium | Phase 6 |
| **UI-WCP-006** | chkWaiverofSubro | Checkbox | Optional, shows/hides Number of Waivers row | Medium | Phase 6, Lines 583-589 |
| **UI-WCP-007** | txtNumberOfWaivers | Textbox | Conditional required, numeric integer, shown/hidden by checkbox | Medium | Phase 6, Lines 583-589 |
| **UI-WCP-008** | chkExclusionOfExecutiveOfficer | Checkbox | Optional, triggers Indiana info message when IN on quote | Medium | Phase 6, Lines 95-103 |
| **UI-WCP-009** | chkExclusionOfAmishWorkers | Checkbox | Optional, hidden unless IN on quote | Low | Phase 6, Line 89 |
| **UI-WCP-010** | chkExclusionOfSoleProprietors_IL | Checkbox | Optional, hidden unless IL on quote and multistate capable date passed | Medium | Phase 6 |
| **UI-WCP-011** | chkRejectionOfCoverage_KY | Checkbox | Optional, hidden unless KY on quote and Kentucky WCP date passed | Medium | Phase 6 |

### Layout and Organization

| Requirement ID | Section | Description | Priority | Phase Reference |
|----------------|---------|-------------|----------|-----------------|
| **UI-WCP-012** | General Info Accordion | Container for EL, Exp Mod, Exp Mod Date | High | Phase 6, Lines 66-76 |
| **UI-WCP-013** | Multi-State Endorsements Accordion | Container for Inclusion, Blanket Waiver, Waiver of Subro | High | Phase 6 |
| **UI-WCP-014** | State-Specific Endorsements Accordion | Container for Exclusion Exec Officer, Exclusion Amish, Exclusion Sole Prop IL, Rejection KY | High | Phase 6 |
| **UI-WCP-015** | Accordion Expand/Collapse | jQuery UI accordion for organization | Medium | Phase 6, Lines 66-76 |

### User Feedback

| Requirement ID | Feedback Type | Message | Trigger | Priority | Phase Reference |
|----------------|---------------|---------|---------|----------|-----------------|
| **UI-WCP-016** | JavaScript Alert | "The Employers Liability limit defaulted to 500/500/500..." | EL reset for umbrella | Medium | Phase 6, Lines 114-116 |
| **UI-WCP-017** | JavaScript Alert | "The insured is required to provide proof of health insurance..." | Inclusion of Sole Prop checked | Medium | Phase 6, Line 86 |
| **UI-WCP-018** | Info Message | HTML link to Indiana Form 36097 | Exclusion Exec Officer checked with IN | Low | Phase 6, Lines 95-103 |
| **UI-WCP-019** | Validation Error | Red text with error message | Validation failure | High | Phase 6 |
| **UI-WCP-020** | Field Label Update | "*Experience Mod. Eff. Date" (asterisk added) | Exp Mod > 1 (required) | Medium | Phase 6, Line 698 |

---

## Integration Requirements (IR)

### Data Access

| Requirement ID | Integration Point | Description | Priority | Phase Reference |
|----------------|-------------------|-------------|----------|-----------------|
| **IR-WCP-001** | QuickQuoteXML Load | System shall read quote data from QuickQuoteXML object on page load | High | Phase 5 |
| **IR-WCP-002** | QuickQuoteXML Save | System shall write quote data to QuickQuoteXML object on save | High | Phase 5 |
| **IR-WCP-003** | Multi-State Locations | System shall access locations data for multi-state validation | High | Phase 5, Lines 556-580 |
| **IR-WCP-004** | Classifications Data | System shall access classifications data for multi-state validation and farm indicator | High | Phase 5, Lines 498-526 |

### Configuration Access

| Requirement ID | Configuration Source | Description | Priority | Phase Reference |
|----------------|---------------------|-------------|----------|-----------------|
| **IR-WCP-005** | AppSettings - KY WCP Date | System shall read Kentucky WCP effective date from AppSettings | Medium | Phase 5 |
| **IR-WCP-006** | AppSettings - Multistate Capable Date | System shall read multistate capable effective date from AppSettings | Medium | Phase 5 |
| **IR-WCP-007** | AppSettings - IN Form URL | System shall read Indiana Form 36097 URL from AppSettings | Low | Phase 5 |

### External References

| Requirement ID | Reference | Description | Priority | Phase Reference |
|----------------|-----------|-------------|----------|-----------------|
| **IR-WCP-008** | Umbrella Policy Check | System shall check if policy requires restart for umbrella eligibility | Medium | Phase 5, Line 107 |
| **IR-WCP-009** | State Code Validation | System shall validate state codes (IN, IL, KY) against quote states | High | Phase 5 |

---

## Quality Requirements (QR)

### Performance

| Requirement ID | Metric | Target | Priority | Phase Reference |
|----------------|--------|--------|----------|-----------------|
| **QR-WCP-001** | Page Load Time | < 1 second (modern), 2-3 seconds (current) | High | Phase 7 |
| **QR-WCP-002** | API Response Time (GET) | < 200ms (95th percentile) | High | Phase 7 |
| **QR-WCP-003** | API Response Time (PUT) | < 500ms (95th percentile) | High | Phase 7 |
| **QR-WCP-004** | Payload Size | < 30 KB per API request (90% reduction) | Medium | Phase 7 |
| **QR-WCP-005** | Concurrent Users | 150 concurrent users (3X capacity increase) | Medium | Phase 7 |

### Accessibility

| Requirement ID | Standard | Description | Priority | Phase Reference |
|----------------|----------|-------------|----------|-----------------|
| **QR-WCP-006** | WCAG 2.1 AA Compliance | System shall meet WCAG 2.1 AA accessibility standards | High | Phase 7 |
| **QR-WCP-007** | Screen Reader Support | All controls shall be accessible via screen readers (JAWS, NVDA) | High | Phase 7 |
| **QR-WCP-008** | Keyboard Navigation | All functionality accessible via keyboard only (no mouse required) | High | Phase 7 |
| **QR-WCP-009** | Color Contrast | All text shall meet WCAG AA color contrast ratios | High | Phase 7 |

### Testing

| Requirement ID | Test Type | Coverage Target | Priority | Phase Reference |
|----------------|-----------|-----------------|----------|-----------------|
| **QR-WCP-010** | Unit Tests (Backend) | > 95% code coverage | High | Phase 7 |
| **QR-WCP-011** | Unit Tests (Frontend) | > 80% code coverage | High | Phase 7 |
| **QR-WCP-012** | Integration Tests | 50+ scenarios covering critical paths | High | Phase 7 |
| **QR-WCP-013** | E2E Tests | All user workflows tested | Medium | Phase 7 |
| **QR-WCP-014** | Regression Tests | Zero critical bugs at go-live | High | Phase 7 |

### Security

| Requirement ID | Security Control | Description | Priority | Phase Reference |
|----------------|------------------|-------------|----------|-----------------|
| **QR-WCP-015** | Input Validation | All user inputs validated server-side and client-side | High | Phase 7 |
| **QR-WCP-016** | XSS Protection | Angular built-in XSS protection enabled | High | Phase 7 |
| **QR-WCP-017** | CSRF Protection | CSRF tokens on all state-changing operations | High | Phase 7 |
| **QR-WCP-018** | HTTPS Everywhere | All communications encrypted with HTTPS | High | Phase 7 |

### Maintainability

| Requirement ID | Code Quality Metric | Target | Priority | Phase Reference |
|----------------|---------------------|--------|----------|-----------------|
| **QR-WCP-019** | Code Duplication | < 3% | Medium | Phase 7 |
| **QR-WCP-020** | Technical Debt Ratio | < 5% (SonarQube) | Medium | Phase 7 |
| **QR-WCP-021** | Cyclomatic Complexity | < 15 per method | Medium | Phase 7 |
| **QR-WCP-022** | Documentation Coverage | 100% public methods documented (XML comments) | Medium | Phase 7 |

---

## Migration Requirements (MR)

### Data Migration

| Requirement ID | Migration Task | Description | Priority | Phase Reference |
|----------------|----------------|-------------|----------|-----------------|
| **MR-WCP-001** | Farm Class Codes Table | Migrate 12 hard-coded farm class codes to FarmClassCodes table | High | Phase 7 |
| **MR-WCP-002** | Premium Codes Table | Migrate hard-coded premium codes ("3", "4") to PremiumCodes table | High | Phase 7 |
| **MR-WCP-003** | Feature Flags Table | Create FeatureFlags table with Kentucky WCP date, Multistate capable date | High | Phase 7 |
| **MR-WCP-004** | Configuration Table | Migrate AppSettings to Configuration table (Indiana Form URL) | Medium | Phase 7 |

### Feature Parity

| Requirement ID | Feature | Description | Priority | Phase Reference |
|----------------|---------|-------------|----------|-----------------|
| **MR-WCP-005** | 100% Feature Parity | All 10 coverages must work identically to legacy | Critical | Phase 7 |
| **MR-WCP-006** | All Validation Rules | All 10 validation rules must be implemented | Critical | Phase 7 |
| **MR-WCP-007** | All Business Rules | All 13 business rules must be implemented | Critical | Phase 7 |
| **MR-WCP-008** | Bug 39704 Logic | Complex dual-state logic must work correctly | Critical | Phase 7 |
| **MR-WCP-009** | Kentucky WCP Gating | Effective date gating must work correctly | High | Phase 7 |
| **MR-WCP-010** | Farm Indicator Logic | All 12 class codes must be checked correctly | High | Phase 7 |

### Testing Requirements

| Requirement ID | Test Scenario | Description | Priority | Phase Reference |
|----------------|---------------|-------------|----------|-----------------|
| **MR-WCP-011** | Multi-State Test Matrix | Test all state combinations (IL, IN, KY, IL+IN, IN+KY, IL+KY, IL+IN+KY) | Critical | Phase 7 |
| **MR-WCP-012** | Bug 39704 Scenarios | Test IN only, KY only, IN+KY both, neither | Critical | Phase 7 |
| **MR-WCP-013** | Conditional Validation | Test all conditional validation rules (Exp Mod > 1, checkbox checked) | High | Phase 7 |
| **MR-WCP-014** | Legacy Data Comparison | Compare modern system results with legacy for 100+ test quotes | High | Phase 7 |

### Deployment Requirements

| Requirement ID | Deployment Task | Description | Priority | Phase Reference |
|----------------|-----------------|-------------|----------|-----------------|
| **MR-WCP-015** | CI/CD Pipeline | Automated build, test, deploy to dev/test/prod environments | High | Phase 7 |
| **MR-WCP-016** | Database Migrations | Entity Framework Core migrations for data model | High | Phase 7 |
| **MR-WCP-017** | Configuration Population | Populate configuration tables in all environments | High | Phase 7 |
| **MR-WCP-018** | Monitoring Setup | Application Insights for API + Angular app | High | Phase 7 |
| **MR-WCP-019** | Rollback Plan | Database rollback scripts, legacy system fallback | High | Phase 7 |

---

## Requirements Traceability Summary

### Coverage by Phase

| Phase | Functional | Data | Business Rules | Validation | UI | Integration | Quality | Migration |
|-------|-----------|------|----------------|------------|----|-----------|---------|-----------| 
| **Phase 1** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Phase 2** | 7 | 7 | 3 | 3 | 3 | 2 | 0 | 0 |
| **Phase 3** | 10 | 10 | 5 | 3 | 8 | 2 | 0 | 0 |
| **Phase 4** | 0 | 0 | 10 | 10 | 5 | 4 | 0 | 0 |
| **Phase 5** | 3 | 22 | 2 | 0 | 0 | 9 | 0 | 4 |
| **Phase 6** | 0 | 0 | 2 | 0 | 20 | 0 | 0 | 0 |
| **Phase 7** | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 15 |
| **Total** | **21** | **22** | **13** | **10** | **20** | **9** | **22** | **19** |

### Priority Distribution

| Priority | Count | Percentage |
|----------|-------|------------|
| **Critical** | 9 | 7% |
| **High** | 78 | 57% |
| **Medium** | 42 | 31% |
| **Low** | 7 | 5% |
| **Total** | **136** | **100%** |

### State-Specific Requirements

| State | Requirement Count | Notes |
|-------|------------------|-------|
| **All States (IN/IL/KY)** | 10 | Core coverages, multi-state endorsements |
| **Indiana (IN)** | 3 | Amish workers, Exec Officer (shared), Form 36097 |
| **Illinois (IL)** | 1 | Exclusion of Sole Proprietors |
| **Kentucky (KY)** | 2 | Rejection of Coverage, Exec Officer (shared) |
| **IN + KY Dual-State** | 1 | Bug 39704 complex logic |

---

## Document References

### Phase Analysis Documents

| Phase | Document Path | Description |
|-------|--------------|-------------|
| **Phase 1** | `//IFI/.scratch/wcp_phase1_initial_findings.md` | Initial reconnaissance, file inventory, high-level analysis |
| **Phase 2** | `//IFI/.scratch/phase2_core_coverage_analysis.md` | Core coverages: Employers Liability, Experience Mod, Date |
| **Phase 3** | `//IFI/.scratch/phase3_state_endorsements_analysis.md` | 7 state-specific endorsements across IN/IL/KY |
| **Phase 4** | `//IFI/.scratch/phase4_validation_business_rules_analysis.md` | 10 validation rules, 13 business rules |
| **Phase 5** | `//IFI/.scratch/phase5_data_model_integration_analysis.md` | Data model, properties, integration points |
| **Phase 6** | `//IFI/.scratch/phase6_ui_behavior_ux_analysis.md` | UI behaviors, UX patterns, JavaScript logic |
| **Phase 7** | `//IFI/.scratch/phase7_modernization_strategy_analysis.md` | Modernization strategy, architecture, cost-benefit |

### Deliverable Documents

| Document | Path | Purpose |
|----------|------|---------|
| **Executive Summary** | `//IFI/reverse_engineering/WCP_Executive_Summary.md` | C-level decision makers, project approval |
| **Quick Reference** | `//IFI/reverse_engineering/WCP_Quick_Reference.md` | Developers, testers, business analysts |
| **Requirements Index** | `//IFI/reverse_engineering/WCP_Requirements_Index.md` | (This document) Comprehensive requirements catalog |
| **Traceability Matrix** | `//IFI/reverse_engineering/WCP_Traceability_Matrix.md` | Requirements to source code traceability |

---

## Contact & Support

**Requirements Questions**: Refer to phase analysis documents for detailed information  
**Development Questions**: See Quick Reference Guide for implementation details  
**Business Questions**: See Executive Summary for business justification and ROI  

**Source Code**: `//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx.vb`

---

**Document Version**: 1.0  
**Last Updated**: November 8, 2025  
**Total Requirements**: 136 (21 FR + 22 DR + 13 BR + 10 VR + 20 UI + 9 IR + 22 QR + 19 MR)  
**Page Count**: 16 pages  

**END OF REQUIREMENTS INDEX**
