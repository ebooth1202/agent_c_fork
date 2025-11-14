# WCP UI/ASCX Extraction Findings

**Extraction Date:** 2024
**LOB:** WCP (Workers Compensation)
**Specialist:** Utah (UI/ASCX Specialist)
**Files Analyzed:** 2
**Fields Documented:** 12 fields (3 general information, 9 endorsement-related)

---

## File: ctl_WCP_Coverages.ascx

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx

**Purpose:** Policy Level Coverages page for WCP - handles general information fields, endorsement selections, and classification management

---

### SECTION: General Information Fields

---

### Field: ddlEmployersLiability

**Field Type:** Dropdown

**Label:** **"*Employer's Liability"** (asterisk indicates required)

**Position:** General Information section, Policy Level Coverages page

**Required Status:** Required

**Default Value:** **"500/500/500"** (Value: 313)

**Informational Text:** **"We require minimum limits of 500/500/500 when quoting an umbrella."** (displayed below field)

**Options:** DATASOURCE: DiamondStaticData.xml via QQHelper.LoadStaticDataOptionsDropDown method

**Verifiable Option Values from Code:**
- **"100/500/100"** (Value: 311) - referenced in code-behind line 177
- **"500/500/500"** (Value: 313) - referenced in code-behind line 178, set as default

**Note:** Complete option set requires examining DiamondStaticData.xml or database query results. Static data loaded via `QQHelper.LoadStaticDataOptionsDropDown(ddlEmployersLiability, QuickQuoteClassName.QuickQuoteObject, QuickQuotePropertyName.EmployersLiabilityId, , Quote.LobType)`

**Client-Side Behavior:** onchange event triggers JavaScript function `Wcp.EmployersLiabilityLimitsChanged()`

**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (Lines 27-32)

**ASCX Markup:**
```
<td style="width:40%;text-align:left;">
    *Employer's Liability
</td>
<td style="width:50%;text-align:left;">
    <asp:DropDownList ID="ddlEmployersLiability" runat="server"></asp:DropDownList>
</td>
```

**Code-Behind Reference:** ctl_WCP_Coverages.ascx.vb Lines 230-242 (LoadStaticData method), Lines 109 (onchange script), Lines 175-180 (ResetEmpLiabilityCheck method)

---

### Field: txtExpMod

**Field Type:** Textbox

**Label:** **"*Experience Modification"** (asterisk indicates required)

**Position:** General Information section, Policy Level Coverages page

**Required Status:** Required

**Default Value:** "1" (if not previously set or if value is "0")

**AutoPostBack:** true

**Conditional Logic:** When value = 1 → bdpExpModEffDate field becomes disabled and label loses required asterisk. When value > 1 → bdpExpModEffDate field becomes enabled and required.

**Validation:** Must be numeric and > 0

**Client-Side Behavior:** onkeyup event triggers JavaScript function `Wcp.ExperienceModificationValueChanged()`

**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (Lines 42-44)

**ASCX Markup:**
```
<td>
    *Experience Modification
</td>
<td>
    <asp:TextBox ID="txtExpMod" runat="server" AutoPostBack="true"></asp:TextBox>                    
</td>
```

**Code-Behind Reference:** ctl_WCP_Coverages.ascx.vb Lines 290-298, 438-449 (Populate method - sets default value), Lines 122 (onkeyup script), Lines 913-923 (txtExpMod_TextChanged event), Lines 559-569 (validation)

---

### Field: bdpExpModEffDate

**Field Type:** Date Picker (BasicDatePicker control)

**Label:** **"*Experience Mod.Eff. Date"** (when ExpMod > 1) OR **"Experience Mod.Eff. Date"** (no asterisk when ExpMod = 1)

**Position:** General Information section, Policy Level Coverages page

**Required Status:** Required only when txtExpMod > 1. Not required (and disabled) when txtExpMod = 1.

**Date Format:** MM/dd/yyyy

**Default Value:** Current date (DateTime.Today) if not previously set

**Calendar Behavior:** ShowCalendarOnTextBoxFocus="true"

**Conditional Enablement:** 
- Enabled and required when Experience Modification > 1
- Disabled when Experience Modification = 1 (value stored as empty string)

**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (Lines 46-52)

**ASCX Markup:**
```
<td>
    <asp:Label ID="lblExpModEffDt" runat="server" Text="*Experience Mod.Eff. Date"></asp:Label>
</td>
<td>
    <BDP:BasicDatePicker ID="bdpExpModEffDate" runat="server" DateFormat="MM/dd/yyyy" ShowCalendarOnTextBoxFocus="true"></BDP:BasicDatePicker>
</td>
```

**Code-Behind Reference:** ctl_WCP_Coverages.ascx.vb Lines 295-298, 449-464 (Populate method - enablement logic), Lines 913-923 (txtExpMod_TextChanged - dynamic label update), Lines 566-571 (validation)

---

### SECTION: Endorsement Checkboxes

