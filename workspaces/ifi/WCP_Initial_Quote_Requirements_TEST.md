# WORKERS' COMPENSATION - INITIAL QUOTE REQUIREMENTS DOCUMENT

**Document:** Workers' Compensation Policy Initial Quote Questions Requirements  
**Analysis Date:** October 31, 2025  
**Source Verification:** 100% Source Code Verified  
**Coverage Scope:** Complete Initial Quote Pre-Qualification functionality

## Executive Summary

The Workers' Compensation Policy (WCP) initial quote process includes 6 pre-qualification questions that appear in a popup modal window during quote initiation. These questions serve as kill questions - filtering mechanisms that determine whether a quote can proceed based on risk assessment criteria. All questions are mandatory and answered via radio button selections. The system uses these responses to identify risks that fall outside IFI's underwriting guidelines, with "Yes" answers to most questions triggering ineligibility workflows that prevent quote completion.

The questions cover five critical business areas: risk assessment (aircraft/watercraft ownership and hazardous materials handling), geographic coverage validation (employee residence requirements), coverage history verification (prior coverage issues), business operation classification (professional employment organizations), and financial stability assessment (tax liens and bankruptcy). One question includes sophisticated conditional logic that displays different versions based on multi-state capability effective dates, ensuring appropriate geographic coverage validation for different policy scenarios.

---

# Section 1.1 - Risk Assessment Questions

## Business Purpose
Risk assessment questions identify high-risk business operations that may fall outside IFI's standard underwriting guidelines. These questions help evaluate the fundamental risk profile of the applicant's business operations before proceeding with detailed quote development.

## Field Specifications

### Aircraft/Watercraft Ownership Assessment
- **Field Type:** Radio button selection (Yes/No)
- **Business Label:** "Does Applicant own, operate or lease aircraft or watercraft?"
- **Position:** First question in initial quote popup modal
- **Required Status:** Required - user must select Yes or No to proceed

### Hazardous Materials Operations Assessment  
- **Field Type:** Radio button selection (Yes/No)
- **Business Label:** "Do/have past, present or discontinued operations involve(d) storing, treating, discharging, applying, disposing, or transporting of hazardous material? (e.g. landfills, wastes, fuel tanks, etc.)"
- **Position:** Second question in initial quote popup modal
- **Required Status:** Required - user must select Yes or No to proceed

## User Experience & Validation

### Aircraft/Watercraft Risk Screening
- **User Action:** Select "Yes" to aircraft/watercraft ownership question
- **System Response:** Question flags as potential ineligibility risk
- **Business Impact:** "Yes" answer typically triggers underwriting review or ineligibility workflow
- **User Must Do:** Provide accurate response based on current business operations

### Hazardous Materials Risk Screening
- **User Action:** Select "Yes" to hazardous materials question
- **System Response:** Question flags as potential ineligibility risk  
- **Business Impact:** "Yes" answer typically triggers underwriting review or ineligibility workflow
- **User Must Do:** Consider all past, present, and discontinued operations when answering

## Source Code Details:
**Primary Location:** UWQuestions.vb, Lines 1869-1879 (Aircraft/Watercraft), Lines 1882-1892 (Hazardous Materials)  
**Secondary Location:** ctlCommercialUWQuestionList.ascx (UI Control)  
**External Dependencies:** Diamond Question Codes 9341, 9086

---

# Section 1.2 - Geographic Coverage Validation

## Business Purpose
Geographic coverage validation ensures that employee residence locations align with IFI's approved coverage territories and multi-state capabilities. This validation prevents quotes from proceeding when employee locations would require coverage outside approved geographic boundaries.

## Field Specifications

### Employee Residence Coverage Assessment
- **Field Type:** Radio button selection (Yes/No)
- **Business Label:** Dynamic based on effective date (see conditional logic below)
- **Position:** Third question in initial quote popup modal
- **Required Status:** Required - user must select Yes or No to proceed

## User Experience & Validation

### Multi-State Coverage Scenario
- **User Action:** Answer employee residence question when quote has multi-state effective date
- **System Response:** Displays multi-state version of question covering Indiana, Illinois, and Kentucky
- **Question Display:** "Do any employees live outside the state(s) of Indiana, Illinois, or Kentucky?"
- **User Must Do:** Consider all employee residence locations across all covered states

