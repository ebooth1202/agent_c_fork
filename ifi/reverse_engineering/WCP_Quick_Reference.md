# WCP Policy Level Coverages - Quick Reference Guide
## Workers' Compensation Requirements at a Glance

**Document Version**: 1.0  
**Date**: November 8, 2025  
**Purpose**: Condensed reference for developers, testers, and business analysts

---

## Coverage Inventory

### Core Coverages (All States)

| # | Coverage Name | Control Type | Required | Default Value | Validation | Storage Level |
|---|--------------|--------------|----------|---------------|------------|---------------|
| 1 | **Employers Liability Limits** | Dropdown | Yes | 500/500/500 | Required field | SubQuote (all states) |
| 2 | **Experience Modification Factor** | Text (decimal) | Yes | 1 | Required, > 0 | Quote |
| 3 | **Experience Modification Eff. Date** | Date Picker | Conditional | Today | Required if Exp Mod > 1 | Quote + SubQuote |

### Multi-State Endorsements (IN/IL/KY)

| # | Coverage Name | States | Control | Required | Storage | Premium Code |
|---|--------------|--------|---------|----------|---------|--------------|
| 4 | **Inclusion of Sole Proprietors** (WC 00 03 10) | IN/IL/KY | Checkbox | No | Governing State | N/A |
| 5 | **Blanket Waiver of Subrogation** (WCP 1001) | IN/IL | Checkbox | No | Governing State | "4" |
| 6 | **Waiver of Subrogation** (WC 00 03 13) | IN/IL | Checkbox + Number | No* | Governing State | "3" ($50/waiver) |

*Number of Waivers required when checkbox checked

### State-Specific Endorsements

| # | Coverage Name | States | Control | Required | Storage | Special Behavior |
|---|--------------|--------|---------|----------|---------|------------------|
| 7 | **Exclusion of Executive Officer** (WC 00 03 08) | IN/KY | Checkbox | No | SubQuote (Bug 39704 logic) | IN Form 36097 message |
| 8 | **Exclusion of Amish Workers** (WC 00 03 08) | IN only | Checkbox | No | IN SubQuote | Hidden unless IN on quote |
| 9 | **Exclusion of Sole Proprietors** (WC 12 03 07) | IL only | Checkbox | No | IL SubQuote | Multistate date gating |
| 10 | **Rejection of Coverage** (WC 16 03 01) | KY only | Checkbox | No | KY SubQuote | KY WCP date gating |

---

## Validation Rules Quick Reference

| Rule ID | Field | Validation | Error Message | Conditional? |
|---------|-------|-----------|---------------|--------------|
| **VR-001** | Employers Liability | Required | "Missing Employers Liability" | No - Always |
| **VR-002** | Experience Mod | Required | "Missing Experience Modification" | No - Always |
| **VR-003** | Experience Mod | Numeric, > 0 | "Invalid Experience Modification" | No - Always |
| **VR-004** | Exp Mod Date | Required | "Missing Experience Mod. Eff. Date" | Yes - Only if Exp Mod > 1 |
| **VR-005** | Number of Waivers | Required | "Missing Number of Waivers" | Yes - Only if checkbox checked |
| **VR-006** | Number of Waivers | Numeric, > 0 | "Invalid Number of Waivers" | Yes - Only if checkbox checked |
| **VR-007** | Multi-State Locations | Each state >= 1 location | "You must have at least one location for each state on the quote (missing: [STATES])" | Yes - Multi-state only |
| **VR-008** | Multi-State Classifications | Each state >= 1 classification | "You have entered a multistate quote but have not entered a classification for each state..." | Yes - Multi-state only |
| **VR-009** | Single-State Location | >= 1 location | "You must have at least one location and classification on the quote" | Yes - Single-state only |
| **VR-010** | Single-State Classification | >= 1 classification | "At least one classification is required." | Yes - Single-state only |

---

## Business Rules Quick Reference

| Rule ID | Rule Name | Description | Source | Priority |
|---------|-----------|-------------|--------|----------|
| **BR-001** | Farm Indicator Detection | If ANY of 12 farm class codes present, set `HasFarmIndicator=true` | Lines 498-526 | High |
| **BR-002** | Date Clearing (Exp Mod = 0/1) | When Exp Mod = 0 or 1, clear all date properties | Lines 409-420 | High |
| **BR-003** | EL Reset for Umbrella (WS-1775) | When policy restart AND EL=100/500/100, reset to 500/500/500 | Lines 106-119 | High |
| **BR-004** | Date Field Enable/Disable | Date field disabled when Exp Mod = 1, enabled otherwise | Lines 298-305, 690-699 | Medium |
| **BR-005** | Waiver Row Visibility | Show/hide Number of Waivers row based on checkbox | Lines 583-589 | Low |
| **BR-006** | Governing State Pattern | Multi-state endorsements stored on governing state | Lines 433-453 | High |
| **BR-007** | Bug 39704 Dual-State Logic | Exclusion of Exec Officer: IN+KY both → store on IN only | Lines 455-467 | High |

