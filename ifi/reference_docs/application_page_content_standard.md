# Application Page Content Standard

**Standard For**: Application Page Requirements Documentation (All LOBs)  
**Version**: 1.0  
**Created**: 2025-11-25  
**Used By**: Ingrid (Inventory), Rita (Extraction Coordination), Mason (Consolidator)  
**References**: LOB_doc_standard_v2.md (universal formatting), `//ifi/meta/application_page_patterns` (metadata)

---

## Document Purpose

This standard defines CONTENT REQUIREMENTS specific to **Application Page** documentation. For universal formatting/structure rules, see `LOB_doc_standard_v2.md`.

**Application Page Focus:** Data collection fields, policyholder information, billing/payment, locations/addresses, prior carrier history, producer assignment, e-signature capture.

---

## Scope Identification

### File Pattern Recognition:

**Application Page Indicators:**
- ✅ **File Pattern:** `VR3[LOB]App.aspx` (e.g., VR3WCPApp.aspx, VR3CAPApp.aspx, VR3BOPApp.aspx)
- ✅ **Page Name:** "Application Page", "Application", "App"
- ✅ **Control Pattern:** `ctl_AppSection_[LOB].ascx` (main container)

**NOT Application Page (Coverage Page):**
- ❌ **File Pattern:** `vr3_[LOB].ascx` (e.g., vr3_WCP.ascx)
- ❌ **Page Name:** "Policy Level Coverages", "Coverages"
- ❌ **Control Pattern:** `ctl_[LOB]_Coverages.ascx`

### Scope Verification Questions:

Before extraction begins, verify:

1. ❓ **File Check:** Is `VR3[LOB]App.aspx` in inventory? (YES = Application Page)
2. ❓ **Not Coverage:** Is inventory focused on vr3_[LOB].ascx? (YES = WRONG SCOPE - Coverage Page)

**If scope unclear:** Check with user before proceeding with extraction.

---

## Required Shared Controls (CRITICAL)

**Application Pages REQUIRE shared controls** - These are NOT optional.

### 7 Mandatory Shared Controls:

**Reference Metadata:** `//ifi/meta/application_page_patterns` → `required_shared_controls`

1. **ctl_AppPolicyholder** / **ctl_Policyholder** - Policyholder information (name, address, contact)
2. **ctl_Billing_Info_PPA** - **Billing/EFT/Payment data** (payment method, bank account, pay plans) **← CRITICAL**
3. **ctl_Prior_Carrier_PPA** - Prior carrier history (previous insurer, policy dates)
4. **ctl_AccidentHistoryList** / **ctlAccidentHistoryList** - Loss/accident history (repeater collection)
5. **ctl_Producer** - Producer/agent assignment
6. **ctl_Esignature** / **ctl_ESignature** - E-signature capture (feature flag controlled)
7. **ctl_App_Rate** - Rating integration (rate button, effective date)

**Additional Common Shared Controls:**
- **ctl_App_AdditionalPolicyholderList** - Additional named insureds (common for commercial LOBs)
- **ctlCommercialUWQuestionList** - Underwriting questions (LOB-specific questions)
- **ctl_AttachmentUpload** - File upload functionality
- **ctlCommercial_IRPM** - IRPM credits/debits
- **ctlCommercial_DocPrint** - Document printing

### Verification Gate:

**BEFORE Phase 1 Extraction:**
- ✅ Verify Ingrid's inventory includes **ALL 7 mandatory shared controls**
- ✅ Verify each control includes all 3 files: `.ascx` + `.ascx.vb` + `.designer.vb`
- ❌ If ANY of the 7 mandatory controls missing: **STOP** - Expand inventory

**Common Failure Pattern:**
- **Symptom:** Inventory shows only LOB-specific files (e.g., 32 files for WCP)
- **Missing:** All shared controls (24+ files missing)
- **Impact:** 80% of Application Page content missing from final document
- **Prevention:** Verify shared controls present in inventory BEFORE extraction begins