**Note:** Multiple endorsements have state-specific visibility controlled by code-behind logic based on Quote.QuickQuoteState and effective date. Initial display:none rows become visible when state conditions are met.

---

### Field: chkInclusionOfSoleProp

**Field Type:** Checkbox

**Label:** **"Inclusion of Sole Proprietors, Partners, and LLC Members (WC 00 03 10)(IN/IL)"** OR **"Inclusion of Sole Proprietors, Partners, and LLC Members (WC 00 03 10)(IN/IL/KY)"** (when Kentucky WCP enabled)

**Position:** Endorsements section, Policy Level Coverages page

**Required Status:** Optional (user choice)

**State Availability:** IN/IL (or IN/IL/KY when effective date >= Kentucky WCP effective date)

**Label Update Logic:** Label text updated in code-behind Populate method based on Quote.QuickQuoteState and effective date (Lines 253-280)

**Progressive Disclosure:** None

**Client-Side Behavior:** onchange event triggers JavaScript function `Wcp.CoverageCheckboxChanged('INCLSOLE', ...)`

**Application Page Requirements:** YES - When selected, Application page displays Named Individual section requiring:
- **Name** (Required) - textbox
- **Type** (Required) - dropdown with options loaded from static data (PositionTitleTypeId), default value "7" (Sole Proprietor)
- **Informational Guidance:** **"Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter."**

**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (Lines 86-92)

**ASCX Markup:**
```
<tr>
    <td style="width:5%;">&nbsp;</td>
    <td style="width:5%;">
        <asp:CheckBox ID="chkInclusionOfSoleProp" runat="server" Text="&nbsp;" />
    </td>
    <td style="width:90%;">
        <asp:Label ID="lblInclusionOfSoleProp" runat="server" Text="Inclusion of Sole Proprietors, Partners, and LLC Members (WC 00 03 10)(IN/IL)"></asp:Label>
    </td>
</tr>
```

**Code-Behind Reference:** ctl_WCP_Coverages.ascx.vb Lines 106 (onchange script), Lines 253-280 (Populate - label update), Lines 467-472 (Populate - checkbox state), Lines 751-754 (Save method)

**Application Control Reference:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx (Lines 22-42)

---

### Field: chkBlanketWaiverOfSubro

**Field Type:** Checkbox

**Label:** **"Blanket Waiver of Subrogation (WCP 1001)(IN/IL)"**

**Position:** Endorsements section, Policy Level Coverages page

**Required Status:** Optional (user choice)

**State Availability:** IN/IL

**Row ID:** trBlanketWaiverOfSubroRow

**Conditional Visibility:** Row hidden (display:none) when KY is governing state and IN/IL not on quote. Otherwise visible (display:'').

**Progressive Disclosure:** None

**Client-Side Behavior:** onchange event triggers JavaScript function `Wcp.CoverageCheckboxChanged('BLNKTW', ...)`

**Application Page Requirements:** None (no downstream Application page fields)

**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (Lines 93-99)

**ASCX Markup:**
```
<tr id="trBlanketWaiverOfSubroRow" runat="server">
    <td style="width:5%;">&nbsp;</td>
    <td style="width:5%;">
        <asp:CheckBox ID="chkBlanketWaiverOfSubro" runat="server" Text="&nbsp;" />
    </td>
    <td>
        <asp:Label ID="lblBlanketWaiverOfSubro" runat="server" Text="Blanket Waiver of Subrogation (WCP 1001)(IN/IL)"></asp:Label>
    </td>
</tr>
```

**Code-Behind Reference:** ctl_WCP_Coverages.ascx.vb Lines 107 (onchange script), Lines 264-268 (Populate - conditional visibility for KY gov state), Lines 473-479 (Populate - checkbox state), Lines 756-762 (Save method)

---

### Field: chkWaiverofSubro

**Field Type:** Checkbox with progressive disclosure

**Label:** **"Waiver of Subrogation (WC 00 03 13)(IN/IL)"**

**Position:** Endorsements section, Policy Level Coverages page

**Required Status:** Optional (user choice)

**State Availability:** IN/IL

**Row ID:** trWaiverOfSubroRow

**Conditional Visibility:** Row hidden (display:none) when KY is governing state and IN/IL not on quote. Otherwise visible (display:'').

**Progressive Disclosure:** YES - Checking this checkbox reveals row trNumberOfWaiversRow containing txtNumberOfWaivers field

**Client-Side Behavior:** onchange event triggers JavaScript function `Wcp.CoverageCheckboxChanged('WAIVERSUBRO', ...)` which controls visibility of trNumberOfWaiversRow

**Application Page Requirements:** YES - When selected, Application page displays Named Individual section requiring:
- **Name** (Required) - textbox
- Number of individual records must equal the value specified in txtNumberOfWaivers field

**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (Lines 100-106)

**ASCX Markup:**
```
<tr id="trWaiverOfSubroRow" runat="server">
    <td style="width:5%;">&nbsp;</td>
    <td style="width:5%;">
        <asp:CheckBox ID="chkWaiverofSubro" runat="server" Text="&nbsp;" />
    </td>
    <td>
        <asp:Label ID="lblWaiverOfSubro" runat="server" Text="Waiver of Subrogation (WC 00 03 13)(IN/IL)"></asp:Label>
    </td>
</tr>
```

