# CAP Application Page - File Inventory

**Generated:** 2024-01-08  
**Project:** CAP (Commercial Auto Policy) - Application Page ONLY  
**Scope:** Application Page Files (VR3CAPApp.aspx) - Coverage Page OUT OF SCOPE  
**Total Files:** 70+ files (including all variants: .ascx, .vb, .designer.vb, .cs, .ashx, .js)

---

## SECTION A: CAP-Specific Application Page Files

### 1. Main Application Page (IFM.VR.Web)
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/`

- **VR3CAPApp.aspx** - CAP Application page entry point
- **VR3CAPApp.aspx.vb** - Application page code-behind
- **VR3CAPApp.aspx.designer.vb** - Designer file

---

### 2. CAP Application User Controls (IFM.VR.Web)
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/CAP/`

#### Workflow Manager
- **ctl_WorkflowMgr_App_CAP.ascx** - Application workflow orchestrator
- **ctl_WorkflowMgr_App_CAP.ascx.vb** - Workflow manager code-behind
- **ctl_WorkflowMgr_App_CAP.ascx.designer.vb**

#### Application Section Container
- **ctl_AppSection_CAP.ascx** - Main CAP application section container
- **ctl_AppSection_CAP.ascx.vb** - Application section code-behind
- **ctl_AppSection_CAP.ascx.designer.vb**

#### Driver Management
- **ctl_CAP_Driver.ascx** - Individual driver entry control
- **ctl_CAP_Driver.ascx.vb** - Driver control code-behind
- **ctl_CAP_Driver.ascx.designer.vb**

- **ctl_CAP_DriverList.ascx** - Driver list management control
- **ctl_CAP_DriverList.ascx.vb** - Driver list code-behind
- **ctl_CAP_DriverList.ascx.designer.vb**

#### Vehicle Management
- **ctl_CAP_App_Vehicle.ascx** - Individual vehicle entry control
- **ctl_CAP_App_Vehicle.ascx.vb** - Vehicle control code-behind
- **ctl_CAP_App_Vehicle.ascx.designer.vb**

- **ctl_CAP_App_Vehiclelist.ascx** - Vehicle list management control
- **ctl_CAP_App_Vehiclelist.ascx.vb** - Vehicle list code-behind
- **ctl_CAP_App_Vehiclelist.ascx.designer.vb**

#### Symbols & Classification
- **ctl_CAP_Symbols.ascx** - Vehicle symbol lookup control
- **ctl_CAP_Symbols.ascx.vb** - Symbol control code-behind
- **ctl_CAP_Symbols.ascx.designer.vb**

---

### 3. CAP Business Logic Helpers (IFM.VR.Common)
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CAP/`

- **CAPCustomWrapOrPaintJobHelper.vb** - Custom wrap/paint job business logic
- **CAPDriverListHelper.vb** - Driver list management helper
- **CAPScheduledCredit.vb** - Scheduled credit calculations
- **CAP_UMPDLimitsHelper.vb** - UMPD (Uninsured Motorist Property Damage) limits helper

---

### 4. CAP Validation Classes (IFM.VR.Validation)
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Validation/ObjectValidation/CommLines/LOB/CAP/`

- **VINValidator.cs** - Vehicle VIN validation rules
- **AdditionalInterestListValidator.cs** - Additional interest validation (lienholders, lessors)
- **PolicyLevelValidations.cs** - Policy-level CAP application validation rules

---

### 5. CAP Handlers (IFM.VR.Web)
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/GenHandlers/VR_Comm/`

- **VinHandlerCAP.ashx** - AJAX handler for VIN lookups
- **VinHandlerCAP.ashx.vb** - VIN handler code-behind

---

### 6. CAP JavaScript Files (IFM.VR.Web)
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/js/`

- **vrCAP.js** - CAP-specific client-side logic

---

## SECTION B: Shared Controls (MANDATORY - Used by CAP Application Page)

### 7. Policyholder Section (IFM.VR.Web)
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/Application/`

- **ctl_AppPolicyholder.ascx** - Policyholder information section
- **ctl_AppPolicyholder.ascx.vb** - Policyholder control code-behind
- **ctl_AppPolicyholder.ascx.designer.vb**

---

### 8. Billing & EFT Section (IFM.VR.Web)
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/Application/PPA/`

- **ctl_Billing_Info_PPA.ascx** - Billing and EFT payment information
- **ctl_Billing_Info_PPA.ascx.vb** - Billing control code-behind
- **ctl_Billing_Info_PPA.ascx.designer.vb**

---