---

## Expected Section Structure

**Application Page documents typically have these major sections:**

### Section 1.0: APPLICATION PAGE DATA COLLECTION

**Expected Subsections:**

#### Core Data Sections (EXPECT in Most LOBs):

**1.1 Policyholder Information** (EXPECTED - from ctl_AppPolicyholder)
- Personal vs Commercial name fields (progressive disclosure)
- Contact information (email, phone)
- Address information (street, city, state, ZIP, county)
- Tax ID information (SSN/FEIN toggle for commercial)

**1.2 Locations/Addresses** (LOB-SPECIFIC structure)
- Workplace addresses (WCP)
- Business locations (BOP, CGL)
- Garaging locations (CAP)
- Structure varies by LOB

**1.3 Prior Carrier Information** (EXPECTED - from ctl_Prior_Carrier_PPA)
- Previous insurer (113 carrier dropdown or similar)
- Policy duration, dates, coverage details

**1.4 Loss/Accident History** (EXPECTED - from ctlAccidentHistoryList)
- Loss items (repeater collection)
- Loss type, date, amount, fault, description

**1.5 Billing Information** (EXPECTED - from ctl_Billing_Info_PPA) **← CRITICAL SECTION**
- Payment method, pay plans
- EFT bank details (routing, account, account type, deduction day)
- Bill To address (conditional)

**1.6 Producer Assignment** (EXPECTED - from ctl_Producer)
- Producer/agent selection dropdown

**1.7 E-Signature** (EXPECTED - from ctl_Esignature)
- E-signature option (Yes/No)
- Email for e-signature delivery (conditional)

**1.8 Effective Date Selection** (EXPECTED - from ctl_App_Rate)
- Effective date field
- Date range validation

#### LOB-Specific Data Sections:

**1.X [LOB-Specific Sections]**
- Named Individual endorsements (WCP)
- Additional interests (BOP)
- Drivers (CAP)
- Etc.

**1.Y Additional Policyholders** (COMMON for commercial LOBs - from ctl_App_AdditionalPolicyholderList)
- Additional named insureds (repeater collection)
- Tax ID type, name fields

---

### Section 2.0: NAVIGATION/WORKFLOW INTEGRATION (if applicable)

**Expected Subsections:**

**2.1 Workflow Navigation**
- Application page workflow steps
- Tree-based navigation (if applicable)

**2.2 Rating Integration**
- Rating triggers
- Quote rating workflow

**2.3 Cross-Module Integration**
- Coverage → Application data requirements
- Application → Coverage data flow

---

### Section 3.0: INTEGRATED COMPONENTS (if applicable)

**Shared dropdowns, common components used across multiple sections**

---

### Section 4.0: EVIDENCE AUDIT TRAIL (MANDATORY)

**4.1 Analysis Methodology**
**4.2 Cross-System Integration Verification Summary**
**4.3 Source Evidence Locations**
**4.4 Analysis Completeness Status**

---

## Application-Specific Patterns

### Repeater Collection Patterns

**Application Pages commonly use repeater collections for:**
- Workplace/Business Locations
- Loss/Accident History items
- Named Individuals / Endorsement individuals
- Additional Policyholders
- Drivers (CAP)
- Vehicles (CAP)

**Documentation Pattern for Repeater Collections:**

```markdown
### 1.X [Collection Name]

[Introductory paragraph explaining collection purpose]

**Collection Pattern:** Repeater-based list control using [child control name] for individual items.

#### 1.X1 Field Specifications

**Collection Management:**
- **Add Item:** [Button label] (e.g., **"Add New Workplace"**)
- **Remove Item:** [Button label] (e.g., **"Remove"**)
- **Save Collection:** [Button label] (e.g., **"Save"**)

**Individual Item Fields:**

---

**[Field 1] Field:**
[Field documentation]

---

**[Field 2] Field:**
[Field documentation]

---

[Continue for all fields in repeater child control]

#### 1.X2 User Selections/User Interactions

- Users click the [Add button label] to add a new item to the collection.

- For each item, users enter: [list required fields]. System validates each item independently.

- Users can remove items by clicking the [Remove button label], which displays confirmation dialog: **"[Confirmation text]"**.

- When users click the [Save button label], the system validates all items in the collection and saves to [storage location].
```