**Code-Behind Reference:** ctl_WCP_Coverages.ascx.vb Lines 108 (onchange script with trNumberOfWaiversRow reference), Lines 264-268 (Populate - conditional visibility for KY gov state), Lines 480-489 (Populate - checkbox state), Lines 534-541 (CheckWaiverOfSubro method), Lines 764-777 (Save method), Lines 573-582 (validation)

**Application Control Reference:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx

---

### Field: txtNumberOfWaivers

**Field Type:** Textbox (numeric input, progressive disclosure field)

**Label:** **"*Number of Waivers"** (asterisk indicates required when visible)

**Position:** Endorsements section, Policy Level Coverages page (within trNumberOfWaiversRow)

**Required Status:** Required when visible (when chkWaiverofSubro is checked)

**Row ID:** trNumberOfWaiversRow

**Progressive Disclosure:** This field is revealed when chkWaiverofSubro checkbox is checked. Row starts with display:none in ASCX, made visible by JavaScript.

**Client-Side Validation:** onkeypress='return event.charCode >= 48 && event.charCode <= 57' (numeric only)

**Server-Side Validation:** Must be numeric and > 0 (error message: **"Invalid Number of Waivers"** or **"Missing Number of Waivers"**)

**Business Rule:** Value determines the number of Named Individual records required on Application page

**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (Lines 107-116)

**ASCX Markup:**
```
<tr id="trNumberOfWaiversRow" runat="server">
    <td colspan="3">
        <table>
            <tr>
                <td style="width:55%;text-align:right;">*Number of Waivers</td>
                <td>
                    <asp:TextBox ID="txtNumberOfWaivers" runat="server" onkeypress='return event.charCode >= 48 && event.charCode <= 57'></asp:TextBox>
                </td>
            </tr>
        </table>
    </td>
</tr>
```

**Code-Behind Reference:** ctl_WCP_Coverages.ascx.vb Lines 108 (onchange script reference in chkWaiverofSubro), Lines 534-541 (CheckWaiverOfSubro method - display logic), Lines 485-488 (Populate - text value), Lines 764-777 (Save method), Lines 573-582 (validation)

---

### Field: chkExclusionOfAmishWorkers

**Field Type:** Checkbox (state-specific, conditionally visible)

**Label:** **"Exclusion of Amish Workers (WC 00 03 08)(IN)"**

**Position:** Endorsements section, Policy Level Coverages page

**Required Status:** Optional (user choice)

**State Availability:** IN only

**Row ID:** trExclusionOfAmishWorkers_row

**Initial Display:** display:none (conditionally visible - row shown only when Indiana is on the quote)

**Conditional Visibility Logic:** Row set to display:'' when SubQuotesContainsState("IN") = True, otherwise display:none

**Progressive Disclosure:** None

**Client-Side Behavior:** onchange event triggers JavaScript function `Wcp.CoverageCheckboxChanged('AMISH', ...)`

**Application Page Requirements:** YES - When selected, Application page displays Named Individual section requiring:
- **Name** (Required) - textbox

**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (Lines 117-123)

**ASCX Markup:**
```
<tr id="trExclusionOfAmishWorkers_row" runat="server" style="display:none;">
    <td style="width:5%;">&nbsp;</td>
    <td style="width:5%;">
        <asp:CheckBox ID="chkExclusionOfAmishWorkers" runat="server" Text="&nbsp;" />
    </td>
    <td>
        <asp:Label ID="lblExclusionOfAmishWorkers" runat="server" Text="Exclusion of Amish Workers (WC 00 03 08)(IN)"></asp:Label>
    </td>
</tr>
```

**Code-Behind Reference:** ctl_WCP_Coverages.ascx.vb Lines 110 (onchange script), Lines 371-382 (Populate - conditional visibility and checkbox state), Lines 806-813 (Save method)

**Application Control Reference:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx

---

### Field: chkExclusionOfExecutiveOfficer

**Field Type:** Checkbox (state-specific, conditionally visible)

**Label:** **"Exclusion of Executive Officer (WC 00 03 08)(IN)"** OR **"Exclusion of Executive Officer (WC 00 03 08)(IN/KY)"** (when Kentucky WCP enabled)

**Position:** Endorsements section, Policy Level Coverages page

**Required Status:** Optional (user choice)

**State Availability:** IN (or IN/KY when effective date >= Kentucky WCP effective date)

**Row ID:** trExclusionOfExecutiveOfficer_row

**Initial Display:** display:none (conditionally visible - row shown only when Indiana or Kentucky is on the quote)

**Conditional Visibility Logic:** Row set to display:'' when SubQuotesContainsState("IN") OR SubQuotesContainsState("KY") = True, otherwise display:none

**Label Update Logic:** Label text updated in code-behind Populate method based on effective date (Lines 253-280)