### Farm Class Codes (12 Total)
**Rule BR-001**: 0005, 0008, 0016, 0034, 0036, 0037, 0050, 0079, 0083, 0113, 0170, 8279

### Premium Codes
- **"3"**: Waiver of Subrogation ($50 per waiver)
- **"4"**: Blanket Waiver of Subrogation

---

## Key Property Mappings

### Quote Level Properties

| Property | Data Type | Source Control | Business Purpose |
|----------|-----------|----------------|------------------|
| `ExperienceModificationFactor` | String (decimal) | txtExpMod | Experience mod value (1 = neutral) |
| `RatingEffectiveDate` | String (date) | bdpExpModEffDate | Primary exp mod date storage |
| `ModificationProductionDate` | String (date) | bdpExpModEffDate | Always cleared (Bug 23129) |
| `HasFarmIndicator` | Boolean | Calculated | Farm quote flag (12 class codes) |

### SubQuote Level Properties (All States)

| Property | Data Type | Source Control | Business Purpose |
|----------|-----------|----------------|------------------|
| `EmployersLiabilityId` | String (numeric ID) | ddlEmployersLiability | EL limit option (same all states) |
| `AnniversaryRatingEffectiveDate` | String (date) | bdpExpModEffDate | Anniversary date for exp mod |
| `HasFarmIndicator` | Boolean | Calculated | Same value as Quote level |

### Governing State Quote Properties

| Property | Data Type | Source Control | States | Business Purpose |
|----------|-----------|----------------|--------|------------------|
| `HasInclusionOfSoleProprietorsPartnersOfficersAndOthers` | String (Y/N) | chkInclusionOfSoleProprietors | IN/IL/KY | Multi-state endorsement |
| `BlanketWaiverOfSubrogation` | String | chkBlanketWaiverOfSubrogation | IN/IL | Premium code "4" |
| `HasWaiverOfSubrogation` | String (Y/N) | chkWaiverofSubro | IN/IL | With number of waivers |
| `WaiverOfSubrogationNumberOfWaivers` | String (integer) | txtNumberOfWaivers | IN/IL | Required if checkbox checked |
| `WaiverOfSubrogationPremiumId` | String | - | IN/IL | Premium code "3" |

### SubQuote State-Specific Properties

**Indiana**:
- `HasExclusionOfSoleProprietorsPartnersOfficersAndOthers` → chkExclusionOfExecutiveOfficer (Bug 39704)
- `HasExclusionOfAmishWorkers` → chkExclusionOfAmishWorkers

**Illinois**:
- `HasExclusionOfSoleProprietorsPartnersOfficersAndOthers_IL` → chkExclusionOfSoleProprietors_IL

**Kentucky**:
- `HasExclusionOfSoleProprietorsPartnersOfficersAndOthers` → chkExclusionOfExecutiveOfficer (Bug 39704, shared with IN)
- `HasKentuckyRejectionOfCoverageEndorsement` → chkRejectionOfCoverage_KY (Task 73087)

---

## Source Code Location Reference

### Primary File
**Path**: `//IFI/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx.vb`

### Key Method Line Numbers

| Method Name | Lines | Purpose | Key Logic |
|-------------|-------|---------|-----------|
| `Populate()` | 230-371 | Load data from quote to UI | Default values, conditional enable/disable |
| `Save()` | 373-484 | Save UI data to quote | Property assignments, Bug 39704, farm indicator |
| `ValidateControl()` | 486-590 | Validate all fields | 10 validation rules |
| `LoadStaticData()` | 137-154 | Load dropdown options | Employers Liability options, default 500/500/500 |
| `ResetEmpLiabilityCheck()` | 106-119 | Reset EL for umbrella | WS-1775 logic |
| `CheckWaiverOfSubro()` | 583-589 | Show/hide waivers row | Conditional visibility |
| `StateQuoteHasClassification()` | 601-616 | Check if state has class | Multi-state validation helper |
| `NumberOfLocationsOnState()` | 175-199 | Count locations for state | Multi-state validation helper |
| `txtExpMod_TextChanged()` | 690-699 | Exp mod value change | Enable/disable date, label update |
| `AddScriptWhenRendered()` | 66-103 | Wire up JavaScript | Client-side event handlers |

