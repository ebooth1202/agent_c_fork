## 2.3 VEHICLE COVERAGES

Vehicle-level coverage options are configured individually for each vehicle in the CAP policy. These coverages include both liability-based coverages that inherit policy-level limits and physical damage coverages with vehicle-specific deductible selections.

### 2.31 Liability UM/UIM Coverage

#### 2.311 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** **"Liability UM/UIM"**
- **Position:** Vehicle Coverages section, Vehicle Entry page
- **Required Status:** Optional (user selection)
- **Tab Index:** 0

#### 2.312 User Selections/User Interactions

- When users access the Vehicle Coverages section for a vehicle, the **"Liability UM/UIM"** checkbox is available for selection to apply liability, uninsured motorist, and underinsured motorist coverages to the vehicle.

- When users check the **"Liability UM/UIM"** checkbox, the vehicle is covered under the liability, UM, and UIM limits established at the policy level on the Policy Level Coverages page. The vehicle inherits these policy-level limit selections without requiring additional limit entry at the vehicle level.

- Users can uncheck the **"Liability UM/UIM"** checkbox to remove these coverages from the vehicle, with the selection saved during the vehicle save operation.

#### 2.313 Source Code Details

**Primary Location:** ctl_CAP_Vehicle.ascx Lines 374-377 (checkbox definition)

**Secondary Location:** NA

**External Dependencies:** NA

---

### 2.32 Medical Payments Coverage

#### 2.321 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** **"Medical Payments"**
- **Position:** Vehicle Coverages section, Vehicle Entry page
- **Required Status:** Optional (user selection)
- **Tab Index:** 0

#### 2.322 User Selections/User Interactions

- When users access the Vehicle Coverages section for a vehicle, the **"Medical Payments"** checkbox is available for selection to apply medical payments coverage to the vehicle.

- When users check the **"Medical Payments"** checkbox, the vehicle is covered under the medical payments limit established at the policy level on the Policy Level Coverages page. The vehicle inherits the policy-level medical payments limit selection without requiring additional limit entry at the vehicle level.

- Users can uncheck the **"Medical Payments"** checkbox to remove this coverage from the vehicle, with the selection saved during the vehicle save operation.

#### 2.323 Source Code Details

**Primary Location:** ctl_CAP_Vehicle.ascx Lines 384-387 (checkbox definition)

**Secondary Location:** NA

**External Dependencies:** NA

---

### 2.33 Comprehensive Coverage

#### 2.331 Field Specifications

**Coverage Checkbox:**
- **Field Type:** Checkbox
- **Business Label:** **"Comprehensive"**
- **Position:** Vehicle Coverages section, Vehicle Entry page
- **Required Status:** Optional (user selection)
- **Progressive Fields:** Deductible dropdown and Custom Paint Job/Wrap checkbox (revealed when checked)

**Deductible Dropdown:**
- **Field Type:** Dropdown list
- **Business Label:** **"Deductible"**
- **Position:** Revealed below Comprehensive checkbox when coverage selected
- **Required Status:** Required when Comprehensive coverage selected
- **Width:** 20%
- **Options:** See Complete Option Set below

**Custom Paint Job/Wrap Checkbox:**
- **Field Type:** Checkbox
- **Business Label:** **"Does this vehicle include a wrap or custom paint job?"**
- **Position:** Revealed below Comprehensive deductible when conditions met
- **Required Status:** Optional (user declaration)
- **Visibility:** Conditionally displayed based on Comprehensive coverage selection

#### 2.332 Complete Option Set

**Deductible Options (4 total user-accessible options):**
- **"$100"** (Value: 100)
- **"$250"** (Value: 250)
- **"$500"** (Value: 500)
- **"$1,000"** (Value: 1000)

**Selection Impact Analysis:**
- **Default Selection:** No default - user must select deductible when Comprehensive coverage is chosen
- **Field Validation:** Deductible selection required for saving when Comprehensive checkbox is checked
- **Data Storage:** Selected deductible value stored with vehicle coverage data
- **Business Rules Triggered:** Lower deductible amounts result in higher premium calculations; Custom Paint Job/Wrap checkbox visibility may be affected by deductible selection and vehicle characteristics

#### 2.333 User Selections/User Interactions

- When users access the Vehicle Coverages section for a vehicle, the **"Comprehensive"** checkbox is available for selection to add comprehensive physical damage coverage to the vehicle.

- When users check the **"Comprehensive"** checkbox, the system reveals the **"Deductible"** dropdown field below the checkbox, allowing users to select their preferred deductible amount from four available options ranging from $100 to $1,000.

- After selecting a deductible amount, the **"Deductible"** dropdown row may also reveal a **"Does this vehicle include a wrap or custom paint job?"** checkbox, which allows users to declare whether the vehicle has custom paint work or wrapping that may require special coverage consideration during claim processing.

- Users can check the **"Does this vehicle include a wrap or custom paint job?"** checkbox if applicable, which captures this vehicle characteristic for underwriting and rating purposes without requiring additional data entry.

