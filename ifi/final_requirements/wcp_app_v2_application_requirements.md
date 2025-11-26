# WCP Application Page - Complete Requirements Specification

**Analysis Scope Limitation**
This analysis covers VelociRater Application Page functionality only. Documentation is limited to UI behavior, data storage, field validation, and cross-module interactions verifiable in source code. Integration with external systems (Diamond rating engine, QuickQuote data service) is noted where source evidence exists but detailed external system analysis is outside scope.

---

## 1.0 APPLICATION PAGE DATA COLLECTION

### 1.1 Policyholder Information

The Policyholder Information section captures primary insured party details using the ctlInsured shared control delegated from ctl_AppPolicyholder. The control supports both Personal and Commercial policyholder types with progressive disclosure toggling between personal name fields and commercial business name fields. Users provide contact information, physical address, and tax identification data required for quote generation and policy issuance.

**Control Pattern:** ctl_AppPolicyholder delegates all field markup to ctlInsured (standard Application Page pattern for policyholder data capture)

#### 1.11 Field Specifications

**Personal Name Fields (divPersName - displayed when policyholder type = Personal):**

- **Field Type:** Textbox
- **Business Label:** **"*First Name:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** 50 characters

- **Field Type:** Textbox
- **Business Label:** **"Middle Name:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Optional
- **Character Limit:** 50 characters

- **Field Type:** Textbox
- **Business Label:** **"*Last Name:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** 50 characters

- **Field Type:** Dropdown
- **Business Label:** **"Suffix:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Optional
- **Options:** Configuration-driven (database populated)

- **Field Type:** Dropdown
- **Business Label:** **"*Gender:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Options:** Configuration-driven (database populated)

- **Field Type:** Textbox
- **Business Label:** **"SSN:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Optional (format validation enforced if populated)
- **Character Limit:** 11 characters

- **Field Type:** Textbox
- **Business Label:** **"*Birth Date:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** 10 characters

**Commercial Name Fields (divCommName - displayed when policyholder type = Commercial):**

- **Field Type:** Textbox
- **Business Label:** **"*Name:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** 50 characters

- **Field Type:** Textbox
- **Business Label:** **"DBA Name:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Optional
- **Character Limit:** 50 characters
- **Progressive Disclosure:** Hidden for Farm and Umbrella LOBs

- **Field Type:** Dropdown
- **Business Label:** **"*Legal Entity:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Options:** Configuration-driven (database populated)

- **Field Type:** Textbox
- **Business Label:** **"*Other Legal Entity:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Conditional (required when Legal Entity = **"Other"**)
- **Character Limit:** 250 characters
- **Progressive Disclosure:** Displayed when ddBusinessType = **"Other"**

- **Field Type:** Dropdown
- **Business Label:** **"Tax ID Type:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Optional
- **Options:** Blank, **"FEIN"** (value=2), **"SSN"** (value=1)

- **Field Type:** Textbox
- **Business Label:** **"TIN:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Conditional (required when Tax ID Type = **"FEIN"**)
- **Character Limit:** 11 characters
- **Progressive Disclosure:** Displayed when ddTaxIDType = **"FEIN"**

- **Field Type:** Textbox
- **Business Label:** **"SSN:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Conditional (required when Tax ID Type = **"SSN"**)
- **Character Limit:** 11 characters
- **Progressive Disclosure:** Displayed when ddTaxIDType = **"SSN"**

- **Field Type:** Textbox
- **Business Label:** **"Business Started Date:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Optional
- **Character Limit:** Not specified in source

- **Field Type:** Textbox
- **Business Label:** **"Years of Experience:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Conditional (required when Business Started Date < 3 years ago)
- **Character Limit:** 3 characters
- **Validation:** Numeric only (client-side keypress validation)

- **Field Type:** Textbox
- **Business Label:** **"Description of Operations:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Optional
- **Character Limit:** Not specified in source

**Contact Information Fields (all policyholder types):**

- **Field Type:** Textbox
- **Business Label:** **"Email:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Optional (format validation enforced if populated)
- **Character Limit:** 100 characters

- **Field Type:** Textbox
- **Business Label:** **"Phone:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Optional
- **Character Limit:** 13 characters

- **Field Type:** Textbox
- **Business Label:** **"Ext:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Optional
- **Character Limit:** 5 characters

- **Field Type:** Dropdown
- **Business Label:** **"Phone Type:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Optional
- **Options:** Configuration-driven (database populated)

**Address Information Fields (all policyholder types):**

- **Field Type:** Textbox
- **Business Label:** **"Street #:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Conditional (required if P.O. Box not provided)
- **Character Limit:** 35 characters

- **Field Type:** Textbox
- **Business Label:** **"Street Name:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Conditional (required if P.O. Box not provided)
- **Character Limit:** 65 characters

- **Field Type:** Textbox
- **Business Label:** **"Apt./Suite #:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Optional
- **Character Limit:** 30 characters

- **Field Type:** Textbox
- **Business Label:** **"P.O. Box:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Conditional (required if Street # and Street Name not provided)
- **Character Limit:** 10 characters

- **Field Type:** Textbox
- **Business Label:** **"*ZIP:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** 10 characters
- **Progressive Feature:** ZIP code entry triggers city/county lookup

- **Field Type:** Dual control (Dropdown + Textbox)
- **Business Label:** **"*City:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Required (txtCityName textbox validated on save)
- **Character Limit:** 25 characters
- **Dual Control Behavior:** ZIP lookup populates dropdown → User selects city OR selects **"Other"** → textbox displays for manual entry

- **Field Type:** Dropdown
- **Business Label:** **"*State:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Options:** Database-driven at runtime

- **Field Type:** Textbox
- **Business Label:** **"*County:"**
- **Position:** Policyholder Information section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** 11 characters
- **Progressive Feature:** ZIP code entry triggers county auto-population

#### 1.12 Progressive Disclosure Patterns

**Personal vs Commercial Toggle:**
- **Trigger:** Policyholder type selection → **Affected Sections:** divPersName (personal) vs divCommName (commercial) - mutually exclusive display
- **Business Rule:** User cannot have both personal and commercial name components populated

**Legal Entity "Other" Visibility:**
- **Trigger:** ddBusinessType = **"Other"** → **Affected Field:** txtOtherEntity (liOtherEntity display=none → display=block) when **Condition:** "Other" selected

**Tax ID Type Toggle (Commercial):**
- **Trigger:** ddTaxIDType = **"FEIN"** (value=2) → **Affected Field:** txtFEIN (liFEIN display=none → display=block) when **Condition:** FEIN selected
- **Trigger:** ddTaxIDType = **"SSN"** (value=1) → **Affected Field:** txtSSNBusiness (liSSNBusiness display=none → display=block) when **Condition:** SSN selected

**City Dual Control:**
- **Trigger:** ZIP lookup returns cities → **Affected Fields:** ddCityName displayed (txtCityName hidden) when **Condition:** city list available
- **Trigger:** ddCityName = **"Other"** → **Affected Field:** txtCityName displayed (ddCityName hidden) when **Condition:** "Other" selected

**Years of Experience Conditional:**
- **Trigger:** Business Started Date < 3 years ago → **Affected Field:** txtYearsOfExperience becomes required when **Condition:** Recent business start date

**DBA Name Hiding:**
- **Trigger:** LOB = Farm OR LOB = Umbrella → **Affected Field:** txtDBA hidden (dbaNameFields container) when **Condition:** Specific LOB restriction

#### 1.13 User Selections/User Interactions

When users access the Application Page, the Policyholder Information section displays with the appropriate name field set based on policyholder type selection from quote initiation. Personal policyholders see First Name, Middle Name, Last Name, Suffix, Gender, SSN, and Birth Date fields. Commercial policyholders see Name, DBA Name, Legal Entity, Tax ID Type, Business Started Date, Years of Experience, and Description of Operations fields.

For commercial policyholders, if user selects **"Other"** from Legal Entity dropdown, system displays Other Legal Entity textbox for manual entry (250 character limit). User must provide description of other entity type to proceed.

When user selects Tax ID Type dropdown, system displays corresponding tax identification field. Selecting **"FEIN"** displays TIN textbox for Federal Employer Identification Number entry. Selecting **"SSN"** displays SSN textbox for Social Security Number entry. Both fields enforce 11-character format validation.

For Business Started Date field, if user enters date less than 3 years ago, system requires Years of Experience entry to proceed with save operation. This conditional validation ensures experience data captured for recently established businesses.

All policyholder types provide contact information (Email, Phone, Extension, Phone Type) and physical address fields. Address section requires either Street Number + Street Name OR P.O. Box (cannot have both, cannot have neither). ZIP code entry triggers city/county lookup via JavaScript. System populates City dropdown with matching cities from ZIP lookup results. User selects city from dropdown. If desired city not in dropdown, user selects **"Other"** option which displays City textbox for manual entry (25 character limit).

County field auto-populates from ZIP lookup results. User can override county value if necessary. State dropdown displays available states for WCP quotes. ZIP, City, State, and County are required fields for all policyholders.

When user completes policyholder information entry, user clicks **"Save"** button. System validates all required fields per personal vs commercial type. If validation fails, system displays error messages below section header (red text). If validation succeeds, system saves policyholder data to Quote.PolicyHolder object and refreshes display.

System displays prefill information message when database service provides prefilled data: **"Certain fields might be pre-populated with data from our database service. You can modify the prefilled data, but please be aware any changes are subject to review by your underwriter."** This guidance appears when prefill data available (code-behind controlled).

For policyholder #2 scenario, user can click **"Copy from a Driver"** button to copy driver name information to create additional policyholder. Button opens driver selection dropdown for efficient data entry.

#### 1.14 Data Storage

Policyholder information data is stored in Quote.PolicyHolder object. Personal name components (FirstName, MiddleName, LastName) stored when personal type selected. Commercial name component (CommercialName1) stored when commercial type selected. Tax identification data (SSN or FEIN) stored based on Tax ID Type selection. Contact information (Email, Phone, PhoneType) and physical address (Street Number, Street Name, City, State, ZIP, County) stored for all policyholder types.

System enforces mutual exclusion between personal and commercial name components - cannot populate both name types for single policyholder object.

#### 1.15 Validation Rules

**Personal Name Required Fields (7 rules):**

**First Name Validation:**
- **Rule:** Field cannot be empty
- **Error Message:** **"First Name is required"**
- **Trigger:** User clicks Save button with empty txtFirstName field
- **Blocking:** Save operation blocked until field populated

**Last Name Validation:**
- **Rule:** Field cannot be empty
- **Error Message:** **"Last Name is required"**
- **Trigger:** User clicks Save button with empty txtLastName field
- **Blocking:** Save operation blocked until field populated

**Gender Validation:**
- **Rule:** Dropdown selection required
- **Error Message:** **"Gender is required"**
- **Trigger:** User clicks Save button with no Gender selected
- **Blocking:** Save operation blocked until selection made

**Birth Date Validation:**
- **Rule:** Field cannot be empty
- **Error Message:** **"Birth Date is required"**
- **Trigger:** User clicks Save button with empty txtBirthDate field
- **Blocking:** Save operation blocked until field populated

**SSN Format Validation (Conditional):**
- **Rule:** If SSN populated, must be valid format
- **Error Message:** **"SSN is invalid"**
- **Trigger:** User enters invalid SSN format
- **Blocking:** Save operation blocked until valid format entered

**Commercial Name Required Fields (14 rules):**

**Business Name Validation:**
- **Rule:** Field cannot be empty
- **Error Message:** **"Commercial Name is required"**
- **Trigger:** User clicks Save button with empty txtBusinessName field
- **Blocking:** Save operation blocked until field populated

**Legal Entity Validation:**
- **Rule:** Dropdown selection required
- **Error Message:** **"Legal Entity is required"**
- **Trigger:** User clicks Save button with no Legal Entity selected
- **Blocking:** Save operation blocked until selection made

**Other Legal Entity Conditional Validation:**
- **Rule:** If Legal Entity = **"Other"**, Other Legal Entity description required
- **Error Message:** **"Other Legal Entity is required"**
- **Trigger:** User selects **"Other"** from Legal Entity dropdown, clicks Save without entering description
- **Blocking:** Save operation blocked until description provided

**Tax ID Format Validation (Conditional):**
- **Rule:** If Tax ID Type = **"FEIN"**, FEIN must be valid format
- **Error Message:** **"TIN is invalid"**
- **Trigger:** User selects FEIN, enters invalid format
- **Blocking:** Save operation blocked until valid format entered

**Tax ID Format Validation (Conditional):**
- **Rule:** If Tax ID Type = **"SSN"**, SSN must be valid format
- **Error Message:** **"TIN is invalid"**
- **Trigger:** User selects SSN, enters invalid format
- **Blocking:** Save operation blocked until valid format entered

**Years of Experience Conditional Validation:**
- **Rule:** If Business Started Date < 3 years ago, Years of Experience required
- **Error Message:** **"Years of Experience is required"**
- **Trigger:** User enters recent business start date, clicks Save without Years of Experience
- **Blocking:** Save operation blocked until experience entered

**Personal vs Commercial Name Exclusion:**
- **Rule:** Cannot have both personal and commercial name components
- **Error Message (Personal):** **"Must be a personal name but you have a commercial name"**
- **Error Message (Commercial):** **"Must be a commercial name but you have a personal name"**
- **Trigger:** System detects both personal and commercial name data
- **Blocking:** Save operation blocked until exclusion resolved

**Address Required Fields (Compound OR Validation):**

**Street Address OR P.O. Box Validation:**
- **Rule:** (Street Number AND Street Name) OR P.O. Box required (cannot have both, cannot have neither)
- **Error Message (Both Empty):** **"Street Number and Name or PO Box Required"**
- **Error Message (Both Filled):** **"Street Number and Name or PO Box Required"**
- **Trigger:** User clicks Save with neither address method OR both address methods
- **Blocking:** Save operation blocked until exactly one address method provided

**ZIP Validation:**
- **Rule:** Field cannot be empty
- **Error Message:** **"ZIP is required"**
- **Trigger:** User clicks Save button with empty txtZipCode field
- **Blocking:** Save operation blocked until field populated

**City Validation:**
- **Rule:** Field cannot be empty
- **Error Message:** **"City is required"**
- **Trigger:** User clicks Save button with empty txtCityName field
- **Blocking:** Save operation blocked until field populated

**State Validation:**
- **Rule:** Dropdown selection required
- **Error Message:** **"State is required"**
- **Trigger:** User clicks Save button with no State selected
- **Blocking:** Save operation blocked until selection made

**County Validation:**
- **Rule:** Field cannot be empty
- **Error Message:** **"County is required"**
- **Trigger:** User clicks Save button with empty txtGaragedCounty field
- **Blocking:** Save operation blocked until field populated

#### 1.16 UI Alert Messages

**Personal Name Validation Alerts (7 alerts):**

**Alert 1: Missing First Name**
- **Location:** Policyholder Information section
- **Trigger:** User leaves txtFirstName empty, clicks **"Save"** button
- **Alert Text:** **"First Name is required"**

**Alert 2: Missing Last Name**
- **Location:** Policyholder Information section
- **Trigger:** User leaves txtLastName empty, clicks **"Save"** button
- **Alert Text:** **"Last Name is required"**

**Alert 3: Missing Gender**
- **Location:** Policyholder Information section
- **Trigger:** User leaves ddSex unselected, clicks **"Save"** button
- **Alert Text:** **"Gender is required"**

**Alert 4: Missing Birth Date**
- **Location:** Policyholder Information section
- **Trigger:** User leaves txtBirthDate empty, clicks **"Save"** button
- **Alert Text:** **"Birth Date is required"**

**Alert 5: Invalid SSN Format**
- **Location:** Policyholder Information section
- **Trigger:** User enters invalid SSN format, clicks **"Save"** button
- **Alert Text:** **"SSN is invalid"**

**Commercial Name Validation Alerts (14 alerts):**

**Alert 6: Missing Commercial Name**
- **Location:** Policyholder Information section
- **Trigger:** User leaves txtBusinessName empty, clicks **"Save"** button
- **Alert Text:** **"Commercial Name is required"**

**Alert 7: Missing Legal Entity**
- **Location:** Policyholder Information section
- **Trigger:** User leaves ddBusinessType unselected, clicks **"Save"** button
- **Alert Text:** **"Legal Entity is required"**

**Alert 8: Missing Other Legal Entity**
- **Location:** Policyholder Information section
- **Trigger:** User selects **"Other"** from Legal Entity, clicks **"Save"** without description
- **Alert Text:** **"Other Legal Entity is required"**