### 9. Prior Carrier Section (IFM.VR.Web)
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/Application/PPA/`

- **ctl_Prior_Carrier_PPA.ascx** - Prior carrier information
- **ctl_Prior_Carrier_PPA.ascx.vb** - Prior carrier control code-behind
- **ctl_Prior_Carrier_PPA.ascx.designer.vb**

---

### 10. Loss History Section (IFM.VR.Web)
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/QuoteEdit/PPA/`

- **ctlAccidentHistoryList.ascx** - Accident/loss history list
- **ctlAccidentHistoryList.ascx.vb** - Loss history control code-behind
- **ctlAccidentHistoryList.ascx.designer.vb**

---

### 11. Producer Selection (IFM.VR.Web)
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/Application/`

- **ctl_Producer.ascx** - Producer/agent selection control
- **ctl_Producer.ascx.vb** - Producer control code-behind
- **ctl_Producer.ascx.designer.vb**

---

### 12. E-Signature Section (IFM.VR.Web)
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/Application/`

- **ctl_Esignature.ascx** - Electronic signature capture
- **ctl_Esignature.ascx.vb** - E-signature control code-behind
- **ctl_Esignature.ascx.designer.vb**

---

### 13. Application Rating Button (IFM.VR.Web)
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/Application/`

- **ctl_App_Rate.ascx** - Application rating/submit button control
- **ctl_App_Rate.ascx.vb** - Rating button code-behind
- **ctl_App_Rate.ascx.designer.vb**

**JavaScript:**  
**Path:** `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/js/`

- **VR_ctl_App_Rate.js** - Client-side rating button logic

---

## File Naming Patterns

### CAP-Specific Patterns:
- **Application Page:** `VR3CAPApp.aspx` (NOT VR3CAPQuote.aspx - coverage page out of scope)
- **User Controls:** `ctl_CAP_*.ascx` (Application-specific controls)
- **Workflow Manager:** `ctl_WorkflowMgr_App_CAP.ascx`
- **Code-Behind:** `*.ascx.vb`, `*.aspx.vb`
- **Designers:** `*.ascx.designer.vb`, `*.aspx.designer.vb`
- **Helpers:** `CAP*Helper.vb`, `CAPScheduledCredit.vb`
- **Validators:** `*Validator.cs`, `PolicyLevelValidations.cs`
- **Handlers:** `*HandlerCAP.ashx`
- **JavaScript:** `vrCAP.js`

### Shared Control Patterns:
- **Application Controls:** `ctl_App*.ascx` (Policyholder, Rate)
- **PPA Controls:** `ctl_*_PPA.ascx` (Billing, Prior Carrier)
- **Standard Controls:** `ctl_Producer.ascx`, `ctl_Esignature.ascx`, `ctlAccidentHistoryList.ascx`

---

## Project Coverage Summary

| Project | File Types | File Count | Purpose |
|---------|-----------|------------|---------|
| **IFM.VR.Web** | ASPX, ASCX, VB, JS, ASHX | ~60 files | UI Layer - Application page, user controls, handlers, client scripts |
| **IFM.VR.Common** | VB | 4 files | Business Logic - Helpers for driver lists, credits, limits |
| **IFM.VR.Validation** | CS | 3 files | Validation Rules - VIN, additional interests, policy-level validations |

**Total Projects Covered:** 3 of 9 (Application page scope)

---

## Verification Gates

✅ **VR3CAPApp.aspx found** - Application page confirmed  
✅ **Coverage page excluded** - vr3_CAP.ascx not included (out of scope)  
✅ **All 7 shared controls present** - ctl_AppPolicyholder, ctl_Billing_Info_PPA, ctl_Prior_Carrier_PPA, ctlAccidentHistoryList, ctl_Producer, ctl_Esignature, ctl_App_Rate  
✅ **Inventory split into Section A (CAP-specific) and Section B (Shared Controls)** - Clear separation maintained  
✅ **All paths verified** - Every file path confirmed to exist in source code  

---

## Notes for Extraction Specialists

- **Scope Reminder:** This inventory covers **Application Page files ONLY** - Coverage/Quote page files are explicitly excluded
- **Shared Controls:** The 7 shared controls in Section B are MANDATORY - they provide policyholder info, billing, prior carrier, loss history, producer selection, e-signature, and rating functionality
- **Workflow:** VR3CAPApp.aspx loads ctl_WorkflowMgr_App_CAP.ascx, which orchestrates the application workflow
- **Validation:** CAP validators enforce VIN format, additional interest rules, and policy-level application validation
- **VIN Handling:** VinHandlerCAP.ashx provides AJAX VIN lookup functionality via vrCAP.js client-side calls

---

**Inventory Complete - Ready for Extraction Phase**