**Progressive Disclosure:** Informational guidance row (trInfo1) appears when this checkbox is checked AND Indiana is on the quote

**Client-Side Behavior:** onchange event triggers JavaScript function `Wcp.CoverageCheckboxChanged('EXCLEXEC', ...)` - with conditional trInfo1 row reference when Indiana is on quote

**Application Page Requirements:** YES - When selected, Application page displays Named Individual section requiring:
- **Name** (Required) - textbox

**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (Lines 124-130)

**ASCX Markup:**
```
<tr id="trExclusionOfExecutiveOfficer_row" runat="server" style="display:none;">
    <td style="width:5%;">&nbsp;</td>
    <td style="width:5%;">
        <asp:CheckBox ID="chkExclusionOfExecutiveOfficer" runat="server" Text="&nbsp;" />
    </td>
    <td>
        <asp:Label ID="lblExclusionOfExecutiveOfficer" runat="server" Text="Exclusion of Executive Officer (WC 00 03 08)(IN)"></asp:Label>
    </td>
</tr>
```

**Code-Behind Reference:** ctl_WCP_Coverages.ascx.vb Lines 113-120 (onchange script with conditional trInfo1 reference), Lines 253-280 (Populate - label update), Lines 366-370 (Populate - conditional visibility and checkbox state), Lines 783-804 (Save method)

**Application Control Reference:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx

---

### Field: trInfo1 (Informational Guidance Row)

**Field Type:** Informational text row (not an input field)

**Display Trigger:** Visible when chkExclusionOfExecutiveOfficer is checked AND Indiana is on the quote

**Row ID:** trInfo1

**Initial Display:** display:none (conditionally visible)

**Conditional Visibility Logic:** 
- Displayed when: chkExclusionOfExecutiveOfficer.Checked = True AND SubQuotesContainsState("IN") = True
- Hidden otherwise

**Informational Text:** **"The State of Indiana requires that you complete and submit form 36097 (Notice For Workers Compensation And Occupational Diseases Coverage) when excluding officers from workers compensation coverage. For your convenience this form can be found [here]. Please mail the form to the WC board as instructed, also submit a copy to your underwriter."** (contains hyperlink to form)

**Link Target:** ConfigurationManager.AppSettings("WCP_Help_WorkCompINStateForm")

**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (Lines 131-137)

**ASCX Markup:**
```
<tr id="trInfo1" runat="server" >
    <td style="width:5%;">&nbsp;</td>
    <td colspan="2" class="informationalText">
        The State of Indiana requires that you complete and submit form 36097 (Notice For Workers Compensation And Occupational Diseases Coverage) when excluding officers from workers compensation coverage.  For your convenience this form can be found <a target="_blank" href="<%=System.Configuration.ConfigurationManager.AppSettings("WCP_Help_WorkCompINStateForm")%>"> here.</a>  Please mail the form to the WC board as instructed, also submit a copy to your underwriter.
    </td>
</tr>
```

**Code-Behind Reference:** ctl_WCP_Coverages.ascx.vb Lines 113-120 (onchange script reference in chkExclusionOfExecutiveOfficer), Lines 395-407 (Populate - conditional visibility logic)

---

### Field: chkExclusionOfSoleProprietorsEtc_IL

**Field Type:** Checkbox (state-specific, conditionally visible)

**Label:** **"Exclusion of Sole Proprietors, Partners, Officers, LLC Members & others (WC 12 03 07)(IL)"**

**Position:** Endorsements section, Policy Level Coverages page

**Required Status:** Optional (user choice)

**State Availability:** IL only (requires multistate-capable effective date)

**Row ID:** trExclusionOfSoleProprietorsEtc_IL_row

**Initial Display:** display:none (conditionally visible - row shown only when Illinois is on the quote AND multistate-capable effective date)

**Conditional Visibility Logic:** Row set to display:'' when IsMultistateCapableEffectiveDate(Quote.EffectiveDate) AND SubQuotesContainsState("IL") = True, otherwise display:none

**Progressive Disclosure:** None

**Client-Side Behavior:** onchange event triggers JavaScript function `Wcp.CoverageCheckboxChanged('EXCLSOLE_IL', ...)`

**Application Page Requirements:** YES - When selected, Application page displays Named Individual section requiring:
- **Name** (Required) - textbox

**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (Lines 138-144)

**ASCX Markup:**
```
<tr id="trExclusionOfSoleProprietorsEtc_IL_row" runat="server" style="display:none;">
    <td style="width:5%;">&nbsp;</td>
    <td style="width:5%;">
        <asp:CheckBox ID="chkExclusionOfSoleProprietorsEtc_IL" runat="server" Text="&nbsp;" />
    </td>
    <td>
        <asp:Label ID="lblExclusionOfSoleProprietorsEtc_IL" runat="server" Text="Exclusion of Sole Proprietors, Partners, Officers, LLC Members & others (WC 12 03 07)(IL)"></asp:Label>
    </td>
</tr>
```