---

### Progressive Disclosure Patterns

**Application Pages have extensive progressive disclosure** (conditional field visibility/enablement).

**Common Progressive Disclosure Patterns:**

1. **Policyholder Type Toggle:**
   - Personal vs Commercial name fields (mutually exclusive)
   - Trigger: Policyholder type selection
   - Affected: divPersName vs divCommName

2. **Payment Method Toggle:**
   - EFT fields appear when pay plan requires EFT
   - Trigger: Pay Plan dropdown selection
   - Affected: divEFTInfo (7+ EFT-specific fields)

3. **Legal Entity "Other" Toggle:**
   - Other Legal Entity textbox appears when Legal Entity = "Other"
   - Trigger: Legal Entity dropdown = "Other"
   - Affected: txtOtherEntity field (becomes visible + required)

4. **Tax ID Type Toggle:**
   - FEIN vs SSN fields (mutually exclusive)
   - Trigger: Tax ID Type dropdown selection
   - Affected: txtFEIN vs txtSSN (show appropriate field)

5. **E-Signature Email Toggle:**
   - Email field appears when e-signature = "Yes"
   - Trigger: E-signature radio button = "Yes"
   - Affected: Email textbox (becomes visible + required)

6. **Bill To Address Toggle:**
   - Bill To address fields appear when Bill To ≠ Policyholder
   - Trigger: Bill To dropdown selection
   - Affected: divBillingInfoAddress (10+ address fields)

**Documentation Pattern:**

Within field documentation, include **Progressive Disclosure** subsection:

```markdown
**Progressive Disclosure:**

- **Trigger:** [Field name] = [value]
- **Behavior:** [This field] appears and becomes [required/enabled/visible]
- **Affected When:** [Specific condition]
```

---

## Application Page Conditional Validation Patterns

**Application Pages have extensive conditional validation** - fields that are optional in some contexts but required in others.

### Common Conditional Patterns:

**Pattern 1: Parent-Child Conditional Required**
- If parent field has value → child field becomes required
- Examples:
  - Prior Insurer ≠ "None" → Expiration Date required
  - Phone Number entered → Phone Type required
  - Pay Plan requires EFT → EFT fields required
  - Legal Entity = "Other" → Other Entity textbox required

**Pattern 2: Compound Validation (OR logic)**
- At least one of multiple fields must be filled
- Examples:
  - Phone OR Email required (at least one)
  - SSN OR FEIN required for Commercial entities

**Pattern 3: Progressive Disclosure Conditional Required**
- Field hidden initially, appears and becomes required when condition met
- Examples:
  - EFT section hidden, appears when Pay Plan requires EFT → All EFT fields required
  - Other Entity textbox hidden, appears when Legal Entity = "Other" → Required

### Documentation Requirement:

**For ALL conditional validations, document in TWO places:**

**1. Field Required Status Line (CRITICAL):**
```markdown
- **Required Status:** Conditional Required - If [parent field/condition], then this field is required
```

**Examples:**
```markdown
- **Required Status:** Conditional Required - If Prior Insurer is not None, then this field is required
- **Required Status:** Conditional Required - If Phone Number is entered, then this field is required
- **Required Status:** Compound Required - At least one of Phone or Email must be provided
```

**2. Validation Rules Subsection (Detail):**
```markdown
**Validation Rules:**

**Business Rule Enforced:**
- **Condition:** If [parent field] is [value/not None/etc.] → This field must be provided
- **Validation Architecture:** [Validator delegation chain]
- **Validation Type:** Conditional Required / Compound Required
- **Error Message:** **"[Exact error text]"**
- **Conditional Logic:** [Detailed business explanation]

**Validation Location:** [File path] Lines [range] ([validator class/method])
```

