### 1.5 Billing Information

The Billing Information section captures payment method, pay plan selection, and Electronic Funds Transfer (EFT) banking details for policy premium payment. This section includes progressive disclosure patterns where EFT-specific fields appear based on the selected pay plan, and Bill To address fields appear when billing to a party other than the policyholder.

#### 1.51 Payment Method and Pay Plan Selection

**Field:** Method

- **Field Type:** Dropdown
- **Label:** **"*Method:"**
- **Required:** Yes
- **Default:** None (blank selection)
- **Options:** DATABASE-DEPENDENT (populated from BillMethod lookup table at runtime) - typical options include: **"Direct Bill"**, **"Agency Bill"**, **"Recurring Credit Card"**
- **Progressive Disclosure:** None
- **Source:** ctl_Billing_Info_PPA.ascx (Lines 18-20)

**Field:** Pay Plan

- **Field Type:** Dropdown
- **Label:** **"*Pay Plan:"**
- **Required:** Yes
- **Default:** None (blank selection)
- **Options:** DATABASE-DEPENDENT (populated from PayPlan lookup table at runtime) - typical CAP options include: **"Annual"**, **"Semi-Annual"**, **"Quarterly"**, **"Monthly"**, **"EFT Monthly"**
- **Progressive Disclosure:** When **"EFT Monthly"** selected → EFT Information section (divEFTInfo) becomes visible
- **Source:** ctl_Billing_Info_PPA.ascx (Lines 23-25)

**Field:** Bill To

- **Field Type:** Dropdown
- **Label:** **"*Bill To:"**
- **Required:** Yes
- **Default:** None (blank selection)
- **Options:** DATABASE-DEPENDENT (populated from BillTo lookup table at runtime) - typical options include: **"Policyholder"**, **"Additional Policyholders"**, **"Other"**
- **Progressive Disclosure:** When **"Other"** selected → Bill To Address section (divBillingInfoAddress) becomes visible
- **Source:** ctl_Billing_Info_PPA.ascx (Lines 28-30)

**User Selections:**

Users select the payment method from the **"Method"** dropdown, choosing between Direct Bill, Agency Bill, or Recurring Credit Card options. The pay plan dropdown offers payment frequency options including Annual, Semi-Annual, Quarterly, Monthly, and EFT Monthly. When users select **"EFT Monthly"** as the pay plan, the system displays the EFT Information section requiring bank account details. The **"Bill To"** dropdown determines who receives the billing statement - when users select **"Other"**, the system displays additional fields to capture the billing addressee name and address information.

**Validation Rules:**