### Critical Logic Sections

| Logic | Lines | Description |
|-------|-------|-------------|
| **Farm Indicator Calculation** | 498-526 | Loop 12 class codes, set flag if found |
| **Date Clearing (Exp Mod 0/1)** | 409-420 | Clear dates at Quote + SubQuote levels |
| **Bug 39704 Dual-State** | 455-467 | IN+KY → store on IN, complex conditional |
| **Kentucky WCP Gating** | 383-388, 479-495 | Effective date check for KY endorsement |
| **Governing State Save** | 433-453 | Multi-state endorsements to governing state |
| **SubQuote State-Specific Save** | 455-495 | State-specific endorsements to SubQuotes |

---

## Historical Bug/Task Reference

| ID | Type | Date | Description | Impact | Code Location |
|----|------|------|-------------|--------|---------------|
| **WS-1775** | Story | 10/11/2013 | Changed EL default from 100/500/100 to 500/500/500 | Umbrella eligibility | Lines 106-119, 145-154 |
| **Bug 23129** | Bug Fix | Unknown | Don't set ModificationProductionDate | Always clear production date | Lines 383-384, 388-389 |
| **Bug 31215** | Bug Fix | Unknown | Always show Indiana Form 36097 info | Simplified conditional | Line 343 |
| **Bug 39704** | Bug Fix | Unknown | Dual-state Exclusion of Exec Officer logic | Complex IN+KY handling | Lines 455-467 |
| **Task 73087** | Feature | 3/10/2022 | Kentucky WCP support | Effective date gating | Lines 383-388, 479-495 |

---

## Configuration Dependencies

| Configuration | Type | Value/Purpose | Modern Approach |
|---------------|------|---------------|-----------------|
| `AppSettings("WC_KY_EffectiveDate")` | AppSetting | Kentucky WCP effective date | Feature flags table |
| `AppSettings("WCP_Help_WorkCompINStateForm")` | AppSetting | URL to Indiana Form 36097 | Configuration table |
| `IFM.VR.Common.Helpers.MultiState.General.KentuckyWCPEffectiveDate` | Constant | Kentucky WCP date constant | Feature flags service |
| Hard-coded premium codes | Code | "3", "4" | PremiumCodes table |
| Hard-coded farm class codes | Code | 12 class codes | FarmClassCodes table |
| State abbreviations | Code | "IN", "IL", "KY" | StateCode enum/value object |

---

## Testing Cheat Sheet

### Critical Test Scenarios

**Experience Mod Logic**:
- [ ] Exp Mod = 1 → Date disabled, not required
- [ ] Exp Mod > 1 (e.g., 1.5) → Date enabled, required
- [ ] Exp Mod < 1 (e.g., 0.85) → Date enabled, not required per validation (verify this is correct)
- [ ] Exp Mod = 1, save → All dates cleared
- [ ] Exp Mod = 0 → Validation error

**Number of Waivers Logic**:
- [ ] Checkbox unchecked → Row hidden, not required
- [ ] Checkbox checked → Row visible, required
- [ ] Checkbox checked, value empty → Validation error
- [ ] Checkbox checked, value = 0 → Validation error
- [ ] Checkbox checked, value = 5 → Valid

**Bug 39704 (Dual-State)**:
- [ ] IN only → Saved to IN SubQuote
- [ ] KY only → Saved to KY SubQuote
- [ ] IN + KY both → Saved to IN SubQuote, KY cleared
- [ ] Neither IN nor KY → Both cleared

**Multi-State Validation**:
- [ ] IL + IN quote → Both need locations, both need classifications
- [ ] IL + IN + KY quote → All three need locations, all three need classifications
- [ ] Missing location on any state → Validation error with state list
- [ ] Missing classification on any state → Validation error (no state list)

**Farm Indicator**:
- [ ] Quote with class code 0005 → HasFarmIndicator = true
- [ ] Quote with class code 1234 → HasFarmIndicator = false
- [ ] Quote with multiple locations, one has 0008 → HasFarmIndicator = true

**Kentucky WCP Gating**:
- [ ] Quote before KY WCP date → Rejection endorsement hidden
- [ ] Quote on/after KY WCP date → Rejection endorsement visible

### Boundary Conditions