**Code-Behind Reference:** ctl_WCP_Coverages.ascx.vb Lines 111 (onchange script), Lines 384-394 (Populate - conditional visibility and checkbox state), Lines 815-822 (Save method)

**Application Control Reference:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx

---

### Field: chkRejectionOfCoverageEndorsement

**Field Type:** Checkbox (state-specific, conditionally visible)

**Label:** **"Rejection of Coverage Endorsement (WC 16 03 01)(KY)"**

**Position:** Endorsements section, Policy Level Coverages page

**Required Status:** Optional (user choice)

**State Availability:** KY only (requires effective date >= Kentucky WCP effective date)

**Row ID:** trRejectionOfCoverageEndorsementRow

**Initial Display:** display:none (conditionally visible - row shown only when Kentucky is on the quote AND effective date >= Kentucky WCP effective date)

**Conditional Visibility Logic:** 
- Row set to display:'' when (CDate(Quote.EffectiveDate).Date >= CDate(KentuckyWCPEffectiveDate).Date AND SubQuotesContainsState("KY")) OR Quote.QuickQuoteState = QuickQuoteState.Kentucky
- Otherwise display:none

**Progressive Disclosure:** None (no additional fields revealed)

**Client-Side Behavior:** No explicit onchange script documented in code-behind (may use default checkbox behavior)

**Application Page Requirements:** YES - When selected, Application page displays Named Individual section requiring:
- **Name** (Required) - textbox

**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Quote/WCP/ctl_WCP_Coverages.ascx (Lines 145-151)

**ASCX Markup:**
```
<tr id="trRejectionOfCoverageEndorsementRow" runat="server" style="display:none;">
    <td style="width:5%;">&nbsp;</td>
    <td style="width:5%;">
        <asp:CheckBox ID="chkRejectionOfCoverageEndorsement" runat="server" Text="&nbsp;" />
    </td>
    <td>
        <asp:Label ID="lblRejectionOfCoverageEndorsement" runat="server" Text="Rejection of Coverage Endorsement (WC 16 03 01)(KY)"></asp:Label>
    </td>
</tr>
```

**Code-Behind Reference:** ctl_WCP_Coverages.ascx.vb Lines 257-263, 275-280 (Populate - conditional visibility for KY gov state and subquote), Lines 409-421 (Populate - checkbox state), Lines 824-831 (Save method)

**Application Control Reference:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx

---

## File: ctl_WCP_NamedIndividual.ascx

**Path:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx

**Purpose:** Application page component for collecting individual-level data when policy-level endorsements are selected. Used by multiple endorsements with different field visibility configurations.

---

### Field: txtName

**Field Type:** Textbox

**Label:** **"*Name"** (asterisk indicates required)

**Position:** Application page, Named Individual section (varies by endorsement type)

**Required Status:** Required for all endorsement types using this control

**Used By Endorsements:**
- Inclusion of Sole Proprietors, Partners, and LLC Members
- Waiver of Subrogation
- Exclusion of Amish Workers
- Exclusion of Executive Officer
- Exclusion of Sole Proprietors etc IL
- Rejection of Coverage Endorsement

**Validation:** Cannot be blank (error message: **"Missing Name"**)

**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx (Lines 24-28)

**ASCX Markup:**
```
<tr>
    <td class="WCPNILabelColumn">
        *Name
    </td>
    <td class="WCPNIDataColumn">
        <asp:TextBox ID="txtName" runat="server"></asp:TextBox>
    </td>
</tr>
```

**Code-Behind Reference:** ctl_WCP_NamedIndividual.ascx.vb Lines 193-226 (Populate method), Lines 238-266 (Save method), Lines 284-286 (validation)

---

### Field: ddlType

**Field Type:** Dropdown (conditionally visible)

**Label:** **"*Type"** (asterisk indicates required)

**Position:** Application page, Named Individual section

**Required Status:** Required when visible (visible only for Inclusion of Sole Proprietors endorsement)

**Row ID:** trTypeRow

**Conditional Visibility:** 
- Visible (display:'') when NIType = InclusionOfSoleProprietersEtc
- Hidden (display:none) for all other endorsement types

**Options:** DATASOURCE: DiamondStaticData.xml via QQHelper.LoadStaticDataOptionsDropDown method

**Data Loading:** `QQHelper.LoadStaticDataOptionsDropDown(Me.ddlType, QuickQuoteClassName.QuickQuoteInclusionExclusionScheduledItem, QuickQuotePropertyName.PositionTitleTypeId, SortBy.TextDescending, Me.Quote.LobType)`

**Default Value:** "7" (Sole Proprietor)

**Used By Endorsements:** Inclusion of Sole Proprietors only

**Validation:** Cannot be blank when visible (error message: **"Missing Type"**)

**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx (Lines 29-35)

**ASCX Markup:**
```
<tr id="trTypeRow" runat="server">
    <td class="WCPNILabelColumn">
        *Type
    </td>
    <td class="WCPNIDataColumn">
        <asp:DropDownList ID="ddlType" runat="server"></asp:DropDownList>
    </td>
</tr>
```

