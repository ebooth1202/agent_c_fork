# CGL Quick Quote Kill Questions - File Inventory

**Generated:** 2024-12-19  
**LOB:** CGL (Commercial General Liability)  
**Focus:** Quick Quote Modal - Eligibility/Kill Questions ONLY  
**Total Files:** 13

---

## Executive Summary

This inventory documents the **Quick Quote Modal Kill Questions** system for CGL (Commercial General Liability). These are eligibility questions presented in a modal popup when starting a new CGL quote, NOT the full application questions or policy-level coverages.

**6 Kill Questions:**
1. PolicyUnderwritingCodeId **9345** - Prior coverage declined/cancelled/non-renewed (3 years)
2. PolicyUnderwritingCodeId **9346** - Sexual abuse/molestation/discrimination/negligent hiring claims  
3. PolicyUnderwritingCodeId **9347** - Blasting or explosive materials operations
4. PolicyUnderwritingCodeId **9348** - Subcontractors without certificate of insurance
5. PolicyUnderwritingCodeId **9349** - Equipment leasing to others
6. PolicyUnderwritingCodeId **9350** - Products related to aircraft/space industry

---

## IFM.VR.Web (UI Layer)

### Quick Quote Modal Control (Shared - Used by All LOBs)

**User Controls:**
- `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/ctlUWQuestionsPopup.ascx` - Modal popup UI (HTML/JavaScript)
- `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/ctlUWQuestionsPopup.ascx.vb` - Code-behind (question loading, validation, save logic)

**Purpose:** Shared modal control that displays kill questions for all LOBs including CGL. Handles:
- Effective date selection
- Kill question yes/no responses
- Additional information text fields
- Client-side validation
- Server-side save logic

### Main CGL Quote Page (Entry Point)

**Pages:**
- `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/VR3Cgl.aspx` - Main CGL quote page
- `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/VR3Cgl.aspx.vb` - Code-behind (loads workflow manager)

**Purpose:** Entry point for CGL quotes. Triggers ctlUWQuestionsPopup modal on new quote creation.

### Supporting JavaScript

**JavaScript Files:**
- `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/js/VrCgl.js` - CGL-specific client-side logic (coverage interactions, NOT kill questions)

**Note:** Kill question JavaScript logic is embedded in `ctlUWQuestionsPopup.ascx`, not in VrCgl.js.

---

## IFM.VR.Common (Business Logic Layer)

### Kill Questions Data Source

**UWQuestions Module:**
- `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/UWQuestions/UWQuestions.vb`
  - **Function:** `GetCGLUnderwritingQuestions()` (Lines 961-1009)
  - **Purpose:** Defines the 6 CGL kill questions with PolicyUnderwritingCodeIds (9345-9350)

### Kill Questions Service Layer

**Service Files:**
- `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/UWQuestions/UnderwritingQuestionsService.vb`
  - **Purpose:** Service class that loads questions from configuration, filters by LOB/state, saves answers to quote object
  - **Key Methods:**
    - `GetQuestions(request)` - Retrieves kill questions for specified LOB/state
    - `SaveAnswers(request)` - Saves user responses to QuickQuoteObject

- `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/UWQuestions/UnderwritingQuestionServiceFactory.vb` - Factory pattern for creating service instances

- `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/UWQuestions/UnderwriterQuestionsService.vb` - Additional service implementation

### CGL Helpers (Supporting Logic)

**Helper Files:**
- `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CGL/EPLIHelper.vb` - EPLI coverage toggle logic (referenced in kill question flow)
- `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Common/Helpers/CGL/CLIHelper.vb` - Cyber Liability Insurance toggle logic (referenced in kill question flow)

---

## IFM.VR.Validation (Validation Layer)

### CGL Validators

**Validation Files:**
- `//ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Validation/ObjectValidation/CommLines/LOB/CGL/PolicyLevelValidations.cs`
  - **Purpose:** Policy-level validation logic (NOT kill question specific, but validates overall quote)

**Note:** Kill question validation is primarily client-side JavaScript in `ctlUWQuestionsPopup.ascx`. Server-side validation ensures all questions answered before allowing quote continuation.

---

## Configuration Files (If Applicable)

**Note:** Kill questions may be configured in JSON format referenced by `UnderwritingQuestionsService.vb` via `VR_UnderwritingQuestionsPath` app setting. Specific configuration file path not yet verified but loaded dynamically from app config.

---

## File Organization Patterns

### Naming Conventions

**Kill Question Code IDs:**
- Format: `9xxx` (9345-9350 for CGL)
- Used as unique identifiers in `PolicyUnderwritingCodeId` field

**Control Naming:**
- Shared control: `ctlUWQuestionsPopup` (not CGL-specific)
- LOB pages: `VR3Cgl.aspx` (LOB-specific entry point)

### Architecture Patterns