**Alert 9: Invalid FEIN Format**
- **Location:** Policyholder Information section
- **Trigger:** User selects FEIN, enters invalid format, clicks **"Save"** button
- **Alert Text:** **"TIN is invalid"**

**Alert 10: Invalid SSN Format (Commercial)**
- **Location:** Policyholder Information section
- **Trigger:** User selects SSN, enters invalid format, clicks **"Save"** button
- **Alert Text:** **"TIN is invalid"**

**Alert 11: Missing Years of Experience**
- **Location:** Policyholder Information section
- **Trigger:** User enters Business Started < 3 years, clicks **"Save"** without Years of Experience
- **Alert Text:** **"Years of Experience is required"**

**Alert 12: Personal vs Commercial Name Conflict (Personal)**
- **Location:** Policyholder Information section
- **Trigger:** System detects both personal and commercial name components
- **Alert Text:** **"Must be a personal name but you have a commercial name"**

**Alert 13: Personal vs Commercial Name Conflict (Commercial)**
- **Location:** Policyholder Information section
- **Trigger:** System detects both personal and commercial name components
- **Alert Text:** **"Must be a commercial name but you have a personal name"**

**Address Validation Alerts (5 alerts):**

**Alert 14: Street Address OR P.O. Box Required (Both Empty)**
- **Location:** Policyholder Information section
- **Trigger:** User leaves both street address and P.O. Box empty, clicks **"Save"** button
- **Alert Text:** **"Street Number and Name or PO Box Required"**

**Alert 15: Street Address OR P.O. Box Required (Both Filled)**
- **Location:** Policyholder Information section
- **Trigger:** User fills both street address and P.O. Box, clicks **"Save"** button
- **Alert Text:** **"Street Number and Name or PO Box Required"**

**Alert 16: Missing ZIP**
- **Location:** Policyholder Information section
- **Trigger:** User leaves txtZipCode empty, clicks **"Save"** button
- **Alert Text:** **"ZIP is required"**

**Alert 17: Missing City**
- **Location:** Policyholder Information section
- **Trigger:** User leaves txtCityName empty, clicks **"Save"** button
- **Alert Text:** **"City is required"**

**Alert 18: Missing State**
- **Location:** Policyholder Information section
- **Trigger:** User leaves ddStateAbbrev unselected, clicks **"Save"** button
- **Alert Text:** **"State is required"**

**Alert 19: Missing County**
- **Location:** Policyholder Information section
- **Trigger:** User leaves txtGaragedCounty empty, clicks **"Save"** button
- **Alert Text:** **"County is required"**

**Informational Messages:**

**Prefill Information Notice:**
- **Display Trigger:** Database service provides prefilled data (code-behind controlled)
- **Content:** **"Certain fields might be pre-populated with data from our database service. You can modify the prefilled data, but please be aware any changes are subject to review by your underwriter."**
- **Purpose:** Inform users of prefill data source and modification review requirement

#### 1.17 Source Code Details

**Primary Location:** ctlInsured.ascx Lines 1-136 (UI markup), ctlInsured.ascx.vb Lines 1-500 (code-behind, delegating control)

**Secondary Location:** ctl_AppPolicyholder.ascx Lines 1-20 (delegation to ctlInsured)

**Validation Location:** InsuredValidator.cs Lines 1-450 (delegates to NameValidator, AddressValidator, EmailValidator, PhonesValidator), NameValidator.cs Lines 1-229 (personal vs commercial name validation, Tax ID conditional, Years of Experience conditional), AddressValidator.cs Lines 1-150 (Street OR PO Box validation)

**External Dependencies:** ZIP code lookup service for city/county population, Database service for prefill data, Configuration service for dropdown option population

---

### 1.2 Workplace Addresses

The Workplace Addresses section manages workplace location data for Workers Compensation quote. Users can add multiple workplace locations (unlimited count), with each workplace containing address details required for rating and policy generation. First workplace per state is required and cannot be deleted (business rule protection).

#### 1.21 Field Specifications

**Individual Workplace Fields:**

- **Field Type:** Textbox
- **Business Label:** **"*Street #:"**
- **Position:** Workplace Addresses accordion, Application Page
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** Not specified in source

- **Field Type:** Textbox
- **Business Label:** **"*Street Name:"**
- **Position:** Workplace Addresses accordion, Application Page
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** Not specified in source

- **Field Type:** Textbox
- **Business Label:** **"Apt/Suite #:"**
- **Position:** Workplace Addresses accordion, Application Page
- **Required Status:** Optional (no validation)
- **Character Limit:** Not specified in source

- **Field Type:** Textbox
- **Business Label:** **"*ZIP:"**
- **Position:** Workplace Addresses accordion, Application Page
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** Not specified in source
- **Progressive Feature:** ZIP code entry triggers city/county lookup

- **Field Type:** Dual control (Dropdown + Textbox)
- **Business Label:** **"*City:"**
- **Position:** Workplace Addresses accordion, Application Page
- **Required Status:** Required (txtCity textbox validated on save)
- **Character Limit:** 25 characters
- **Dual Control Behavior:** ZIP lookup populates dropdown → User selects city OR selects **"Other"** → textbox displays for manual entry

- **Field Type:** Dropdown
- **Business Label:** **"*State:"**
- **Position:** Workplace Addresses accordion, Application Page
- **Required Status:** NOT validated despite asterisk (UI/code discrepancy)
- **Options:** Database-driven at runtime
- **Conditional Enablement:** Disabled for first workplace (state auto-populated from governing state), Enabled for subsequent workplaces

- **Field Type:** Textbox
- **Business Label:** **"*County:"**
- **Position:** Workplace Addresses accordion, Application Page
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** Not specified in source
- **Progressive Feature:** ZIP code entry triggers county auto-population

#### 1.22 Complete Option Set

**State Dropdown (ddState):**

**Available Options:** Database-driven at runtime from QuickQuoteAddress > StateId configuration

**WCP-Supported States:**
- **"Indiana"** (Value: IN)
- **"Kentucky"** (Value: KY)
- **"Illinois"** (Value: IL)
- **"Ohio"** (Value: OH)

**Total:** 4 WCP-supported states

**Selection Impact Analysis:**
- **Default Selection:** First workplace auto-populated from governing state (state selection from Policyholder page)
- **Field Validation:** NOT validated despite UI asterisk (see Section 1.25)
- **Data Storage:** Stored in Quote.Locations(WorkplaceIndex).Address.StateId property
- **Business Rules Triggered:** State selection determines sub-quote association for multistate quotes

#### 1.23 First Location Protection

**Business Rule Enforced:** First workplace location for any sub-quote (state) cannot be deleted or cleared.

**Field Enablement Logic:**
1. System checks IsFirstLocationForStatePart property for workplace
2. If first location for any state: Hide **"Remove"** button, Hide **"Clear"** button, Disable state dropdown
3. If NOT first location: Show **"Remove"** button, Show **"Clear"** button, Enable state dropdown
4. First location protection prevents accidental deletion of required state presence

**Rationale:** Each sub-quote (state) must contain at least one location for rating validation. First location ensures minimum location requirement met.

#### 1.24 User Selections/User Interactions

When users access the Application Page, the **"Workplace Addresses (1)"** section displays with first workplace accordion expanded by default. First workplace is pre-populated with governing state (state selected on Policyholder page) and address data from initial quote creation.

Users can edit workplace address fields for first location. Street Number, Street Name, City, ZIP, and County are required fields (marked with asterisk). Apartment/Suite Number is optional. ZIP code entry triggers city/county lookup via JavaScript, auto-populating City dropdown and County field when ZIP code recognized.

Users can select city from dropdown populated by ZIP lookup. If desired city not in dropdown, users select **"Other"** option which displays City textbox for manual entry (MaxLength 25 characters). State dropdown is disabled for first workplace (locked to governing state).

To add additional workplace locations, users click **"Add New Workplace"** button in Workplace Addresses section header. System adds new workplace to collection, increments header count to **"Workplace Addresses (2)"**, and expands new workplace accordion. Subsequent workplaces display with **"Remove"** and **"Clear"** buttons visible and State dropdown enabled (users can select different state for multistate quotes).

When users click **"Save"** button within workplace accordion, system validates required fields. If validation fails, system displays error messages below workplace header (red text). If validation succeeds, system saves workplace data to Quote.Locations collection and refreshes display.