This ensures conditional logic is visible at both high-level (Required Status) and detailed level (Validation Rules).

---

### Application-Specific Alert Patterns

**Expected Alert Categories for Application Pages:**

**Reference Metadata:** `//ifi/meta/application_page_patterns` → `expected_alert_patterns`

1. **Required Field Validation Alerts:**
   - Policyholder name, address required fields
   - Billing required fields (payment method, pay plan)
   - Prior carrier required fields (previous insurer, expiration date)
   - Location required fields (street, city, state, ZIP, county)

2. **Billing/EFT Validation Alerts:**
   - EFT account format validation (routing number = 9 digits)
   - Bank account number format
   - Deduction day range (1-31)
   - EFT terms agreement required

3. **Prior Carrier Date Validation Alerts:**
   - Expiration date format
   - Expiration date must be past (or within range)

4. **Effective Date Validation Alerts:**
   - Effective date format (MM/DD/YYYY)
   - Effective date range (minimum/maximum dates)
   - Future/past date rules

5. **Producer Selection Validation Alerts:**
   - Producer assignment required (if applicable to LOB)

6. **Location/Address Validation Alerts:**
   - Geocoding validation
   - County lookup validation
   - State eligibility validation

**Coverage Page alert patterns are different:**
- Coverage selection alerts
- Limit validation alerts
- Endorsement conflict alerts
- Deselection confirmation dialogs

---

## Data Storage Patterns

**Application Page typically stores to these Quote object areas:**

**Reference Metadata:** `//ifi/meta/application_page_patterns` → `data_storage_paths`

### Expected Storage Paths:

- `Quote.PolicyHolder` properties (name, address, contact, tax ID)
- `Quote.Locations` collection (workplace addresses, business locations)
- `Quote.BillingInfo` properties (payment method, EFT details, pay plan)
- `Quote.ProducerInfo` properties (producer assignment, contact)
- `Quote.EffectiveDate` property (policy effective date)
- `Quote.PriorCarrier` properties (previous insurer, dates, coverage)
- `Quote.LossHistory` collection (loss/accident items)
- `Quote.AdditionalPolicyholders` collection (additional named insureds)

**Coverage Page stores to different areas:**
- `Quote.Coverages` collection (coverage selections)
- `Quote.Endorsements` collection (endorsement selections)
- Coverage-specific properties (limits, deductibles, etc.)

---

## Inventory Verification Gates

**Used By:** Doug (Phase 0 preparation), Rita (Pre-extraction verification)

### Pre-Extraction Verification Checklist:

**BEFORE Phase 1 Extraction begins, verify:**

#### Gate 1: Scope Confirmation
❓ **Question:** Is `VR3[LOB]App.aspx` in inventory?
- ✅ YES = Application Page (correct scope)
- ❌ NO = Check if `vr3_[LOB].ascx` present (Coverage Page - wrong scope)

#### Gate 2: Shared Controls Present
❓ **Question:** Does inventory include Billing, Policyholder, Prior Carrier, Producer, E-signature controls?
- ✅ YES = Proceed with extraction
- ❌ NO = **STOP** - Inventory incomplete, expand to include shared controls

#### Gate 3: LOB vs Shared Split
❓ **Question:** Does inventory distinguish between LOB-specific and shared controls?
- ✅ YES = Clear categorization
- ❌ NO = Risk of missing shared controls, request explicit categorization from Ingrid

#### Gate 4: Expected Sections Coverage
❓ **Question:** Do inventory files cover: Policyholder, Billing, Prior Carrier, Locations, Producer, E-signature?
- ✅ YES = All standard sections covered
- ❌ NO = **STOP** - Missing standard sections, expand inventory

### Inventory Structure Requirement:

**Ingrid's inventory MUST have two explicit sections:**

**Section 1: LOB-Specific Files**
- VR3[LOB]App.aspx (Application page)
- ctl_AppSection_[LOB] (main container)
- LOB-specific controls (Workplace, Named Individuals, etc.)
- LOB-specific JavaScript files
- LOB-specific helpers/handlers

**Section 2: SHARED CONTROLS USED BY APPLICATION PAGE** ⚠️ REQUIRED
- ctl_AppPolicyholder (.ascx + .ascx.vb + .designer.vb)
- ctl_Billing_Info_PPA (.ascx + .ascx.vb + .designer.vb)
- ctl_Prior_Carrier_PPA (.ascx + .ascx.vb + .designer.vb)
- ctlAccidentHistoryList (.ascx + .ascx.vb + .designer.vb)
- ctl_Producer (.ascx + .ascx.vb + .designer.vb)
- ctl_Esignature (.ascx + .ascx.vb + .designer.vb)
- ctl_App_Rate (.ascx + .ascx.vb + .designer.vb)
- (Plus any other shared controls referenced)

**If Section 2 is missing or empty:** **STOP** - Inventory incomplete, critical shared controls excluded.

---

## Expected Document Structure

**Application Page documents typically follow this structure:**

```markdown
# [LOB] Application Page - Complete Requirements Specification

**Analysis Scope Limitation**
[Standard scope disclaimer]

---

## 1.0 APPLICATION PAGE DATA COLLECTION

### 1.1 Policyholder Information
[Personal vs Commercial name fields, contact info, address]

### 1.2 [LOB-Specific Section - Locations/Addresses]
[Workplace Addresses (WCP), Business Locations (BOP), Garaging Locations (CAP)]

### 1.3 Prior Carrier Information
[Previous insurer, policy duration, dates]

### 1.4 Loss/Accident History
[Loss items repeater collection]

### 1.5 Billing Information
[Payment method, pay plans, EFT bank details, Bill To address]

### 1.6 Producer Assignment
[Producer selection]

### 1.7 E-Signature
[E-signature option, email]

### 1.8 Effective Date Selection
[Effective date field, validation]

### 1.X [LOB-Specific Sections]
[Named Individual endorsements (WCP), Additional interests (BOP), Drivers (CAP), etc.]

### 1.Y Additional Policyholders
[Additional named insureds - common for commercial LOBs]

---

## 2.0 NAVIGATION/WORKFLOW INTEGRATION

### 2.1 Workflow Navigation
[Application page workflow steps, tree navigation]

### 2.2 Rating Integration
[Rating triggers, quote rating workflow]

### 2.3 Cross-Module Integration
[Coverage → Application data requirements, Application → Coverage data flow]

---

## 3.0 INTEGRATED COMPONENTS (if applicable)

[Shared dropdowns, common components used across sections]

---

## 4.0 EVIDENCE AUDIT TRAIL

### 4.1 Analysis Methodology
### 4.2 Cross-System Integration Verification Summary
### 4.3 Source Evidence Locations
### 4.4 Analysis Completeness Status
```

---

## Section-Specific Guidance

### 1.1 Policyholder Information

**Expected Content:**
- **Personal Name Fields** (7 fields): First, Middle, Last, Suffix, Gender, SSN, Birth Date
- **Commercial Name Fields** (10 fields): Business Name, DBA, Legal Entity, Other Entity, Tax ID Type, FEIN/SSN, Business Started, Years Experience, Description of Operations
- **Contact Information** (5 fields): Email, Phone, Extension, Phone Type
- **Address Information** (12 fields): Street Number, Street Name, Apt/Suite, PO Box, ZIP, City (dual control), State, County, C/O fields

**Total Expected Fields:** 30-35 fields

**Progressive Disclosure:**
- Personal vs Commercial toggle (divPersName vs divCommName)
- Legal Entity "Other" toggle (txtOtherEntity)
- Tax ID Type toggle (FEIN vs SSN)
- City dual control (dropdown vs textbox)