**Code-Behind Reference:** ctl_WCP_NamedIndividual.ascx.vb Lines 130-148 (SetControlType method - conditional visibility), Lines 161-163 (LoadStaticData method), Lines 194 (Populate - default value), Lines 203-205 (Populate - selected value), Lines 242-245 (Save method), Lines 279-282 (validation)

---

### Field: trInfoRow (Informational Guidance)

**Field Type:** Informational text row (not an input field)

**Display Trigger:** Visible only when NIType = InclusionOfSoleProprietersEtc

**Row ID:** trInfoRow

**Conditional Visibility:**
- Visible (display:'') when NIType = InclusionOfSoleProprietersEtc
- Hidden (display:none) for all other endorsement types

**Informational Text:** **"Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter."**

**CSS Class:** informationalText

**Source:** //ifi/source-code/Primary Source Code/WebSystems_VelociRater/IFM.VR.Web/User Controls/VR Commercial/Application/WCP/ctl_WCP_NamedIndividual.ascx (Lines 36-40)

**ASCX Markup:**
```
<tr id="trInfoRow" runat="server">
    <td colspan="2" class="informationalText">
        Sole Proprietors, Partners & LLC Members who elect to be included must provide written proof of health insurance coverage via the Upload tool in VelociRater or sent to your Underwriter.
    </td>
</tr>
```

**Code-Behind Reference:** ctl_WCP_NamedIndividual.ascx.vb Lines 127-148 (SetControlType method - conditional visibility)

---

## Progressive Disclosure Patterns

### Pattern 1: Waiver of Subrogation → Number of Waivers

**Trigger:** chkWaiverofSubro checkbox checked

**Reveals:** trNumberOfWaiversRow (containing txtNumberOfWaivers field)

**Behavior:** 
- When checked: trNumberOfWaiversRow.Attributes.Add("style", "display:''")
- When unchecked: trNumberOfWaiversRow.Attributes.Add("style", "display:none")

**JavaScript Function:** Wcp.CoverageCheckboxChanged('WAIVERSUBRO', chkWaiverofSubro.ClientID, trNumberOfWaiversRow.ClientID, '', '', '','')

**Source:** ctl_WCP_Coverages.ascx.vb Lines 108 (onchange script), Lines 534-541 (CheckWaiverOfSubro method)

---

### Pattern 2: Experience Modification → Experience Mod Effective Date Enablement

**Trigger:** txtExpMod value change

**Conditional Logic:**
- When txtExpMod = 1:
  - bdpExpModEffDate.Enabled = False
  - lblExpModEffDt.Text = **"Experience Mod.Eff. Date"** (no asterisk)
  - Field not required for validation
  
- When txtExpMod > 1:
  - bdpExpModEffDate.Enabled = True
  - lblExpModEffDt.Text = **"*Experience Mod.Eff. Date"** (with asterisk)
  - Field becomes required for validation

**Behavior:** AutoPostBack on txtExpMod triggers server-side event (txtExpMod_TextChanged) which updates field enablement and label text

**JavaScript Function:** Wcp.ExperienceModificationValueChanged(txtExpMod.ClientID, bdpExpModEffDate.ClientID)

**Source:** ctl_WCP_Coverages.ascx Lines 43 (AutoPostBack="true"), ctl_WCP_Coverages.ascx.vb Lines 122 (onkeyup script), Lines 449-464 (Populate method), Lines 913-923 (txtExpMod_TextChanged event)

---

### Pattern 3: Exclusion of Executive Officer → Indiana Form Guidance

**Trigger:** chkExclusionOfExecutiveOfficer checkbox checked AND Indiana is on the quote

**Reveals:** trInfo1 row (informational text about Indiana form 36097)

**Conditional Logic:**
- Displayed when: chkExclusionOfExecutiveOfficer.Checked = True AND SubQuotesContainsState("IN") = True
- Hidden when: chkExclusionOfExecutiveOfficer.Checked = False OR Indiana is not on the quote

**Behavior:** JavaScript function controls visibility based on checkbox state and state availability

**JavaScript Function:** Wcp.CoverageCheckboxChanged('EXCLEXEC', chkExclusionOfExecutiveOfficer.ClientID, '', '', '', '', trInfo1.ClientID) - note trInfo1 passed as 7th parameter

**Source:** ctl_WCP_Coverages.ascx.vb Lines 113-120 (onchange script with conditional trInfo1 reference), Lines 395-407 (Populate - conditional visibility logic)

---

### Pattern 4: Inclusion of Sole Proprietors → Application Page Type Dropdown

**Trigger:** chkInclusionOfSoleProp checkbox selected

**Reveals:** On Application page, the Type dropdown (ddlType) and informational guidance (trInfoRow) appear in Named Individual section

**Conditional Visibility:** trTypeRow and trInfoRow set to display:'' when NIType = InclusionOfSoleProprietersEtc, hidden for all other endorsement types