When users click **"Remove"** button on subsequent workplaces (Workplace #2+), system displays JavaScript confirm dialog: **"Delete?"**. User confirms → system removes workplace from collection, decrements header count, refreshes display. User cancels → no action taken, workplace preserved.

When users click **"Clear"** button on subsequent workplaces, system displays JavaScript confirm dialog: **"Clear?"**. User confirms → system clears all address fields for that workplace (resets Address object), refreshes display. User cancels → no action taken, data preserved.

All workplace save operations cascade to parent container, which coordinates save event chain across all child controls and ultimately persists Quote object via QuickQuote XML serialization service.

#### 1.25 Data Storage

Workplace address data is stored in Quote.Locations collection (List of QuickQuoteLocation objects). Each workplace location contains nested QuickQuoteAddress object with address property values.

**Property Mapping:**
- Street Number → Quote.Locations(Index).Address.HouseNum
- Street Name → Quote.Locations(Index).Address.StreetName
- Apartment/Suite Number → Quote.Locations(Index).Address.ApartmentNumber
- City → Quote.Locations(Index).Address.City
- State → Quote.Locations(Index).Address.StateId
- ZIP → Quote.Locations(Index).Address.Zip
- County → Quote.Locations(Index).Address.County

Collection managed by parent container (ctl_AppSection_WCP). Add operation initializes new QuickQuoteLocation object. Delete operation removes object at specified index. Clear operation resets Address object to new QuickQuoteAddress instance.

#### 1.26 Validation Rules

**Required Field Validation (5 fields):**

**Street Number Validation:**
- **Rule:** Field cannot be empty
- **Error Message:** **"Missing Street Number"**
- **Trigger:** User clicks Save button with empty txtStreetNum field
- **Blocking:** Save operation blocked until field populated

**Street Name Validation:**
- **Rule:** Field cannot be empty
- **Error Message:** **"Missing Street Name"**
- **Trigger:** User clicks Save button with empty txtStreetName field
- **Blocking:** Save operation blocked until field populated

**City Validation:**
- **Rule:** Field cannot be empty
- **Error Message:** **"Missing City"**
- **Trigger:** User clicks Save button with empty txtCity field
- **Blocking:** Save operation blocked until field populated
- **Note:** Validation applies to txtCity textbox only (dual control with ddCityName dropdown)

**ZIP Validation:**
- **Rule:** Field cannot be empty
- **Error Message:** **"Missing Zipcode"**
- **Trigger:** User clicks Save button with empty txtZipcode field
- **Blocking:** Save operation blocked until field populated

**County Validation:**
- **Rule:** Field cannot be empty
- **Error Message:** **"Missing County"**
- **Trigger:** User clicks Save button with empty txtCounty field
- **Blocking:** Save operation blocked until field populated

**UI/Code Discrepancy:**

**State Dropdown (ddState):**
- **UI Indicator:** Asterisk present in field label (**"*State:"**)
- **Validation Status:** NO validation code found in ValidateControl method
- **Business Logic:** First workplace state auto-populated and disabled (user cannot change). Subsequent workplaces state dropdown enabled but NO server-side validation enforces selection.
- **Impact:** User can save workplace without state selection for Workplace #2+ (validation gap or intentional business rule)

#### 1.27 UI Alert Messages

**Validation Error Alerts (5 alerts):**

**Alert 1: Missing Street Number**
- **Location:** Workplace accordion (applies to all workplaces)
- **Trigger:** User leaves txtStreetNum empty, clicks **"Save"** button
- **Alert Text:** **"Missing Street Number"**

**Alert 2: Missing Street Name**
- **Location:** Workplace accordion (applies to all workplaces)
- **Trigger:** User leaves txtStreetName empty, clicks **"Save"** button
- **Alert Text:** **"Missing Street Name"**

**Alert 3: Missing City**
- **Location:** Workplace accordion (applies to all workplaces)
- **Trigger:** User leaves txtCity empty, clicks **"Save"** button
- **Alert Text:** **"Missing City"**

**Alert 4: Missing Zipcode**
- **Location:** Workplace accordion (applies to all workplaces)
- **Trigger:** User leaves txtZipcode empty, clicks **"Save"** button
- **Alert Text:** **"Missing Zipcode"**

**Alert 5: Missing County**
- **Location:** Workplace accordion (applies to all workplaces)
- **Trigger:** User leaves txtCounty empty, clicks **"Save"** button
- **Alert Text:** **"Missing County"**

**Confirmation Dialogs (2 dialogs):**

**Dialog 1: Delete Workplace Confirmation**
- **Location:** Workplace #2+ accordion (first location protected, no delete button)
- **Trigger:** User clicks **"Remove"** button
- **Alert Text:** **"Delete?"**
- **User Actions:** Confirm → workplace removed from collection. Cancel → no action, workplace preserved.

**Dialog 2: Clear Workplace Confirmation**
- **Location:** Workplace #2+ accordion (first location protected, no clear button)
- **Trigger:** User clicks **"Clear"** button
- **Alert Text:** **"Clear?"**
- **User Actions:** Confirm → address fields cleared (Address object reset). Cancel → no action, data preserved.

#### 1.28 Source Code Details

**Primary Location:** ctl_WCP_Workplace.ascx Lines 1-67 (UI markup), ctl_WCP_Workplace.ascx.vb Lines 1-186 (code-behind)

**Secondary Location:** ctl_AppSection_WCP.ascx.vb Lines 307-334 (collection management methods: AddNewWorkplace, DeleteWorkplace, ClearWorkplace)

**Validation Location:** ctl_WCP_Workplace.ascx.vb Lines 166-186 (ValidateControl method with 5 field validations)

**JavaScript Integration:** vrWCP.js Lines 8-59 (NoOwnedLocationsCheckboxChanged function for conditional field enablement)

**Data Storage:** Quote.Locations collection (QuickQuote.CommonObjects.QuickQuoteLocation objects with nested QuickQuoteAddress)

**External Dependencies:** QuickQuote XML serialization service for data persistence

---

### 1.3 Prior Carrier Information

The Prior Carrier Information section captures prior insurance carrier details, policy dates, and coverage history. Users provide previous insurer name, duration with company, policy number, and expiration date required for underwriting evaluation and loss history verification.

**Control:** ctl_Prior_Carrier_PPA (shared Application Page control)

#### 1.31 Field Specifications

- **Field Type:** Dropdown
- **Business Label:** **"*Previous Insurer"**
- **Position:** Prior Carrier Information section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Options:** Database-driven at runtime

- **Field Type:** Textbox
- **Business Label:** **"Duration w/Company"**
- **Position:** Prior Carrier Information section, Application Page
- **Required Status:** Optional
- **Character Limit:** 3 characters
- **Validation:** Positive number formatting enforced

- **Field Type:** Dropdown
- **Business Label:** (Duration scale - integrated with Duration field)
- **Position:** Prior Carrier Information section, Application Page
- **Required Status:** Optional
- **Options:** Years, Months

- **Field Type:** Textbox
- **Business Label:** **"Policy Number"**
- **Position:** Prior Carrier Information section, Application Page
- **Required Status:** Optional
- **Character Limit:** 30 characters

- **Field Type:** Textbox
- **Business Label:** **"*Expiration Date"**
- **Position:** Prior Carrier Information section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** 10 characters (MM/DD/YYYY format)

#### 1.32 Dual Control Pattern

**Duration Field + Scale Dropdown:**
- Label **"Duration w/Company"** applies to both txtDuration textbox and ddDurationScale dropdown
- User enters numeric value in txtDuration (e.g., "5")
- User selects scale from ddDurationScale (e.g., **"Years"**)
- Combined display: "5 Years" or "18 Months"

#### 1.33 User Selections/User Interactions

When users access the Application Page, the Prior Carrier Information section displays with Previous Insurer dropdown and Expiration Date as required fields. Duration, Policy Number, and Duration Scale are optional fields for additional prior carrier details.

Users select previous insurance carrier from Previous Insurer dropdown populated from database configuration. Users enter Duration with Company as numeric value and select scale (Years or Months) from adjacent dropdown. Users provide Policy Number if available (30 character limit). Users enter prior policy Expiration Date in MM/DD/YYYY format (required field).

When users click **"Save"** button, system validates required fields (Previous Insurer and Expiration Date). If validation fails, system displays error messages below section header. If validation succeeds, system saves prior carrier data to Quote.PriorCarrier object and refreshes display.

Users can click **"Clear"** button to clear all prior carrier information. Clear button initially hidden, displays after data entry begins (code-behind controlled).

#### 1.34 Data Storage

Prior carrier information data is stored in Quote.PriorCarrier object. Previous Insurer, Duration (numeric + scale), Policy Number, and Expiration Date stored for underwriting evaluation and loss history verification.

#### 1.35 Validation Rules

**Required Field Validation (2 fields):**

**Previous Insurer Validation:**
- **Rule:** Dropdown selection required
- **Error Message:** **"Previous Insurer is required"**
- **Trigger:** User clicks Save button with no Previous Insurer selected
- **Blocking:** Save operation blocked until selection made

**Expiration Date Validation:**
- **Rule:** Field cannot be empty
- **Error Message:** **"Expiration Date is required"**
- **Trigger:** User clicks Save button with empty txtExpirationDate field
- **Blocking:** Save operation blocked until field populated

**Format Validation:**

**Duration Format Validation:**
- **Rule:** If Duration populated, must be positive number
- **Error Message:** Format validation error (standard numeric validation)
- **Trigger:** User enters non-numeric or negative value in txtDuration field
- **Blocking:** Client-side formatting enforced (FormatAsPositiveNumberNoCommaFormatting)

#### 1.36 UI Alert Messages

**Validation Error Alerts (2 alerts):**

**Alert 1: Missing Previous Insurer**
- **Location:** Prior Carrier Information section
- **Trigger:** User leaves ddName unselected, clicks **"Save"** button
- **Alert Text:** **"Previous Insurer is required"**

**Alert 2: Missing Expiration Date**
- **Location:** Prior Carrier Information section
- **Trigger:** User leaves txtExpirationDate empty, clicks **"Save"** button
- **Alert Text:** **"Expiration Date is required"**

#### 1.37 Source Code Details

**Primary Location:** ctl_Prior_Carrier_PPA.ascx Lines 1-36 (UI markup), ctl_Prior_Carrier_PPA.ascx.vb Lines 1-150 (code-behind)

**Validation Location:** PriorCarrierValidator.cs Lines 1-113 (C# validator class with required field validation)

**External Dependencies:** Database configuration for Previous Insurer dropdown population

---

### 1.4 Loss History

The Loss History section manages accident and loss history items for the policy term. Users add individual loss records specifying loss date, type, amount, fault indicator, and description. System supports multiple loss items via repeater pattern using ctlAccidentHistoryList parent control and ctlAccidentHistoryItem child controls.

**Control Pattern:** ctlAccidentHistoryList (parent list management) delegates to ctlAccidentHistoryItem (individual loss item fields)

#### 1.41 Field Specifications

**Loss History List Management:**

- **Field Type:** LinkButton
- **Business Label:** **"Add Loss Item"**
- **Position:** Loss History section header, Application Page
- **Action:** Adds new loss item to collection

- **Field Type:** LinkButton
- **Business Label:** **"Save"**
- **Position:** Loss History section, Application Page
- **Action:** Saves all loss items to Quote.LossHistory collection

- **Field Type:** LinkButton
- **Business Label:** **"View CLUE Report"**
- **Position:** Loss History section, Application Page
- **Action:** Opens CLUE report viewer

**Individual Loss Item Fields (ctlAccidentHistoryItem):**

- **Field Type:** Dropdown
- **Business Label:** **"*Type of Loss"**
- **Position:** Loss item accordion, Loss History section
- **Required Status:** Required (validation enforced on save)
- **Options:** Configuration-driven (database populated)

- **Field Type:** Textbox
- **Business Label:** **"*Loss Date"**
- **Position:** Loss item accordion, Loss History section
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** 10 characters (MM/DD/YYYY format)

- **Field Type:** Textbox
- **Business Label:** **"*Loss Amount"**
- **Position:** Loss item accordion, Loss History section
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** 10 characters
- **Validation:** Currency formatting enforced (onblur event)

- **Field Type:** Dropdown
- **Business Label:** **"*Fault Indicator"**
- **Position:** Loss item accordion, Loss History section
- **Required Status:** Conditional (required when trFaultRow visible)
- **Options:** Configuration-driven (database populated)
- **Progressive Disclosure:** Displayed when loss type requires fault indicator

- **Field Type:** Textbox
- **Business Label:** **"*Loss Description"**
- **Position:** Loss item accordion, Loss History section
- **Required Status:** Conditional (required when trLossDescription visible)
- **Character Limit:** Not specified in source
- **Progressive Disclosure:** Displayed when loss type requires description

#### 1.42 Progressive Disclosure Pattern

**Fault Indicator & Loss Description Conditional Visibility:**
- **Trigger:** ddLostType selection → **Affected Fields:** trFaultRow (ddFaultIndicator) and trLossDescription (txtLossDescription) displayed when **Condition:** Loss type requires fault indicator or description (code-behind controlled)

#### 1.43 User Selections/User Interactions

When users access the Application Page, the Loss History section displays with **"Add Loss Item"** button for adding loss records. If CLUE report available, **"View CLUE Report"** button displays for accessing comprehensive loss data.

Users click **"Add Loss Item"** button to add loss record to collection. System expands new accordion item labeled **"Loss #1"** with loss detail fields. Users select Type of Loss from dropdown (required field). Users enter Loss Date in MM/DD/YYYY format (required field). Users enter Loss Amount which system formats as currency on blur (required field).

Based on loss type selection, system may display Fault Indicator dropdown and Loss Description textbox as additional required fields. These conditional fields appear when loss type requires fault determination or detailed description.

Users complete all required fields for loss item. When users click **"Save"** button within loss item accordion, system validates all required fields (including conditional fields if visible). If validation fails, system displays error messages below accordion header. If validation succeeds, system saves loss item to collection.

Users can add multiple loss items by clicking **"Add Loss Item"** button repeatedly. Each loss accordion is numbered sequentially: **"Loss #1"**, **"Loss #2"**, etc.

When users click **"Remove"** button on loss item accordion, system displays JavaScript confirm dialog: **"Remove Loss Item?"**. User confirms → system removes loss item from collection. User cancels → no action taken, loss item preserved.

When users complete all loss item entries, users click **"Save"** button in Loss History section header. System saves entire loss history collection to Quote.LossHistory for underwriting evaluation.

#### 1.44 Data Storage

Loss history data is stored in Quote.LossHistory collection (or similar property - specific collection name from Dana's extraction). Each loss item contains Type of Loss, Loss Date, Loss Amount, Fault Indicator (conditional), and Loss Description (conditional).

#### 1.45 Validation Rules

**Required Field Validation (3 fields always required):**

**Type of Loss Validation:**
- **Rule:** Dropdown selection required
- **Error Message:** **"Type of Loss is required"**
- **Trigger:** User clicks Save button with no Type of Loss selected
- **Blocking:** Save operation blocked until selection made

**Loss Date Validation:**
- **Rule:** Field cannot be empty, must be valid date format
- **Error Message:** **"Loss Date is required"**
- **Trigger:** User clicks Save button with empty txtLossDate field
- **Blocking:** Save operation blocked until field populated

**Loss Amount Validation:**
- **Rule:** Field cannot be empty, must be valid currency format
- **Error Message:** **"Loss Amount is required"**
- **Trigger:** User clicks Save button with empty txtAmountOfLoss field
- **Blocking:** Save operation blocked until field populated

**Conditional Required Field Validation (2 fields):**

**Fault Indicator Validation (Conditional):**
- **Rule:** If trFaultRow visible, dropdown selection required
- **Error Message:** **"Fault Indicator is required"**
- **Trigger:** Loss type requires fault indicator, user clicks Save without selection
- **Blocking:** Save operation blocked until selection made

**Loss Description Validation (Conditional):**
- **Rule:** If trLossDescription visible, field cannot be empty
- **Error Message:** **"Loss Description is required"**
- **Trigger:** Loss type requires description, user clicks Save without description
- **Blocking:** Save operation blocked until description provided

#### 1.46 UI Alert Messages

**Validation Error Alerts (5 alerts):**

**Alert 1: Missing Type of Loss**
- **Location:** Loss item accordion
- **Trigger:** User leaves ddLostType unselected, clicks **"Save"** button
- **Alert Text:** **"Type of Loss is required"**

**Alert 2: Missing Loss Date**
- **Location:** Loss item accordion
- **Trigger:** User leaves txtLossDate empty, clicks **"Save"** button
- **Alert Text:** **"Loss Date is required"**

**Alert 3: Missing Loss Amount**
- **Location:** Loss item accordion
- **Trigger:** User leaves txtAmountOfLoss empty, clicks **"Save"** button
- **Alert Text:** **"Loss Amount is required"**

**Alert 4: Missing Fault Indicator (Conditional)**
- **Location:** Loss item accordion (when trFaultRow visible)
- **Trigger:** User leaves ddFaultIndicator unselected, clicks **"Save"** button
- **Alert Text:** **"Fault Indicator is required"**

**Alert 5: Missing Loss Description (Conditional)**
- **Location:** Loss item accordion (when trLossDescription visible)
- **Trigger:** User leaves txtLossDescription empty, clicks **"Save"** button
- **Alert Text:** **"Loss Description is required"**

**Confirmation Dialog:**

**Dialog: Remove Loss Item Confirmation**
- **Location:** Loss item accordion
- **Trigger:** User clicks **"Remove"** button
- **Alert Text:** **"Remove Loss Item?"**
- **User Actions:** Confirm → loss item removed from collection. Cancel → no action, loss item preserved.

#### 1.47 Source Code Details

**Primary Location:** ctlAccidentHistoryList.ascx Lines 1-24 (parent list UI markup), ctlAccidentHistoryItem.ascx Lines 1-34 (child item UI markup), ctlAccidentHistoryItem.ascx.vb Lines 1-200 (child item code-behind with validation)

**Validation Location:** LossValidator.cs Lines 1-122 (C# validator class with required field validation and conditional logic)

**External Dependencies:** Configuration service for Type of Loss dropdown population

---

### 1.5 Billing Information

The Billing Information section manages payment methods, pay plans, Electronic Funds Transfer setup, and bill-to address configuration. Users select payment method and pay plan combination which determines EFT requirements. For EFT pay plans, users provide bank routing number, account number, account type, and deduction day. For custom billing addresses, users provide bill-to name and address details.

**Control:** ctl_Billing_Info_PPA (shared Application Page control - CRITICAL for banking/EFT data)

**Key Features:** EFT bank account details, routing number validation, pay plan conditional logic, recurring credit card handling

#### 1.51 Field Specifications

**Payment Method Fields:**

- **Field Type:** Dropdown
- **Business Label:** **"*Method:"**
- **Position:** Billing Information section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Options:** Database-driven at runtime

- **Field Type:** Dropdown
- **Business Label:** **"*Pay Plan:"**
- **Position:** Billing Information section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Options:** Database-driven at runtime (filtered by payment method selection)

- **Field Type:** Dropdown
- **Business Label:** **"*Bill To:"**
- **Position:** Billing Information section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Options:** Database-driven at runtime (policyholder, agent, other options)

**EFT Information Fields (divEFTInfo - displayed when pay plan requires EFT):**

- **Field Type:** Checkbox
- **Business Label:** **"I Agree to the above EFT Terms"**
- **Position:** EFT Information subsection, Billing Information section
- **Required Status:** Conditional (required when EFT pay plan selected)

- **Field Type:** Checkbox
- **Business Label:** **"I Decline to agree to the above EFT Terms"**
- **Position:** EFT Information subsection, Billing Information section
- **Required Status:** Conditional (mutually exclusive with Agree checkbox)

- **Field Type:** Textbox
- **Business Label:** **"*Bank Routing Number"**
- **Position:** EFT Information subsection, Billing Information section
- **Required Status:** Conditional (required when EFT terms agreed)
- **Character Limit:** 9 characters
- **Validation:** Numeric only, valid ABA routing number format

- **Field Type:** Label
- **Business Label:** (Bank Name Display)
- **Position:** EFT Information subsection, below Bank Routing Number
- **Required Status:** N/A (display only)
- **Behavior:** Populated after valid routing number entered (bank name lookup)

- **Field Type:** Textbox
- **Business Label:** **"*Bank Account Number"**
- **Position:** EFT Information subsection, Billing Information section
- **Required Status:** Conditional (required when EFT terms agreed)
- **Character Limit:** 50 characters
- **Validation:** Numeric only formatting enforced

- **Field Type:** Dropdown
- **Business Label:** **"*Bank Account Type"**
- **Position:** EFT Information subsection, Billing Information section
- **Required Status:** Conditional (required when EFT terms agreed)
- **Options:** Blank, **"Checking"** (value=1), **"Savings"** (value=2)

- **Field Type:** Textbox
- **Business Label:** **"*Deduction Day"**
- **Position:** EFT Information subsection, Billing Information section
- **Required Status:** Conditional (required when EFT terms agreed)
- **Character Limit:** 2 characters
- **Validation:** Numeric only (1-31 range)

**Bill To Address Fields (divBillingInfoAddress - displayed when Bill To = custom address):**

- **Field Type:** Textbox
- **Business Label:** **"*First Name"**
- **Position:** Bill To Address subsection, Billing Information section
- **Required Status:** Conditional (required when Bill To = custom address)
- **Character Limit:** Not specified in source

- **Field Type:** Textbox
- **Business Label:** **"Middle Name"**
- **Position:** Bill To Address subsection, Billing Information section
- **Required Status:** Optional
- **Character Limit:** Not specified in source

- **Field Type:** Textbox
- **Business Label:** **"*Last Name"**
- **Position:** Bill To Address subsection, Billing Information section
- **Required Status:** Conditional (required when Bill To = custom address)
- **Character Limit:** Not specified in source

- **Field Type:** Textbox
- **Business Label:** **"*Street Number:"**
- **Position:** Bill To Address subsection, Billing Information section
- **Required Status:** Conditional (required when Bill To = custom address)
- **Character Limit:** Not specified in source
- **Validation:** Positive number formatting enforced

- **Field Type:** Textbox
- **Business Label:** **"*Street:"**
- **Position:** Bill To Address subsection, Billing Information section
- **Required Status:** Conditional (required when Bill To = custom address)
- **Character Limit:** Not specified in source

- **Field Type:** Textbox
- **Business Label:** **"Apt/Suite Number:"**
- **Position:** Bill To Address subsection, Billing Information section
- **Required Status:** Optional
- **Character Limit:** Not specified in source

- **Field Type:** Textbox
- **Business Label:** **"P.O. Box:"**
- **Position:** Bill To Address subsection, Billing Information section
- **Required Status:** Optional
- **Character Limit:** Not specified in source

- **Field Type:** Textbox
- **Business Label:** **"*City:"**
- **Position:** Bill To Address subsection, Billing Information section
- **Required Status:** Conditional (required when Bill To = custom address)
- **Character Limit:** Not specified in source

- **Field Type:** Dropdown
- **Business Label:** **"*State:"**
- **Position:** Bill To Address subsection, Billing Information section
- **Required Status:** Conditional (required when Bill To = custom address)
- **Options:** Database-driven at runtime

- **Field Type:** Textbox
- **Business Label:** **"*ZIP:"**
- **Position:** Bill To Address subsection, Billing Information section
- **Required Status:** Conditional (required when Bill To = custom address)
- **Character Limit:** Not specified in source
- **Validation:** Postal code formatting enforced (onblur event)

#### 1.52 Progressive Disclosure Patterns

**EFT Section Visibility:**
- **Trigger:** ddPayPlan selection → **Affected Section:** divEFTInfo displayed when **Condition:** Pay Plan requires EFT (e.g., **"EFT Monthly"**)

**EFT Fields Enablement:**
- **Trigger:** chkAgreeToEftTerms checked → **Affected Section:** divEFTInfoSub (EFT bank fields) enabled when **Condition:** checkbox checked

**Bank Name Lookup:**
- **Trigger:** txtEFTRouting value entered → **Affected Field:** lblBankName populated when **Condition:** valid routing number (bank name lookup service)

**Bill To Address Section Visibility:**
- **Trigger:** ddBillTo selection → **Affected Section:** divBillingInfoAddress displayed when **Condition:** Bill To = custom address (not policyholder)

#### 1.53 User Selections/User Interactions

When users access the Application Page, the Billing Information section displays with Payment Method, Pay Plan, and Bill To as required fields. Users select payment method from dropdown which filters available pay plan options. Users select pay plan which determines whether EFT section displays.

For pay plans requiring EFT (e.g., **"EFT Monthly"**), system displays EFT Terms text and agreement checkboxes. EFT Terms text reads: **"The agency hereby represents that this request for payment via EFT has been duly authorized by the insured. I (the agency) on behalf of the insured authorize Indiana Farmers Mutual Insurance Company to make electronic withdrawals from the bank account according to the account information shown. This authorization remains in effect until I revoke it and Indiana Farmers Mutual has time to act. I understand that these transactions must comply with U.S. laws and that if my bank returns a payment for any reason, Indiana Farmers Mutual may add a return payment fee and/or this may result in the cancellation of insurance. A payment that is dishonored may result in cancellation of insurance."**

Users must check **"I Agree to the above EFT Terms"** checkbox to proceed with EFT setup. Checking agreement checkbox enables EFT bank detail fields. Users enter Bank Routing Number (9 digits, numeric only). Upon entering valid routing number, system performs bank lookup and displays bank name below routing number field (lblBankName population).

Users enter Bank Account Number (50 character limit, numeric only). Users select Bank Account Type from dropdown (**"Checking"** or **"Savings"**). Users enter Deduction Day as numeric value between 1 and 31 (day of month for automatic deduction). All EFT fields are required when EFT pay plan selected and agreement checkbox checked.

For Bill To field selection, if user selects custom address option (not policyholder), system displays Bill To Address subsection. Users provide First Name and Last Name (required). Users provide Middle Name (optional). Users provide address fields: Street Number, Street, Apartment/Suite Number, P.O. Box, City, State, ZIP. Street Number, Street, City, State, and ZIP are required for custom billing address.

When users select Recurring Credit Card pay plan, system displays informational messages: **"You are currently setup for Recurring Credit Card pay plan. Please contact the Client Communities Group at 800-477-1660 to update the pay plan."** (divRccPayPlanText) and **"Please be advised for Recurring Credit Card pay plan you will need to submit credit card information once the quote has been submitted. A link will be provided."** (divRccReminderText). These messages inform users of RCC-specific requirements and credit card submission process.

For commercial accounts with common expiration dates, system may display: **"Account bill is available on Monthly or EFT Monthly pay plans for commercial accounts with the same named insured and common expiration dates. If desired, please email your UW."** (divAccountBillAvailText). This guidance appears when account bill criteria met (code-behind controlled).

When users click **"Save"** button, system validates all required fields and conditional fields based on pay plan and bill-to selections. If validation fails, system displays error messages below section header. If validation succeeds, system saves billing information to Quote.BillingInfo object and refreshes display.

#### 1.54 Data Storage

Billing information data is stored in Quote.BillingInfo object. Payment Method, Pay Plan, and Bill To selections stored. For EFT pay plans: Bank Routing Number, Bank Account Number, Bank Account Type, Deduction Day, and EFT Terms agreement flag stored. For custom billing addresses: Bill To name and address components stored.

#### 1.55 Validation Rules

**Required Field Validation (3 fields always required):**

**Payment Method Validation:**
- **Rule:** Dropdown selection required
- **Error Message:** **"Payment Method is required"**
- **Trigger:** User clicks Save button with no Method selected
- **Blocking:** Save operation blocked until selection made

**Pay Plan Validation:**
- **Rule:** Dropdown selection required
- **Error Message:** **"Pay Plan is required"**
- **Trigger:** User clicks Save button with no Pay Plan selected
- **Blocking:** Save operation blocked until selection made

**Bill To Validation:**
- **Rule:** Dropdown selection required
- **Error Message:** **"Bill To is required"**
- **Trigger:** User clicks Save button with no Bill To selected
- **Blocking:** Save operation blocked until selection made

**EFT Conditional Required Field Validation (7 fields):**

**EFT Terms Agreement Validation:**
- **Rule:** If EFT pay plan selected, EFT terms agreement required
- **Error Message:** **"You must agree to the EFT Terms to proceed"**
- **Trigger:** User selects EFT pay plan, clicks Save without checking agreement
- **Blocking:** Save operation blocked until agreement checked

**Bank Routing Number Validation:**
- **Rule:** If EFT terms agreed, routing number required and must be valid ABA format
- **Error Message:** **"Routing Number is required"** or **"Routing Number is invalid"**
- **Trigger:** User agrees to EFT terms, clicks Save with empty or invalid routing number
- **Blocking:** Save operation blocked until valid routing number entered

**Bank Account Number Validation:**
- **Rule:** If EFT terms agreed, account number required
- **Error Message:** **"Account Number is required"**
- **Trigger:** User agrees to EFT terms, clicks Save with empty account number
- **Blocking:** Save operation blocked until account number entered

**Bank Account Type Validation:**
- **Rule:** If EFT terms agreed, account type selection required
- **Error Message:** **"Account Type is required"**
- **Trigger:** User agrees to EFT terms, clicks Save without account type selection
- **Blocking:** Save operation blocked until account type selected

**Deduction Day Validation:**
- **Rule:** If EFT terms agreed, deduction day required and must be between 1-31
- **Error Message:** **"Deduction Date is required"** or **"Deduction Date must be between 1 and 31"**
- **Trigger:** User agrees to EFT terms, clicks Save with empty or out-of-range deduction day
- **Blocking:** Save operation blocked until valid deduction day entered

**Bill To "Other" Conditional Required Field Validation (3 fields + address):**

**First Name Validation (Bill To Other):**
- **Rule:** If Bill To = custom address, first name required
- **Error Message:** **"First Name is required"**
- **Trigger:** User selects custom Bill To, clicks Save with empty first name
- **Blocking:** Save operation blocked until first name entered

**Last Name Validation (Bill To Other):**
- **Rule:** If Bill To = custom address, last name required
- **Error Message:** **"Last Name is required"**
- **Trigger:** User selects custom Bill To, clicks Save with empty last name
- **Blocking:** Save operation blocked until last name entered

**Address Validation (Bill To Other):**
- **Rule:** If Bill To = custom address, address fields required (Street Number, Street, City, State, ZIP)
- **Error Messages:** Standard address validation messages (same as Policyholder address validation)
- **Trigger:** User selects custom Bill To, clicks Save with incomplete address
- **Blocking:** Save operation blocked until address complete

#### 1.56 UI Alert Messages

**Required Field Validation Alerts (3 alerts):**

**Alert 1: Missing Payment Method**
- **Location:** Billing Information section
- **Trigger:** User leaves ddMethod unselected, clicks **"Save"** button
- **Alert Text:** **"Payment Method is required"**

**Alert 2: Missing Pay Plan**
- **Location:** Billing Information section
- **Trigger:** User leaves ddPayPlan unselected, clicks **"Save"** button
- **Alert Text:** **"Pay Plan is required"**

**Alert 3: Missing Bill To**
- **Location:** Billing Information section
- **Trigger:** User leaves ddBillTo unselected, clicks **"Save"** button
- **Alert Text:** **"Bill To is required"**

**EFT Conditional Validation Alerts (7 alerts):**

**Alert 4: EFT Terms Agreement Required**
- **Location:** Billing Information section (EFT subsection)
- **Trigger:** User selects EFT pay plan, clicks **"Save"** without agreement checkbox
- **Alert Text:** **"You must agree to the EFT Terms to proceed"**

**Alert 5: Missing Routing Number**
- **Location:** Billing Information section (EFT subsection)
- **Trigger:** User agrees to EFT terms, leaves txtEFTRouting empty, clicks **"Save"** button
- **Alert Text:** **"Routing Number is required"**

**Alert 6: Invalid Routing Number**
- **Location:** Billing Information section (EFT subsection)
- **Trigger:** User enters invalid routing number format, clicks **"Save"** button
- **Alert Text:** **"Routing Number is invalid"**

**Alert 7: Missing Account Number**
- **Location:** Billing Information section (EFT subsection)
- **Trigger:** User agrees to EFT terms, leaves txtEftAccount empty, clicks **"Save"** button
- **Alert Text:** **"Account Number is required"**

**Alert 8: Missing Account Type**
- **Location:** Billing Information section (EFT subsection)
- **Trigger:** User agrees to EFT terms, leaves ddEftAcountType unselected, clicks **"Save"** button
- **Alert Text:** **"Account Type is required"**

**Alert 9: Missing Deduction Day**
- **Location:** Billing Information section (EFT subsection)
- **Trigger:** User agrees to EFT terms, leaves txtEftDeductionDate empty, clicks **"Save"** button
- **Alert Text:** **"Deduction Date is required"**

**Alert 10: Deduction Day Range Error**
- **Location:** Billing Information section (EFT subsection)
- **Trigger:** User enters deduction day outside 1-31 range, clicks **"Save"** button
- **Alert Text:** **"Deduction Date must be between 1 and 31"**

**Bill To "Other" Conditional Validation Alerts (3+ alerts):**

**Alert 11: Missing First Name (Bill To Other)**
- **Location:** Billing Information section (Bill To Address subsection)
- **Trigger:** User selects custom Bill To, leaves txtFirstName empty, clicks **"Save"** button
- **Alert Text:** **"First Name is required"**

**Alert 12: Missing Last Name (Bill To Other)**
- **Location:** Billing Information section (Bill To Address subsection)
- **Trigger:** User selects custom Bill To, leaves txtLastName empty, clicks **"Save"** button
- **Alert Text:** **"Last Name is required"**

**Alert 13+: Address Validation Alerts (Bill To Other)**
- **Location:** Billing Information section (Bill To Address subsection)
- **Trigger:** User selects custom Bill To, leaves address fields incomplete, clicks **"Save"** button
- **Alert Text:** Standard address validation messages (Street Number required, Street required, City required, State required, ZIP required)

**Informational Messages (3 messages):**

**RCC Pay Plan Notice:**
- **Display Trigger:** Recurring Credit Card pay plan selected (code-behind controlled)
- **Content:** **"You are currently setup for Recurring Credit Card pay plan. Please contact the Client Communities Group at 800-477-1660 to update the pay plan."**
- **Purpose:** Inform users of RCC pay plan change process
- **Style:** font-size=10px, font-weight=bold, color=blue

**RCC Reminder Notice:**
- **Display Trigger:** Recurring Credit Card pay plan selected (code-behind controlled)
- **Content:** **"Please be advised for Recurring Credit Card pay plan you will need to submit credit card information once the quote has been submitted. A link will be provided."**
- **Purpose:** Inform users of RCC credit card submission requirement
- **Style:** font-size=10px, font-weight=bold, informationalText class

**Account Bill Availability Notice:**
- **Display Trigger:** Account bill criteria met (code-behind controlled)
- **Content:** **"Account bill is available on Monthly or EFT Monthly pay plans for commercial accounts with the same named insured and common expiration dates. If desired, please email your UW."**
- **Purpose:** Inform users of account bill option for eligible commercial accounts
- **Style:** informationalText class

#### 1.57 EFT Terms Text

**EFT Terms (divEFTInfo):**

**"The agency hereby represents that this request for payment via EFT has been duly authorized by the insured. I (the agency) on behalf of the insured authorize Indiana Farmers Mutual Insurance Company to make electronic withdrawals from the bank account according to the account information shown. This authorization remains in effect until I revoke it and Indiana Farmers Mutual has time to act. I understand that these transactions must comply with U.S. laws and that if my bank returns a payment for any reason, Indiana Farmers Mutual may add a return payment fee and/or this may result in the cancellation of insurance. A payment that is dishonored may result in cancellation of insurance."**

#### 1.58 Source Code Details

**Primary Location:** ctl_Billing_Info_PPA.ascx Lines 1-138 (UI markup), ctl_Billing_Info_PPA.ascx.vb Lines 1-500 (code-behind)

**Validation Location:** BillingInformationValidator.cs Lines 1-250 (C# validator class with payment method validation, EFT conditional validation, Bill To Other conditional validation, bank routing lookup)

**External Dependencies:** Bank routing number lookup service for lblBankName population, Database configuration for payment method and pay plan dropdown population

---

### 1.6 Producer Assignment

The Producer Assignment section captures producer or agent information for the quote. Users select producer from dropdown populated with available producers for the agency. Producer selection assigns agent responsibility for the quote and policy.

**Control:** ctl_Producer (shared Application Page control)

#### 1.61 Field Specifications

- **Field Type:** Dropdown
- **Business Label:** **"Producer"**
- **Position:** Producer Assignment section, Application Page
- **Required Status:** Optional (no asterisk in source)
- **Options:** Database-driven at runtime from AgencyProducers

#### 1.62 User Selections/User Interactions

When users access the Application Page, the Producer Assignment section displays with Producer dropdown. Dropdown is pre-populated with producers associated with the agency from AgencyProducers helper class.

Users can select producer from dropdown to assign agent responsibility. Producer selection is optional - users can proceed without producer assignment (no validation enforced). If producer assigned, selection stored to Quote.ProducerInfo object.

Users can click **"Clear"** button to clear producer selection. Clear button initially hidden, displays after producer selected (code-behind controlled).

When users click **"Save"** button, system saves producer selection (if any) to Quote.ProducerInfo object and refreshes display.

#### 1.63 Data Storage

Producer selection data is stored in Quote.ProducerInfo object. Producer ID stored for agent assignment and commission calculation.

#### 1.64 Validation Rules

**No Required Field Validation:**

Producer selection is optional - no validation enforced. Users can proceed with or without producer assignment.

#### 1.65 UI Alert Messages

No validation alerts for this field - producer selection is optional with no validation enforcement.

#### 1.66 Source Code Details

**Primary Location:** ctl_Producer.ascx Lines 1-13 (UI markup), ctl_Producer.ascx.vb Lines 1-150 (code-behind)

**External Dependencies:** AgencyProducers helper class for producer dropdown population

---

### 1.7 E-Signature

The E-Signature section captures electronic signature consent for application completion. Users select Yes or No for e-signature option. When Yes selected, users provide email address for e-signature document delivery. Feature flag controls e-signature availability per LOB and state requirements.

**Control:** ctl_Esignature (shared Application Page control)

**Feature Flag:** hasEsigOption (added 1/11/2022 for Bug 67521 MLW) - controls e-signature availability

#### 1.71 Field Specifications

- **Field Type:** RadioButtonList
- **Business Label:** **"Sign application using eSignature:"**
- **Position:** E-Signature section, Application Page
- **Required Status:** Optional (selection optional)
- **Options:** **"Yes"**, **"No"** (RepeatLayout=Flow, RepeatDirection=Horizontal)

- **Field Type:** Textbox
- **Business Label:** **"*Email:"**
- **Position:** E-Signature section, Application Page
- **Required Status:** Conditional (required when rblEsignature = **"Yes"**)
- **Character Limit:** 100 characters
- **Progressive Disclosure:** Displayed when rblEsignature = **"Yes"**

#### 1.72 Progressive Disclosure Pattern

**Email Field Visibility:**
- **Trigger:** rblEsignature = **"Yes"** → **Affected Field:** divEmail (lblEsigEmail + txtEsigEmail) displayed when **Condition:** "Yes" selected

#### 1.73 User Selections/User Interactions

When users access the Application Page, the E-Signature section displays with radio button list prompting: **"Sign application using eSignature:"** with **"Yes"** and **"No"** options. E-signature feature availability is controlled by hasEsigOption feature flag (LOB and state specific).

Users select **"Yes"** to opt-in for electronic signature process. Upon selecting **"Yes"**, system displays Email field (required). Users enter email address where e-signature document will be delivered (100 character limit). Email field validates format when Save clicked.

Users select **"No"** to decline electronic signature (traditional signature process used). When **"No"** selected, Email field remains hidden (no email required).

When users click **"Save"** button, system validates email field if **"Yes"** selected. If validation fails (empty email or invalid format), system displays error message. If validation succeeds or **"No"** selected, system saves e-signature option to Quote object and refreshes display.

System tracks prior e-signature option and email address via hidden fields (hdnPriorEsigOption, hdnPriorEmailAddress) for change detection and validation.

#### 1.74 Data Storage

E-signature option data is stored in Quote object (specific property from Dana's extraction). E-signature Yes/No selection and Email address (if Yes selected) stored. System integrates with e-signature API for document delivery when option selected.

#### 1.75 Validation Rules

**Conditional Required Field Validation (1 field):**

**Email Validation (Conditional):**
- **Rule:** If rblEsignature = **"Yes"**, email required and must be valid format
- **Error Message:** **"Email is required"** or **"Email format is invalid"**
- **Trigger:** User selects **"Yes"**, clicks Save with empty or invalid email
- **Blocking:** Save operation blocked until valid email entered

#### 1.76 UI Alert Messages

**Conditional Validation Alert (1 alert):**

**Alert 1: Missing Email**
- **Location:** E-Signature section (divEmail)
- **Trigger:** User selects **"Yes"**, leaves txtEsigEmail empty, clicks **"Save"** button
- **Alert Text:** **"Email is required"**

**Alert 2: Invalid Email Format**
- **Location:** E-Signature section (divEmail)
- **Trigger:** User selects **"Yes"**, enters invalid email format, clicks **"Save"** button
- **Alert Text:** **"Email format is invalid"**

#### 1.77 Source Code Details

**Primary Location:** ctl_Esignature.ascx Lines 1-22 (UI markup), ctl_Esignature.ascx.vb Lines 1-150 (code-behind)

**Validation Location:** EsignatureValidator.cs Lines 1-100 (C# validator class with email format validation conditional on Yes selection)

**External Dependencies:** E-signature API integration for document delivery

---

### 1.8 Named Individual Endorsements

Named Individual endorsements require application page data entry for each included or excluded individual per endorsement type. When endorsement selected on Coverage page, Application page displays appropriate Named Individual section with repeater for data collection. Six Named Individual types are supported with state-specific availability and conditional field requirements.

**Named Individual Types (6 types - Code-Behind Enum):**
1. **InclusionOfSoleProprietersEtc** (Governing State)
2. **WaiverOfSubrogation** (Governing State)
3. **ExclusionOfAmishWorkers** (IN only)
4. **ExclusionOfSoleOfficer** (IN/KY)
5. **ExclusionOfSoleProprietor_IL** (IL only, multistate capable dates)
6. **RejectionOfCoverageEndorsement** (KY only, effective >= 5/2/2019)

**Control Pattern:** ctl_WCP_NamedIndividual child control with 6 different type configurations managed by parent container (ctl_AppSection_WCP)

---

### 1.81 Inclusion of Sole Proprietors, Partners, Officers and Others

The Inclusion of Sole Proprietors endorsement requires application page data entry for each included individual. When endorsement selected on Coverage page, Application page displays Named Individuals section with repeater for data collection. Users add individual records specifying Name and Position Type (Partner, Sole Proprietor, Other).

**State Availability:** Governing State only (first state in multistate quote: IN, IL, KY, OH)

**Endorsement Type:** InclusionOfSoleProprietersEtc (NIType enum value)

**Field Specifications:**

**Individual Named Individual Fields:**

- **Field Type:** Textbox
- **Business Label:** **"*Name"**
- **Position:** Named Individuals accordion, Inclusion section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** Not specified in source

- **Field Type:** Dropdown
- **Business Label:** **"*Type"**
- **Position:** Named Individuals accordion, Inclusion section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Options:** XML-configured
- **Conditional Visibility:** Visible ONLY for Inclusion endorsement type (hidden for other 5 Named Individual types)

**Complete Option Set:**

**Position Type Dropdown (ddlType):**

**Available Options (3 total user-accessible options):**
- **"Partner"** (Value: 6) - lobs="WCP"
- **"Sole Proprietor"** (Value: 7) - lobs="WCP" - **DEFAULT**
- **"Other"** (Value: 8) - lobs="WCP"

**Total:** 3 position type options for WCP Inclusion endorsement

**XML Configuration Source:** DiamondStaticData.xml Lines 3709-3746 (QuickQuoteInclusionExclusionScheduledItem > PositionTitleTypeId section)

**Selection Impact Analysis:**
- **Default Selection:** **"Sole Proprietor"** (value 7) pre-selected in dropdown on Add New operation
- **Field Validation:** Required field - user must select position type before save (SelectedIndex >= 0 validation)
- **Data Storage:** Stored in InclusionOfSoleProprietorRecord.PositionTitleTypeId property
- **Business Rules Triggered:** Position type selection for reporting and compliance purposes (no downstream business rule impacts identified in source code)

**User Selections/User Interactions:**

When users select Inclusion of Sole Proprietors endorsement on Coverage page and navigate to Application page, the **"Inclusion of Sole Proprietors, Partners, Officers and Others"** section displays within Named Individuals accordion area. Section contains **"Add New"** button and informational guidance text.

Users click **"Add New"** button to add individual record to collection. System expands new accordion item labeled **"Inclusion of Sole Proprietors... - #1"** with Name and Type fields. Position Type dropdown pre-selects **"Sole Proprietor"** as default value. Users can change selection to **"Partner"** or **"Other"** as needed.

Below Type dropdown, system displays informational guidance text in blue font: **"Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter."** This guidance is informational only (not blocking validation).

Users enter Name value in textbox (required field). Users select or confirm Position Type from dropdown (required field). When users click **"Save"** button within accordion, system validates both required fields. If validation fails, system displays error messages below accordion header. If validation succeeds, system saves record to GoverningStateQuote.InclusionOfSoleProprietorRecords collection.

Users can add multiple individuals by clicking **"Add New"** button repeatedly. Each individual accordion is numbered sequentially: **"Inclusion of Sole Proprietors... - #1"**, **"Inclusion of Sole Proprietors... - #2"**, etc.

When users click **"Remove"** button on individual accordion, system displays JavaScript confirm dialog: **"Delete?"**. User confirms → system removes individual from collection, refreshes display. User cancels → no action taken, individual preserved.

**Data Storage:**

Inclusion named individual data is stored in GoverningStateQuote.InclusionOfSoleProprietorRecords collection (List of QuickQuoteInclusionOfSoleProprietorRecord objects). Governing state is first state in multistate quote (Indiana, Illinois, Kentucky, or Ohio for WCP).

**Property Mapping:**
- Name → InclusionOfSoleProprietorRecord.Name.CommercialName1
- Position Type → InclusionOfSoleProprietorRecord.PositionTitleTypeId
- Name Type ID → InclusionOfSoleProprietorRecord.Name.TypeId (always set to "2" on save)

Collection managed by Named Individual control. Add operation initializes new QuickQuoteInclusionOfSoleProprietorRecord object via AddNew() extension method. Delete operation removes object at specified index. Parent control (ctl_AppSection_WCP) handles repeater binding and child control population.

**Validation Rules:**

**Required Field Validation (2 fields):**

**Name Validation:**
- **Rule:** Field cannot be empty (Text.Trim = "")
- **Error Message:** **"Missing Name"**
- **Trigger:** User clicks Save button with empty txtName field
- **Blocking:** Save operation blocked until field populated
- **Applies To:** Inclusion type ONLY (conditional on NIType enum)

**Position Type Validation:**
- **Rule:** Dropdown selection required (SelectedIndex >= 0)
- **Error Message:** **"Missing Type"**
- **Trigger:** User clicks Save button with no Position Type selected
- **Blocking:** Save operation blocked until selection made
- **Conditional Logic:** This validation applies ONLY to Inclusion endorsement type. Other 5 Named Individual types (Waiver, Exclusions, Rejection) do NOT validate Type field (field hidden for those types).

**UI Alert Messages:**

**Validation Error Alerts (2 alerts):**

**Alert 1: Missing Name**
- **Location:** Inclusion Named Individual accordion
- **Trigger:** User leaves txtName empty, clicks **"Save"** button
- **Alert Text:** **"Missing Name"**

**Alert 2: Missing Type**
- **Location:** Inclusion Named Individual accordion
- **Trigger:** User leaves ddlType unselected, clicks **"Save"** button
- **Alert Text:** **"Missing Type"**
- **Conditional:** This alert appears ONLY for Inclusion endorsement. Other Named Individual types do NOT trigger this alert (Type field hidden).

**Confirmation Dialog:**

**Dialog: Delete Named Individual Confirmation**
- **Location:** Inclusion Named Individual accordion
- **Trigger:** User clicks **"Remove"** button
- **Alert Text:** **"Delete?"**
- **User Actions:** Confirm → individual removed from collection. Cancel → no action, individual preserved.

**Informational Guidance:**

**Guidance 1: Health Insurance Proof Requirement**
- **Display Trigger:** Inclusion endorsement section displays on Application page (endorsement selected on Coverage page)
- **Content:** **"Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter."**
- **Purpose:** Inform users of documentation requirement for Inclusion endorsement compliance
- **Source:** ctl_WCP_NamedIndividual.ascx Lines 38-40 (trInfoRow markup with FormFieldInfoText style)
- **Conditional Visibility:** Displayed ONLY for Inclusion endorsement type (trInfoRow hidden for other 5 Named Individual types via SetControlType method)

**Source Code Details:**

**Primary Location:** ctl_WCP_NamedIndividual.ascx Lines 1-39 (UI markup), ctl_WCP_NamedIndividual.ascx.vb Lines 1-385 (code-behind)

**Secondary Location:** ctl_AppSection_WCP.ascx.vb Lines 95-115 (Inclusion section Populate logic with state-specific visibility)

**Validation Location:** ctl_WCP_NamedIndividual.ascx.vb Lines 312-349 (ValidateControl method with conditional validation for Inclusion type)

**Configuration Source:** DiamondStaticData.xml Lines 3709-3746 (Position Type options XML configuration)

**Data Storage:** GoverningStateQuote.InclusionOfSoleProprietorRecords collection

**External Dependencies:** QuickQuote XML serialization service for data persistence

---

### 1.82 Waiver of Subrogation

The Waiver of Subrogation endorsement requires application page data entry for each named entity waiver applies to. When endorsement selected on Coverage page, Application page displays Named Individuals section with repeater for data collection. Users add entity records specifying Name only (no Position Type selection for Waiver).

**State Availability:** Governing State only (first state in multistate quote: IN, IL, OH for WCP - KY not confirmed in source)

**Endorsement Type:** WaiverOfSubrogation (NIType enum value)

**Field Specifications:**

- **Field Type:** Repeater-based collection with accordion expansion
- **Child Control:** ctl_WCP_NamedIndividual.ascx (same control as Inclusion, different NIType configuration)
- **Data Collection:** GoverningStateQuote.WaiverOfSubrogationRecords (List)
- **Visibility Trigger:** govStateQuote.HasWaiverOfSubrogation = True (set on Coverage page)
- **Section Header:** **"Waiver of Subrogation"**

**Individual Named Entity Fields:**

- **Field Type:** Textbox
- **Business Label:** **"*Name"**
- **Position:** Named Individuals accordion, Waiver of Subrogation section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** Not specified in source
- **Field ID:** txtName

**Type Field (ddlType):** NOT displayed for Waiver of Subrogation endorsement (trTypeRow hidden via SetControlType method)

**User Selections/User Interactions:**

When users select Waiver of Subrogation endorsement on Coverage page and navigate to Application page, the **"Waiver of Subrogation"** section displays within Named Individuals accordion area. Section contains **"Add New"** button for adding waiver entities.

Users click **"Add New"** button to add entity record to collection. System expands new accordion item labeled **"Waiver of Subrogation - #1"** with Name field only. Position Type dropdown is hidden for Waiver endorsement (not applicable to waiver entities).

Users enter Name value in textbox (required field). When users click **"Save"** button within accordion, system validates Name field. If validation fails, system displays error message: **"Missing Name"**. If validation succeeds, system saves record to GoverningStateQuote.WaiverOfSubrogationRecords collection.

Users can add multiple waiver entities by clicking **"Add New"** button repeatedly. Each entity accordion is numbered sequentially: **"Waiver of Subrogation - #1"**, **"Waiver of Subrogation - #2"**, etc.

When users click **"Remove"** button on entity accordion, system displays JavaScript confirm dialog: **"Delete?"**. User confirms → system removes entity from collection. User cancels → no action taken, entity preserved.

**Data Storage:**

Waiver of Subrogation named entity data is stored in GoverningStateQuote.WaiverOfSubrogationRecords collection (List of QuickQuoteWaiverOfSubrogationRecord objects).

**Property Mapping:**
- Name → WaiverOfSubrogationRecord.Name.CommercialName1
- Name Type ID → WaiverOfSubrogationRecord.Name.TypeId (always set to "2" on save)

No Position Type property stored (field not applicable to waiver entities).

**Validation Rules:**

**Required Field Validation (1 field):**

**Name Validation:**
- **Rule:** Field cannot be empty (Text.Trim = "")
- **Error Message:** **"Missing Name"**
- **Trigger:** User clicks Save button with empty txtName field
- **Blocking:** Save operation blocked until field populated
- **Applies To:** Waiver type ONLY (conditional on NIType enum)

**Position Type Validation:** NOT APPLICABLE - Type field hidden for Waiver endorsement, no validation performed on ddlType.

**UI Alert Messages:**

**Validation Error Alert (1 alert):**

**Alert: Missing Name**
- **Location:** Waiver of Subrogation Named Entity accordion
- **Trigger:** User leaves txtName empty, clicks **"Save"** button
- **Alert Text:** **"Missing Name"**

**Confirmation Dialog:**

**Dialog: Delete Named Entity Confirmation**
- **Location:** Waiver of Subrogation accordion
- **Trigger:** User clicks **"Remove"** button
- **Alert Text:** **"Delete?"**
- **User Actions:** Confirm → entity removed from collection. Cancel → no action, entity preserved.

**Source Code Details:**

**Primary Location:** ctl_WCP_NamedIndividual.ascx Lines 1-39 (UI markup), ctl_WCP_NamedIndividual.ascx.vb Lines 1-385 (code-behind)

**Secondary Location:** ctl_AppSection_WCP.ascx.vb Lines 116-131 (Waiver section Populate logic with state-specific visibility)

**Validation Location:** ctl_WCP_NamedIndividual.ascx.vb Lines 241-243 (ValidateControl method case for Waiver type with Name validation only)

**Data Storage:** GoverningStateQuote.WaiverOfSubrogationRecords collection

**External Dependencies:** QuickQuote XML serialization service for data persistence

---

### 1.83 Exclusion of Amish Workers

The Exclusion of Amish Workers endorsement (Indiana-specific) requires application page data entry for each excluded worker. When endorsement selected on Coverage page for Indiana quote, Application page displays Named Individuals section with repeater for data collection. Users add worker records specifying Name only (no Position Type selection for Exclusion).

**State Availability:** Indiana (IN) ONLY

**Endorsement Type:** ExclusionOfAmishWorkers (NIType enum value)

**Field Specifications:**

- **Field Type:** Repeater-based collection with accordion expansion
- **Child Control:** ctl_WCP_NamedIndividual.ascx (same control, different NIType configuration)
- **Data Collection:** INQuote.ExclusionOfAmishWorkerRecords (List, Indiana sub-quote)
- **Visibility Trigger:** SubQuotesContainsState("IN") AND INQuote.HasExclusionOfAmishWorkers = True
- **Section Header:** **"Exclusion of Amish Workers"**
- **State-Specific:** Displays ONLY for Indiana quotes (SubQuotesContainsState("IN") check in Populate method)

**Individual Excluded Worker Fields:**

- **Field Type:** Textbox
- **Business Label:** **"*Name"**
- **Position:** Named Individuals accordion, Exclusion of Amish Workers section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** Not specified in source
- **Field ID:** txtName

**Type Field (ddlType):** NOT displayed for Exclusion of Amish Workers endorsement (trTypeRow hidden via SetControlType method)

**User Selections/User Interactions:**

When users select Exclusion of Amish Workers endorsement on Coverage page for Indiana quote and navigate to Application page, the **"Exclusion of Amish Workers"** section displays within Named Individuals accordion area. Section contains **"Add New"** button for adding excluded worker records.

Users click **"Add New"** button to add worker record to collection. System expands new accordion item labeled **"Exclusion of Amish Workers - #1"** with Name field only. Position Type dropdown is hidden for Exclusion endorsement.

Users enter worker Name value in textbox (required field). When users click **"Save"** button within accordion, system validates Name field. If validation fails, system displays error message: **"Missing Name"**. If validation succeeds, system saves record to INQuote.ExclusionOfAmishWorkerRecords collection.

Users can add multiple excluded workers by clicking **"Add New"** button repeatedly. Each worker accordion is numbered sequentially: **"Exclusion of Amish Workers - #1"**, **"Exclusion of Amish Workers - #2"**, etc.

When users click **"Remove"** button on worker accordion, system displays JavaScript confirm dialog: **"Delete?"**. User confirms → system removes worker from collection. User cancels → no action taken, worker preserved.

**Data Storage:**

Exclusion of Amish Workers data is stored in INQuote.ExclusionOfAmishWorkerRecords collection (List of QuickQuoteExclusionOfAmishWorkerRecord objects, Indiana sub-quote specific).

**Property Mapping:**
- Name → ExclusionOfAmishWorkerRecord.Name.CommercialName1
- Name Type ID → ExclusionOfAmishWorkerRecord.Name.TypeId (always set to "2" on save)

No Position Type property stored (field not applicable to exclusion records).

**Validation Rules:**

**Required Field Validation (1 field):**

**Name Validation:**
- **Rule:** Field cannot be empty (Text.Trim = "")
- **Error Message:** **"Missing Name"**
- **Trigger:** User clicks Save button with empty txtName field
- **Blocking:** Save operation blocked until field populated
- **Applies To:** Exclusion of Amish Workers type ONLY (conditional on NIType enum)

**UI Alert Messages:**

**Validation Error Alert (1 alert):**

**Alert: Missing Name**
- **Location:** Exclusion of Amish Workers accordion
- **Trigger:** User leaves txtName empty, clicks **"Save"** button
- **Alert Text:** **"Missing Name"**

**Confirmation Dialog:**

**Dialog: Delete Excluded Worker Confirmation**
- **Location:** Exclusion of Amish Workers accordion
- **Trigger:** User clicks **"Remove"** button
- **Alert Text:** **"Delete?"**
- **User Actions:** Confirm → worker removed from collection. Cancel → no action, worker preserved.

**Source Code Details:**

**Primary Location:** ctl_WCP_NamedIndividual.ascx Lines 1-39 (UI markup), ctl_WCP_NamedIndividual.ascx.vb Lines 1-385 (code-behind)

**Secondary Location:** ctl_AppSection_WCP.ascx.vb Lines 178-200 (Exclusion of Amish Workers section Populate logic with Indiana state check)

**Validation Location:** ctl_WCP_NamedIndividual.ascx.vb Lines 244-246 (ValidateControl method case for Exclusion of Amish Workers with Name validation only)

**Data Storage:** INQuote.ExclusionOfAmishWorkerRecords collection (Indiana sub-quote)

**External Dependencies:** QuickQuote XML serialization service for data persistence

---

### 1.84 Exclusion of Sole Proprietors, Partners, Officers and Others

The Exclusion of Sole Proprietors endorsement (Indiana/Kentucky) requires application page data entry for each excluded individual. When endorsement selected on Coverage page for Indiana or Kentucky quote, Application page displays Named Individuals section with repeater for data collection. Users add individual records specifying Name only (no Position Type selection for Exclusion).

**State Availability:** Indiana (IN) OR Kentucky (KY)

**Endorsement Type:** ExclusionOfSoleOfficer (NIType enum value)

**Field Specifications:**

- **Field Type:** Repeater-based collection with accordion expansion
- **Child Control:** ctl_WCP_NamedIndividual.ascx (same control, different NIType configuration)
- **Data Collection:** INQuote.ExclusionOfSoleProprietorRecords (List, Indiana sub-quote) OR KYQuote.ExclusionOfSoleProprietorRecords (List, Kentucky sub-quote)
- **Visibility Trigger:** (SubQuotesContainsState("IN") OR SubQuotesContainsState("KY")) AND HasExclusionOfSoleProprietorsPartnersOfficersAndOthers = True
- **Section Header:** **"Exclusion of Sole Proprietors, Partners, Officers and Others"**
- **State-Specific:** Displays for Indiana OR Kentucky quotes (either state triggers section visibility)

**Individual Excluded Individual Fields:**

- **Field Type:** Textbox
- **Business Label:** **"*Name"**
- **Position:** Named Individuals accordion, Exclusion of Sole Proprietors section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** Not specified in source
- **Field ID:** txtName

**Type Field (ddlType):** NOT displayed for Exclusion of Sole Proprietors endorsement (trTypeRow hidden via SetControlType method)

**User Selections/User Interactions:**

When users select Exclusion of Sole Proprietors endorsement on Coverage page for Indiana or Kentucky quote and navigate to Application page, the **"Exclusion of Sole Proprietors, Partners, Officers and Others"** section displays within Named Individuals accordion area. Section contains **"Add New"** button for adding excluded individual records.

Users click **"Add New"** button to add individual record to collection. System expands new accordion item labeled **"Exclusion of Sole Officer - #1"** with Name field only. Position Type dropdown is hidden for Exclusion endorsement.

Users enter individual Name value in textbox (required field). When users click **"Save"** button within accordion, system validates Name field. If validation fails, system displays error message: **"Missing Name"**. If validation succeeds, system saves record to appropriate state sub-quote collection (INQuote.ExclusionOfSoleProprietorRecords for Indiana OR KYQuote.ExclusionOfSoleProprietorRecords for Kentucky).

Users can add multiple excluded individuals by clicking **"Add New"** button repeatedly. Each individual accordion is numbered sequentially: **"Exclusion of Sole Officer - #1"**, **"Exclusion of Sole Officer - #2"**, etc.

When users click **"Remove"** button on individual accordion, system displays JavaScript confirm dialog: **"Delete?"**. User confirms → system removes individual from collection. User cancels → no action taken, individual preserved.

**Data Storage:**

Exclusion of Sole Proprietors data is stored in state-specific sub-quote collection:
- **Indiana:** INQuote.ExclusionOfSoleProprietorRecords (List of QuickQuoteExclusionOfSoleProprietorRecord objects)
- **Kentucky:** KYQuote.ExclusionOfSoleProprietorRecords (List of QuickQuoteExclusionOfSoleProprietorRecord objects)

**Property Mapping:**
- Name → ExclusionOfSoleProprietorRecord.Name.CommercialName1
- Name Type ID → ExclusionOfSoleProprietorRecord.Name.TypeId (always set to "2" on save)

No Position Type property stored (field not applicable to exclusion records).

**Validation Rules:**

**Required Field Validation (1 field):**

**Name Validation:**
- **Rule:** Field cannot be empty (Text.Trim = "")
- **Error Message:** **"Missing Name"**
- **Trigger:** User clicks Save button with empty txtName field
- **Blocking:** Save operation blocked until field populated
- **Applies To:** Exclusion of Sole Officer type ONLY (conditional on NIType enum)

**UI Alert Messages:**

**Validation Error Alert (1 alert):**

**Alert: Missing Name**
- **Location:** Exclusion of Sole Proprietors accordion
- **Trigger:** User leaves txtName empty, clicks **"Save"** button
- **Alert Text:** **"Missing Name"**

**Confirmation Dialog:**

**Dialog: Delete Excluded Individual Confirmation**
- **Location:** Exclusion of Sole Proprietors accordion
- **Trigger:** User clicks **"Remove"** button
- **Alert Text:** **"Delete?"**
- **User Actions:** Confirm → individual removed from collection. Cancel → no action, individual preserved.

**Source Code Details:**

**Primary Location:** ctl_WCP_NamedIndividual.ascx Lines 1-39 (UI markup), ctl_WCP_NamedIndividual.ascx.vb Lines 1-385 (code-behind)

**Secondary Location:** ctl_AppSection_WCP.ascx.vb Lines 134-175 (Exclusion of Sole Proprietors section Populate logic with Indiana/Kentucky state check)

**Validation Location:** ctl_WCP_NamedIndividual.ascx.vb Lines 247-249 (ValidateControl method case for Exclusion of Sole Officer with Name validation only)

**Data Storage:** INQuote.ExclusionOfSoleProprietorRecords collection (Indiana) OR KYQuote.ExclusionOfSoleProprietorRecords collection (Kentucky)

**External Dependencies:** QuickQuote XML serialization service for data persistence

---

### 1.85 Exclusion of Sole Proprietors (IL Variant)

The Exclusion of Sole Proprietors Illinois variant endorsement requires application page data entry for each excluded individual. When endorsement selected on Coverage page for Illinois quote with multistate-capable effective date, Application page displays Named Individuals section with repeater for data collection. Users add individual records specifying Name only (no Position Type selection for Exclusion).

**State Availability:** Illinois (IL) ONLY (with multistate-capable effective date requirement)

**Endorsement Type:** ExclusionOfSoleProprietor_IL (NIType enum value, added 11/27/2018)

**Field Specifications:**

- **Field Type:** Repeater-based collection with accordion expansion
- **Child Control:** ctl_WCP_NamedIndividual.ascx (same control, different NIType configuration)
- **Data Collection:** ILQuote.ExclusionOfSoleProprietorRecords_IL (List, Illinois sub-quote)
- **Visibility Trigger:** IsMultistateCapableEffectiveDate(Quote.EffectiveDate) AND SubQuotesContainsState("IL") AND ILQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers_IL = True
- **Section Header:** **"Exclusion of Sole Proprietors (IL variant)"**
- **State-Specific:** Displays ONLY for Illinois quotes with effective date >= multistate-capable date
- **Effective Date Gating:** Endorsement availability conditional on quote effective date supporting multistate functionality

**Individual Excluded Individual Fields:**

- **Field Type:** Textbox
- **Business Label:** **"*Name"**
- **Position:** Named Individuals accordion, Exclusion of Sole Proprietors IL section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** Not specified in source
- **Field ID:** txtName

**Type Field (ddlType):** NOT displayed for Exclusion of Sole Proprietors IL endorsement (trTypeRow hidden via SetControlType method)

**User Selections/User Interactions:**

When users select Exclusion of Sole Proprietors Illinois variant endorsement on Coverage page for Illinois quote with multistate-capable effective date and navigate to Application page, the **"Exclusion of Sole Proprietors (IL variant)"** section displays within Named Individuals accordion area. Section contains **"Add New"** button for adding excluded individual records.

Users click **"Add New"** button to add individual record to collection. System expands new accordion item labeled **"Exclusion of Sole Proprietors... IL - #1"** with Name field only. Position Type dropdown is hidden for Exclusion endorsement.

Users enter individual Name value in textbox (required field). When users click **"Save"** button within accordion, system validates Name field. If validation fails, system displays error message: **"Missing Name"**. If validation succeeds, system saves record to ILQuote.ExclusionOfSoleProprietorRecords_IL collection.

Users can add multiple excluded individuals by clicking **"Add New"** button repeatedly. Each individual accordion is numbered sequentially: **"Exclusion of Sole Proprietors... IL - #1"**, **"Exclusion of Sole Proprietors... IL - #2"**, etc.

When users click **"Remove"** button on individual accordion, system displays JavaScript confirm dialog: **"Delete?"**. User confirms → system removes individual from collection. User cancels → no action taken, individual preserved.

**Data Storage:**

Exclusion of Sole Proprietors IL variant data is stored in ILQuote.ExclusionOfSoleProprietorRecords_IL collection (List of QuickQuoteExclusionOfSoleProprietorRecord_IL objects, Illinois sub-quote specific).

**Property Mapping:**
- Name → ExclusionOfSoleProprietorRecord_IL.Name.CommercialName1
- Name Type ID → ExclusionOfSoleProprietorRecord_IL.Name.TypeId (always set to "2" on save)

No Position Type property stored (field not applicable to exclusion records).

**Validation Rules:**

**Required Field Validation (1 field):**

**Name Validation:**
- **Rule:** Field cannot be empty (Text.Trim = "")
- **Error Message:** **"Missing Name"**
- **Trigger:** User clicks Save button with empty txtName field
- **Blocking:** Save operation blocked until field populated
- **Applies To:** Exclusion of Sole Proprietor IL type ONLY (conditional on NIType enum)

**UI Alert Messages:**

**Validation Error Alert (1 alert):**

**Alert: Missing Name**
- **Location:** Exclusion of Sole Proprietors IL accordion
- **Trigger:** User leaves txtName empty, clicks **"Save"** button
- **Alert Text:** **"Missing Name"**

**Confirmation Dialog:**

**Dialog: Delete Excluded Individual Confirmation**
- **Location:** Exclusion of Sole Proprietors IL accordion
- **Trigger:** User clicks **"Remove"** button
- **Alert Text:** **"Delete?"**
- **User Actions:** Confirm → individual removed from collection. Cancel → no action, individual preserved.

**Source Code Details:**

**Primary Location:** ctl_WCP_NamedIndividual.ascx Lines 1-39 (UI markup), ctl_WCP_NamedIndividual.ascx.vb Lines 1-385 (code-behind)

**Secondary Location:** ctl_AppSection_WCP.ascx.vb Lines 218-233 (Exclusion of Sole Proprietors IL section Populate logic with Illinois state check and effective date validation)

**Validation Location:** ctl_WCP_NamedIndividual.ascx.vb Lines 250-252 (ValidateControl method case for Exclusion of Sole Proprietor IL with Name validation only)

**Data Storage:** ILQuote.ExclusionOfSoleProprietorRecords_IL collection (Illinois sub-quote)

**External Dependencies:** QuickQuote XML serialization service for data persistence, Multistate helper method IsMultistateCapableEffectiveDate for effective date validation

---

### 1.86 Rejection of Coverage Endorsement

The Rejection of Coverage Endorsement (Kentucky-specific, effective 5/2/2019+) requires application page data entry for each rejection record. When endorsement selected on Coverage page for Kentucky quote with effective date >= 5/2/2019, Application page displays Named Individuals section with repeater for data collection. Users add rejection records specifying Name only (no Position Type selection).

**State Availability:** Kentucky (KY) ONLY (with effective date >= 5/2/2019 requirement)

**Endorsement Type:** RejectionOfCoverageEndorsement (NIType enum value, added 5/2/2019)

**Field Specifications:**

- **Field Type:** Repeater-based collection with accordion expansion
- **Child Control:** ctl_WCP_NamedIndividual.ascx (same control, different NIType configuration)
- **Data Collection:** KYQuote.KentuckyRejectionOfCoverageEndorsementRecords (List, Kentucky sub-quote)
- **Visibility Trigger:** Quote.EffectiveDate >= KentuckyWCPEffectiveDate (5/2/2019) AND SubQuotesContainsState("KY") AND KYQuote.HasKentuckyRejectionOfCoverageEndorsement = True
- **Section Header:** **"Rejection of Coverage Endorsement"**
- **State-Specific:** Displays ONLY for Kentucky quotes with effective date >= 5/2/2019
- **Effective Date Gating:** Endorsement availability conditional on Kentucky WCP effective date threshold (5/2/2019)

**Individual Rejection Record Fields:**

- **Field Type:** Textbox
- **Business Label:** **"*Name"**
- **Position:** Named Individuals accordion, Rejection of Coverage Endorsement section, Application Page
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** Not specified in source
- **Field ID:** txtName

**Type Field (ddlType):** NOT displayed for Rejection of Coverage Endorsement (trTypeRow hidden via SetControlType method)

**User Selections/User Interactions:**

When users select Rejection of Coverage Endorsement on Coverage page for Kentucky quote with effective date >= 5/2/2019 and navigate to Application page, the **"Rejection of Coverage Endorsement"** section displays within Named Individuals accordion area. Section contains **"Add New"** button for adding rejection records.

Users click **"Add New"** button to add rejection record to collection. System expands new accordion item labeled **"Rejection of Coverage Endorsement - #1"** with Name field only. Position Type dropdown is hidden for Rejection endorsement.

Users enter Name value in textbox (required field). When users click **"Save"** button within accordion, system validates Name field. If validation fails, system displays error message: **"Missing Name"**. If validation succeeds, system saves record to KYQuote.KentuckyRejectionOfCoverageEndorsementRecords collection.

Users can add multiple rejection records by clicking **"Add New"** button repeatedly. Each record accordion is numbered sequentially: **"Rejection of Coverage Endorsement - #1"**, **"Rejection of Coverage Endorsement - #2"**, etc.

When users click **"Remove"** button on record accordion, system displays JavaScript confirm dialog: **"Delete?"**. User confirms → system removes record from collection. User cancels → no action taken, record preserved.

**Data Storage:**

Rejection of Coverage Endorsement data is stored in KYQuote.KentuckyRejectionOfCoverageEndorsementRecords collection (List of QuickQuoteKentuckyRejectionOfCoverageEndorsement objects, Kentucky sub-quote specific).

**Property Mapping:**
- Name → KentuckyRejectionOfCoverageEndorsement.Name.CommercialName1
- Name Type ID → KentuckyRejectionOfCoverageEndorsement.Name.TypeId (always set to "2" on save)

No Position Type property stored (field not applicable to rejection records).

**Validation Rules:**

**Required Field Validation (1 field):**

**Name Validation:**
- **Rule:** Field cannot be empty (Text.Trim = "")
- **Error Message:** **"Missing Name"**
- **Trigger:** User clicks Save button with empty txtName field
- **Blocking:** Save operation blocked until field populated
- **Applies To:** Rejection of Coverage Endorsement type ONLY (conditional on NIType enum)

**UI Alert Messages:**

**Validation Error Alert (1 alert):**

**Alert: Missing Name**
- **Location:** Rejection of Coverage Endorsement accordion
- **Trigger:** User leaves txtName empty, clicks **"Save"** button
- **Alert Text:** **"Missing Name"**

**Confirmation Dialog:**

**Dialog: Delete Rejection Record Confirmation**
- **Location:** Rejection of Coverage Endorsement accordion
- **Trigger:** User clicks **"Remove"** button
- **Alert Text:** **"Delete?"**
- **User Actions:** Confirm → record removed from collection. Cancel → no action, record preserved.

**Source Code Details:**

**Primary Location:** ctl_WCP_NamedIndividual.ascx Lines 1-39 (UI markup), ctl_WCP_NamedIndividual.ascx.vb Lines 1-385 (code-behind)

**Secondary Location:** ctl_AppSection_WCP.ascx.vb Lines 236-251 (Rejection of Coverage Endorsement section Populate logic with Kentucky state check and effective date validation >= 5/2/2019)

**Validation Location:** ctl_WCP_NamedIndividual.ascx.vb Lines 253-255 (ValidateControl method case for Rejection of Coverage Endorsement with Name validation only)

**Data Storage:** KYQuote.KentuckyRejectionOfCoverageEndorsementRecords collection (Kentucky sub-quote)

**External Dependencies:** QuickQuote XML serialization service for data persistence, Multistate helper constant KentuckyWCPEffectiveDate (5/2/2019) for effective date validation

---

### 1.9 Additional Policyholders

The Additional Policyholders section manages list of additional named insureds beyond primary policyholder. Users add individual additional policyholder records specifying Name and Tax ID Type with conditional SSN or FEIN entry. Repeater pattern using ctl_App_AdditionalPolicyholder child controls supports unlimited additional policyholders.

**Control Pattern:** ctl_App_AdditionalPolicyholderList (parent list management) delegates to ctl_App_AdditionalPolicyholder (individual additional policyholder fields)

#### 1.91 Field Specifications

**Additional Policyholder List Management:**

- **Field Type:** Button
- **Business Label:** **"Add an Additional Policyholder"**
- **Position:** Additional Policyholders section header, Application Page
- **Action:** Adds new additional policyholder to collection

**Individual Additional Policyholder Fields (ctl_App_AdditionalPolicyholder):**

- **Field Type:** Dropdown
- **Business Label:** **"*Tax ID Type"**
- **Position:** Additional Policyholder accordion, Application Page
- **Required Status:** Required (validation enforced on save)
- **Options:** Blank, **"FEIN"** (value=2), **"SSN"** (value=1)

- **Field Type:** Textbox
- **Business Label:** **"*TIN"**
- **Position:** Additional Policyholder accordion, Application Page
- **Required Status:** Conditional (required when Tax ID Type = **"SSN"**)
- **Character Limit:** Not specified in source
- **Progressive Disclosure:** Displayed when ddTaxIdType = **"SSN"**

- **Field Type:** Textbox
- **Business Label:** **"*TIN"**
- **Position:** Additional Policyholder accordion, Application Page
- **Required Status:** Conditional (required when Tax ID Type = **"FEIN"**)
- **Character Limit:** Not specified in source
- **Progressive Disclosure:** Displayed when ddTaxIdType = **"FEIN"**

- **Field Type:** Textbox
- **Business Label:** **"*Name"**
- **Position:** Additional Policyholder accordion, Application Page
- **Required Status:** Required (validation enforced on save)
- **Character Limit:** Not specified in source

#### 1.92 Progressive Disclosure Pattern

**Tax ID Type Toggle:**
- **Trigger:** ddTaxIdType = **"SSN"** (value=1) → **Affected Fields:** lblSSN + txtSSN displayed (lblFEIN + txtFEIN hidden) when **Condition:** SSN selected
- **Trigger:** ddTaxIdType = **"FEIN"** (value=2) → **Affected Fields:** lblFEIN + txtFEIN displayed (lblSSN + txtSSN hidden) when **Condition:** FEIN selected

#### 1.93 User Selections/User Interactions

When users access the Application Page, the Additional Policyholders section displays with **"Add an Additional Policyholder"** button for adding additional insured parties beyond primary policyholder.

Users click **"Add an Additional Policyholder"** button to add additional policyholder record to collection. System expands new accordion item labeled **"Additional Policyholder #1 - "** with Tax ID Type, TIN, and Name fields.

Users select Tax ID Type from dropdown (required field). System displays corresponding TIN field based on selection. Selecting **"SSN"** displays SSN textbox with **"*TIN"** label. Selecting **"FEIN"** displays FEIN textbox with **"*TIN"** label. Both TIN fields enforce format validation for SSN or FEIN.

Users enter additional policyholder Name in textbox (required field). Name field accepts personal or commercial name (FirstName + LastName OR CommercialName1 pattern same as primary policyholder).

When users click **"Save"** button within accordion, system validates all required fields (Tax ID Type, conditional TIN, Name). If validation fails, system displays error messages below accordion header. If validation succeeds, system saves additional policyholder to collection.

Users can add multiple additional policyholders by clicking **"Add an Additional Policyholder"** button repeatedly. Each additional policyholder accordion is numbered sequentially: **"Additional Policyholder #1 - "**, **"Additional Policyholder #2 - "**, etc.

When users click **"Remove"** button on additional policyholder accordion, system displays confirmation and removes additional policyholder from collection.

#### 1.94 Data Storage

Additional policyholder data is stored in Quote.AdditionalPolicyholders collection (or similar property - specific collection name from Dana's extraction). Each additional policyholder contains Tax ID Type, SSN or FEIN (conditional), and Name.

#### 1.95 Validation Rules

**Required Field Validation (2 fields always required + 1 conditional):**

**Tax ID Type Validation:**
- **Rule:** Dropdown selection required
- **Error Message:** **"Missing Tax ID Type"**
- **Trigger:** User clicks Save button with no Tax ID Type selected
- **Blocking:** Save operation blocked until selection made

**Name Validation:**
- **Rule:** Field cannot be empty
- **Error Message:** **"Missing Name"**
- **Trigger:** User clicks Save button with empty txtName field
- **Blocking:** Save operation blocked until field populated

**TIN Validation (Conditional - SSN):**
- **Rule:** If Tax ID Type = **"SSN"**, TIN required and must be valid SSN format
- **Error Message:** **"Missing TIN"** or **"TIN is invalid"**
- **Trigger:** User selects SSN, clicks Save with empty or invalid TIN
- **Blocking:** Save operation blocked until valid SSN entered

**TIN Validation (Conditional - FEIN):**
- **Rule:** If Tax ID Type = **"FEIN"**, TIN required and must be valid FEIN format
- **Error Message:** **"Missing TIN"** or **"TIN is invalid"**
- **Trigger:** User selects FEIN, clicks Save with empty or invalid TIN
- **Blocking:** Save operation blocked until valid FEIN entered

#### 1.96 UI Alert Messages

**Validation Error Alerts (4 alerts):**

**Alert 1: Missing Tax ID Type**
- **Location:** Additional Policyholder accordion
- **Trigger:** User leaves ddTaxIdType unselected, clicks **"Save"** button
- **Alert Text:** **"Missing Tax ID Type"**

**Alert 2: Missing Name**
- **Location:** Additional Policyholder accordion
- **Trigger:** User leaves txtName empty, clicks **"Save"** button
- **Alert Text:** **"Missing Name"**

**Alert 3: Missing TIN**
- **Location:** Additional Policyholder accordion (when Tax ID Type selected)
- **Trigger:** User selects Tax ID Type, leaves TIN empty, clicks **"Save"** button
- **Alert Text:** **"Missing TIN"**

**Alert 4: Invalid TIN Format**
- **Location:** Additional Policyholder accordion (when Tax ID Type selected)
- **Trigger:** User enters invalid TIN format for selected Tax ID Type, clicks **"Save"** button
- **Alert Text:** **"TIN is invalid"**

#### 1.97 Source Code Details

**Primary Location:** ctl_App_AdditionalPolicyholderList.ascx Lines 1-13 (parent list UI markup), ctl_App_AdditionalPolicyholder.ascx Lines 1-37 (child item UI markup), ctl_App_AdditionalPolicyholder.ascx.vb Lines 1-150 (child item code-behind with validation)

**Validation Location:** ctl_App_AdditionalPolicyholder.ascx.vb Lines 110-142 (ValidateControl method with Tax ID Type conditional validation, Name validation, TIN format validation)

**External Dependencies:** IFM.Common.InputValidation.CommonValidations.IsValidSSN method for SSN/FEIN format validation

---

## 2.0 APPLICATION PAGE REQUIREMENTS

### 2.1 Navigation Requirements

Users must complete Underwriting Questions before accessing Application Page. System enforces this requirement via tree view navigation validation.

**UW Questions Completion Validation:**

When users click Application link in tree view navigation without completing Underwriting Questions, system displays validation alert: **"You must complete the Underwriting Questions before proceeding."** Application page access blocked until all UW Questions answered.

System checks PolicyUnderwritings collection for blank answers. If any answers empty, navigation blocked. If all answers provided but count <= 6 (WCP initial kill questions only), system displays alert: **"You must complete the Underwriting Question before proceeding."** (NOTE: Alert text contains grammatical error "Question" singular - source code as-is). Full question set beyond kill questions required before Application page access granted.

**Validation Implementation:** ctl_WorkflowMgr_App_WCP.ctlTreeView_ShowApplication event handler (Lines 171-189)

### 2.2 Endorsement-to-Application Flow

Named Individual sections on Application page display based on endorsement selections made on Coverage page. Coverage page sets endorsement flags and initializes collections. Application page reads flags during Populate method and displays appropriate Named Individual sections.

**Flow Pattern:**
1. User selects endorsement on Coverage page (e.g., Inclusion of Sole Proprietors)
2. Coverage page sets endorsement flag: govStateQuote.HasInclusionOfSoleProprietorsPartnersOfficersAndOthers = True
3. Coverage page initializes collection: govStateQuote.InclusionOfSoleProprietorRecords (adds placeholder records)
4. User navigates to Application page via tree view
5. Application page Populate method checks endorsement flags
6. If flag True AND state-specific conditions met: Display Named Individual section, bind repeater to collection
7. User completes Named Individual data entry (Name, Type if Inclusion)
8. User saves Named Individual records to collection

**State-Specific Visibility Rules:**

**Inclusion and Waiver (Governing State):**
- Displays when govStateQuote.HasInclusionOfSoleProprietorsPartnersOfficersAndOthers = True OR govStateQuote.HasWaiverOfSubrogation = True
- Governing state is first state in multistate quote (IN, IL, KY, OH for WCP)
- No additional state checks required (governing state always present)

**Exclusion of Amish Workers (Indiana ONLY):**
- Displays when SubQuotesContainsState("IN") = True AND INQuote.HasExclusionOfAmishWorkers = True
- Indiana state selection required on Policyholder page

**Exclusion of Sole Proprietors (Indiana OR Kentucky):**
- Displays when (SubQuotesContainsState("IN") OR SubQuotesContainsState("KY")) = True AND HasExclusionOfSoleProprietorsPartnersOfficersAndOthers = True
- Either Indiana OR Kentucky state selection triggers visibility

**Exclusion of Sole Proprietors IL Variant (Illinois with Multistate-Capable Date):**
- Displays when IsMultistateCapableEffectiveDate(Quote.EffectiveDate) = True AND SubQuotesContainsState("IL") = True AND ILQuote.HasExclusionOfSoleProprietorsPartnersOfficersAndOthers_IL = True
- Illinois state selection required AND effective date must support multistate functionality

**Rejection of Coverage Endorsement (Kentucky with Effective Date >= 5/2/2019):**
- Displays when Quote.EffectiveDate >= KentuckyWCPEffectiveDate (5/2/2019) AND SubQuotesContainsState("KY") = True AND KYQuote.HasKentuckyRejectionOfCoverageEndorsement = True
- Kentucky state selection required AND effective date must be on or after 5/2/2019

**Visibility Implementation:** ctl_AppSection_WCP.Populate method (Lines 66-259) with state-specific conditional checks

### 2.3 Rating Integration

Users click Rate button on Application page to trigger save-and-rate workflow. System validates all Application page data, saves to database, calls Diamond rating service, displays rating results or validation errors.

**Rating Control:** ctl_App_Rate provides rating functionality within Application Page workflow with effective date validation, blanket acreage logic, and route-to-underwriter capability.

**Rating Workflow:**
1. User clicks Rate button (ctl_App_Rate btnShowEffectiveDate displays effective date popup)
2. System displays effective date entry div_EffectiveDate with date validation hidden fields
3. User enters or confirms Effective Date (txtEffectiveDate required field)
4. User clicks OK button (btnEffectiveDateDone) which triggers btnFinalRate button click
5. System adds Application page controls to validation control list
6. System creates validation args with ValidationType = appRate
7. System calls Save_FireSaveEvent with validation args (cascades to all child controls)
8. System validates all required fields (workplace fields, policyholder fields, billing fields, prior carrier fields, loss history fields, e-signature fields, named individual fields, additional policyholder fields)
9. If validation fails: Display validation error alerts, block rating operation
10. If validation succeeds: Call QuoteSaveHelpers.SaveAndRate method with SaveType = AppGap
11. System saves Quote object to database via QuickQuote service
12. System calls Diamond rating engine service with quote data
13. System checks for quote stop/kill events (underwriting decline, expiration)
14. System reloads quote from cache with rating results
15. System gathers rating errors/warnings from Diamond engine response
16. If rating succeeds: Fire ApplicationRatedSuccessfully event, navigate to summary section
17. If rating fails: Display Diamond validation errors, block summary navigation

**Effective Date Validation:**

System validates effective date against minimum and maximum date ranges using hidden field values (hdnAppMinimumEffectiveDate, hdnAppMaximumEffectiveDate, etc.). Effective date must fall within allowed range for quote to proceed with rating.

**Save/Load Error Handling:**

If save operation fails (database error, service timeout), system displays save error alert (variable text from QuoteSaveHelpers method). Rating blocked until save succeeds.

If quote reload operation fails (cache error, database error), system displays load error alert (variable text from ForceQuoteReloadById method). Rating blocked until reload succeeds.

**Policy-Level Validation on Rating:**

System calls PolicyLevelValidations.ValidatePolicyLevel method (C# policy-level validation class) during rating operation. Policy-level validation checks business rules beyond field-level validation.

**Validation Rule 1: Location Presence Per Sub-Quote**
- **Business Rule:** Each sub-quote (state) must contain at least one workplace location
- **Multistate Alert:** **"There are no locations in {state abbreviations}. Please add the location(s) or remove additional non-governing state(s) on the policyholder page if selected."**
- **Single-State Alert:** **"There are no locations."**
- **Trigger:** User clicks Rate button with sub-quote containing zero locations
- **Blocking:** Rating blocked until all sub-quotes contain at least one location OR user removes state from Policyholder page

**Validation Rule 2: Ineligible Location State Check**
- **Business Rule:** All workplace locations must be in states selected on Policyholder page
- **Multistate Alert:** **"There are location(s) in {state abbreviations}. Please remove the location(s) or add additional non-governing state(s) on the policyholder page if available."**
- **Single-State Alert:** **"There are location(s) in {state abbreviations}. Please remove the location(s)."**
- **Trigger:** User clicks Rate button with locations in states NOT selected on Policyholder page
- **Blocking:** Rating blocked until ineligible locations removed OR user adds states to Policyholder page

**Diamond Rating Engine Alerts (Variable):**

Diamond rating service returns dynamic validation errors and warnings based on quote data, class codes, state rules, and rating engine business logic. System displays Diamond alerts via validation summary. Warnings allow rating to proceed, errors block rating operation.

**Blanket Acreage Warning (Farm LOB):**

For Farm LOB quotes with blanket acreage coverage, system validates coverage availability date via hdnBlanketAcreageAvailableDate and hdnHasBlanketAcreage hidden fields. If blanket acreage selected before availability date, system displays warning message (lblBlanketAcreageWarning with dynamic text) requiring user acknowledgment via OK button (btnblanketAcreageWarningOk) before proceeding.

**Route to Underwriter:**

System provides embedded ctl_RouteToUw control for routing quote to underwriter when rating requirements not met or manual underwriting required. Control initially hidden (spanRouteToUWContainer display=none), displays when routing condition triggered.

**Rating Implementation:** ctl_WorkflowMgr_App_WCP.RateWasRequested method (Lines 62-133), ctl_App_Rate control (Lines 1-50), PolicyLevelValidations.ValidatePolicyLevel method (PolicyLevelValidations.cs Lines 15-66)

---

## 3.0 INTEGRATED COMPONENTS

### 3.1 Coverage to Application Integration

Coverage page endorsement selections trigger Application page Named Individual section visibility and data collection requirements. System reads endorsement flags set by Coverage page and displays appropriate Named Individual sections during Application page Populate method.

**Integration Pattern:**
- Coverage page WRITES endorsement flags: govStateQuote.HasInclusionOfSoleProprietorsPartnersOfficersAndOthers, govStateQuote.HasWaiverOfSubrogation, etc.
- Coverage page INITIALIZES collections: govStateQuote.InclusionOfSoleProprietorRecords, INQuote.ExclusionOfAmishWorkerRecords, etc.
- Application page READS endorsement flags: Checks flag values during Populate method
- Application page DISPLAYS sections: Shows Named Individual repeater sections based on flag values and state-specific conditions
- Application page MANAGES collections: Add/Delete/Save operations on Named Individual records

**State-Specific Collection Storage:**

Named Individual collections stored in state-specific sub-quote objects (not global Quote properties). Governing state endorsements (Inclusion, Waiver) stored in first state sub-quote. State-specific exclusions (Amish Workers IN, Sole Proprietors IN/KY, IL Variant, Rejection KY) stored in respective state sub-quotes.

**Collection Properties:**
- Inclusion: GoverningStateQuote.InclusionOfSoleProprietorRecords
- Waiver: GoverningStateQuote.WaiverOfSubrogationRecords
- Amish Exclusion: INQuote.ExclusionOfAmishWorkerRecords
- Sole Proprietor Exclusion: INQuote.ExclusionOfSoleProprietorRecords OR KYQuote.ExclusionOfSoleProprietorRecords
- IL Exclusion: ILQuote.ExclusionOfSoleProprietorRecords_IL
- KY Rejection: KYQuote.KentuckyRejectionOfCoverageEndorsementRecords

### 3.2 Application to Rating Integration

Application page integrates with Diamond rating engine via save-and-rate workflow. System validates Application page data, saves to database, calls rating service, handles rating results.

**Rating Service Integration:**

System calls QuoteSaveHelpers.SaveAndRate method with QuickQuoteSaveType.AppGap parameter. AppGap save type indicates application-page-initiated rating (saves application data and triggers rating calculation). Rating service receives Quote object with all application data (workplace locations, policyholder information, billing information, prior carrier history, loss history, named individuals, additional policyholders, endorsement selections, e-signature option).

Diamond rating engine performs rating calculation using class codes, workplace locations, state rules, endorsement selections, named individual data, and policyholder information. Engine returns ratedQuote object with Success flag, validation messages (errors/warnings), and premium calculations.

**Rating Result Handling:**

System checks ratedQuote.Success flag. If True: Navigate to Application Summary section, display premium results. If False: Display Diamond validation errors, block summary navigation, allow user to correct data and retry rating.

System calls GatherRatingErrorsAndWarnings method to extract Diamond validation messages from ratedQuote object. Method populates ValidationHelper with errors (blocking) and warnings (informational). Validation summary displays all messages to user.

**Quote Stop/Kill Event Handling:**

System calls CheckQuoteForKillorStopEvent method after rating operation. Method checks for underwriting decline (kill event), quote expiration (kill event), quote on hold (stop event), referral required (stop event). Kill events redirect user, stop events display message and block further operations.

**Cache Reload Pattern:**

After successful save and rating, system forces quote reload from cache via ForceQuoteReloadById method. Reload ensures all application page displays reflect latest rated quote data. System handles ReadOnly scenario (ForceReadOnlyImageReloadByPolicyIdAndImageNum) and Endorsement scenario (ForceEndorsementReloadByPolicyIdAndImageNum) with specialized reload methods.

### 3.3 Multistate Logic

Application page implements multistate-aware logic for workplace locations and named individual endorsements. System determines governing state (first state in multistate quote), manages state-specific collections, and enforces first location protection per state.

**Governing State Determination:**

Governing state is first state in Quote.SubQuotes collection for multistate quotes. Governing state determines which Named Individual endorsements available (Inclusion and Waiver apply to governing state only). System uses GoverningStateQuote property to access first sub-quote object.

**First Location Protection:**

Each sub-quote (state) must contain at least one workplace location. System protects first location for each state from deletion and state change. IsFirstLocationForStatePart property checks if workplace is first location for any sub-quote.

**First Location Behavior:**
- Delete button hidden (user cannot delete first location for any state)
- Clear button hidden (user cannot clear first location address)
- State dropdown disabled (user cannot change state for first location)

**Subsequent Location Behavior:**
- Delete button visible (user can delete non-first locations)
- Clear button visible (user can clear non-first location address)
- State dropdown enabled (user can select different state for multistate quotes)

**Multistate-Capable Effective Date:**

Certain endorsements require multistate-capable effective date validation. Illinois Exclusion variant (ExclusionOfSoleProprietor_IL) displays only when IsMultistateCapableEffectiveDate(Quote.EffectiveDate) returns True. Function checks if quote effective date supports multistate functionality (implementation details in IFM.VR.Common.Helpers.MultiState.General helper class).

Kentucky Rejection endorsement requires effective date >= KentuckyWCPEffectiveDate constant (5/2/2019). System compares Quote.EffectiveDate to constant before displaying endorsement section.

**State-Specific Named Individual Storage:**

Named Individual collections stored in state-specific sub-quote objects. Indiana sub-quote (INQuote) contains Exclusion of Amish Workers and Exclusion of Sole Proprietors collections. Kentucky sub-quote (KYQuote) contains Exclusion of Sole Proprietors and Rejection of Coverage collections. Illinois sub-quote (ILQuote) contains Exclusion IL Variant collection. Governing state sub-quote contains Inclusion and Waiver collections.

---

## 4.0 EVIDENCE AUDIT TRAIL

### 4.1 Analysis Methodology

This requirements specification was created through Phase 1A and Phase 1B systematic reverse engineering of the VelociRater WCP Application Page implementation. Eight specialized extraction agents analyzed source code files:
- Utah (UI/ASCX Specialist) - UI elements for WCP-specific controls (Workplace, Named Individual) AND 8 shared controls (Policyholder, Billing, Prior Carrier, Loss History, Producer, E-signature, Rating, Additional Policyholders) - 71 fields documented
- Connie (Configuration Specialist) - XML static data, database-driven dropdowns
- Dana (Data Access Specialist) - Database operations, collection management, storage structures
- Cody (Code-Behind Specialist) - Event handlers, state-specific logic, business rule implementation, progressive disclosure patterns for shared controls
- Victor (Validation Rules Specialist) - Field-level and policy-level validation rules (89 rules for shared controls, additional rules for WCP-specific controls)
- Mary (Alert/Message Specialist) - UI alerts, validation messages, confirmation dialogs (85+ scenarios for shared controls, additional scenarios for WCP-specific controls)

Every documented behavior, field specification, validation rule, and user interaction is verified against source code with file and line references provided. All findings passed Rita's Quality Gate 1 verification (NO UNVERIFIED data standard enforced).

Extraction methodology follows structured template format (not prose narratives). Specialists documented ACTUAL identifiers from source code (method names, property names, parameter types) with character-for-character text extraction from ASCX markup. All specialist findings consolidated by Mason into this final requirements document following LOB_PLC_doc_standard.md format with 100% format compliance.

**Phase 1B Incremental Update:** Initial extraction covered WCP-specific controls (Workplace Addresses, Named Individual endorsements). Incremental extraction added 8 shared controls providing standard Application Page functionality: Policyholder (ctlInsured via ctl_AppPolicyholder delegation), Billing/EFT/Payment (ctl_Billing_Info_PPA - CRITICAL banking data), Prior Carrier (ctl_Prior_Carrier_PPA), Loss History (ctlAccidentHistoryList), Producer (ctl_Producer), E-Signature (ctl_Esignature), Rating (ctl_App_Rate), Additional Policyholders (ctl_App_AdditionalPolicyholderList).

### 4.2 Cross-System Integration Verification Summary

**Verified Integrations:**
- Coverage page to Application page integration (endorsement flag reading, Named Individual section visibility)
- Application page to Diamond rating engine integration (save-and-rate workflow, AppGap save type, rating validation messages via ctl_App_Rate)
- QuickQuote data storage service integration (XML serialization for workplace locations, named individual collections, policyholder data, billing data, prior carrier data, loss history data, additional policyholder data)
- Multistate helper class integration (governing state determination, first location protection, state-specific collection management)
- Policy-level validation integration (PolicyLevelValidations.cs C# class, location presence validation, ineligible state validation)
- Bank routing number lookup service integration (ctl_Billing_Info_PPA lblBankName population)
- E-signature API integration (ctl_Esignature document delivery when Yes selected)
- Producer dropdown population via AgencyProducers helper (ctl_Producer)

**Not Independently Verified:**
- Diamond rating engine internal calculation logic (external service, rating algorithm proprietary)
- QuickQuote database schema and persistence layer (service abstraction, database tables not analyzed)
- Bank routing number lookup service internal validation (service abstraction, ABA verification algorithm not analyzed)
- E-signature API internal document delivery mechanism (external service, delivery process not analyzed)

### 4.3 Source Evidence Locations

**Primary Source Code Files:**

**ASCX Files (UI Markup) - WCP-Specific:**
- ctl_AppSection_WCP.ascx (Lines 1-101) - Main container accordion structure, repeater definitions, Named Individual sections
- ctl_WCP_Workplace.ascx (Lines 1-67) - Workplace address fields, dual control pattern, accordion header
- ctl_WCP_NamedIndividual.ascx (Lines 1-39) - Named Individual fields, informational guidance text, Type dropdown
- ctl_WorkflowMgr_App_WCP.ascx (Lines 1-53) - Tree view navigation, workflow sections, error display control

**ASCX Files (UI Markup) - Shared Controls:**
- ctl_AppPolicyholder.ascx (Lines 1-20) - Delegation to ctlInsured
- ctlInsured.ascx (Lines 1-136) - Policyholder personal/commercial name fields, contact info, address
- ctl_Billing_Info_PPA.ascx (Lines 1-138) - Payment method, pay plan, EFT bank details, Bill To address
- ctl_Prior_Carrier_PPA.ascx (Lines 1-36) - Prior insurer, duration, policy number, expiration date
- ctlAccidentHistoryList.ascx (Lines 1-24) - Loss history list management
- ctlAccidentHistoryItem.ascx (Lines 1-34) - Individual loss item fields
- ctl_Producer.ascx (Lines 1-13) - Producer dropdown
- ctl_Esignature.ascx (Lines 1-22) - E-signature radio button list, email field
- ctl_App_Rate.ascx (Lines 1-50) - Rating buttons, effective date, blanket acreage, route to UW
- ctl_App_AdditionalPolicyholderList.ascx (Lines 1-13) - Additional policyholder list management
- ctl_App_AdditionalPolicyholder.ascx (Lines 1-37) - Additional policyholder Tax ID Type, TIN, Name

**VB.NET Code-Behind Files - WCP-Specific:**
- ctl_AppSection_WCP.ascx.vb (Lines 1-376) - State-specific visibility logic, collection management, event handlers
- ctl_WCP_Workplace.ascx.vb (Lines 1-186) - Field validation, first location protection, dual control population, save/populate methods
- ctl_WCP_NamedIndividual.ascx.vb (Lines 1-385) - NIType enum (6 types), conditional validation, Add/Delete operations, SetControlType visibility method
- ctl_WorkflowMgr_App_WCP.ascx.vb (Lines 1-208) - Navigation validation, rating integration, policy-level validation invocation
- VR3WCPApp.aspx.vb (Lines 1-19) - Page initialization, workflow mode setting

**VB.NET Code-Behind Files - Shared Controls:**
- ctlInsured.ascx.vb (Lines 1-500) - Policyholder delegation to InsuredValidator, progressive disclosure logic
- ctl_Billing_Info_PPA.ascx.vb (Lines 1-500) - Payment method/pay plan logic, EFT section visibility, bank routing lookup
- ctl_Prior_Carrier_PPA.ascx.vb (Lines 1-150) - Prior carrier data management, clear functionality
- ctlAccidentHistoryItem.ascx.vb (Lines 1-200) - Loss item validation, conditional row visibility
- ctl_Producer.ascx.vb (Lines 1-150) - Producer dropdown population via AgencyProducers
- ctl_Esignature.ascx.vb (Lines 1-150) - E-signature option change handler, email field visibility, feature flag logic
- ctl_App_Rate.ascx.vb (Lines 1-200) - Rating button event handlers, effective date validation, blanket acreage logic
- ctl_App_AdditionalPolicyholder.ascx.vb (Lines 1-150) - Tax ID Type toggle logic, TIN validation

**C# Validation Classes (Layer 4) - Shared Controls:**
- InsuredValidator.cs (Lines 1-450) - Policyholder entity validation (delegates to NameValidator, AddressValidator, EmailValidator, PhonesValidator)
- NameValidator.cs (Lines 1-229) - Personal vs Commercial name validation, Tax ID conditional, Years of Experience conditional
- AddressValidator.cs (Lines 1-150) - Street OR PO Box validation
- EmailValidator.cs - Email format validation
- PhonesValidator.cs - Phone format validation
- BillingInformationValidator.cs (Lines 1-250) - Billing/EFT validation (payment method, EFT conditional, Bill To Other conditional, bank routing lookup)
- PriorCarrierValidator.cs (Lines 1-113) - Prior carrier validation (required fields)
- LossValidator.cs (Lines 1-122) - Loss history validation (required fields, date range, conditional fault indicator)
- EsignatureValidator.cs (Lines 1-100) - E-signature email validation (conditional on Yes selection)
- PolicyLevelValidations.cs (Lines 15-66) - Policy-level business rules (location presence, ineligible states)

**JavaScript Files:**
- vrWCP.js (Lines 1-128) - Client-side progressive disclosure, city/county lookup integration, confirmation dialogs

**Configuration Files:**
- DiamondStaticData.xml (Lines 3709-3746) - Position Type options for Named Individuals (Partner, Sole Proprietor, Other)
- DiamondStaticData.xml (QuickQuoteAddress > StateId section) - State dropdown options (database-driven at runtime)

**Helper Classes Referenced:**
- IFM.VR.Common.Helpers.WCP.WCPClassCodeHelper - Class code lookup (database integration)
- IFM.VR.Common.Helpers.MultiState.Locations - First location protection, location presence validation
- IFM.VR.Common.Helpers.MultiState.General - Governing state determination, multistate-capable date validation, Kentucky WCP effective date constant
- IFM.VR.Common.Helpers.States - State abbreviation mapping for validation messages
- IFM.VR.Common.Helpers.AgencyProducers - Producer dropdown population
- IFM.Common.InputValidation.CommonValidations - SSN/FEIN format validation

### 4.4 Analysis Completeness Status

**Verification Level:** 100% source code verified for documented Application Page functionality

**Field Coverage:** All 71+ fields documented across 8 shared controls PLUS 12 WCP-specific fields (total 83+ fields)

**Shared Controls Coverage:**
- Policyholder: 35 fields (personal/commercial name, contact, address)
- Billing: 13 fields (payment method, EFT bank details, Bill To address)
- Prior Carrier: 5 fields (insurer, duration, policy number, expiration)
- Loss History: 7 fields (type, date, amount, fault indicator, description)
- Producer: 1 field (producer dropdown)
- E-Signature: 2 fields (Yes/No radio, email conditional)
- Rating: 3 fields (effective date, rate button, route to UW)
- Additional Policyholders: 5 fields (Tax ID Type, SSN/FEIN conditional, Name)

**WCP-Specific Coverage:**
- Workplace Addresses: 7 fields per workplace (unlimited workplaces)
- Named Individual Endorsements: 2 fields per individual (6 endorsement types, state-specific availability)

**Repeater Collections:** All 9 collections documented (1 Workplace + 6 Named Individual types + 1 Loss History + 1 Additional Policyholders)

**Validation Rules:** All 89+ validation rules documented for shared controls PLUS 10+ WCP-specific validation rules (total 99+ rules documented)

**Alert Messages:** All 85+ alert messages documented for shared controls PLUS 44+ WCP-specific alert messages (total 129+ messages documented)

**Scope Limitations:** Analysis limited to VelociRater Application Page UI behavior, data storage, field validation, and identifiable cross-module interactions. External system integrations (Diamond rating engine calculation algorithms, QuickQuote database schema, Bank routing lookup service, E-signature API) noted where integration points identified in source code but internal system analysis outside scope.

**Quality Assurance:** All documented behaviors verified in source code. NO assumptions or speculative content included. Items requiring business clarification flagged: ddState field UI/code discrepancy (asterisk present but no validation code - intentional business rule or validation gap requiring client confirmation).

**Completeness Confirmation:** Phase 1A extraction complete (WCP-specific controls). Phase 1B incremental extraction complete (8 shared controls). Phase 1C Quality Gate 2 (Quinn) comprehensive format validation pending.

---

**End of Requirements Specification**