**Modal Flow:**
1. User navigates to **VR3Cgl.aspx**
2. **ctlUWQuestionsPopup** modal triggered on page load (new quote)
3. **GetCGLUnderwritingQuestions()** retrieves 6 kill questions from `UWQuestions.vb`
4. **UnderwritingQuestionsService** loads questions, filters by LOB (CGL=9)
5. User answers questions in modal
6. **JavaScript validation** ensures all questions answered
7. **SaveAnswers()** persists responses to `QuickQuoteObject.PolicyUnderwritings`
8. Modal closes, main quote workflow begins

**Data Flow:**
```
UWQuestions.vb (Data Source)
    ↓
UnderwritingQuestionsService.vb (Service Layer)
    ↓
ctlUWQuestionsPopup.ascx.vb (UI Controller)
    ↓
ctlUWQuestionsPopup.ascx (Modal UI - JavaScript)
    ↓
User Interaction (Answer Questions)
    ↓
Save to QuickQuoteObject.PolicyUnderwritings
    ↓
Continue to Main Quote Workflow
```

---

## Cross-References

### LOB-Specific Files
- **CGL-Specific Kill Questions:** `IFM.VR.Common/UWQuestions/UWQuestions.vb` → `GetCGLUnderwritingQuestions()`
- **CGL Page Entry Point:** `IFM.VR.Web/VR3Cgl.aspx`
- **CGL Helpers:** `IFM.VR.Common/Helpers/CGL/*`

### Shared Components (Used by All LOBs)
- **Modal Control:** `IFM.VR.Web/User Controls/ctlUWQuestionsPopup.ascx`
- **Service Layer:** `IFM.VR.Common/UWQuestions/UnderwritingQuestionsService.vb`

---

## Notes for Extraction Specialists

### Important Context

1. **Shared Control:** `ctlUWQuestionsPopup.ascx` is used by **ALL LOBs** (HOM, DFR, FAR, BOP, PPA, WCP, CGL, etc.). Extract CGL-specific logic carefully, distinguishing from other LOB code paths.

2. **LOB Identification:** CGL is identified by LOB ID **9** in code. Look for `Case 9` or `LobType = 9` statements.

3. **Kill Question IDs:** CGL kill questions use PolicyUnderwritingCodeIds **9345-9350**.

4. **Not Full Application:** This inventory covers ONLY the quick quote modal kill questions, NOT:
   - Full CGL application questions (separate user controls)
   - Policy-level coverage questions
   - Location-specific questions
   - Classification code selection

5. **Modal Trigger Logic:** The modal is triggered when starting a NEW quote. Look for "new quote" detection logic in `VR3Cgl.aspx.vb` or master page.

### Extraction Boundaries

**INCLUDE:**
- ctlUWQuestionsPopup control (CGL-specific sections)
- GetCGLUnderwritingQuestions() function
- UnderwritingQuestionsService methods (CGL filtering)
- Kill question save logic for CGL
- Client-side JavaScript validation (CGL path)

**EXCLUDE:**
- Full application questions
- Policy-level coverage controls
- Location workflow
- Classification code lookup
- Rating logic

---

## Verification Status

✅ **Verified Paths:**
- IFM.VR.Web/User Controls/ctlUWQuestionsPopup.ascx
- IFM.VR.Web/VR3Cgl.aspx
- IFM.VR.Common/UWQuestions/UWQuestions.vb
- IFM.VR.Common/UWQuestions/UnderwritingQuestionsService.vb
- IFM.VR.Common/Helpers/CGL/EPLIHelper.vb
- IFM.VR.Common/Helpers/CGL/CLIHelper.vb
- IFM.VR.Validation/ObjectValidation/CommLines/LOB/CGL/PolicyLevelValidations.cs

✅ **Code Inspection Completed:**
- Confirmed GetCGLUnderwritingQuestions() contains 6 kill questions (9345-9350)
- Verified ctlUWQuestionsPopup is shared control with CGL logic branch
- Confirmed UnderwritingQuestionsService handles question loading/saving

---

## Kill Question Details

### Question 1 (9345)
**Text:** "Any prior coverage declined, cancelled or non-renewed during the prior 3 years?"  
**Type:** Kill Question  
**Additional Info:** Yes response requires explanation

### Question 2 (9346)
**Text:** "Any past losses or claims relating to sexual abuse or molestation allegations, discrimination or negligent hiring?"  
**Type:** Kill Question  
**Additional Info:** Yes response requires explanation

### Question 3 (9347)
**Text:** "Do any operations include blasting or utilize or store explosive material?"  
**Type:** Kill Question  
**Additional Info:** Yes response requires explanation

### Question 4 (9348)
**Text:** "Are subcontractors allowed to work without providing you with a certificate of insurance?"  
**Type:** Kill Question  
**Additional Info:** Yes response requires explanation

### Question 5 (9349)
**Text:** "Does applicant lease equipment to others with or without operators?"  
**Type:** Kill Question  
**Additional Info:** Yes response requires explanation

### Question 6 (9350)
**Text:** "Any products related to the aircraft or space industry?"  
**Type:** Kill Question  
**Additional Info:** Yes response requires explanation

---

## End of Inventory