**Validation Focus:**
- Required field validation (First Name, Last Name, Gender, Birth Date, Business Name, Legal Entity, ZIP, City, State, County)
- Format validation (SSN, FEIN, Birth Date)
- Conditional validation (Other Entity when "Other" selected)

---

### 1.5 Billing Information **← CRITICAL SECTION**

**Expected Content:**
- **Payment Method Fields** (3 fields): Method, Pay Plan, Bill To
- **EFT Information Fields** (7 fields): EFT terms agreement, Routing Number, Bank Name (auto-populated), Account Number, Account Type, Deduction Day
- **Bill To Address Fields** (10 fields): First Name, Last Name, Street Number, Street Name, Apt/Suite, PO Box, City, State, ZIP

**Total Expected Fields:** 13-20 fields

**Progressive Disclosure:**
- EFT section appears when pay plan requires EFT
- Bill To address appears when Bill To ≠ Policyholder
- EFT fields enabled when terms agreement checked

**Validation Focus:**
- Payment method required
- Pay plan required
- EFT routing number format (9 digits)
- Bank account number format
- Deduction day range (1-31)
- Bill To address required fields (when section visible)

**CRITICAL:** If Billing Information section is missing from Application Page document, 100% scope failure. Billing/EFT is ALWAYS present on Application Pages.

---

### 1.3 Prior Carrier Information

**Expected Content:**
- **Previous Insurer Field:** Dropdown with 100+ carrier options (typically 113 carriers)
- **Duration Field:** Textbox + dropdown scale (years/months) - dual control pattern
- **Policy Number Field:** Textbox (optional)
- **Expiration Date Field:** Textbox (required)

**Total Expected Fields:** 5 fields (4 if duration scale combined)

**Complete Option Set CRITICAL:**
- Previous Insurer dropdown typically has 113 carrier options
- Options are DATABASE-DEPENDENT (loaded from QuickQuote database)
- Must document as DATABASE-DEPENDENT with estimated count: "113 carrier options (verified from production system)"
- Do NOT leave vague: "various carriers available" ❌

**Validation Focus:**
- Previous Insurer required (dropdown selection)
- Expiration Date required and format validated
- Duration format validated if provided

---

### 1.4 Loss/Accident History

**Expected Content:**
- **Repeater Collection:** ctlAccidentHistoryList (parent) with ctlAccidentHistoryItem (child)
- **Collection Management:** Add Loss Item, Remove (with confirmation), Save
- **Individual Loss Fields** (7 fields): Type of Loss, Loss Date, Loss Amount, Fault Indicator, Loss Description

**Total Expected Fields:** 7 fields per loss item (repeater pattern)

**Progressive Disclosure:**
- Fault Indicator and Loss Description may be conditional based on Loss Type

**Validation Focus:**
- Type of Loss required
- Loss Date required and format validated
- Loss Amount required and currency formatted
- Conditional required: Fault Indicator, Loss Description (when rows visible)

---

## Button Documentation Pattern

**Context:** Buttons (LinkButtons, Buttons, Submit Buttons) require documentation for visibility conditions and click behavior.

### Standard Button Documentation Template:

**Use this template for ALL buttons:**

```markdown
---

**[Button Name] Button:**

- **Button Type:** [LinkButton/Button/Submit Button/Image Button]
- **Button Label:** **"[Exact button text]"**
- **Position:** [Section name], [Page name]
- **Visibility Status:** [See Visibility Options below]
- **Button Action:** [What happens when clicked - brief description of fact and not assumption, summary or any other inferences]

**Click Behavior:**

**Business Rule:**
- **Action:** [What happens when button clicked]
- **Success Condition:** [What happens if action succeeds]
- **Failure Condition:** [What happens if action fails - error message/alert]
- **Validation:** [Any validation performed before/during action]

**Source Evidence:** [File path] Lines [range] ([click handler method name])

---

**[Next Button Name] Button:**

[Repeat pattern]
```