**Behavior:** Application page control (ctl_WCP_NamedIndividual) uses NIType property to determine which fields to display

**Source:** ctl_WCP_NamedIndividual.ascx.vb Lines 127-148 (SetControlType method)

---

## State-Specific Visibility Logic

### Indiana (IN) Specific Endorsements:

**chkExclusionOfAmishWorkers:**
- Visible when: SubQuotesContainsState("IN") = True
- Hidden otherwise
- Source: ctl_WCP_Coverages.ascx.vb Lines 371-382

**chkExclusionOfExecutiveOfficer:**
- Visible when: SubQuotesContainsState("IN") OR SubQuotesContainsState("KY") = True
- Label updates to include KY when effective date >= Kentucky WCP effective date
- Source: ctl_WCP_Coverages.ascx.vb Lines 253-280, 366-370

**trInfo1 (Indiana form guidance):**
- Visible when: chkExclusionOfExecutiveOfficer.Checked = True AND SubQuotesContainsState("IN") = True
- Hidden otherwise
- Source: ctl_WCP_Coverages.ascx.vb Lines 395-407

---

### Illinois (IL) Specific Endorsements:

**chkExclusionOfSoleProprietorsEtc_IL:**
- Visible when: IsMultistateCapableEffectiveDate(Quote.EffectiveDate) = True AND SubQuotesContainsState("IL") = True
- Hidden otherwise
- Source: ctl_WCP_Coverages.ascx.vb Lines 384-394

---

### Kentucky (KY) Specific Endorsements:

**chkRejectionOfCoverageEndorsement:**
- Visible when: (CDate(Quote.EffectiveDate).Date >= CDate(KentuckyWCPEffectiveDate).Date AND SubQuotesContainsState("KY")) OR Quote.QuickQuoteState = QuickQuoteState.Kentucky
- Hidden otherwise
- Source: ctl_WCP_Coverages.ascx.vb Lines 257-263, 275-280, 409-421

**Label updates for multi-state Kentucky support:**
- lblInclusionOfSoleProp: Changes from (IN/IL) to (IN/IL/KY) when Kentucky enabled
- lblExclusionOfExecutiveOfficer: Changes from (IN) to (IN/KY) when Kentucky enabled
- Source: ctl_WCP_Coverages.ascx.vb Lines 253-280

---

### Indiana/Illinois Combined:

**chkBlanketWaiverOfSubro and chkWaiverofSubro:**
- When KY is governing state: rows hidden (display:none) if IN/IL not on quote, otherwise visible (display:'')
- Source: ctl_WCP_Coverages.ascx.vb Lines 264-268

---

## Naming Conventions Observed

### Control Prefixes:
- **ddl** = DropDownList (e.g., ddlEmployersLiability, ddlType)
- **txt** = TextBox (e.g., txtExpMod, txtNumberOfWaivers, txtName)
- **chk** = CheckBox (e.g., chkInclusionOfSoleProp, chkWaiverofSubro)
- **lbl** = Label (e.g., lblExpModEffDt, lblInclusionOfSoleProp)
- **bdp** = BasicDatePicker (e.g., bdpExpModEffDate)
- **tr** = Table Row (e.g., trNumberOfWaiversRow, trInfo1)
- **lnk** = LinkButton (e.g., lnkSaveGeneralInfo, lnkNew)
- **btn** = Button (e.g., btnSave, btnSaveAndRate)
- **div** = Div container (e.g., divGeneralInfo, divEndorsements)
- **hdn** = HiddenField (e.g., hdnAccordGenInfo, hdnNIType)

### Endorsement Field Patterns:
- Checkbox: chk[EndorsementName] (e.g., chkInclusionOfSoleProp)
- Label: lbl[EndorsementName] (e.g., lblInclusionOfSoleProp)
- Row: tr[EndorsementName]Row (e.g., trBlanketWaiverOfSubroRow)

### Section Patterns:
- div[SectionName] (e.g., divGeneralInfo, divEndorsements, divClassification)
- lnkSave[SectionName] (e.g., lnkSaveGeneralInfo, lnkSaveEndorsements)

---

## Validation Rules Summary

**Source:** ctl_WCP_Coverages.ascx.vb Lines 548-657 (ValidateControl method)

### General Information Fields:

**ddlEmployersLiability:**
- Required: Cannot be unselected (SelectedIndex < 0)
- Error message: **"Missing Employers Liability"**

**txtExpMod:**
- Required: Cannot be blank
- Must be numeric
- Must be > 0
- Error messages: **"Missing Experience Modification"** OR **"Invalid Experience Modification"**

**bdpExpModEffDate:**
- Conditionally required: Required only when txtExpMod > 1
- Error message: **"Missing Experience Mod. Eff. Date"**

### Endorsement Fields:

**txtNumberOfWaivers:**
- Conditionally required: Required when chkWaiverofSubro is checked
- Must be numeric
- Must be > 0
- Error messages: **"Missing Number of Waivers"** OR **"Invalid Number of Waivers"**