- If users uncheck the **"Comprehensive"** checkbox after making selections, the system hides the deductible dropdown and custom paint job/wrap checkbox, clearing any previously selected values from the vehicle coverage configuration.

- During vehicle save operations, the system validates that a deductible has been selected if Comprehensive coverage is checked, and stores the comprehensive coverage selection, deductible amount, and custom paint job/wrap declaration for use in rating and policy generation processes.

#### 2.334 Source Code Details

**Primary Location:** ctl_CAP_Vehicle.ascx Lines 415-418 (Comprehensive checkbox definition), Lines 424 (deductible dropdown definition), Lines 430-433 (custom paint job/wrap checkbox definition)

**Secondary Location:** NA

**External Dependencies:** NA

---

### 2.34 Collision Coverage

#### 2.341 Field Specifications

**Coverage Checkbox:**
- **Field Type:** Checkbox
- **Business Label:** **"Collision"**
- **Position:** Vehicle Coverages section, Vehicle Entry page
- **Required Status:** Optional (user selection)
- **Progressive Fields:** Deductible dropdown and Custom Paint Job/Wrap checkbox (revealed when checked)

**Deductible Dropdown:**
- **Field Type:** Dropdown list
- **Business Label:** **"Deductible"**
- **Position:** Revealed below Collision checkbox when coverage selected
- **Required Status:** Required when Collision coverage selected
- **Width:** 20%
- **Options:** See Complete Option Set below

**Custom Paint Job/Wrap Checkbox:**
- **Field Type:** Checkbox
- **Business Label:** **"Does this vehicle include a wrap or custom paint job?"**
- **Position:** Revealed below Collision deductible when conditions met
- **Required Status:** Optional (user declaration)
- **Visibility:** Conditionally displayed based on Collision coverage selection

#### 2.342 Complete Option Set

**Deductible Options (4 total user-accessible options):**
- **"$100"** (Value: 100)
- **"$250"** (Value: 250)
- **"$500"** (Value: 500)
- **"$1,000"** (Value: 1000)

**Selection Impact Analysis:**
- **Default Selection:** No default - user must select deductible when Collision coverage is chosen
- **Field Validation:** Deductible selection required for saving when Collision checkbox is checked
- **Data Storage:** Selected deductible value stored with vehicle coverage data
- **Business Rules Triggered:** Lower deductible amounts result in higher premium calculations; Custom Paint Job/Wrap checkbox visibility may be affected by deductible selection and vehicle characteristics

#### 2.343 User Selections/User Interactions

- When users access the Vehicle Coverages section for a vehicle, the **"Collision"** checkbox is available for selection to add collision physical damage coverage to the vehicle.

- When users check the **"Collision"** checkbox, the system reveals the **"Deductible"** dropdown field below the checkbox, allowing users to select their preferred deductible amount from four available options ranging from $100 to $1,000.

- After selecting a deductible amount, the **"Deductible"** dropdown row may also reveal a **"Does this vehicle include a wrap or custom paint job?"** checkbox, which allows users to declare whether the vehicle has custom paint work or wrapping that may require special coverage consideration during claim processing.

- Users can check the **"Does this vehicle include a wrap or custom paint job?"** checkbox if applicable, which captures this vehicle characteristic for underwriting and rating purposes without requiring additional data entry.

- If users uncheck the **"Collision"** checkbox after making selections, the system hides the deductible dropdown and custom paint job/wrap checkbox, clearing any previously selected values from the vehicle coverage configuration.

- During vehicle save operations, the system validates that a deductible has been selected if Collision coverage is checked, and stores the collision coverage selection, deductible amount, and custom paint job/wrap declaration for use in rating and policy generation processes.

#### 2.344 Source Code Details

**Primary Location:** ctl_CAP_Vehicle.ascx Lines 435-438 (Collision checkbox definition), Lines 444 (deductible dropdown definition), Lines 450-453 (custom paint job/wrap checkbox definition)

**Secondary Location:** NA

**External Dependencies:** NA

---

### 2.35 UMPD Coverage

#### 2.351 Field Specifications

**Coverage Checkbox:**
- **Field Type:** Checkbox
- **Business Label:** **"UMPD"**
- **Position:** Vehicle Coverages section, Vehicle Entry page
- **Required Status:** Optional (user selection)
- **Row Visibility:** Initially hidden (display:none)
- **Progressive Field:** Coverage Limit text field (revealed when checked)

**Coverage Limit Field:**
- **Field Type:** Text input (read-only)
- **Business Label:** **"Coverage Limit"**
- **Position:** Revealed below UMPD checkbox when coverage selected
- **Required Status:** N/A (display only)
- **Width:** 40%
- **Read-Only Status:** Yes
- **Background Color:** Light Gray
- **Default Value:** **"15,000"**
- **Tab Index:** 0
- **Row Visibility:** Initially hidden (display:none), revealed when UMPD checkbox checked

#### 2.352 User Selections/User Interactions

- When users access the Vehicle Coverages section for a vehicle, the **"UMPD"** (Uninsured Motorist Property Damage) checkbox may be available for selection depending on state and policy configuration, as the checkbox row is initially hidden and displayed conditionally.