### Button Visibility Status Options:

**1. Always Visible** - Button always displays regardless of context or data
```markdown
- **Visibility Status:** Always Visible
```
**Examples:** Save button, Add New button, Clear button

**2. Always Hidden** - Button never displays (not applicable to this LOB/page)
```markdown
- **Visibility Status:** Always Hidden - [Reason why not applicable]
```
**Examples:** 
- **"View CLUE Report"** for Commercial Lines (WCP, CAP, BOP, CGL) - CLUE Reports only available for Personal Lines
- LOB-specific buttons on wrong LOB page

**3. Conditional Visible - Page Context**
```markdown
- **Visibility Status:** Conditional Visible - Visible on [Page A], Hidden on [Page B]
```
**Examples:**
- Visible on Application Page, Hidden on Coverage Page
- Visible on Edit mode, Hidden on Read-Only mode

**4. Conditional Visible - Data Dependent**
```markdown
- **Visibility Status:** Conditional Visible - If [data condition], button displays; otherwise hidden
```
**Examples:**
- If loss history records exist, button displays; otherwise hidden
- If workplace count > 0, button displays; otherwise hidden

**5. Conditional Visible - Progressive Disclosure**
```markdown
- **Visibility Status:** Conditional Visible - If [parent field/section] is [condition], button displays
```
**Examples:**
- If EFT section is visible, EFT Terms Agreement button displays
- If endorsement is selected, endorsement detail button displays

**6. Conditional Enabled/Disabled (Visibility Separate)**
```markdown
- **Visibility Status:** Always Visible
- **Enabled Status:** Conditional - If [condition], button is enabled; otherwise disabled (grayed out)
```
**Examples:**
- Button always visible but enabled only when loss data exists
- Button always visible but disabled until required fields completed

**7. Conditional Visible - LOB-Specific**
```markdown
- **Visibility Status:** Conditional Visible - Visible for [LOB types], Hidden for [other LOB types]
```
**Examples:**
- View CLUE Report: Visible for Personal Lines (HOM, PPA), Hidden for Commercial Lines (WCP, CAP, BOP, CGL)
- LOB-specific report buttons

### Button Click Behavior Documentation:

**Document what happens when button is clicked:**

**Success Path:**
- What action is performed
- What data is saved/loaded/displayed
- What page/section user navigates to (if navigation button)

**Failure Path:**
- What validation is performed
- What error messages display if validation fails
- What alerts display if action fails

**Example:**

```markdown
**Click Behavior:**

**Business Rule:**
- **Action:** Attempts to retrieve CLUE report PDF from third-party reporting service for current quote
- **Success Condition:** If CLUE report data exists → PDF file downloads with filename "CLUE_{PolicyNumber}.pdf"
- **Failure Condition:** If no loss records found → Alert displays: **"No Loss Records Found."**
- **Validation:** None (report retrieval attempt always executes)

**Source Evidence:** ctlAccidentHistoryList.ascx.vb Lines 190-199 (lnkClueReport_Click event handler)
```

### When to Document Buttons:

✅ **Document when:**
- Button performs important action (Save, Add, Remove, Calculate, Generate Report)
- Button has conditional visibility
- Button triggers validation
- Button navigates to different page/section
- Button displays confirmation dialogs

❌ **May skip when:**
- Button is standard UI chrome (Close, Cancel in simple contexts)
- Button behavior is obvious and has no business logic

---


## Application Page vs Coverage Page Comparison