### Application Page Fields (ctl_WCP_NamedIndividual):

**txtName:**
- Required for all endorsement types
- Cannot be blank
- Error message: **"Missing Name"**

**ddlType:**
- Required when visible (Inclusion of Sole Proprietors only)
- Cannot be unselected (SelectedIndex < 0)
- Error message: **"Missing Type"**

---

## Notes for Code-Behind Specialist (Cody)

### Significant Code-Behind Logic to Analyze:

1. **State-specific visibility logic:** Lines 244-421 in Populate method - complex conditional logic for showing/hiding endorsements based on Quote.QuickQuoteState, SubQuotesContainsState(), effective date comparisons, and Kentucky WCP enablement date

2. **Dynamic label updates:** Lines 253-280 - lblInclusionOfSoleProp and lblExclusionOfExecutiveOfficer text changes based on state availability

3. **Progressive disclosure methods:** 
   - CheckWaiverOfSubro() (Lines 534-541) - controls trNumberOfWaiversRow visibility
   - txtExpMod_TextChanged (Lines 913-923) - enables/disables bdpExpModEffDate and updates label

4. **Save method complexity:** Lines 543-547 (Save method declaration) - multi-state data storage logic for endorsements, storing values on appropriate state quotes (governing state vs. specific state quotes)

5. **Classification management:** Lines 187-226 (AddNewClassification), Lines 693-722 (DeleteClassification) - handles multistate vs single-state classification logic

6. **Static data loading:** Lines 230-242 (LoadStaticData) - QQHelper methods for dropdown population from DiamondStaticData.xml

7. **Employer's Liability reset logic:** Lines 167-183 (ResetEmpLiabilityCheck) - special handling for umbrella minimum requirements

8. **JavaScript event binding:** Lines 97-124 (AddScriptWhenRendered) - extensive client-side event wiring for checkboxes and fields

---

## Notes for Validation Rules Specialist (Victor)

### Client-Side Validation Attributes:

**txtNumberOfWaivers:**
- onkeypress='return event.charCode >= 48 && event.charCode <= 57'
- Restricts input to numeric characters only (0-9)
- Source: ctl_WCP_Coverages.ascx Line 113

**txtExpMod:**
- onkeyup event triggers JavaScript validation function Wcp.ExperienceModificationValueChanged()
- Source: ctl_WCP_Coverages.ascx.vb Line 122

### Server-Side Validation (ASP.NET Validators):

**Note:** No RequiredFieldValidator or RegularExpressionValidator controls visible in ASCX markup. All validation appears to be custom code-behind validation in ValidateControl method.

### Custom Validation Logic:

**ValidateControl Method (Lines 548-657):**
- Me.ValidationHelper.GroupName sets validation group context
- Me.ValidationHelper.AddError(...) adds validation errors with accordion list references
- Validation includes dropdown selection, numeric range checks, required field checks, and conditional requirements

**Conditional Validation:**
- bdpExpModEffDate: Validated only when txtExpMod > 1
- txtNumberOfWaivers: Validated only when chkWaiverofSubro.Checked = True

### JavaScript Validation Functions:

**Wcp.CoverageCheckboxChanged():** Handles endorsement checkbox change events with progressive disclosure logic

**Wcp.ExperienceModificationValueChanged():** Handles txtExpMod field changes with real-time enablement updates

**Wcp.EmployersLiabilityLimitsChanged():** Handles ddlEmployersLiability change events

---

## Summary Statistics

**Total Fields Documented:** 12 primary input fields
- General Information: 3 fields (ddlEmployersLiability, txtExpMod, bdpExpModEffDate)
- Endorsements: 8 checkboxes + 1 progressive disclosure field (txtNumberOfWaivers)
- Application Page: 2 fields (txtName, ddlType)

**State-Specific Endorsements:** 6 endorsements with conditional visibility
- IN only: 1 (Exclusion of Amish Workers)
- IN/KY: 1 (Exclusion of Executive Officer)
- IL only: 1 (Exclusion of Sole Proprietors IL)
- KY only: 1 (Rejection of Coverage Endorsement)
- IN/IL: 4 (Inclusion of Sole Proprietors, Blanket Waiver, Waiver of Subrogation, conditionally visible based on KY gov state)

**Progressive Disclosure Patterns:** 4 patterns identified
- Waiver of Subrogation → Number of Waivers field
- Experience Modification → Experience Mod Eff Date enablement
- Exclusion of Executive Officer → Indiana form guidance
- Inclusion of Sole Proprietors → Application page Type dropdown

**Application Page Requirements:** 6 endorsements require Application page data entry

**Informational Guidance Elements:** 2
- Indiana form 36097 notice (trInfo1)
- Sole Proprietors health insurance requirement (trInfoRow)

**JavaScript Functions Referenced:** 3
- Wcp.CoverageCheckboxChanged()
- Wcp.ExperienceModificationValueChanged()
- Wcp.EmployersLiabilityLimitsChanged()

---

## End of UI/ASCX Extraction Findings