### Single-State Coverage Scenario  
- **User Action:** Answer employee residence question when quote has non-multi-state effective date
- **System Response:** Displays single-state version with dynamic state name
- **Question Display:** "Do any employees live outside the state of {governing state}?"
- **User Must Do:** Consider all employee residence locations relative to the governing state

### Conditional Logic Documentation

**Multi-State Effective Date Determination:**
- **Trigger Condition:** System evaluates effective date using multi-state capability logic
- **Multi-State Display:** When effective date >= Kentucky WCP effective date
- **Single-State Display:** When effective date < Kentucky WCP effective date
- **Dynamic Population:** Governing state string populated based on acceptable coverage states

**Question Version Selection:**
- **Version A (Multi-State):** Diamond Code 9573 - "Do any employees live outside the state(s) of Indiana, Illinois, or Kentucky?"
- **Version B (Single-State):** Diamond Code 9342 - "Do any employees live outside the state of {governingStateString}?"

## Source Code Details:
**Primary Location:** UWQuestions.vb, Lines 1894-1925 (Conditional Logic Implementation)  
**Secondary Location:** IFM.VR.Common.Helpers.MultiState.General (Multi-state Date Evaluation)  
**External Dependencies:** Diamond Question Codes 9573, 9342

---

# Section 1.3 - Coverage History Verification

## Business Purpose
Coverage history verification identifies applicants with prior insurance difficulties that may indicate elevated risk or underwriting concerns. This screening helps assess the applicant's insurance track record and potential for successful policy management.

## Field Specifications

### Prior Coverage Issues Assessment
- **Field Type:** Radio button selection (Yes/No)
- **Business Label:** "Any prior coverage declined, cancelled or non-renewed during the prior 3 years?"
- **Position:** Fourth question in initial quote popup modal
- **Required Status:** Required - user must select Yes or No to proceed

## User Experience & Validation

### Coverage History Screening
- **User Action:** Select "Yes" to prior coverage issues question
- **System Response:** Question flags as potential ineligibility risk
- **Time Scope:** User must consider all coverage events within prior 3-year period
- **Coverage Types:** Includes declined applications, policy cancellations, and non-renewals
- **User Must Do:** Review complete insurance history for 3-year lookback period before answering

## Source Code Details:
**Primary Location:** UWQuestions.vb, Lines 1929-1939  
**Secondary Location:** ctlCommercialUWQuestionList.ascx (UI Control)  
**External Dependencies:** Diamond Question Code 9343

---

# Section 1.4 - Business Operation Classification

## Business Purpose
Business operation classification identifies specialized employment arrangements that require different underwriting approaches or fall outside standard workers' compensation coverage models. This screening ensures appropriate risk assessment for non-traditional employment structures.

## Field Specifications

### Professional Employment Organization Assessment
- **Field Type:** Radio button selection (Yes/No)
- **Business Label:** "Is the Applicant involved in the operation of a professional employment organization, employee leasing operation, or temporary employment agency?"
- **Position:** Fifth question in initial quote popup modal
- **Required Status:** Required - user must select Yes or No to proceed

## User Experience & Validation

### Employment Structure Screening
- **User Action:** Select "Yes" to professional employment organization question
- **System Response:** Question flags as potential ineligibility risk
- **Operation Types:** Covers professional employment organizations, employee leasing operations, and temporary employment agencies
- **User Must Do:** Consider all aspects of business operation model, including any employee leasing or PEO arrangements

## Source Code Details:
**Primary Location:** UWQuestions.vb, Lines 1942-1952  
**Secondary Location:** ctlCommercialUWQuestionList.ascx (UI Control)  
**External Dependencies:** Diamond Question Code 9344

---

# Section 1.5 - Financial Stability Assessment

## Business Purpose
Financial stability assessment identifies applicants with recent financial difficulties that may indicate elevated risk for policy performance or claims management. This critical screening question includes special processing logic as a confirmed kill question with immediate ineligibility workflow triggers.

## Field Specifications