**Business Rule Enforced:**
- **Condition:** Method, Pay Plan, and Bill To are always required for all quotes
- **Validation Architecture:** 5-Layer validation (VB.NET code-behind ValidateControl → C# BillingInformationValidator.BillingInformationValidation)
- **Validation Type:** Required
- **Error Messages:**
  - **"Missing Method"** (if Method not selected)
  - **"Missing Pay Plan"** (if Pay Plan not selected)
  - **"Missing Bill To"** (if Bill To not selected)
- **Cross-Field Business Rule:** If Method = **"Agency Bill"** AND Bill To = **"Agent"** → invalid combination
- **Error Message:** **"Invalid Bill To and Method combination"**

**Validation Location:** ctl_Billing_Info_PPA.ascx.vb (Lines 341-391 ValidateControl) → BillingInformationValidator.cs (Lines 45-68)

**UI Alert Messages:**

- Alert: **"Missing Method"** - Displays when Method dropdown is blank upon save/rate
- Alert: **"Missing Pay Plan"** - Displays when Pay Plan dropdown is blank upon save/rate
- Alert: **"Missing Bill To"** - Displays when Bill To dropdown is blank upon save/rate
- Alert: **"Invalid Bill To and Method combination"** - Displays when Agency Bill method is combined with Bill To Agent (invalid pairing)

**Progressive Disclosure:**

- **Trigger:** Pay Plan = **"EFT Monthly"**
- **Behavior:** EFT Information section (divEFTInfo) appears with 7 EFT-specific fields (EFT Terms checkbox, Routing Number, Bank Name, Account Number, Account Type, Deduction Day)
- **Trigger:** Bill To = **"Other"**
- **Behavior:** Bill To Address section (divBillingInfoAddress) appears with 11 name and address fields

**Source Code Details:**

ctl_Billing_Info_PPA.ascx (Lines 1-151)
ctl_Billing_Info_PPA.ascx.vb (Lines 341-391 ValidateControl, Lines 395-470 Save, Lines 250-295 Progressive Disclosure)
BillingInformationValidator.cs (Lines 45-68)

---

#### 1.52 EFT Information (Electronic Funds Transfer)

**Note:** This section appears ONLY when Pay Plan = **"EFT Monthly"**

**EFT Terms Agreement:**

The system displays the following EFT terms text:

**"The agency hereby represents that this request for payment via EFT has been duly authorized by the insured. I (the agency) on behalf of the insured authorize Indiana Farmers Mutual Insurance Company to make electronic withdrawals from the bank account according to the account information shown. This authorization remains in effect until I revoke it and Indiana Farmers Mutual has time to act. I understand that these transactions must comply with U.S. laws and that if my bank returns a payment for any reason, Indiana Farmers Mutual may add a return payment fee and/or this may result in the cancellation of insurance. A payment that is dishonored may result in cancellation of insurance."**

**Field:** Agree To EFT Terms

- **Field Type:** Checkbox
- **Label:** **"I Agree to the above EFT Terms"**
- **Required:** Yes (when EFT section visible)
- **Default:** Unchecked
- **Progressive Disclosure:** When checked → EFT bank fields become enabled for input
- **Source:** ctl_Billing_Info_PPA.ascx (Line 51)

**Field:** Decline EFT Terms

- **Field Type:** Checkbox
- **Label:** **"I Decline to agree to the above EFT Terms"**
- **Required:** No
- **Default:** Unchecked
- **Progressive Disclosure:** Mutually exclusive with **"I Agree to the above EFT Terms"** checkbox
- **Source:** ctl_Billing_Info_PPA.ascx (Line 52)

**Field:** Bank Routing Number

- **Field Type:** Textbox
- **Label:** **"*Bank Routing Number"**
- **Required:** Yes (when EFT section visible AND Agree To EFT Terms checked)
- **Default:** None
- **MaxLength:** 9 characters (numeric only)
- **Progressive Disclosure:** Enabled when Agree To EFT Terms checked
- **Source:** ctl_Billing_Info_PPA.ascx (Lines 57-59)

**Field:** Bank Name (Display Only)

- **Field Type:** Label (auto-populated)
- **Label:** None (displays bank name after routing number validated)
- **Required:** N/A (display-only field)
- **Default:** None
- **Progressive Disclosure:** Populated automatically after valid routing number entered and lookup completes
- **Source:** ctl_Billing_Info_PPA.ascx (Line 60)

**Field:** Bank Account Number

- **Field Type:** Textbox
- **Label:** **"*Bank Account Number"**
- **Required:** Yes (when EFT section visible AND Agree To EFT Terms checked)
- **Default:** None
- **MaxLength:** 50 characters (numeric only)
- **Progressive Disclosure:** Enabled when Agree To EFT Terms checked
- **Source:** ctl_Billing_Info_PPA.ascx (Lines 65-66)

**Field:** Bank Account Type

- **Field Type:** Dropdown
- **Label:** **"*Bank Account Type"**
- **Required:** Yes (when EFT section visible AND Agree To EFT Terms checked)
- **Default:** None (blank option)
- **Options:**
  - (blank)
  - **"Checking"** (value: 1)
  - **"Savings"** (value: 2)
- **Progressive Disclosure:** Enabled when Agree To EFT Terms checked
- **Source:** ctl_Billing_Info_PPA.ascx (Lines 70-75)

**Field:** Deduction Day

- **Field Type:** Textbox
- **Label:** **"*Deduction Day"**
- **Required:** Yes (when EFT section visible AND Agree To EFT Terms checked)
- **Default:** None
- **MaxLength:** 2 characters (numeric value 1-31)
- **Progressive Disclosure:** Enabled when Agree To EFT Terms checked
- **Source:** ctl_Billing_Info_PPA.ascx (Lines 79-80)

**User Selections:**

When users select **"EFT Monthly"** as the pay plan, the EFT Information section appears displaying the EFT terms agreement text. Users must check the **"I Agree to the above EFT Terms"** checkbox to enable the EFT bank account fields. Once agreed, users enter the 9-digit bank routing number which triggers an automatic bank name lookup that populates the Bank Name label. Users then enter the bank account number (4-50 numeric digits), select the account type (**"Checking"** or **"Savings"**), and specify the monthly deduction day (1-31). All five fields are required when the EFT section is visible and the terms agreement is checked.

**Validation Rules:**

**Business Rule Enforced:**
- **Condition:** If Pay Plan = **"EFT Monthly"** → All EFT fields required AND Agree To EFT Terms must be checked
- **Validation Architecture:** 5-Layer validation (VB.NET code-behind ValidateControl → C# BillingInformationValidator.BillingInformationValidation with extensive EFT validation logic)
- **Validation Type:** Conditional Required + Format + Business Rule

**Agree To EFT Terms Validation:**
- **Rule:** Must be checked when EFT section visible
- **Error Message:** **"Missing EFT Terms"**
- **Source:** BillingInformationValidator.cs (Lines 112-117)

**Routing Number Validation:**
- **Rule 1 (Required):** Cannot be empty when EFT section visible
- **Error Message:** **"Missing Routing Number"**
- **Rule 2 (Length + Format):** Must be exactly 9 numeric digits
- **Error Message:** **"Routing Number must be exactly 9 numeric digits"**
- **Rule 3 (Valid Routing Number):** Must pass ABA routing number algorithm validation
- **Error Message:** **"Invalid Routing Number"**
- **Source:** BillingInformationValidator.cs (Lines 119-142)

**Account Number Validation:**
- **Rule 1 (Required):** Cannot be empty when EFT section visible
- **Error Message:** **"Missing Account Number"**
- **Rule 2 (Length + Format):** Must be numeric and 4-50 characters
- **Error Message:** **"Account Number must be numeric and between 4 and 50 characters"**
- **Source:** BillingInformationValidator.cs (Lines 144-155)

**Account Type Validation:**
- **Rule:** Must select **"Checking"** or **"Savings"** (cannot be blank) when EFT section visible
- **Error Message:** **"Missing Account Type"**
- **Source:** BillingInformationValidator.cs (Lines 157-161)

**Deduction Day Validation:**
- **Rule 1 (Required):** Cannot be empty when EFT section visible
- **Error Message:** **"Missing Deduction Date"**
- **Rule 2 (Range):** Must be between 1 and 31
- **Error Message:** **"Deduction Date must be between 1 and 31"**
- **Source:** BillingInformationValidator.cs (Lines 163-174)

**Validation Location:** ctl_Billing_Info_PPA.ascx.vb (Lines 341-391 ValidateControl) → BillingInformationValidator.cs (Lines 112-174)

**UI Alert Messages:**

- Alert: **"Missing EFT Terms"** - Displays when EFT Monthly pay plan selected but user has not checked **"I Agree to the above EFT Terms"**
- Alert: **"Missing Routing Number"** - Displays when Routing Number field is blank with EFT Monthly pay plan
- Alert: **"Routing Number must be exactly 9 numeric digits"** - Displays when Routing Number is not exactly 9 digits or contains non-numeric characters
- Alert: **"Invalid Routing Number"** - Displays when Routing Number fails ABA routing number algorithm validation
- Alert: **"Missing Account Number"** - Displays when Account Number field is blank with EFT Monthly pay plan
- Alert: **"Account Number must be numeric and between 4 and 50 characters"** - Displays when Account Number format/length is invalid
- Alert: **"Missing Account Type"** - Displays when Account Type dropdown is blank with EFT Monthly pay plan
- Alert: **"Missing Deduction Date"** - Displays when Deduction Day field is blank with EFT Monthly pay plan
- Alert: **"Deduction Date must be between 1 and 31"** - Displays when Deduction Day is outside valid range

**Progressive Disclosure:**

- **Trigger:** Pay Plan = **"EFT Monthly"**
- **Behavior:** divEFTInfo section (Lines 44-84) becomes visible, displaying EFT terms text and 7 EFT fields
- **Sub-Trigger:** Agree To EFT Terms checkbox checked
- **Behavior:** EFT bank account fields (Routing Number, Account Number, Account Type, Deduction Day) become enabled for user input

**Source Code Details:**

ctl_Billing_Info_PPA.ascx (Lines 44-84 EFT section)
ctl_Billing_Info_PPA.ascx.vb (Lines 280-295 Progressive Disclosure, Lines 341-391 ValidateControl)
BillingInformationValidator.cs (Lines 112-174 EFT validation logic)

---

#### 1.53 Bill To Address Information

**Note:** This section appears ONLY when Bill To = **"Other"**

**Field:** First Name (Bill To)

- **Field Type:** Textbox
- **Label:** **"*First Name"**
- **Required:** Yes (when Bill To section visible)
- **Default:** None
- **MaxLength:** Not specified
- **Source:** ctl_Billing_Info_PPA.ascx (Lines 95-97)

**Field:** Middle Name (Bill To)

- **Field Type:** Textbox
- **Label:** **"Middle Name"**
- **Required:** No
- **Default:** None
- **MaxLength:** Not specified
- **Source:** ctl_Billing_Info_PPA.ascx (Lines 100-102)

**Field:** Last Name (Bill To)

- **Field Type:** Textbox
- **Label:** **"*Last Name"**
- **Required:** Yes (when Bill To section visible)
- **Default:** None
- **MaxLength:** Not specified
- **Source:** ctl_Billing_Info_PPA.ascx (Lines 105-107)

**Field:** Street Number (Bill To)

- **Field Type:** Textbox
- **Label:** **"*Street Number:"**
- **Required:** Yes (when Bill To section visible) - must provide Street Number + Street Name OR P.O. Box
- **Default:** None
- **MaxLength:** Not specified
- **Source:** ctl_Billing_Info_PPA.ascx (Lines 113-115)

**Field:** Street (Bill To)

- **Field Type:** Textbox
- **Label:** **"*Street:"**
- **Required:** Yes (when Bill To section visible) - must provide Street Number + Street Name OR P.O. Box
- **Default:** None
- **MaxLength:** Not specified
- **Source:** ctl_Billing_Info_PPA.ascx (Lines 118-120)

**Field:** Apt/Suite Number (Bill To)

- **Field Type:** Textbox
- **Label:** **"Apt/Suite Number:"**
- **Required:** No
- **Default:** None
- **MaxLength:** Not specified
- **Source:** ctl_Billing_Info_PPA.ascx (Lines 123-124)

**Field:** P.O. Box (Bill To)

- **Field Type:** Textbox
- **Label:** **"P.O. Box:"**
- **Required:** Conditional - must provide Street Number + Street Name OR P.O. Box (when Bill To section visible)
- **Default:** None
- **MaxLength:** Not specified
- **Source:** ctl_Billing_Info_PPA.ascx (Lines 128-129)

**Field:** City (Bill To)

- **Field Type:** Textbox
- **Label:** **"*City:"**
- **Required:** Yes (when Bill To section visible)
- **Default:** None
- **MaxLength:** Not specified
- **Source:** ctl_Billing_Info_PPA.ascx (Lines 132-134)

**Field:** State (Bill To)

- **Field Type:** Dropdown
- **Label:** **"*State:"**
- **Required:** Yes (when Bill To section visible)
- **Default:** None
- **Options:** DATABASE-DEPENDENT (populated from state list at runtime)
- **Source:** ctl_Billing_Info_PPA.ascx (Lines 137-139)

**Field:** ZIP (Bill To)

- **Field Type:** Textbox
- **Label:** **"*ZIP:"**
- **Required:** Yes (when Bill To section visible)
- **Default:** None
- **MaxLength:** Not specified (5 or 9 digits with optional dash)
- **Source:** ctl_Billing_Info_PPA.ascx (Lines 142-143)

**User Selections:**

When users select **"Other"** from the **"Bill To"** dropdown, the Bill To Address section appears requiring the billing addressee name and address details. Users enter the first and last name (middle name optional), then provide either a street address (Street Number + Street Name with optional Apt/Suite Number) OR a P.O. Box address. City, State, and ZIP are always required. The system validates that users provide at least one complete address format (street address or P.O. Box) and prevents users from providing both simultaneously.

**Validation Rules:**

**Business Rule Enforced:**
- **Condition:** If Bill To = **"Other"** → All Bill To address fields required (Name + Address + City + State + ZIP)
- **Validation Architecture:** 5-Layer validation (VB.NET code-behind ValidateControl → C# BillingInformationValidator.BillingInformationValidation → AddressValidator for address validation)
- **Validation Type:** Conditional Required + Compound Address Validation

**Name Field Validation:**
- **Rule:** First Name and Last Name required when Bill To section visible
- **Error Messages:**
  - **"Missing First Name"**
  - **"Missing Last Name"**
- **Source:** BillingInformationValidator.cs (Lines 70-82)

**Address Compound Validation:**
- **Rule 1 (OR Logic):** Must provide (Street Number + Street Name) OR P.O. Box
- **Error Message:** **"Missing Street Number and Street Name, and P.O. Box"**
- **Rule 2 (Exclusion):** Cannot provide BOTH street address AND P.O. Box
- **Error Message:** **"Street Number and Street Name, and P.O. Box cannot both be provided"**
- **Source:** BillingInformationValidator.cs (Lines 84-110) → AddressValidator.cs (Lines 51-61)

**City/State/ZIP Validation:**
- **Rule:** City, State, and ZIP required when Bill To section visible
- **Error Messages:**
  - **"Missing City"**
  - **"Missing State"**
  - **"Missing Zip Code"**
- **ZIP Format Rule:** Must be 5 digits or 5+4 format
- **Error Message:** **"Invalid Zip Code"**
- **Source:** BillingInformationValidator.cs (Lines 84-110) → AddressValidator.cs (Lines 70-93)

**Validation Location:** ctl_Billing_Info_PPA.ascx.vb (Lines 341-391 ValidateControl) → BillingInformationValidator.cs (Lines 70-110) → AddressValidator.cs (Lines 51-93)

**UI Alert Messages:**

- Alert: **"Missing First Name"** - Displays when First Name field blank with Bill To = "Other"
- Alert: **"Missing Last Name"** - Displays when Last Name field blank with Bill To = "Other"
- Alert: **"Missing Street Number and Street Name, and P.O. Box"** - Displays when neither street address nor P.O. Box provided
- Alert: **"Street Number and Street Name, and P.O. Box cannot both be provided"** - Displays when both address types provided (mutual exclusion)
- Alert: **"Missing City"** - Displays when City field blank with Bill To = "Other"
- Alert: **"Missing State"** - Displays when State dropdown blank with Bill To = "Other"
- Alert: **"Missing Zip Code"** - Displays when ZIP field blank with Bill To = "Other"
- Alert: **"Invalid Zip Code"** - Displays when ZIP format is invalid

**Progressive Disclosure:**

- **Trigger:** Bill To = **"Other"**
- **Behavior:** divBillingInfoAddress section (Lines 86-149) becomes visible, displaying 11 name and address fields for the billing addressee

**Source Code Details:**

ctl_Billing_Info_PPA.ascx (Lines 86-149 Bill To Address section)
ctl_Billing_Info_PPA.ascx.vb (Lines 250-253 Progressive Disclosure, Lines 341-391 ValidateControl)
BillingInformationValidator.cs (Lines 70-110)
AddressValidator.cs (Lines 51-93)

---

### 1.6 Producer Assignment

The Producer Assignment section allows users to assign a producer or agent to the policy. This field is OPTIONAL with NO validation requirements per source code analysis.

#### 1.61 Producer Selection

**Field:** Producer

- **Field Type:** Dropdown
- **Label:** **"Producer"**
- **Required:** No (completely optional per source code - no validation enforced)
- **Default:** None (blank selection)
- **Width:** 300px
- **Options:** DATABASE-DEPENDENT (populated from producer/agent database list at runtime)
- **Progressive Disclosure:** None
- **Source:** ctl_Producer.ascx (Line 9)

**User Selections:**

Users can optionally select a producer or agent from the **"Producer"** dropdown to assign them to the policy. This field has NO validation requirements - users can leave it blank or select a producer without any system enforcement. The producer list is populated dynamically from the database containing available producers/agents for the user's organization.

**Validation Rules:**

**NO VALIDATION:** Per source code analysis, the Producer field has NO validation requirements. It is completely optional with no required field validation, no business rules, and no conditional logic. Users can save/rate the application whether or not a producer is selected.

**UI Alert Messages:**

**NO ALERTS:** No validation alerts exist for the Producer field since it has no validation requirements.

**Source Code Details:**

ctl_Producer.ascx (Lines 1-11)
ctl_Producer.ascx.vb (Lines 1-250) - No ValidateControl method present, no validation logic

---

### 1.7 E-Signature

The E-Signature section captures the user's preference for electronic signature delivery and the email address for signature delivery if electronic signature is selected. This section includes progressive disclosure where the email field becomes required only when the user selects **"Yes"** for e-signature.

#### 1.71 E-Signature Selection and Email

**Field:** Sign Application Using E-Signature

- **Field Type:** Radio Button List
- **Label:** **"Sign application using eSignature:"**
- **Required:** Yes (on Application Page - not required on Quote Rate)
- **Default:** None (no pre-selection)
- **Options:**
  - **"Yes"**
  - **"No"**
- **Progressive Disclosure:** When **"Yes"** selected → Email field becomes required
- **Source:** ctl_Esignature.ascx (Lines 9-12)

**Field:** E-Signature Email

- **Field Type:** Textbox
- **Label:** **"*Email:"**
- **Required:** Conditional Required - Yes when E-Signature = **"Yes"**, No when E-Signature = **"No"**
- **Default:** None
- **MaxLength:** 100 characters
- **Width:** 300px
- **Progressive Disclosure:** Required status changes based on E-Signature selection
- **Source:** ctl_Esignature.ascx (Lines 15-16)

**User Selections:**

Users must select either **"Yes"** or **"No"** for the e-signature option when on the Application Page. If users select **"Yes"**, the email field becomes required and must contain a valid email address for delivery of the electronic signature request. If users select **"No"**, the email field remains optional. The e-signature option determines the method of signature capture for the final application - electronic delivery via email or traditional paper signature.

**Validation Rules:**

**Business Rule Enforced:**
- **Condition:** E-Signature selection required on Application Page (not required on Quote Rate)
- **Validation Architecture:** 5-Layer validation (VB.NET code-behind ValidateControl → C# EsignatureValidator.ValidateEsignature)
- **Validation Type:** Required (on App Page) + Conditional Required (Email when "Yes") + Format (Email)

**E-Signature Selection Validation:**
- **Rule:** Must select **"Yes"** or **"No"** when on Application Page
- **Error Message:** **"Missing Signature selection"**
- **Source:** ctl_Esignature.ascx.vb (Lines 274-278)

**Email Conditional Required Validation:**
- **Rule:** If E-Signature = **"Yes"** → Email address required
- **Error Message:** **"Missing E-Signature Email"**
- **Source:** EsignatureValidator.cs (Lines 35-40)

**Email Format Validation:**
- **Rule:** If E-Signature = **"Yes"** AND Email provided → Must be valid email format (regex pattern validation)
- **Error Message:** **"Invalid E-Signature Email format"**
- **Source:** EsignatureValidator.cs (Lines 42-47)

**Validation Location:** ctl_Esignature.ascx.vb (Lines 256-285 ValidateControl, Lines 290-370 Save) → EsignatureValidator.cs (Lines 35-47)

**UI Alert Messages:**

- Alert: **"Missing Signature selection"** - Displays when user attempts to save/rate on Application Page without selecting **"Yes"** or **"No"** for e-signature
- Alert: **"Missing E-Signature Email"** - Displays when user selects **"Yes"** for e-signature but leaves email field blank
- Alert: **"Invalid E-Signature Email format"** - Displays when user provides email address that does not match valid email format pattern

**Progressive Disclosure:**

- **Trigger:** E-Signature radio button = **"Yes"**
- **Behavior:** Email field (txtEsigEmail) becomes required - validation enforces email presence and format
- **Trigger:** E-Signature radio button = **"No"**
- **Behavior:** Email field (txtEsigEmail) remains optional - validation does not enforce email presence

**Source Code Details:**

ctl_Esignature.ascx (Lines 1-20)
ctl_Esignature.ascx.vb (Lines 220-235 Progressive Disclosure, Lines 256-285 ValidateControl, Lines 290-370 Save)
EsignatureValidator.cs (Lines 35-47)

---

### 1.8 Effective Date Selection

The Effective Date Selection section captures the policy effective date through a popup date picker interface. This field includes extensive validation logic including minimum/maximum date range enforcement, state-specific date restrictions (historical Ohio rule), and company-specific new company date rules for Indiana Farmers Indemnity quotes.

#### 1.81 Rate Button and Effective Date Picker

**Button:** Rate

- **Button Type:** Button (HTML input)
- **Button Label:** **"Rate"**
- **Position:** ctl_App_Rate control, Application Page footer
- **Visibility Status:** Always Visible on Application Page
- **Button Action:** Opens Effective Date picker popup (div_EffectiveDate) for user to enter/confirm effective date before rating

**Click Behavior:**

**Business Rule:**
- **Action:** Displays Effective Date picker popup overlay with txtEffectiveDate field and hidden validation fields
- **Success Condition:** User enters valid effective date within acceptable range → Clicks **"OK"** button → Popup closes → Final rate button (btnFinalRate) triggers rating process
- **Failure Condition:** User enters invalid effective date (outside range, invalid format) → Validation alert displays → User must correct date before proceeding
- **Validation:** Effective Date minimum/maximum range validation, format validation, state-specific rules

**Source Evidence:** ctl_App_Rate.ascx (Line 13, btnShowEffectiveDate), ctl_App_Rate.ascx.vb (Lines 180-220 popup display logic)

---

**Field:** Effective Date

- **Field Type:** Textbox (within popup date picker)
- **Label:** **"*Effective Date:"**
- **Required:** Yes (for rating - not required on initial Application Page save)
- **Default:** None
- **MaxLength:** Not specified (date format MM/DD/YYYY)
- **Progressive Disclosure:** None (always required when rating)
- **Source:** ctl_App_Rate.ascx (Lines 23-24)

**Button:** OK (Effective Date Confirmation)

- **Button Type:** Button (HTML input)
- **Button Label:** **"OK"**
- **Position:** Effective Date picker popup (div_EffectiveDate)
- **Visibility Status:** Visible when Effective Date popup displayed
- **Button Action:** Confirms effective date selection, closes popup, triggers final rating

**Click Behavior:**

**Business Rule:**
- **Action:** Validates effective date entry → Closes popup → Triggers final rating process (btnFinalRate)
- **Success Condition:** Effective date is valid (within range, proper format) → Popup closes → Rating proceeds
- **Failure Condition:** Effective date is invalid → Validation alert displays → Popup remains open → User must correct date
- **Validation:** Effective Date minimum/maximum range, format, state-specific rules

**Source Evidence:** ctl_App_Rate.ascx (Line 27, btnEffectiveDateDone), ctl_App_Rate.ascx.vb (Lines 227-257 ValidateControl)

---

**User Selections:**

When users click the **"Rate"** button on the Application Page, the system displays the Effective Date picker popup. Users enter the policy effective date in MM/DD/YYYY format or use the date picker calendar (if JavaScript enabled). The system validates the entered date against minimum and maximum date ranges (typically -60 days to +90 days from current date, configurable per LOB and state). After entering a valid effective date and clicking **"OK"**, the popup closes and the system proceeds with the rating process. If the date is outside the acceptable range or fails state-specific validations, an alert displays and users must correct the date before proceeding.

**Validation Rules:**

**Business Rule Enforced:**
- **Condition:** Effective Date required for rating (not required for Application Page save without rating)
- **Validation Architecture:** 5-Layer validation (VB.NET code-behind ValidateControl → C# PolicyLevelValidator.PolicyValidation + inline VB.NET business rules)
- **Validation Type:** Required + Date Range (Min/Max) + State-Specific Rules + Company-Specific Rules

**Required Validation:**
- **Rule:** Effective Date cannot be empty when rating
- **Error Message:** **"Missing Effective Date"**
- **Source:** PolicyLevelValidator.cs (Lines 30-35)

**Date Range Validation (Minimum):**
- **Rule:** Effective Date must be on or after MinimumEffectiveDate (configurable, typically Today - 60 days)
- **Error Message:** **"Effective Date must be on or after [MinimumEffectiveDate]"**
- **Source:** PolicyLevelValidator.cs (Lines 37-42)

**Date Range Validation (Maximum):**
- **Rule:** Effective Date must be on or before MaximumEffectiveDate (configurable, typically Today + 90 days)
- **Error Message:** **"Effective Date must be on or before [MaximumEffectiveDate]"**
- **Source:** PolicyLevelValidator.cs (Lines 44-49)

**State-Specific Validation (Ohio - Historical Rule):**
- **Rule:** If SubQuotesContainsState("OH") → Effective Date must be >= 2/1/2021
- **Error Message:** **"You have selected Ohio as your state. We cannot write in Ohio prior to 2-1-21. Please change your effective date to 2-1-21 or later."**
- **Source:** ctl_App_Rate.ascx.vb (Lines 240-243)
- **Note:** Temporary validation rule for Ohio market entry - can be removed after 3/1/2021

**Company-Specific Validation (New Company Date - Indiana Farmers Indemnity):**
- **Rule:** If Database_DiaCompany = IndianaFarmersIndemnity → Effective Date must be >= NewCoGoverningStateEffDate (configured per state)
- **Error Message:** **"The effective date for rated Indiana Farmers Indemnity Quotes must be on or after [earliestNewCoEffectiveDate]"**
- **Source:** ctl_App_Rate.ascx.vb (Lines 245-248)
- **Note:** Enforces minimum effective date for new company (Indiana Farmers Indemnity) quotes based on state-specific go-live dates

**Date Crossing Validation (Endorsements):**
- **Rule:** Endorsement effective dates must not cross uncrossable date lines (policy expiration, billing dates, etc.)
- **Error Messages:** Various date-crossing error messages (hidden fields hdnAppBeforeDateMsg, hdnAppAfterDateMsg contain dynamic messages)
- **Source:** ctl_App_Rate.ascx JavaScript validation + VB.NET code-behind validation

**Validation Location:** ctl_App_Rate.ascx.vb (Lines 227-257 ValidateControl, Lines 240-248 State/Company-Specific Rules) → PolicyLevelValidator.cs (Lines 30-49)

**UI Alert Messages:**

- Alert: **"Missing Effective Date"** - Displays when user attempts to rate without entering an effective date
- Alert: **"Effective Date must be on or after [MinimumEffectiveDate]"** - Displays when entered date is before the minimum allowed date (typically Today - 60 days)
- Alert: **"Effective Date must be on or before [MaximumEffectiveDate]"** - Displays when entered date is after the maximum allowed date (typically Today + 90 days)
- Alert: **"You have selected Ohio as your state. We cannot write in Ohio prior to 2-1-21. Please change your effective date to 2-1-21 or later."** - Historical Ohio market entry restriction (temporary rule)
- Alert: **"The effective date for rated Indiana Farmers Indemnity Quotes must be on or after [earliestNewCoEffectiveDate]"** - Displays for Indiana Farmers Indemnity quotes when effective date precedes state-specific new company go-live date
- Alert: **"[Date Crossing Message]"** - Dynamic alert messages for endorsement date crossing validations (messages stored in hidden fields hdnAppBeforeDateMsg, hdnAppAfterDateMsg)

**Hidden Fields (Validation Support):**

The Effective Date validation system uses nine hidden fields to store validation parameters and dynamic error messages:

- **hdnAppOriginalEffectiveDate** - Original effective date (for endorsement comparison)
- **hdnAppMinimumEffectiveDate** - Minimum allowed effective date (configurable per LOB/state)
- **hdnAppMaximumEffectiveDate** - Maximum allowed effective date (configurable per LOB/state)
- **hdnAppMinimumEffectiveDateAllQuotes** - Minimum effective date across all subquotes (multi-state logic)
- **hdnAppMaximumEffectiveDateAllQuotes** - Maximum effective date across all subquotes (multi-state logic)
- **hdnAppQuoteHasMinimumEffectiveDate** - Boolean flag indicating if quote has minimum date restriction
- **hdnAppMinimumQuoteEffectiveDateIsGreaterThanDateForAllQuotes** - Boolean flag for multi-state date comparison
- **hdnAppBeforeDateMsg** - Dynamic error message for date before minimum
- **hdnAppAfterDateMsg** - Dynamic error message for date after maximum

**Source:** ctl_App_Rate.ascx (Lines 28-36)

**Source Code Details:**

ctl_App_Rate.ascx (Lines 1-47)
ctl_App_Rate.ascx.vb (Lines 180-220 Popup Display, Lines 227-257 ValidateControl, Lines 240-248 State/Company-Specific Validation)
PolicyLevelValidator.cs (Lines 30-49)
VR_ctl_App_Rate.js (Lines 1-500 JavaScript date validation)

---

### 1.9 Drivers

The Drivers section captures individual driver information for CAP policies using a repeater collection pattern. Each driver record contains six required fields (First Name, Last Name, Birth Date, DL Number, DL State, and optional Middle Name). The system enforces an endorsement transaction limit restricting driver additions/deletions to a maximum of 3 drivers per endorsement transaction.

#### 1.91 Driver Collection Management

**Collection Pattern:** Repeater-based list control (ctl_CAP_DriverList.ascx) using ctl_CAP_Driver.ascx child control for individual driver items.

**Collection Header:**

- **Dynamic Label:** **"Drivers (0)"** - Displays current driver count (e.g., **"Drivers (3)"** when 3 drivers exist)
- **Source:** ctl_CAP_DriverList.ascx (Line 8)

**Collection Management Buttons:**

**Button:** Add Driver (Top)

- **Button Type:** LinkButton
- **Button Label:** **"Add Driver"**
- **Position:** Collection header (top of driver list)
- **Visibility Status:** Always Visible on Application Page, Hidden on endorsements with >3 driver changes
- **Button Action:** Adds new blank driver record to collection

**Click Behavior:**

**Business Rule:**
- **Action:** Creates new driver instance → Adds to collection → Renders new driver accordion item with blank fields
- **Success Condition:** Driver count < transaction limit → New driver added successfully
- **Failure Condition:** Endorsement with >= 3 driver changes → Button hidden → Transaction limit message displays
- **Validation:** None (validation occurs on Save)

**Source Evidence:** ctl_CAP_DriverList.ascx (Line 10), ctl_CAP_DriverList.ascx.vb (Lines 100-120 btnAddDriver_Click)

---

**Button:** Save (Collection)

- **Button Type:** LinkButton
- **Button Label:** **"Save"**
- **Position:** Collection header (top of driver list)
- **Visibility Status:** Always Visible on Application Page
- **Button Action:** Validates and saves all driver records in collection

**Click Behavior:**

**Business Rule:**
- **Action:** Iterates through all driver items → Calls ValidateControl for each driver → If all valid: Save all drivers to Quote.Drivers collection → Display success message
- **Success Condition:** All driver records pass validation → Saved to database → Success message displays
- **Failure Condition:** Any driver record fails validation → Alert displays with specific field error → No save occurs until errors corrected
- **Validation:** All six driver fields validated per driver (First Name, Last Name, Birth Date, DL Number, DL State required)

**Source Evidence:** ctl_CAP_DriverList.ascx (Line 11), ctl_CAP_DriverList.ascx.vb (Lines 180-220 btnSave_Click)

---

**Button:** Add Driver (Bottom)

- **Button Type:** Button
- **Button Label:** **"Add Driver"**
- **Position:** Collection footer (bottom of driver list)
- **Visibility Status:** Conditional Visible - Visible on Application Page new business, Hidden on endorsements
- **Button Action:** Same as Add Driver (Top) button

**Source Evidence:** ctl_CAP_DriverList.ascx (Line 30, ID: btnAddDriver)

---

**Button:** Save Drivers

- **Button Type:** Button
- **Button Label:** **"Save Drivers"**
- **Position:** Collection footer (bottom of driver list)
- **Visibility Status:** Conditional Visible - Visible on Application Page new business, Hidden on endorsements
- **Button Action:** Same as Save (Collection) button

**Source Evidence:** ctl_CAP_DriverList.ascx (Line 31, ID: btnSaveVehicles) - Note: Button ID references "Vehicles" but button label is "Save Drivers" (likely copy-paste naming inconsistency)

---

**Button:** Vehicles Page

- **Button Type:** Button
- **Button Label:** **"Vehicles Page"**
- **Position:** Collection footer (bottom of driver list)
- **Visibility Status:** Conditional Visible - Visible on Application Page new business, Hidden on endorsements
- **Button Action:** Navigates user to Vehicles section

**Source Evidence:** ctl_CAP_DriverList.ascx (Line 32, ID: btnVehicles)

---

**Button:** Rate This Quote

- **Button Type:** Button
- **Button Label:** **"Rate This Quote"**
- **Position:** Collection footer (bottom of driver list)
- **Visibility Status:** Conditional Visible - Visible on Application Page new business, Hidden on endorsements
- **Button Action:** Triggers rating process (opens Effective Date picker popup)

**Source Evidence:** ctl_CAP_DriverList.ascx (Line 33, ID: btnSaveAndRate)

---

**Endorsement Transaction Limit Message:**

**Message:** **"Only 3 drivers can be added or deleted per transaction, contact your underwriter for changes involving more than 3."**

**Visibility:** Hidden by default (display:none), shown when endorsement transaction involves >3 driver additions/deletions

**Source:** ctl_CAP_DriverList.ascx (Lines 26-28, divEndorsementMaxTransactionsMessage)

---

#### 1.92 Individual Driver Field Specifications

**Field:** First Name

- **Field Type:** Textbox
- **Label:** **"*First Name:"**
- **Required:** Yes (on Application Page OR Add/Delete Driver endorsement with new driver)
- **Default:** None
- **MaxLength:** 55 characters
- **Source:** ctl_CAP_Driver.ascx (Lines 19-20)

**Field:** Middle Name

- **Field Type:** Textbox
- **Label:** **"Middle Name:"**
- **Required:** No
- **Default:** None
- **MaxLength:** 55 characters
- **Source:** ctl_CAP_Driver.ascx (Lines 27-28)

**Field:** Last Name

- **Field Type:** Textbox
- **Label:** **"*Last Name:"**
- **Required:** Yes (on Application Page OR Add/Delete Driver endorsement with new driver)
- **Default:** None
- **MaxLength:** 55 characters
- **Source:** ctl_CAP_Driver.ascx (Lines 37-38)

**Field:** Birth Date

- **Field Type:** Textbox
- **Label:** **"*Birth Date:"**
- **Required:** Yes (on Application Page OR Add/Delete Driver endorsement with new driver)
- **Default:** None
- **MaxLength:** Not specified (date format MM/DD/YYYY expected)
- **Source:** ctl_CAP_Driver.ascx (Lines 23-24)

**Field:** DL Number (Driver License Number)

- **Field Type:** Textbox
- **Label:** **"*DL Number:"**
- **Required:** Yes (on Application Page OR Add/Delete Driver endorsement with new driver)
- **Default:** None
- **MaxLength:** 55 characters
- **Source:** ctl_CAP_Driver.ascx (Lines 32-33)

**Field:** DL State (Driver License State)

- **Field Type:** Dropdown
- **Label:** **"*DL State:"**
- **Required:** Yes (on Application Page OR Add/Delete Driver endorsement with new driver)
- **Default:** None (blank selection)
- **Options:** DATABASE-DEPENDENT (populated from state list at runtime)
- **Source:** ctl_CAP_Driver.ascx (Lines 41-42)

**Individual Driver Action Buttons:**

**Button:** Remove

- **Button Type:** LinkButton
- **Button Label:** **"Remove"**
- **Position:** Individual driver item header
- **Visibility Status:** Always Visible for each driver item
- **Button Action:** Removes driver from collection with confirmation dialog

**Click Behavior:**

**Business Rule:**
- **Action:** Displays JavaScript confirmation dialog → If user confirms: Removes driver from collection → Refreshes driver list
- **Success Condition:** User confirms removal → Driver removed from collection → Driver list refreshed
- **Failure Condition:** User cancels removal → Driver remains in collection
- **Validation:** None (confirmation is only gate)

**Source Evidence:** ctl_CAP_Driver.ascx (Line 11), ctl_CAP_Driver.ascx.vb (Lines 140-160 lnkRemove_Click)

---

**User Selections:**

Users manage the driver collection by clicking **"Add Driver"** to add new driver records to the collection. For each driver, users enter First Name, Last Name (both required), optional Middle Name, Birth Date (required, MM/DD/YYYY format), DL Number (required), and select DL State from the dropdown (required). Users can remove drivers by clicking the **"Remove"** link on each driver item, which displays a confirmation dialog before deletion. The **"Save"** button validates all driver records and saves them to the database. On endorsements, the system enforces a transaction limit of 3 driver additions/deletions per endorsement - if users attempt to add/delete more than 3 drivers, the system displays a transaction limit message directing them to contact their underwriter for assistance.

**Validation Rules:**

**Business Rule Enforced:**
- **Condition:** All six driver fields (First Name, Last Name, Birth Date, DL Number, DL State, Middle Name) validated on Application Page OR Add/Delete Driver endorsement with new driver
- **Validation Architecture:** 2-Layer validation (VB.NET code-behind ValidateControl method with inline validation logic)
- **Validation Type:** Required + Format (Birth Date)

**First Name Validation:**
- **Rule:** Cannot be empty when on Application Page or new driver on endorsement
- **Error Message:** **"Missing First Name"**
- **Source:** ctl_CAP_Driver.ascx.vb (Lines 139-154)

**Last Name Validation:**
- **Rule:** Cannot be empty when on Application Page or new driver on endorsement
- **Error Message:** **"Missing Last Name"**
- **Source:** ctl_CAP_Driver.ascx.vb (Lines 139-154)

**Birth Date Validation:**
- **Rule:** Cannot be empty when on Application Page or new driver on endorsement
- **Error Message:** **"Missing Birth Date"**
- **Source:** ctl_CAP_Driver.ascx.vb (Lines 139-154)

**DL Number Validation:**
- **Rule:** Cannot be empty when on Application Page or new driver on endorsement
- **Error Message:** **"Missing DL number"**
- **Source:** ctl_CAP_Driver.ascx.vb (Lines 139-154)

**DL State Validation:**
- **Rule:** Must select a state from dropdown (SelectedIndex > 0) when on Application Page or new driver on endorsement
- **Error Message:** **"Missing DL state"**
- **Source:** ctl_CAP_Driver.ascx.vb (Lines 139-154)

**Endorsement Transaction Limit:**
- **Rule:** On Add/Delete Driver endorsements, cannot add or delete more than 3 drivers per transaction
- **Error Message:** **"Only 3 drivers can be added or deleted per transaction, contact your underwriter for changes involving more than 3."** (displayed as informational message, not validation alert)
- **Source:** ctl_CAP_DriverList.ascx (Lines 26-28)

**Validation Location:** ctl_CAP_Driver.ascx.vb (Lines 139-154 ValidateControl, Lines 160-210 Save)

**UI Alert Messages:**

- Alert: **"Missing First Name"** - Displays when First Name field is blank upon save
- Alert: **"Missing Last Name"** - Displays when Last Name field is blank upon save
- Alert: **"Missing Birth Date"** - Displays when Birth Date field is blank upon save
- Alert: **"Missing DL number"** - Displays when DL Number field is blank upon save
- Alert: **"Missing DL state"** - Displays when DL State dropdown has no selection upon save

**Informational Message (Not Validation Alert):**
- Message: **"Only 3 drivers can be added or deleted per transaction, contact your underwriter for changes involving more than 3."** - Displays on endorsements when transaction limit reached (divEndorsementMaxTransactionsMessage)

**Progressive Disclosure:**

**Endorsement Field Enablement:**
- **Trigger:** Quote is endorsement (IsQuoteEndorsement = True) AND Driver is existing driver (not new driver added during endorsement)
- **Behavior:** All six driver fields become disabled (read-only) - users cannot edit existing driver information on endorsements, only add new drivers or remove existing drivers
- **Source:** ctl_CAP_Driver.ascx.vb Populate() (Lines 90-98)

**Source Code Details:**

ctl_CAP_Driver.ascx (Lines 1-47 Individual driver control)
ctl_CAP_DriverList.ascx (Lines 1-39 Driver list management)
ctl_CAP_Driver.ascx.vb (Lines 90-98 Populate with progressive disclosure, Lines 139-154 ValidateControl, Lines 160-210 Save)
ctl_CAP_DriverList.ascx.vb (Lines 100-120 Add driver, Lines 180-220 Save drivers)

---

### 1.10 Vehicles

The Vehicles section captures individual vehicle information for CAP policies using a repeater collection pattern. Each vehicle record contains VIN (required), VIN lookup integration for automatic population of vehicle details (Year, Make, Model, Size, Cost, Class Code, Symbols), and optional Loss/Payee assignment fields (Loss/Payee Name, Loss/Payee Type, ATIMA). The VIN field includes extensive validation logic including length validation (different rules for pre-1981 vs 1981+ vehicles), format validation (alphanumeric only), and VIN lookup integration with error handling.

#### 1.101 Vehicle Collection Management

**Collection Pattern:** Repeater-based list control (ctl_CAP_App_Vehiclelist.ascx) using ctl_CAP_App_Vehicle.ascx child control for individual vehicle items.

**Collection Management:** Similar to Driver collection - Add Vehicle, Save Vehicle, Remove buttons with repeater structure

**Source:** ctl_CAP_App_Vehiclelist.ascx (Lines 1-11)

---

#### 1.102 Individual Vehicle Field Specifications

**Informational Text:**

The system displays the following informational message at the top of each vehicle item:

**"Adding or changes to the VIN may return data that will adjust your class code based on the correct size and cost. The premium will be adjusted accordingly."**

**Source:** ctl_CAP_App_Vehicle.ascx (Lines 17-20)

---

**Field:** VIN (Vehicle Identification Number)

- **Field Type:** Textbox
- **Label:** **"*VIN:"**
- **Required:** Yes (for all validation types EXCEPT quoteRate where VIN can be partially complete)
- **Default:** None
- **MaxLength:** 30 characters
- **Progressive Disclosure:** Triggers VIN lookup on blur → Populates hidden fields (Year, Make, Model, Size, Cost, Class Code, Symbols)
- **Source:** ctl_CAP_App_Vehicle.ascx (Lines 22-24)

**Field:** Loss/Payee Name

- **Field Type:** Dropdown
- **Label:** **"Loss/Payee Name:"**
- **Required:** No
- **Default:** None (blank selection)
- **Options:** DATABASE-DEPENDENT (populated from Additional Interest list at runtime)
- **Progressive Disclosure:** None
- **Source:** ctl_CAP_App_Vehicle.ascx (Lines 25-28)

**Field:** Loss/Payee Type

- **Field Type:** Dropdown
- **Label:** **"Loss/Payee Type:"**
- **Required:** No
- **Default:** None (blank selection)
- **Options:**
  - **"CA 20 01 Additional Interest"** (value: 64)
  - **"CA 99 44 Loss Payable"** (value: 76)
- **Progressive Disclosure:** None
- **Source:** ctl_CAP_App_Vehicle.ascx (Lines 35-40)

**Field:** ATIMA

- **Field Type:** Dropdown
- **Label:** **"ATIMA:"**
- **Required:** No
- **Default:** **"None"** (value: 0)
- **Options:**
  - **"None"** (value: 0)
  - **"ATIMA"** (value: 1)
  - **"ISAOA"** (value: 2)
  - **"ATIMA/ISAOA"** (value: 3)
- **Progressive Disclosure:** None
- **Source:** ctl_CAP_App_Vehicle.ascx (Lines 43-50)

---

**Hidden Fields (VIN Lookup Results):**

The VIN lookup process populates 19 hidden fields with vehicle details retrieved from the VIN database:

**Vehicle Details:**
- **hdnVehicleNum** - Internal vehicle number
- **hdnVehicleYear** - Vehicle year
- **hdnVehicleMake** - Vehicle make
- **hdnVehicleModel** - Vehicle model
- **hdnVehicleSize** - Vehicle size classification
- **hdnVehicleCostNew** - Vehicle cost new
- **hdnVehicleClassCode** - Vehicle class code (impacts rating)

**Rating Details:**
- **hdnRateType** - Rate type code
- **hdnUseCode** - Vehicle use code
- **hdnOperator** - Operator code
- **hdnOperatorType** - Operator type code
- **hdnTrailerType** - Trailer type code
- **hdnRadius** - Radius code
- **hdnSecClass** - Secondary class code
- **hdnSecClassType** - Secondary class type code

**Symbol Details:**
- **hdnOtherThanCollisionSymbol** - Comprehensive coverage symbol
- **hdnCollisionSymbol** - Collision coverage symbol
- **hdnLiabilitySymbol** - Liability coverage symbol
- **hdnOtherThanCollisionOverride** - Comprehensive symbol override flag
- **hdnCollisionOverride** - Collision symbol override flag
- **hdnLiabilityOverride** - Liability symbol override flag

**VIN Validation:**
- **hdnValidVin** - Boolean flag indicating VIN validation success

**Source:** ctl_CAP_App_Vehicle.ascx (Lines 67-88)

---

**VIN Validation Popup:**

When VIN lookup fails validation, the system displays a popup (divVinLookupValidation) with error message and confirmation button.

**Popup Header:** **"Errors:"**

**Popup Message:** **"VIN could not be validated. Please confirm."**

**Button:** OK

- **Button Type:** Button
- **Button Label:** **"OK"**
- **Position:** VIN validation popup
- **Button Action:** User acknowledges VIN validation failure → Popup closes → User can proceed with unvalidated VIN or correct VIN

**Source:** ctl_CAP_App_Vehicle.ascx (Lines 53-64)

---

**User Selections:**

Users enter the 17-digit (or 5-17 for pre-1981 vehicles) VIN in the **"*VIN:"** field. When users leave the VIN field (onblur event), the system triggers a VIN lookup process via VinHandlerCAP.ashx web service. If the VIN is found in the database, the system automatically populates 19 hidden fields with vehicle details including Year, Make, Model, Size, Cost, Class Code, and Symbol assignments. If the VIN lookup fails or returns invalid data, the system displays a popup alert: **"VIN could not be validated. Please confirm."** Users can optionally assign a Loss/Payee Name from the Additional Interest dropdown, select a Loss/Payee Type (**"CA 20 01 Additional Interest"** or **"CA 99 44 Loss Payable"**), and choose an ATIMA designation if applicable. All three Loss/Payee fields are optional. The informational text at the top of each vehicle section warns users that VIN changes may adjust the class code and premium accordingly.

**Validation Rules:**

**Business Rule Enforced:**
- **Condition:** VIN field validated for all validation types (appRate, quoteRate, endorsement) with different rules per validation type
- **Validation Architecture:** 5-Layer validation (VB.NET code-behind ValidateControl → C# VINValidator.VINValidation with extensive VIN validation logic)
- **Validation Type:** Required + Length (Context-Dependent) + Format + Business Rule (Class Code on App Rate)

**VIN Required Validation:**
- **Rule:** VIN cannot be empty for all validation types EXCEPT quoteRate (quoteRate allows blank VIN)
- **Error Message:** **"Missing VIN"**
- **Source:** VINValidator.cs (Lines 29-31)

**VIN Length Validation (1981+ Vehicles):**
- **Rule 1 (Quote Rate / Endorsement):** If vehicle.Year >= 1981 AND validationType = quoteRate/endorsement: VIN must be 8-17 characters
- **Error Message:** **"VIN must be 8 - 17 characters"**
- **Rule 2 (App Rate):** If vehicle.Year >= 1981 AND validationType = appRate: VIN must be exactly 17 characters
- **Error Message:** **"VIN must be 17 characters"**
- **Source:** VINValidator.cs (Lines 36-59)

**VIN Length Validation (Pre-1981 Vehicles):**
- **Rule:** If vehicle.Year < 1981: VIN must be 5-17 characters
- **Error Message:** **"VIN must be 5 - 17 characters"**
- **Source:** VINValidator.cs (Lines 61-65)

**VIN Format Validation:**
- **Rule:** VIN must contain only alphanumeric characters (no special characters, spaces, or symbols)
- **Error Message:** **"VIN contains special characters"**
- **Source:** VINValidator.cs (Lines 67-71)

**Vehicle Year Validation:**
- **Rule:** Vehicle Year must be between 1981 and (current year + 1)
- **Error Message:** **"Year must be entered - no earlier than 1981 and no later than [current year + 1]"**
- **Source:** VINValidator.cs (Lines 75-80)

**Vehicle Class Code Validation (App Rate Only):**
- **Rule:** If on Application Page (IsOnAppPage = True) AND Class Code is empty after VIN lookup: invalid (VIN lookup must populate Class Code for rating)
- **Error Message:** **"Invalid class code due to VIN Lookup"**
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 295-297)

**Endorsement VIN Enablement:**
- **Rule:** If quote is endorsement: VIN field disabled (read-only) - users cannot edit VIN on endorsements
- **Source:** ctl_CAP_App_Vehicle.ascx.vb Populate() (Line 203)

**Validation Location:** ctl_CAP_App_Vehicle.ascx.vb (Lines 283-299 ValidateControl, Lines 302-500 Save) → VINValidator.cs (Lines 29-80)

**UI Alert Messages:**

- Alert: **"Missing VIN"** - Displays when VIN field is blank upon save/rate (except Quote Rate which allows blank VIN)
- Alert: **"VIN must be 8 - 17 characters"** - Displays for 1981+ vehicles at Quote Rate or Endorsement when VIN length is outside 8-17 character range
- Alert: **"VIN must be 17 characters"** - Displays for 1981+ vehicles at App Rate when VIN is not exactly 17 characters
- Alert: **"VIN must be 5 - 17 characters"** - Displays for pre-1981 vehicles when VIN length is outside 5-17 character range
- Alert: **"VIN contains special characters"** - Displays when VIN contains non-alphanumeric characters (spaces, dashes, special symbols)
- Alert: **"Year must be entered - no earlier than 1981 and no later than [current year + 1]"** - Displays when vehicle Year is outside valid range (1981 to current year + 1)
- Alert: **"Invalid class code due to VIN Lookup"** - Displays on Application Page when VIN lookup fails to populate Class Code (required for rating)

**VIN Validation Popup (Non-Alert):**
- Popup Message: **"VIN could not be validated. Please confirm."** - Displays when VIN lookup fails or returns invalid data (informational popup, not blocking validation alert - user can acknowledge and proceed)

**Progressive Disclosure:**

**VIN Lookup Triggered Fields:**
- **Trigger:** User enters VIN and leaves field (onblur event)
- **Behavior:** VinHandlerCAP.ashx web service called → If successful: Populates 19 hidden fields with vehicle details (Year, Make, Model, Size, Cost, Class Code, Symbols) → If unsuccessful: Displays VIN validation popup
- **Source:** ctl_CAP_App_Vehicle.ascx (Lines 67-88 hidden fields), VinHandlerCAP.ashx (VIN lookup web service)

**VIN Validation Failure Popup:**
- **Trigger:** VIN lookup fails validation (invalid VIN, VIN not found in database, web service error)
- **Behavior:** divVinLookupValidation popup appears with error message: **"VIN could not be validated. Please confirm."** → User clicks **"OK"** → Popup closes → User can correct VIN or proceed with unvalidated VIN
- **Source:** ctl_CAP_App_Vehicle.ascx (Lines 53-64)

**Endorsement VIN Field Enablement:**
- **Trigger:** Quote is endorsement (IsQuoteEndorsement = True)
- **Behavior:** VIN field (txtVinNumber) becomes disabled (read-only) - users cannot edit VIN on endorsements, only add new vehicles or remove existing vehicles
- **Source:** ctl_CAP_App_Vehicle.ascx.vb Populate() (Line 203)

**Informational Text:**
- **Display:** Always visible at top of each vehicle item
- **Message:** **"Adding or changes to the VIN may return data that will adjust your class code based on the correct size and cost. The premium will be adjusted accordingly."**
- **Purpose:** Informs users that VIN changes trigger class code recalculation which impacts premium

**Source Code Details:**

ctl_CAP_App_Vehicle.ascx (Lines 1-89 Individual vehicle control)
ctl_CAP_App_Vehiclelist.ascx (Lines 1-11 Vehicle list management)
ctl_CAP_App_Vehicle.ascx.vb (Lines 203 Endorsement enablement, Lines 283-299 ValidateControl, Lines 302-500 Save)
VINValidator.cs (Lines 29-80)
VinHandlerCAP.ashx (VIN lookup web service integration)

---

### 1.11 Coverage Symbols

The Coverage Symbols section defines which covered auto symbols apply to each coverage type for the CAP policy. This section presents a matrix of checkboxes where rows represent coverage types (Liability, Medical Payments, Uninsured/Underinsured Motorist, Comprehensive, Collision, Towing and Labor) and columns represent symbol numbers (1, 2, 3, 4, 7, 8, 9). Symbol selections are managed via JavaScript with NO server-side validation alerts - the system uses automatic mutual exclusivity behavior and client-side validation only.

#### 1.111 Coverage Symbol Selection Matrix

**Section Header:**

- **Header Text:** **"Covered Auto Coverage Symbols"**
- **Save Button:** **"Save"** link button (top right of section)
- **Source:** ctl_CAP_Symbols.ascx (Lines 6-8)

**Symbol Matrix Structure:**

The section displays a table where:
- **Rows:** Coverage types (7 rows for Liability, Medical Payments, UM/UIM, Comprehensive, Collision, Towing and Labor)
- **Columns:** Symbol numbers (1, 2, 3, 4, 7, 8, 9) - checkboxes for applicable symbols per coverage

**Note:** Not all symbol numbers apply to all coverage types. Each coverage type has a specific subset of applicable symbols based on ISO Commercial Auto policy forms.

---

#### 1.112 Liability Coverage Symbols

**Coverage Type:** Liability

**Applicable Symbols:** 1, 2, 3, 4, 7, 8, 9 (all seven symbols)

**Symbol Selection Fields:**

- **Symbol 1 Checkbox:** **"1"** (Any Auto)
- **Symbol 2 Checkbox:** **"2"** (Owned Autos Only)
- **Symbol 3 Checkbox:** **"3"** (Owned Private Passenger Autos Only)
- **Symbol 4 Checkbox:** **"4"** (Owned Autos Other Than Private Passenger Autos Only)
- **Symbol 7 Checkbox:** **"7"** (Specifically Described Autos)
- **Symbol 8 Checkbox:** **"8"** (Hired Autos)
- **Symbol 9 Checkbox:** **"9"** (Non-Owned Autos)

**User Selections:**

Users can select any combination of the seven symbol checkboxes for Liability coverage. Symbol 1 (**"Any Auto"**) is the broadest coverage providing liability for any auto, while Symbols 2-4, 7-9 restrict coverage to specific vehicle categories. Users commonly select Symbol 1 for comprehensive liability protection or select multiple specific symbols (e.g., Symbols 2, 8, 9) for owned, hired, and non-owned auto combinations.

**JavaScript Behavior:**

The symbol matrix uses JavaScript for client-side mutual exclusivity enforcement and conditional enablement. Specific mutual exclusivity rules may prevent certain symbol combinations (e.g., Symbol 1 may disable other symbols when selected, as "Any Auto" encompasses all other categories).

**Source:** ctl_CAP_Symbols.ascx (Lines 31-57)

---

#### 1.113 Medical Payments Coverage Symbols

**Coverage Type:** Medical Payments

**Applicable Symbols:** 2, 3, 4, 7 (four symbols)

**Symbol Selection Fields:**

- **Symbol 2 Checkbox:** **"2"** (Owned Autos Only)
- **Symbol 3 Checkbox:** **"3"** (Owned Private Passenger Autos Only)
- **Symbol 4 Checkbox:** **"4"** (Owned Autos Other Than Private Passenger Autos Only)
- **Symbol 7 Checkbox:** **"7"** (Specifically Described Autos)

**User Selections:**

Users select from four symbol options for Medical Payments coverage. Medical Payments typically applies to owned autos (Symbol 2), with options to restrict to specific vehicle types (Symbols 3, 4) or specifically described autos (Symbol 7). Symbols 1, 8, and 9 do NOT apply to Medical Payments per ISO Commercial Auto policy forms.

**Source:** ctl_CAP_Symbols.ascx (Lines 58-77)

---

#### 1.114 Uninsured/Underinsured Motorist Coverage Symbols

**Coverage Type:** Uninsured/Underinsured Motorist (UM/UIM)

**Applicable Symbols:** 2, 3, 4, 7 (four symbols)

**Progressive Disclosure:** This section has THREE possible displays based on state requirements:

**Display 1: Combined UM/UIM (Default):**

- **Row:** **"Uninsured/Underinsured Motorist"** (trUMUIMSymbols)
- **Symbol 2 Checkbox:** **"2"** (Owned Autos Only)
- **Symbol 3 Checkbox:** **"3"** (Owned Private Passenger Autos Only)
- **Symbol 4 Checkbox:** **"4"** (Owned Autos Other Than Private Passenger Autos Only)
- **Symbol 7 Checkbox:** **"7"** (Specifically Described Autos)
- **Source:** ctl_CAP_Symbols.ascx (Lines 78-91)

**Display 2: Separate UM (State-Specific):**

- **Row:** **"Uninsured Motorist"** (trUMSymbols, display:none by default)
- **Symbol 2 Checkbox:** **"2"** (Owned Autos Only)
- **Symbol 3 Checkbox:** **"3"** (Owned Private Passenger Autos Only)
- **Symbol 4 Checkbox:** **"4"** (Owned Autos Other Than Private Passenger Autos Only)
- **Symbol 7 Checkbox:** **"7"** (Specifically Described Autos)
- **Source:** ctl_CAP_Symbols.ascx (Lines 92-106)

**Display 3: Separate UIM (State-Specific):**

- **Row:** **"Underinsured Motorist"** (trUIMSymbols, display:none by default)
- **Symbol 2 Checkbox:** **"2"** (Owned Autos Only)
- **Symbol 3 Checkbox:** **"3"** (Owned Private Passenger Autos Only)
- **Symbol 4 Checkbox:** **"4"** (Owned Autos Other Than Private Passenger Autos Only)
- **Symbol 7 Checkbox:** **"7"** (Specifically Described Autos)
- **Source:** ctl_CAP_Symbols.ascx (Lines 107-120)

**User Selections:**

Users select from four symbol options for UM/UIM coverage. The display mode (combined vs separate UM/UIM) is determined by state selection via code-behind logic. In most states, UM and UIM are combined into a single row with one set of symbol selections. In some states, UM and UIM must be selected separately with independent symbol assignments per state regulatory requirements.

**Progressive Disclosure:**

- **Trigger:** State selection determines UM/UIM display mode (code-behind logic based on Quote.State)
- **Behavior:**
  - **Default:** trUMUIMSymbols row visible (combined UM/UIM)
  - **State-Specific Variation 1:** trUMSymbols row visible (separate UM), trUMUIMSymbols hidden
  - **State-Specific Variation 2:** trUIMSymbols row visible (separate UIM), trUMUIMSymbols hidden
- **Source:** ctl_CAP_Symbols.ascx.vb Populate() method (state-based toggle logic)

**Source:** ctl_CAP_Symbols.ascx (Lines 78-120)

---

#### 1.115 Comprehensive Coverage Symbols

**Coverage Type:** Comprehensive (Other Than Collision)

**Applicable Symbols:** 2, 3, 4, 7, 8 (five symbols)

**Symbol Selection Fields:**

- **Symbol 2 Checkbox:** **"2"** (Owned Autos Only)
- **Symbol 3 Checkbox:** **"3"** (Owned Private Passenger Autos Only)
- **Symbol 4 Checkbox:** **"4"** (Owned Autos Other Than Private Passenger Autos Only)
- **Symbol 7 Checkbox:** **"7"** (Specifically Described Autos)
- **Symbol 8 Checkbox:** **"8"** (Hired Autos)

**User Selections:**

Users select from five symbol options for Comprehensive coverage. Comprehensive (Other Than Collision) typically applies to owned autos (Symbol 2), with options to restrict to specific vehicle types (Symbols 3, 4), specifically described autos (Symbol 7), or include hired autos (Symbol 8). Symbols 1 and 9 do NOT apply to Comprehensive per ISO Commercial Auto policy forms.

**Source:** ctl_CAP_Symbols.ascx (Lines 121-140)

---

#### 1.116 Collision Coverage Symbols

**Coverage Type:** Collision

**Applicable Symbols:** 2, 3, 4, 7, 8 (five symbols)

**Symbol Selection Fields:**

- **Symbol 2 Checkbox:** **"2"** (Owned Autos Only)
- **Symbol 3 Checkbox:** **"3"** (Owned Private Passenger Autos Only)
- **Symbol 4 Checkbox:** **"4"** (Owned Autos Other Than Private Passenger Autos Only)
- **Symbol 7 Checkbox:** **"7"** (Specifically Described Autos)
- **Symbol 8 Checkbox:** **"8"** (Hired Autos)

**User Selections:**

Users select from five symbol options for Collision coverage. Collision typically applies to owned autos (Symbol 2), with options to restrict to specific vehicle types (Symbols 3, 4), specifically described autos (Symbol 7), or include hired autos (Symbol 8). Symbols 1 and 9 do NOT apply to Collision per ISO Commercial Auto policy forms. Collision and Comprehensive symbol selections are typically aligned (same symbols selected for both coverages).

**Source:** ctl_CAP_Symbols.ascx (Lines 141-160)

---

#### 1.117 Towing and Labor Coverage Symbols

**Coverage Type:** Towing and Labor

**Applicable Symbols:** 7 ONLY (one symbol)

**Symbol Selection Field:**

- **Symbol 7 Checkbox:** **"7"** (Specifically Described Autos)

**User Selections:**

Towing and Labor coverage applies ONLY to Symbol 7 (Specifically Described Autos) per ISO Commercial Auto policy forms. Users check the Symbol 7 checkbox to assign Towing and Labor coverage to specifically described autos in the policy. This is the only symbol applicable to this coverage type.

**Source:** ctl_CAP_Symbols.ascx (Lines 161-175)

---

#### 1.118 Symbol Definitions Reference Table

The section displays a reference table explaining each symbol definition for user guidance:

**Symbol Definitions:**

- **Symbol 1:** **"1. Any 'Auto'"** - Provides coverage for any auto
- **Symbol 2:** **"2. Owned 'Autos' Only"** - Restricts coverage to owned autos only
- **Symbol 3:** **"3. Owned Private Passenger 'Autos' Only"** - Restricts coverage to owned private passenger autos only
- **Symbol 4:** **"4. Owned 'Autos' Other Than Private Passenger 'Autos' Only"** - Restricts coverage to owned commercial autos (excluding private passenger)
- **Symbol 7:** **"7. Specifically Described 'Autos'"** - Restricts coverage to autos specifically described/scheduled in the policy
- **Symbol 8:** **"8. Hired 'Autos'"** - Provides coverage for hired/leased autos
- **Symbol 9:** **"9. Non-Owned 'Autos'"** - Provides coverage for non-owned autos (e.g., employee-owned autos used for business)

**Source:** ctl_CAP_Symbols.ascx (Lines 178-212)

---

**User Selections:**

Users review the coverage symbol matrix and select applicable symbols for each coverage type by checking the appropriate checkboxes. The symbol definitions reference table provides guidance on what each symbol number represents. Users must understand that Symbol 1 (**"Any Auto"**) is the broadest coverage option, while Symbols 2-4, 7-9 restrict coverage to specific vehicle categories. After making symbol selections, users click the **"Save"** link button to save their choices. The system enforces mutual exclusivity rules via JavaScript - for example, selecting Symbol 1 for Liability may automatically deselect other symbols since "Any Auto" encompasses all vehicle categories.

**Validation Rules:**

**NO SERVER-SIDE VALIDATION:** The Coverage Symbols section uses JavaScript-based client-side validation and automatic mutual exclusivity behavior. There are NO server-side validation rules, NO validation alerts, and NO error messages for symbol selections. The system relies on JavaScript to prevent invalid symbol combinations and guide users toward valid selections.

**JavaScript Mutual Exclusivity:**

JavaScript code manages symbol selection behavior, including:
- Automatic deselection of conflicting symbols (e.g., selecting Symbol 1 may deselect Symbols 2-4, 7-9)
- Conditional enablement/disablement of checkboxes based on coverage type
- State-specific UM/UIM display mode toggling (combined vs separate rows)

**Source:** VR_CAP_Symbols.js (JavaScript file, lines not specified in ASCX extraction)

**UI Alert Messages:**

**NO ALERTS:** No server-side validation alerts exist for Coverage Symbols. JavaScript handles validation with client-side behavior only (automatic checkbox toggling, conditional enablement, no alert popups).

**Progressive Disclosure:**

**UM/UIM State-Specific Display:**
- **Trigger:** State selection determines UM/UIM display mode (code-behind logic)
- **Behavior:**
  - **Default:** trUMUIMSymbols row visible (combined UM/UIM symbols)
  - **State-Specific:** trUMSymbols row visible OR trUIMSymbols row visible (separate UM/UIM symbols)
- **Source:** ctl_CAP_Symbols.ascx.vb Populate() method

**Source Code Details:**

ctl_CAP_Symbols.ascx (Lines 1-214)
ctl_CAP_Symbols.ascx.vb (Lines 1-300 Populate method for UM/UIM state-based display)
VR_CAP_Symbols.js (JavaScript mutual exclusivity and client-side validation logic)

---