| Field | Boundary | Expected Result |
|-------|----------|-----------------|
| Exp Mod | 0.00 | Invalid |
| Exp Mod | 0.01 | Valid |
| Exp Mod | 0.99 | Valid (date enabled, not required) |
| Exp Mod | 1.00 | Valid (date disabled) |
| Exp Mod | 1.01 | Valid (date enabled, required) |
| Number of Waivers | 0 | Invalid (if checkbox checked) |
| Number of Waivers | 1 | Valid |
| Number of Waivers | Decimal (e.g., 1.5) | Invalid (integer required) |

---

## Modern Architecture Target

### API Endpoints

| Endpoint | Method | Purpose | Request/Response |
|----------|--------|---------|------------------|
| `/api/wcp/quotes/{quoteId}/coverages` | GET | Get coverages | WcpCoveragesDto |
| `/api/wcp/quotes/{quoteId}/coverages` | PUT | Save coverages | SaveWcpCoveragesCommand |
| `/api/wcp/coverages/options` | GET | Get dropdown options | OptionsDto (EL limits) |
| `/api/wcp/states` | GET | Get available states | StatesDto (based on effective date) |

### Angular Components

| Component | Purpose | Forms | Key Features |
|-----------|---------|-------|--------------|
| `wcp-coverages` | Main container | coveragesForm | Routing, orchestration |
| `general-info` | Core coverages | generalInfoGroup | EL, Exp Mod, Date |
| `endorsements` | All endorsements | endorsementsGroup | Checkboxes, conditional fields |
| `multi-state-endorsements` | IN/IL/KY endorsements | - | 3 endorsements |
| `state-specific-endorsements` | State-only endorsements | - | 4 endorsements by state |

### Key Services

| Service | Purpose | Methods |
|---------|---------|---------|
| `WcpCoverageService` | API communication | getCoverages(), saveCoverages() |
| `FarmIndicatorService` | Farm indicator logic | determinesFarmIndicator(quote) |
| `FeatureFlagService` | Feature flags | isKentuckyWcpEnabled(date), isMultiStateCapable(date) |
| `ValidationService` | Custom validators | expModDateValidator, numberOfWaiversValidator |

---

## Quick Migration Checklist

### Phase 1: API (Weeks 1-4)
- [ ] Domain entities: Quote, SubQuote, Coverage
- [ ] Value objects: StateCode, ExperienceMod, EmployersLiability
- [ ] Repositories: IWcpCoverageRepository, IFarmClassCodeRepository
- [ ] Services: IWcpCoverageService, IFarmIndicatorService, IFeatureFlagService
- [ ] Validators: SaveWcpCoveragesCommandValidator (FluentValidation)
- [ ] Controllers: WcpCoveragesController
- [ ] Unit tests: 90%+ coverage

### Phase 2: Angular Shell (Weeks 5-6)
- [ ] Angular 17 project with standalone components
- [ ] Angular Material 17+ theme
- [ ] Routing structure
- [ ] Shared components: header, error display
- [ ] HTTP client service with interceptors
- [ ] WcpCoverageService (API calls)

### Phase 3: Features (Weeks 7-10)
- [ ] Core coverages component (EL, Exp Mod, Date)
- [ ] Multi-state endorsements component (3 endorsements)
- [ ] State-specific endorsements component (4 endorsements)
- [ ] Custom validators (conditional requirements)
- [ ] Material expansion panels (accordions)
- [ ] Component tests: 80%+ coverage

### Phase 4: Testing (Weeks 11-12)
- [ ] Integration tests (E2E with Cypress)
- [ ] Multi-state scenarios (all combinations)
- [ ] Bug 39704 scenarios (IN, KY, IN+KY)
- [ ] Performance testing (< 1 sec page load)
- [ ] Accessibility testing (WCAG 2.1 AA)
- [ ] UAT with business users

### Phase 5: Deployment (Week 13)
- [ ] Deploy API to Azure App Service
- [ ] Deploy Angular to Azure Static Web Apps
- [ ] Database migrations
- [ ] Configuration tables populated
- [ ] Monitoring configured (Application Insights)
- [ ] User training
- [ ] Go-live

---

## Contact & Support

**Technical Questions**: [Development Team Lead]  
**Business Questions**: [Business Analyst / Product Owner]  
**Requirements Documentation**: See phase analysis documents in `//IFI/.scratch/`

**Related Documents**:
- Executive Summary: `//IFI/reverse_engineering/WCP_Executive_Summary.md`
- Requirements Index: `//IFI/reverse_engineering/WCP_Requirements_Index.md`
- Traceability Matrix: `//IFI/reverse_engineering/WCP_Traceability_Matrix.md`

---

**Document Version**: 1.0  
**Last Updated**: November 8, 2025  
**Page Count**: 8 pages  

**END OF QUICK REFERENCE GUIDE**