### Financial Issues Assessment
- **Field Type:** Radio button selection (Yes/No)
- **Business Label:** "Any tax liens or bankruptcy within the last 5 years? (If 'Yes', please specify)"
- **Position:** Sixth question in initial quote popup modal
- **Required Status:** Required - user must select Yes or No to proceed
- **Additional Information:** Includes text prompt for specification when "Yes" is selected

## User Experience & Validation

### Financial Stability Screening with Ineligibility Processing
- **User Action:** Select "Yes" to financial issues question
- **System Response:** Triggers immediate confirmation dialog
- **Confirmation Message:** **"The risk is ineligible, if answered 'Yes' in error select 'Cancel'. If answered correctly, select 'OK'"**
- **User Selection - Cancel:** Returns to question for correction
- **User Selection - OK:** Archives quote and returns user to MyVelocirater main screen
- **Time Scope:** User must consider all financial events within prior 5-year period
- **Financial Events:** Includes tax liens and bankruptcy proceedings
- **User Must Do:** Review complete financial history for 5-year lookback period and provide specifications if answering "Yes"

### Kill Question Processing Logic
- **Kill Question Status:** Confirmed true kill question with immediate workflow termination
- **Processing Method:** JavaScript-driven confirmation and quote archival process
- **No Recovery Path:** Once confirmed, quote cannot be recovered or continued
- **Workflow Impact:** Complete termination of quote process with return to main system

## Source Code Details:
**Primary Location:** UWQuestions.vb, Lines 2222-2233 (Kill Question Definition)  
**Secondary Location:** ctlCommercialUWQuestionList.ascx, HandleRadioButtonClicksWCP() Lines 369-392 (JavaScript Processing)  
**External Dependencies:** Diamond Question Code 9107, ArchiveQuote() Function

---

# CROSS-MODULE DEPENDENCIES

## Coverage/Field: Initial Quote Questions Response Processing

### Linkage 1: QuickQuote Workflow Integration

**Selection/Value in This Module:**
- **Field/Coverage:** All 6 WCP Initial Quote Questions
- **User Action:** Complete all required question responses
- **Value Example:** All questions answered with appropriate Yes/No selections

**Triggers Requirement In:**
- **Module/Page:** Main WCP Quote Development Workflow
- **Section:** Coverage selection and premium calculation areas
- **User Must:** Proceed to detailed coverage selection only after successful pre-qualification

**Business Rule:**
All initial quote questions must be completed with acceptable responses (typically "No" answers) before user can access main quote development functionality.

**Validation Impact:**
Failed pre-qualification (ineligible responses) prevents access to detailed quote development and archives the quote attempt.

**Source Code Evidence:**
- **This Module:** UWQuestions.vb (Question Definition), ctlCommercialUWQuestionList.ascx (UI Processing)
- **Linked Module:** QuickQuote.CommonObjects framework integration
- **Data Flow:** Question responses stored in QuickQuoteObject for downstream processing

### Linkage 2: Diamond System Integration

**Selection/Value in This Module:**
- **Field/Coverage:** Individual question responses
- **User Action:** Answer specific kill questions
- **Value Example:** "Yes" response to Diamond Code 9107 (Financial Issues)

**Triggers Requirement In:**
- **Module/Page:** Diamond Underwriting System
- **Section:** Risk assessment and underwriting decision processing
- **User Must:** N/A (System-to-system integration)

**Business Rule:**
WCP kill question responses are transmitted to Diamond system for underwriting rule evaluation and decision processing.

**Validation Impact:**
Diamond codes ensure consistent question identification across VelociRater and external underwriting systems.

**Source Code Evidence:**
- **This Module:** Diamond Codes 9341, 9086, 9573, 9342, 9343, 9344, 9107 in UWQuestions.vb
- **Linked Module:** Diamond system integration endpoints
- **Data Flow:** Question responses mapped to Diamond codes for external system processing

---

**Document Created By:** Mason IFI Requirements Extraction Specialist  
**Transform Date:** October 31, 2025  
**Source Analysis:** Douglas IFI Analysis Team Orchestrator, Rex IFI Pattern Miner Enhanced  
**Output Location:** //project/workspaces/ifi/WCP_Initial_Quote_Requirements_TEST.md