| Aspect | Application Page | Policy Level Coverages |
|--------|------------------|----------------------|
| **File Pattern** | VR3[LOB]App.aspx | vr3_[LOB].ascx |
| **Focus** | Data collection, policyholder info, billing | Coverage options, limits, endorsements |
| **Shared Controls** | **EXPECTED/REQUIRED** (7 mandatory) | Rare/minimal |
| **Primary Sections** | Policyholder, Billing, Prior Carrier, Locations, Producer, E-signature | General Info (3-5 fields), Endorsements (10-20) |
| **Field Count** | 80-120+ fields typical | 20-40 fields typical |
| **Validation Patterns** | Required fields, format validation, EFT validation | Coverage selection, limit validation, endorsement conflicts |
| **Progressive Disclosure** | Extensive (Personal/Commercial, EFT, Bill To, etc.) | Moderate (endorsement checkboxes → progressive fields) |
| **Repeater Collections** | Common (Locations, Loss History, Additional PH) | Rare (maybe Named Individuals for endorsements) |

---

## Common Failure Patterns

### Failure Pattern 1: Missing Shared Controls

**Symptom:** Application Page document missing 80% of content (no Billing/EFT, no Policyholder, no Prior Carrier)

**Root Cause:** Ingrid's inventory excluded shared controls, focused only on LOB-specific files

**Example:**
- Inventory: 32 LOB-specific files only
- Missing: 24 shared control files (8 controls × 3 files each)
- Result: Only LOB-specific sections documented (Workplace Addresses, Named Individuals), all standard Application Page sections missing

**Prevention:**
1. Verify shared controls present in inventory BEFORE Phase 1 extraction
2. Reference `//ifi/meta/application_page_patterns` metadata
3. Use verification gates (4 gates documented above)
4. Brief Ingrid explicitly: "Inventory MUST include all shared controls relative to the LOB"

**Learned From:** WCP App v2 (2025-11-25)

---

### Failure Pattern 2: Scope Confusion (Application vs Coverage)

**Symptom:** Wrong page analyzed (Coverage Page files when Application Page requested, or vice versa)

**Root Cause:** Ambiguous scope communication, file pattern not verified

**Example:**
- User requests: "WCP Application Page"
- Ingrid inventories: vr3_WCP.ascx (Coverage Page)
- Result: Coverage options documented instead of application data collection

**Prevention:**
1. Verify file pattern: VR3[LOB]App.aspx (Application) vs vr3_[LOB].ascx (Coverage)
2. Ask clarifying question if scope unclear
3. Check inventory for correct page file before extraction

---

## Quality Assurance for Application Pages

### Application Page-Specific Checks:

**Before delivering Application Page document, verify:**

- [ ] Policyholder Information section present (1.1)
- [ ] Billing Information section present (1.5) **← CRITICAL CHECK**
- [ ] Prior Carrier section present (1.3)
- [ ] Loss/Accident History section present (1.4)
- [ ] Producer Assignment section present (1.6)
- [ ] E-Signature section present (1.7)
- [ ] Effective Date documented (1.8 or within Rating Integration)
- [ ] All 7 mandatory shared controls documented
- [ ] EFT/banking data fully documented (payment method, bank account, routing number, pay plans)
- [ ] Prior Carrier carrier dropdown documented (113 options enumerated OR DATABASE-DEPENDENT noted)
- [ ] Repeater collections documented (Locations, Loss History, Additional Policyholders if applicable)

**If ANY mandatory section missing:** Document is incomplete for Application Page scope.

---

## Success Criteria

**An Application Page document following this standard will:**
- ✅ Include all 7 mandatory shared controls
- ✅ Document Billing/EFT data completely (payment method, bank details, pay plans)
- ✅ Document Policyholder information (Personal vs Commercial)
- ✅ Document Prior Carrier information (carrier dropdown with 100+ options)
- ✅ Document Loss History repeater collection
- ✅ Document Producer assignment
- ✅ Document E-signature capture
- ✅ Include LOB-specific sections (Locations, endorsement setup, etc.)
- ✅ Have 80-120+ fields documented (vs 20-40 for Coverage Pages)
- ✅ Focus on data collection and user input (vs coverage selection)

---

**End of Application Page Content Standard**