- When users check the **"UMPD"** checkbox, the system reveals the **"Coverage Limit"** text field below the checkbox, which displays a read-only limit value of **"15,000"** in a light gray background.

- The **"Coverage Limit"** field is display-only and cannot be edited by users, providing a fixed $15,000 UMPD coverage limit when this coverage is selected for the vehicle.

- Users cannot modify the UMPD limit amount through the user interface, as the limit is system-controlled and applies uniformly when UMPD coverage is selected for any vehicle.

- If users uncheck the **"UMPD"** checkbox after selection, the system hides the **"Coverage Limit"** field, removing UMPD coverage from the vehicle during the save operation.

#### 2.353 Source Code Details

**Primary Location:** ctl_CAP_Vehicle.ascx Lines 394-397 (UMPD checkbox definition), Lines 399-406 (coverage limit field definition)

**Secondary Location:** NA

**External Dependencies:** NA

---

### 2.36 Rental Reimbursement Coverage

#### 2.361 Field Specifications

**Coverage Checkbox:**
- **Field Type:** Checkbox
- **Business Label:** **"Rental Reimbursement (Included in Enhancement Endorsement)"**
- **Position:** Vehicle Coverages section, Vehicle Entry page
- **Required Status:** Optional (user selection)
- **Progressive Fields:** Number of Days text field and Daily Reimbursement text field (revealed when checked)

**Number of Days Field:**
- **Field Type:** Text input
- **Business Label:** **"Number of Days"**
- **Position:** Revealed in row below Rental Reimbursement checkbox when coverage selected
- **Required Status:** Required when Rental Reimbursement coverage selected
- **Width:** 10%

**Daily Reimbursement Field:**
- **Field Type:** Text input
- **Business Label:** **"Daily Reimbursement"**
- **Position:** Revealed in same row as Number of Days when coverage selected
- **Required Status:** Required when Rental Reimbursement coverage selected
- **Width:** 10%

#### 2.362 User Selections/User Interactions

- When users access the Vehicle Coverages section for a vehicle, the **"Rental Reimbursement (Included in Enhancement Endorsement)"** checkbox is available for selection to add rental reimbursement coverage to the vehicle, which provides rental car cost coverage when the insured vehicle is out of service due to a covered loss.

- When users check the **"Rental Reimbursement"** checkbox, the system reveals a data entry row containing two text fields: **"Number of Days"** and **"Daily Reimbursement"**, which allow users to specify the coverage parameters for rental reimbursement.

- Users enter the maximum number of days for rental coverage in the **"Number of Days"** field and the maximum daily reimbursement amount in the **"Daily Reimbursement"** field, with both values required for complete rental reimbursement coverage configuration.

- The rental reimbursement coverage selection and parameters are associated with the Enhancement Endorsement, as indicated in the checkbox label, which means this coverage option integrates with the broader Enhancement Endorsement coverage package for the policy.

- If users uncheck the **"Rental Reimbursement"** checkbox after making selections, the system hides the **"Number of Days"** and **"Daily Reimbursement"** fields, clearing any previously entered values from the vehicle coverage configuration.

- During vehicle save operations, the system validates that both the number of days and daily reimbursement amount have been entered if Rental Reimbursement coverage is checked, and stores these values for use in rating and policy generation processes.

#### 2.363 Source Code Details

**Primary Location:** ctl_CAP_Vehicle.ascx Lines 455-458 (Rental Reimbursement checkbox definition), Lines 465 (Number of Days field definition), Lines 470 (Daily Reimbursement field definition)

**Secondary Location:** NA

**External Dependencies:** NA

---

### 2.37 Towing and Labor Coverage

#### 2.371 Field Specifications

- **Field Type:** Checkbox
- **Business Label:** **"Towing and Labor (Included in Enhancement Endorsement)"**
- **Position:** Vehicle Coverages section, Vehicle Entry page
- **Required Status:** Optional (user selection)
- **Progressive Fields:** None (simple checkbox selection)

#### 2.372 User Selections/User Interactions

- When users access the Vehicle Coverages section for a vehicle, the **"Towing and Labor (Included in Enhancement Endorsement)"** checkbox is available for selection to add towing and labor coverage to the vehicle, which provides coverage for towing costs and labor charges when the vehicle requires roadside assistance or towing services.

- When users check the **"Towing and Labor"** checkbox, the coverage is applied to the vehicle without requiring additional data entry or configuration, as this is a simple coverage election without parameter selections.

- The towing and labor coverage selection is associated with the Enhancement Endorsement, as indicated in the checkbox label, which means this coverage option integrates with the broader Enhancement Endorsement coverage package for the policy.

- Users can uncheck the **"Towing and Labor"** checkbox to remove this coverage from the vehicle, with the selection saved during the vehicle save operation.

#### 2.373 Source Code Details

**Primary Location:** ctl_CAP_Vehicle.ascx Lines 477-480 (Towing and Labor checkbox definition)

**Secondary Location:** NA

**External Dependencies:** NA
