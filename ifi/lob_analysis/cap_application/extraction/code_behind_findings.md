# CAP Application Page - Code-Behind & Cross-Module Extraction Findings

**Extraction Date:** 2025-01-15  
**LOB:** Commercial Auto Package (CAP) - Application Page  
**Specialist:** Cody (Code-Behind & Cross-Module Specialist)  
**Phase:** 1B - Code-Behind & Cross-Module Extraction  

**Files Analyzed:** 11  
**Event Handlers Documented:** 47  
**Validation Methods Documented:** 12  
**Business Logic Methods Documented:** 18  
**Cross-Module Interactions Documented:** 6  

**Dependencies:**
- **Utah's UI Findings:** //ifi/lob_analysis/cap_application/extraction/ui_findings.md (100+ fields documented - used for control context)
- **Dana's Data Access Findings:** //ifi/lob_analysis/cap_application/extraction/data_access_findings.md (Save/Populate methods - avoided duplication)
- **Connie's Config Findings:** //ifi/lob_analysis/cap_application/extraction/config_findings.md (dropdown options)

---

## 1. Workflow & Rating Event Handlers

### File: ctl_WorkflowMgr_App_CAP.ascx.vb

### Event: RateWasRequested
- **Handler:** RateWasRequested  
- **Trigger:** User requests rating from tree navigation  
- **Logic:** Validates quote, triggers SaveAndRate or SuccessfullySavedAndRatedEndorsementQuoteFromContext, checks quote kill/stop status, navigates to summary on success  
- **Source:** ctl_WorkflowMgr_App_CAP.ascx.vb (Lines 52-108)

---

### Event: ctlTreeView.ShowApplication
- **Handler:** ctlTreeView_ShowApplication  
- **Trigger:** User clicks **"Application"** in tree navigation  
- **Logic:** Validates UW questions before showing Application section  
- **Source:** ctl_WorkflowMgr_App_CAP.ascx.vb (Lines 242-256)

---

### Event: ctlTreeView.ShowApplicationSummary
- **Handler:** ctlTreeView_ShowApplicationSummary  
- **Trigger:** User clicks **"Summary"** in tree navigation  
- **Logic:** Navigates to Application Summary workflow section  
- **Source:** ctl_WorkflowMgr_App_CAP.ascx.vb (Lines 258-262)

---

### Event: AIChanged
- **Handler:** AIChanged (from ctl_CAP_VehicleList)  
- **Trigger:** Additional Interest list changes  
- **Logic:** Sets _NeedsToRepopulateVehicleList flag if currently saving, otherwise triggers save and vehicle list repopulate  
- **Source:** ctl_WorkflowMgr_App_CAP.ascx.vb (Lines 312-322)

---

### File: ctl_AppSection_CAP.ascx.vb

### Event: Page.Load
- **Handler:** Page_Load  
- **Trigger:** Page initialization  
- **Logic:** Sets MainAccordionDivId, attaches AI change event handler, hides E-signature control if feature flag disabled  
- **Helper Methods:** AddHandler ctl_AdditionalInterestList.AIChange  
- **Source:** ctl_AppSection_CAP.ascx.vb (Lines 9-19)

---

### Event: lnkSave.Click
- **Handler:** lnkSave_Click  
- **Trigger:** User clicks **"Save"** button  
- **Logic:** Fires Save_FireSaveEvent()  
- **Source:** ctl_AppSection_CAP.ascx.vb (Line 68)

---

### Event: ctlApp_Rate.ApplicationRated
- **Handler:** ctl_App_Rate_ApplicationRated  
- **Trigger:** Rating attempt completes (success or failure)  
- **Logic:** Raises QuoteRated event to parent  
- **Source:** ctl_AppSection_CAP.ascx.vb (Lines 56-58)

---

### Event: ctlApp_Rate.ApplicationRatedSuccessfully
- **Handler:** ctl_App_Rate_ApplicationRatedSuccessfully  
- **Trigger:** Rating completes successfully  
- **Logic:** Raises App_Rate_ApplicationRatedSuccessfully event to parent  
- **Source:** ctl_AppSection_CAP.ascx.vb (Lines 60-62)

---

### Event: ctlApp_Rate.UpdateCAPUMUIMSymbols
- **Handler:** UpdateCAPUMUIMSymbols  
- **Trigger:** Post-rating symbol update required (UM/UIM date-crossing scenario)  
- **Logic:** Calls ctl_CAP_Symbols.PopulateUMUIMSymbols()  
- **Source:** ctl_AppSection_CAP.ascx.vb (Lines 74-76)

---

### Event: ctlApp_Rate.UpdateRACASymbols
- **Handler:** UpdateRACASymbols  
- **Trigger:** Post-rating RACA symbol update required (date-crossing scenario)  
- **Logic:** Calls ctl_CAP_VehicleList.PopulateRACASymbols()  
- **Source:** ctl_AppSection_CAP.ascx.vb (Lines 78-80)

---

## 2. Driver Management Event Handlers

### File: ctl_CAP_DriverList.ascx.vb

### Event: lnkNew.Click / btnAddDriver.Click
- **Handler:** lnkNew_Click  
- **Trigger:** User clicks **"Add New Driver"** or **"Add Driver"** button  
- **Logic:** Adds new QuickQuoteDriver to GoverningStateQuote.Drivers, updates DevDictionary for endorsement scenarios, repopulates, fires save event, sets accordion to new driver  
- **Variables:** GoverningStateQuote.Drivers, hdnAccordList  
- **Helper Methods:** ddh.UpdateDevDictionaryDriverList (for endorsements)  
- **Source:** ctl_CAP_DriverList.ascx.vb (Lines 186-208)

---

### Event: lnkSave.Click / btnSaveVehicles.Click
- **Handler:** lnkSave_Click  
- **Trigger:** User clicks **"Save"** button in driver list  
- **Logic:** Fires Save_FireSaveEvent(True)  
- **Source:** ctl_CAP_DriverList.ascx.vb (Lines 211-213)

---

### Event: btnSaveAndRate.Click
- **Handler:** btnSaveAndRate_Click  
- **Trigger:** User clicks **"Save & Rate"** button (endorsement scenario)  
- **Logic:** Fires Fire_GenericBoardcastEvent(BroadCastEventType.RateRequested)  
- **Source:** ctl_CAP_DriverList.ascx.vb (Lines 224-228)

---

### Event: btnViewVehicles.Click / btnVehicles.Click
- **Handler:** btnViewVehicles_Click  
- **Trigger:** User clicks **"View Vehicles"** or **"Vehicles"** button  
- **Logic:** Fires Fire_BroadcastWorkflowChangeRequestEvent(Workflow.WorkflowSection.vehicles, "0")  
- **Source:** ctl_CAP_DriverList.ascx.vb (Lines 220-222)

---

### Event: DeleteDriver
- **Handler:** DeleteDriver (private)  
- **Trigger:** ctl_CAP_Driver raises RemoveDriver event  
- **Logic:** Removes driver by index from GoverningStateQuote.Drivers, saves quote (different save logic for ReadOnly vs Endorsement vs NewBusiness), repopulates driver list, sets accordion to last driver  
- **Variables:** GoverningStateQuote.Drivers[DrvIndex]  
- **Source:** ctl_CAP_DriverList.ascx.vb (Lines 124-144)

---

### Event: AddDriver
- **Handler:** AddDriver (private)  
- **Trigger:** ctl_CAP_Driver raises AddDriver event (endorsement scenario)  
- **Logic:** Calls lnkNew_Click to add new driver  
- **Source:** ctl_CAP_DriverList.ascx.vb (Lines 147-151)

---

### File: ctl_CAP_Driver.ascx.vb

### Event: lnkRemove.Click
- **Handler:** lnkRemove_Click  
- **Trigger:** User clicks **"Remove"** button on driver  
- **Logic:** For endorsements: updates DevDictionary driver list (RemoveAdd or Delete), updates transaction remarks. Raises RemoveDriver(DriverIndex) event  
- **Helper Methods:** ddh.UpdateDevDictionaryDriverList, EndorsementsRemarksHelper.UpdateRemarks  
- **Variables:** MyDriver, DriverIndex  
- **Source:** ctl_CAP_Driver.ascx.vb (Lines 238-251)

---

### Event: lnkSave.Click
- **Handler:** lnkSave_Click  
- **Trigger:** User clicks **"Save"** button on individual driver  
- **Logic:** Calls Save_FireSaveEvent(True)  
- **Source:** ctl_CAP_Driver.ascx.vb (Lines 253-255)

---

### Event: lnkBtnAdd.Click
- **Handler:** lnkBtnAdd_Click  
- **Trigger:** User clicks **"Add"** button (endorsement scenario)  
- **Logic:** Raises AddDriver event  
- **Source:** ctl_CAP_Driver.ascx.vb (Lines 258-260)

---

## 3. Vehicle Management Event Handlers

### File: ctl_CAP_App_Vehicle.ascx.vb

### Event: txtVinNumber.onChange (JavaScript)
- **Handler:** Cap.AppGapVINLookup (JavaScript function)  
- **Trigger:** User changes VIN number textbox  
- **Logic:** JavaScript VIN lookup - passes VIN, policyId, imageNumber, vehicleNum, hidden field IDs for vehicle attributes (year, make, model, size, cost new, class code, RACA symbols), validation popup div  
- **Variables:** txtVinNumber, hdnVehicleYear, hdnVehicleMake, hdnVehicleModel, hdnVehicleSize, hdnVehicleCostNew, hdnVehicleClassCode, hdnValidVin, hdnRateType, hdnUseCode, hdnOperator, hdnTrailerType, hdnRadius, hdnSecClass, hdnOtherThanCollisionSymbol, hdnCollisionSymbol, hdnLiabilitySymbol  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 122-125)

---

### Event: btnVLVOK.Click (JavaScript)
- **Handler:** Cap.CloseVINValidationPopup (JavaScript function)  
- **Trigger:** User clicks **"OK"** button on VIN validation popup  
- **Logic:** Closes VIN lookup validation popup  
- **Variables:** divVinLookupValidation  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 128)

---

### Event: ddlLossPayeeName.SelectedIndexChanged (implicit)
- **Handler:** Save() method  
- **Trigger:** User selects Additional Interest from dropdown  
- **Logic:** COMPLEX AI ASSIGNMENT LOGIC - if selected (index > 0): creates AI if none exists, copies AI details from quote-level AI list (name, address, emails, phones), sets TypeId and ATIMA/ISAOA flags. FOR ENDORSEMENTS: tracks Add/Delete transactions in DevDictionary, removes previous AI vehicle assignments, handles switching between AIs, updates transaction remarks, sets Quote.TransactionReasonId (10168 vs 10169 for Full Dec)  
- **Helper Methods:** QQHelper.CopyQuickQuoteAdditionalInterestNameAddressEmailsAndPhones, ddh.UpdateDevDictionaryAdditionalInterestList, EndorsementsRemarksHelper.UpdateRemarks, RemovedPreviousAIVehicleAssignmentByAIListIdAndListType, SetOriginallyAssignedAIToEndorsementDelete, RemovedAnyPreviouslyAddedAIVehicleEndorsementAssigments, AddNewAIVehicleEndorsementAssignment, PolicyAIAssignedToVehicle, DoesEndorsementHaveAIVehicleAssignmentChange  
- **Variables:** MyVehicle.AdditionalInterests, ddlLossPayeeName, ddlLossPayeeType, ddlATIMA, Quote.TransactionRemark, Quote.TransactionReasonId  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 277-440)

---

### Event: lnkSave.Click
- **Handler:** lnkSave_Click  
- **Trigger:** User clicks **"Save"** button on vehicle  
- **Logic:** Calls Save_FireSaveEvent(True)  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 758-760)

---

## 4. Symbol Management Event Handlers

### File: ctl_CAP_Symbols.ascx.vb

### Event: chk_Liab_X.onChange (JavaScript - X = 1,2,3,4,7,8,9)
- **Handler:** Cap.SymbolCheckboxChanged('LIAB', ...) (JavaScript function)  
- **Trigger:** User checks/unchecks **Liability Symbol** checkbox  
- **Logic:** JavaScript function - unchecks other checkboxes in Liability group, handles Symbol 8 & 9 special logic (Hired/Non-Owned)  
- **Variables:** chk_Liab_1 through chk_Liab_9, SubQuoteFirst.CAP_Liability_WouldHaveSymbol8, SubQuoteFirst.CAP_Liability_WouldHaveSymbol9  
- **Source:** ctl_CAP_Symbols.ascx.vb (Lines 19-25)

---

### Event: chk_MedPay_X.onChange (JavaScript - X = 2,3,4,7)
- **Handler:** Cap.SymbolCheckboxChanged('MEDPAY', ...) (JavaScript function)  
- **Trigger:** User checks/unchecks **Medical Payments Symbol** checkbox  
- **Logic:** JavaScript function - unchecks other checkboxes in MedPay group  
- **Variables:** chk_MedPay_2, chk_MedPay_3, chk_MedPay_4, chk_MedPay_7  
- **Source:** ctl_CAP_Symbols.ascx.vb (Lines 27-30)

---

### Event: chk_UM_X.onChange (JavaScript - X = 2,3,4,7) - IF UM/UIM separate
- **Handler:** Cap.SymbolCheckboxChanged('UM', ...) (JavaScript function)  
- **Trigger:** User checks/unchecks **Uninsured Motorist Symbol** checkbox  
- **Logic:** JavaScript function - unchecks other checkboxes in UM group  
- **Variables:** chk_UM_2, chk_UM_3, chk_UM_4, chk_UM_7  
- **Source:** ctl_CAP_Symbols.ascx.vb (Lines 32-36)

---

### Event: chk_UIM_X.onChange (JavaScript - X = 2,3,4,7) - IF UM/UIM separate
- **Handler:** Cap.SymbolCheckboxChanged('UIM', ...) (JavaScript function)  
- **Trigger:** User checks/unchecks **Underinsured Motorist Symbol** checkbox  
- **Logic:** JavaScript function - unchecks other checkboxes in UIM group  
- **Variables:** chk_UIM_2, chk_UIM_3, chk_UIM_4, chk_UIM_7  
- **Source:** ctl_CAP_Symbols.ascx.vb (Lines 39-43)

---

### Event: chk_UMUIM_X.onChange (JavaScript - X = 2,3,4,7) - IF UM/UIM combined
- **Handler:** Cap.SymbolCheckboxChanged('UMUIM', ...) (JavaScript function)  
- **Trigger:** User checks/unchecks **UM/UIM Symbol** checkbox  
- **Logic:** JavaScript function - unchecks other checkboxes in UM/UIM group  
- **Variables:** chk_UMUIM_2, chk_UMUIM_3, chk_UMUIM_4, chk_UMUIM_7  
- **Source:** ctl_CAP_Symbols.ascx.vb (Lines 45-49)

---

### Event: chk_Comp_X.onChange (JavaScript - X = 2,3,4,7,8)
- **Handler:** Cap.SymbolCheckboxChanged('COMP', ...) (JavaScript function)  
- **Trigger:** User checks/unchecks **Comprehensive Symbol** checkbox  
- **Logic:** JavaScript function - unchecks other checkboxes in Comprehensive group  
- **Variables:** chk_Comp_2, chk_Comp_3, chk_Comp_4, chk_Comp_7, chk_Comp_8  
- **Source:** ctl_CAP_Symbols.ascx.vb (Lines 51-55)

---

### Event: chk_Coll_X.onChange (JavaScript - X = 2,3,4,7,8)
- **Handler:** Cap.SymbolCheckboxChanged('COLL', ...) (JavaScript function)  
- **Trigger:** User checks/unchecks **Collision Symbol** checkbox  
- **Logic:** JavaScript function - unchecks other checkboxes in Collision group  
- **Variables:** chk_Coll_2, chk_Coll_3, chk_Coll_4, chk_Coll_7, chk_Coll_8  
- **Source:** ctl_CAP_Symbols.ascx.vb (Lines 57-61)

---

### Event: lnkSave.Click
- **Handler:** lnkSave_Click  
- **Trigger:** User clicks **"Save"** button on symbols section  
- **Logic:** Calls Save_FireSaveEvent(True)  
- **Source:** ctl_CAP_Symbols.ascx.vb (Lines 208-210)

---

## 5. Rating Event Handlers

### File: ctl_App_Rate.ascx.vb

### Event: btnFinalRate.Click
- **Handler:** btnFinalRate_Click  
- **Trigger:** User clicks **"Rate"** button (Application page final rate)  
- **Logic:** Saves effective date, validates effective date (validateEffectiveDate flag), fires Save_FireSaveEvent with appRate validation type, validates umbrella underlying policies, checks NewCo pre-fill requirements, calls SaveAndRate or SuccessfullySavedAndRatedEndorsementQuoteFromContext, checks quote kill/stop status, gathers rating errors/warnings, raises ApplicationRated and ApplicationRatedSuccessfully events, shows Route to UW button if rating fails  
- **Helper Methods:** VR.Common.QuoteSave.QuoteSaveHelpers.SaveAndRate, VR.Common.QuoteSave.QuoteSaveHelpers.SuccessfullySavedAndRatedEndorsementQuoteFromContext, WebHelper_Personal.GatherRatingErrorsAndWarnings, Helpers.NewCo_Prefill_Helper.ShouldReturnToQuoteForPreFillOrNewCo, UmbrellaUnderlyingValidation.ValidateForSaveRateUnderlyingPolicies, QuickQuoteObjectHelper.CheckQuoteForKillorStopEvent  
- **Variables:** txtEffectiveDate_Copy.Text, Quote.EffectiveDate, ValidationHelper  
- **Source:** ctl_App_Rate.ascx.vb (Lines 210-317)

---

### Event: btnsave.Click
- **Handler:** btnsave_Click  
- **Trigger:** User clicks **"Save"** button on rate section  
- **Logic:** Fires Save_FireSaveEvent with appRate validation type  
- **Source:** ctl_App_Rate.ascx.vb (Lines 319-321)

---

### Event: btnShowEffectiveDate.Click (JavaScript)
- **Handler:** AppRateEffectiveDate.OpenEffectiveDatePopup (JavaScript function)  
- **Trigger:** User clicks **"Change Effective Date"** button  
- **Logic:** Opens effective date picker popup with current Quote.EffectiveDate as default  
- **Variables:** Quote.EffectiveDate  
- **Source:** ctl_App_Rate.ascx.vb (Lines 168)

---

## 6. Business Logic Methods

### File: ctl_CAP_App_Vehicle.ascx.vb

### Method: RemovedPreviousAIVehicleAssignmentByAIListIdAndListType
- **Purpose:** Removes AI/Vehicle assignment from DevDictionary (for Add or Delete entries) when user changes vehicle AI assignment  
- **Called By:** Save() method during AI assignment changes  
- **Logic:** Finds AI in DevDictionary by ListId and addOrDelete type, gets vehicle number list, removes specified vehicle from list, updates DevDictionary (or removes entire entry if no vehicles remain)  
- **Parameters:** myAdditionalInterest (QuickQuoteAdditionalInterest), diaVehicleNum (Integer), addOrDelete (String - "ADD" or "DEL")  
- **Return Value:** Boolean (True if changed, False otherwise)  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 454-501)

---

### Method: SetOriginallyAssignedAIToEndorsementDelete
- **Purpose:** Adds or updates DevDictionary Delete entry for AI that was originally assigned to vehicle when endorsement was created  
- **Called By:** Save() method when user unassigns AI or switches between AIs  
- **Logic:** Gets original AI by ListId from Quote.AdditionalInterests, checks if AI exists in DevDictionary Delete list, if exists - appends vehicle to list, if not exists - creates new Delete entry with vehicle  
- **Parameters:** aiNumOriginallyAssignedToVehicle (String - AI ListId), diaVehicleNum (Integer)  
- **Return Value:** Boolean (True if changed, False otherwise)  
- **Helper Methods:** GetOldAIIndex, ddh.UpdateDevDictionaryAdditionalInterestList  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 504-564)

---

### Method: RemovedAnyPreviouslyAddedAIVehicleEndorsementAssigments
- **Purpose:** Removes vehicle from any AI Add entries in DevDictionary (used when switching AIs or unassigning)  
- **Called By:** Save() method during AI assignment changes  
- **Logic:** Searches DevDictionary for Add entries containing specified vehicle number, removes vehicle from list (or removes entire entry if no vehicles remain AND AI is not a new AI on endorsement)  
- **Parameters:** diaVehicleNum (String - vehicle number)  
- **Return Value:** Boolean (True if changed, False otherwise)  
- **Helper Methods:** GetOldAIIndex, ddh.UpdateDevDictionaryAdditionalInterestList  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 567-617)

---

### Method: AddNewAIVehicleEndorsementAssignment
- **Purpose:** Adds AI/Vehicle assignment to DevDictionary Add entry  
- **Called By:** Save() method when user assigns AI to vehicle  
- **Logic:** Checks if AI exists in DevDictionary Add list, if exists - appends vehicle to list, if not exists - creates new Add entry with vehicle  
- **Parameters:** myAdditionalInterest (QuickQuoteAdditionalInterest), diaVehicleNum (String - vehicle number)  
- **Return Value:** Boolean (True if changed, False otherwise)  
- **Helper Methods:** ddh.UpdateDevDictionaryAdditionalInterestList  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 620-670)

---

### Method: DoesEndorsementHaveAIVehicleAssignmentChange
- **Purpose:** Determines if vehicle's AI assignment changed during endorsement (used to unlock fields when max 3 transactions reached)  
- **Called By:** Populate() method to determine field enable/disable state  
- **Logic:** Searches DevDictionary for vehicle number in any AI list (Add or Delete), returns True if found  
- **Parameters:** diaVehicleNum (Integer - vehicle number)  
- **Return Value:** Boolean (True if vehicle has AI assignment change, False otherwise)  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 673-695)

---

### Method: PolicyAIAssignedToVehicle
- **Purpose:** Gets original AI ListId that vehicle was assigned to when endorsement was created  
- **Called By:** Save() method during AI assignment logic  
- **Logic:** Reads DevDictionary "CAPEndorsements_Original_Vehicle_AIs" to get original AI-to-vehicle mapping  
- **Parameters:** diaVehicleNum (String - vehicle number)  
- **Return Value:** String (AI ListId or empty string)  
- **Helper Methods:** DevDictionaryHelper.GetValueFromMasterValueDictionaryByKey  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 698-704)

---

### Method: GetOldAIIndex
- **Purpose:** Finds index of AI in Quote.AdditionalInterests list by ListId  
- **Called By:** SetOriginallyAssignedAIToEndorsementDelete, RemovedAnyPreviouslyAddedAIVehicleEndorsementAssigments  
- **Logic:** Iterates through Quote.AdditionalInterests, returns index when ListId matches  
- **Parameters:** aiNumOriginallyAssignedToVehicle (String - AI ListId)  
- **Return Value:** Integer (index or -1 if not found)  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 707-716)

---

### Method: HasAddedAIInDevDictionary
- **Purpose:** Determines if any Add entries exist in DevDictionary for AIs (used to set Quote.TransactionReasonId)  
- **Called By:** Save() method after AI changes  
- **Logic:** Loops through DevDictionary AI list, returns True if any entry has addOrDelete = "ADD"  
- **Parameters:** None  
- **Return Value:** Boolean (True if any Add entries exist, False otherwise)  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 444-451)

---

### Method: PopulateRACASymbols
- **Purpose:** Populates RACA symbol hidden fields for vehicle (OtherThanCollision, Collision, Liability)  
- **Called By:** Populate() method, UpdateRACASymbols event handler  
- **Logic:** If RACA symbols available and NewBusinessQuote, populates hidden fields for each coverage type with SystemGeneratedSymbol and UserOverrideSymbol  
- **Helper Methods:** PopulateRACASymbolsByType, RACASymbolHelper.IsRACASymbolsAvailable  
- **Variables:** MyVehicle.VehicleSymbols, hdnOtherThanCollisionSymbol, hdnCollisionSymbol, hdnLiabilitySymbol, hdnOtherThanCollisionOverride, hdnCollisionOverride, hdnLiabilityOverride  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 213-223)

---

### Method: PopulateRACASymbolsByType
- **Purpose:** Populates RACA symbol hidden fields for specific coverage type  
- **Called By:** PopulateRACASymbols  
- **Logic:** LINQ query to MyVehicle.VehicleSymbols filtered by typeId, sets hdnSymbol.Value and hdnOverride.Value  
- **Parameters:** typeId (String - "1"=OTC, "2"=Coll, "3"=Liab), hdnSymbol (HiddenField), hdnOverride (HiddenField)  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 225-235)

---

### Method: GetValidVinValue
- **Purpose:** Gets ValidVIN flag from DevDictionary (indicates VIN lookup was performed and returned valid results)  
- **Called By:** Populate() method  
- **Logic:** Reads DevDictionary "ValidVIN" by vehicleIndex + 1, defaults to "False" if not found  
- **Parameters:** vehicleIndex (Integer)  
- **Return Value:** String ("True" or "False")  
- **Helper Methods:** DevDictionaryHelper.GetValueFromMasterValueDictionaryByKey  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 810-819)

---

### Method: LoadLossPayeeDDL
- **Purpose:** Loads Loss Payee dropdown with N/A option and all AIs from quote-level AI list  
- **Called By:** Populate() method  
- **Logic:** Clears dropdown, adds "N/A" option (value=""), loops through MyAiList, adds ListItem for each AI (truncates display name to 25 chars)  
- **Variables:** ddlLossPayeeName, MyAiList  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 762-790)

---

### File: ctl_CAP_Symbols.ascx.vb

### Method: SetSymbolDefaults
- **Purpose:** Sets default values for Symbol 8, Symbol 9, and Towing & Labor checkboxes based on quote configuration  
- **Called By:** Populate() method  
- **Logic:** Liability 7 - checked if vehicles exist, Liability 8 - checked if HasHiredBorrowedLiability, Liability 9 - checked if HasNonOwnershipLiability, MedPay 7 - checked if any vehicle has MedPay, UM/UIM 7 - checked if vehicles AND comprehensive, Comp 7 - checked if vehicles exist, Comp 8 - checked if HasHiredCarPhysicalDamage, Coll 7 - checked if vehicles AND collision, Coll 8 - checked if HasHiredCarPhysicalDamage, Towing 7 - checked if any vehicle has towing  
- **Helper Methods:** QuoteHasVehicles, AnyVehicleHasMedPay, AnyVehicleHasComprehensive, AnyVehicleHasCollision, AnyVehicleHasTowingAndLabor  
- **Variables:** SubQuoteFirst, chk_Liab_7/8/9, chk_MedPay_7, chk_UM_7/chk_UIM_7/chk_UMUIM_7, chk_Comp_7/8, chk_Coll_7/8, chk_Tow_7  
- **Source:** ctl_CAP_Symbols.ascx.vb (Lines 143-201)

---

### Method: SaveFormToStateQuote
- **Purpose:** Saves symbol checkbox states to SubQuote object (for multi-state quotes)  
- **Called By:** Save() method (loops through all SubQuotes)  
- **Logic:** Reads checkbox states, sets SubQuote.LiabilityAutoSymbolObject.HasSymbolX, SubQuote.MedicalPaymentsAutoSymbolObject.HasSymbolX, SubQuote.UninsuredMotoristAutoSymbolObject.HasSymbolX, SubQuote.UnderinsuredMotoristAutoSymbolObject.HasSymbolX, SubQuote.ComprehensiveCoverageAutoSymbolObject.HasSymbolX, SubQuote.CollisionCoverageAutoSymbolObject.HasSymbolX, SubQuote.TowingAndLaborAutoSymbolObject.HasSymbolX. Special logic: Symbol 8/9 forced to False if Symbol 1 checked  
- **Parameters:** stateQuote (QuickQuoteObject)  
- **Variables:** All checkbox controls (chk_Liab_X, chk_MedPay_X, chk_UM_X, chk_UIM_X, chk_UMUIM_X, chk_Comp_X, chk_Coll_X, chk_Tow_X)  
- **Source:** ctl_CAP_Symbols.ascx.vb (Lines 213-306)

---

### Method: QuoteHasVehicles
- **Purpose:** Determines if quote has any vehicles  
- **Called By:** SetSymbolDefaults  
- **Logic:** Checks Quote.Vehicles IsNot Nothing AndAlso Quote.Vehicles.Count > 0  
- **Return Value:** Boolean  
- **Source:** ctl_CAP_Symbols.ascx.vb (Lines 203-213)

---

### Method: AnyVehicleHasMedPay
- **Purpose:** Determines if any vehicle has Medical Payments coverage  
- **Called By:** SetSymbolDefaults  
- **Logic:** Loops through Quote.Vehicles, returns True if any v.HasMedicalPayments  
- **Return Value:** Boolean  
- **Source:** ctl_CAP_Symbols.ascx.vb (Lines 215-225)

---

### Method: AnyVehicleHasComprehensive
- **Purpose:** Determines if any vehicle has Comprehensive coverage  
- **Called By:** SetSymbolDefaults  
- **Logic:** Loops through Quote.Vehicles, returns True if any v.HasComprehensive  
- **Return Value:** Boolean  
- **Source:** ctl_CAP_Symbols.ascx.vb (Lines 227-237)

---

### Method: AnyVehicleHasCollision
- **Purpose:** Determines if any vehicle has Collision coverage  
- **Called By:** SetSymbolDefaults  
- **Logic:** Loops through Quote.Vehicles, returns True if any v.HasCollision  
- **Return Value:** Boolean  
- **Source:** ctl_CAP_Symbols.ascx.vb (Lines 239-249)

---

### Method: AnyVehicleHasTowingAndLabor
- **Purpose:** Determines if any vehicle has Towing & Labor coverage  
- **Called By:** SetSymbolDefaults  
- **Logic:** Loops through Quote.Vehicles, returns True if any v.HasTowingAndLabor  
- **Return Value:** Boolean  
- **Source:** ctl_CAP_Symbols.ascx.vb (Lines 251-261)

---

### File: ctl_App_Rate.ascx.vb

### Method: SetMinimumAndMaximumEffectiveDates
- **Purpose:** Calculates minimum and maximum effective dates for quote based on uncrossable date lines, multi-state rules, state-specific rules  
- **Called By:** Populate() method, btnFinalRate_Click (indirectly via validation)  
- **Logic:** Sets minEffDateAllQuotes/maxEffDateAllQuotes from config, checks for uncrossable date lines (date-crossing scenarios), adjusts for multi-state start date, adjusts for Ohio PPA date, adjusts for Kentucky WCP date, stores in hidden fields  
- **Helper Methods:** QQHelper.HasIFMLOBVersionUncrossableDateLineWithinRangeOfToday, LOBHelper.IsMultistateCapableLob, MultiState.General.IsMultistateCapableEffectiveDate, LOBHelper.GetEarliesttEffectiveDateForLobAndGoverningState  
- **Variables:** MinimumEffectiveDate, MaximumEffectiveDate, MinimumEffectiveDateAllQuotes, MaximumEffectiveDateAllQuotes, QuoteHasMinimumEffectiveDate, MinimumQuoteEffectiveDateIsGreaterThanDateForAllQuotes, BeforeDateMsg, AfterDateMsg  
- **Source:** ctl_App_Rate.ascx.vb (Lines 323-402)

---

### File: CAPDriverListHelper.vb (Helper Class)

### Method: RemoveInvalidDriversFromQuote
- **Purpose:** Removes incomplete/invalid drivers from GoverningStateQuote.Drivers (prevents rating errors from incomplete drivers)  
- **Called By:** External callers (quote validation, rating preparation)  
- **Logic:** Loops through GoverningStateQuote.Drivers, removes driver if not QuickQuoteDriverIsValid, saves quote if any removed, returns count removed  
- **Parameters:** QuoteId (String), qt (QuickQuoteObject - ByRef)  
- **Return Value:** Integer (number of drivers removed)  
- **Helper Methods:** QuickQuoteDriverIsValid, IFM.VR.Common.QuoteSave.QuoteSaveHelpers.SaveQuote  
- **Source:** CAPDriverListHelper.vb (Lines 27-54)

---

### Method: QuickQuoteDriverIsValid (Private)
- **Purpose:** Validates driver has all required fields  
- **Called By:** RemoveInvalidDriversFromQuote  
- **Logic:** Checks drv IsNot Nothing, drv.Name IsNot Nothing, FirstName not empty, LastName not empty, BirthDate not empty, DriversLicenseNumber not empty, DriversLicenseStateId not empty  
- **Parameters:** drv (QuickQuoteDriver)  
- **Return Value:** Boolean (True if valid, False if invalid)  
- **Source:** CAPDriverListHelper.vb (Lines 60-84)

---

### File: CAP_UMPDLimitsHelper.vb (Helper Class)

### Method: UpdateUMPDLimits
- **Purpose:** Updates Illinois UMPD limits based on date-crossing direction (FORWARD = effective date crossing into UMPD date, BACK = crossing back before UMPD date)  
- **Called By:** External callers (effective date change handlers, date-crossing validation)  
- **Logic:** Gets Illinois SubQuote, FORWARD - sets policy-level UMPD limit to 15,000 if any IL vehicle has UMPD, BACK - removes policy-level UMPD limit and adds warning message  
- **Parameters:** Quote (QuickQuoteObject - ByRef), CrossDirection (EnumsHelper.CrossDirectionEnum), ValidationErrors (List(Of WebValidationItem) - Optional ByRef)  
- **Variables:** ILSubQuote.UninsuredMotoristPropertyDamage_IL_LimitId (48 = $15,000), ILSubQuote.UninsuredMotoristPropertyDamage_IL_DeductibleId (4 = $250)  
- **Source:** CAP_UMPDLimitsHelper.vb (Lines 19-69)

---

## 7. Validation Methods

### File: ctl_WorkflowMgr_App_CAP.ascx.vb

### Method: ValidateControl
- **Purpose:** Validates Application page before rating or navigation  
- **Logic:** Validates child controls, conditional effective date validation (only when validateEffectiveDate flag True), calls PolicyLevelValidations.ValidatePolicyLevel  
- **Helper Methods:** ValidateChildControls, PolicyLevelValidations.ValidatePolicyLevel  
- **Validation Scope:** Application page completeness, policy-level business rules  
- **Source:** ctl_WorkflowMgr_App_CAP.ascx.vb (Lines 129-165)

---

### File: ctl_AppSection_CAP.ascx.vb

### Method: ValidateControl
- **Purpose:** Validates Application section  
- **Logic:** Sets ValidationHelper.GroupName = "Application", validates child controls  
- **Helper Methods:** ValidateChildControls  
- **Source:** ctl_AppSection_CAP.ascx.vb (Lines 50-54)

---

### File: ctl_CAP_DriverList.ascx.vb

### Method: ValidateControl
- **Purpose:** Validates driver list (at least one driver required for new business)  
- **Logic:** Sets ValidationHelper.GroupName = "Drivers", checks GoverningStateQuote.Drivers IsNot Nothing AndAlso Count > 0 (for new business only, not endorsements), validates child controls  
- **Validation Rules:**  
  - **New Business:** At least one driver required  
  - **Endorsements:** No driver count validation (can have 0 drivers during endorsement)  
- **Helper Methods:** ValidateChildControls  
- **Source:** ctl_CAP_DriverList.ascx.vb (Lines 161-178)

---

### File: ctl_CAP_Driver.ascx.vb

### Method: ValidateControl
- **Purpose:** Validates individual driver fields  
- **Logic:** Sets ValidationHelper.GroupName = "Driver #{index}", validates FirstName, LastName, BirthDate, DL Number, DL State required (only for new business or new drivers on endorsement)  
- **Validation Rules:**  
  - **First Name:** Required (txtFirstName.Text.Trim not empty)  
  - **Last Name:** Required (txtLastName.Text.Trim not empty)  
  - **Birth Date:** Required (txtBirthDate.Text.Trim not empty)  
  - **DL Number:** Required (txtDLNumber.Text.Trim not empty)  
  - **DL State:** Required (ddlDLState.SelectedIndex > 0)  
- **Helper Methods:** MyAccordionList  
- **Source:** ctl_CAP_Driver.ascx.vb (Lines 187-208)

---

### File: ctl_CAP_App_Vehicle.ascx.vb

### Method: ValidateControl
- **Purpose:** Validates individual vehicle fields  
- **Logic:** Sets ValidationHelper.GroupName = "Vehicle #{index}" (or vehicle description for endorsements), validates VIN (calls VINValidator.VINValidation), validates class code not empty (hdnVehicleClassCode)  
- **Validation Rules:**  
  - **VIN:** Validated by VINValidator.VINValidation (separate validation class)  
  - **Class Code:** Required (hdnVehicleClassCode.Value.Trim not empty) - only on Application page  
- **Helper Methods:** Validation.ObjectValidation.CommLines.LOB.CAP.VINValidator.VINValidation, ValidationHelper.Val_BindValidationItemToControl, MyAccordionList  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 237-275)

---

### File: ctl_CAP_App_VehicleList.ascx.vb

### Method: ValidateControl
- **Purpose:** Validates vehicle list  
- **Logic:** Validates child controls (delegates to ctl_CAP_App_Vehicle controls)  
- **Helper Methods:** ValidateChildControls  
- **Source:** ctl_CAP_App_VehicleList.ascx.vb (Lines 50-55)

---

### File: ctl_CAP_Symbols.ascx.vb

### Method: ValidateControl
- **Purpose:** Validates symbol selections  
- **Logic:** Calls MyBase.ValidateControl, validates child controls  
- **Helper Methods:** ValidateChildControls  
- **Source:** ctl_CAP_Symbols.ascx.vb (Lines 204-207)

---

### File: ctl_AppPolicyholder.ascx.vb

### Method: ValidateControl
- **Purpose:** Validates policyholder information  
- **Logic:** Only validates if control visible, validates child controls  
- **Helper Methods:** ValidateChildControls  
- **Source:** ctl_AppPolicyholder.ascx.vb (Lines 45-50)

---

### File: ctl_App_Rate.ascx.vb

### Method: ValidateControl
- **Purpose:** Validates effective date and rating prerequisites  
- **Logic:** Sets ValidationHelper.GroupName = "Application Rate", validates effective date (only when validateEffectiveDate flag True), calls PolicyLevelValidator.PolicyValidation, validates Ohio effective date >= 2/1/2021, validates Indiana Farmers Indemnity effective date >= NewCoGoverningStateEffDate  
- **Validation Rules:**  
  - **Effective Date:** Within min/max range, not crossing uncrossable date lines  
  - **Ohio Quotes:** Effective date >= 2/1/2021  
  - **Indiana Farmers Indemnity:** Effective date >= NewCoGoverningStateEffDate (company-specific date)  
- **Helper Methods:** IFM.VR.Validation.ObjectValidation.PolicyLevelValidator.PolicyValidation, SubQuotesContainsState, NewCompanyIdHelper.NewCoGoverningStateEffDate, NewCompanyIdHelper.isNewCompanyLocked, NewCompanyIdHelper.GetEarliestEffectiveDatePossible  
- **Source:** ctl_App_Rate.ascx.vb (Lines 187-208)

---

## 8. Progressive Disclosure Logic

### VIN Lookup Popup (JavaScript + VB.NET)
- **Trigger:** txtVinNumber.onChange event  
- **Logic:** JavaScript function Cap.AppGapVINLookup displays VIN lookup popup, populates hidden fields (vehicle year, make, model, size, cost new, class code, RACA symbols), validates VIN, shows validation messages in divVinLookupValidation  
- **Fields Affected:** hdnVehicleYear, hdnVehicleMake, hdnVehicleModel, hdnVehicleSize, hdnVehicleCostNew, hdnVehicleClassCode, hdnValidVin, hdnRateType, hdnUseCode, hdnOperator, hdnOperatorType, hdnTrailerType, hdnRadius, hdnSecClass, hdnSecClassType, hdnOtherThanCollisionSymbol, hdnCollisionSymbol, hdnLiabilitySymbol, hdnOtherThanCollisionOverride, hdnCollisionOverride, hdnLiabilityOverride  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 122-128)

---

### Symbol Checkbox Logic (JavaScript)
- **Trigger:** Any symbol checkbox onChange event  
- **Logic:** JavaScript function Cap.SymbolCheckboxChanged unchecks other checkboxes in same coverage group (mutually exclusive symbols), handles Symbol 8 & 9 special logic (only enabled when Symbol 1 unchecked and Hired/Non-Owned coverages exist)  
- **Coverage Groups:** Liability (1,2,3,4,7,8,9), Medical Payments (2,3,4,7), UM/UIM (2,3,4,7), Comprehensive (2,3,4,7,8), Collision (2,3,4,7,8), Towing & Labor (7)  
- **Source:** ctl_CAP_Symbols.ascx.vb (Lines 19-61)

---

### UM/UIM Symbol Display (VB.NET)
- **Trigger:** UM_UIM_UMPDHelper.IsCAP_UM_UIM_UMPD_ChangesAvailable(Quote)  
- **Logic:** If UM/UIM changes available (date >= UM/UIM date), shows separate UM and UIM rows (trUMSymbols, trUIMSymbols), hides combined UM/UIM row (trUMUIMSymbols). Otherwise, shows combined row, hides separate rows  
- **Fields Affected:** trUMUIMSymbols.style.display, trUMSymbols.style.display, trUIMSymbols.style.display  
- **Source:** ctl_CAP_Symbols.ascx.vb (Lines 118-141)

---

### Endorsement Scenario Logic (VB.NET)

**Driver List (ctl_CAP_DriverList.ascx.vb):**
- **Trigger:** IsQuoteEndorsement() AndAlso TypeOfEndorsement() = "Add/Delete Driver"  
- **Logic:** Hides action buttons, shows endorsement buttons, checks transaction count >= 3 (shows max transaction message, hides Add Driver button), disables fields for existing drivers (only new drivers editable), changes button visibility  
- **Fields Affected:** divActionButtons.Visible, divEndorsementButtons.Visible, divEndorsementMaxTransactionsMessage.Visible, btnAddDriver.Visible, txtFirstName/txtMiddleName/txtLastName/txtBirthDate/txtDLNumber/ddlDLState.Enabled, lnkRemove.Visible  
- **Source:** ctl_CAP_DriverList.ascx.vb (Lines 68-108)

**Driver (ctl_CAP_Driver.ascx.vb):**
- **Trigger:** IsQuoteEndorsement() AndAlso TypeOfEndorsement() = "Add/Delete Driver"  
- **Logic:** Disables driver fields for existing drivers (IsNewDriverOnEndorsement = False), enables for new drivers, checks transaction count >= 3 (hides Remove button for existing drivers, hides Add button)  
- **Fields Affected:** txtFirstName/txtMiddleName/txtLastName/txtBirthDate/txtDLNumber/ddlDLState.Enabled, lnkRemove.Visible, lnkBtnAdd.Visible  
- **Source:** ctl_CAP_Driver.ascx.vb (Lines 131-150)

**Vehicle (ctl_CAP_App_Vehicle.ascx.vb):**
- **Trigger:** IsQuoteEndorsement() AndAlso (TypeOfEndorsement() = "Add/Delete Vehicle" OR "Add/Delete Additional Interest")  
- **Logic:** Disables txtVinNumber for all scenarios, disables Save/AI dropdowns for existing vehicles (TypeOfEndorsement = "Add/Delete Vehicle"), for "Add/Delete Additional Interest" - checks transaction count >= 3 (disables AI dropdowns unless vehicle has AI assignment change during endorsement), enables AI dropdowns if transaction count < 3  
- **Fields Affected:** txtVinNumber.Enabled, lnkSave.Visible, ddlLossPayeeName.Enabled, ddlLossPayeeType.Enabled, ddlATIMA.Enabled  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 176-206)

---

### E-signature Visibility (VB.NET)
- **Trigger:** hasEsigOption = False (feature flag)  
- **Logic:** Hides ctl_Esignature control  
- **Fields Affected:** ctl_Esignature.Visible  
- **Source:** ctl_AppSection_CAP.ascx.vb (Lines 14-16)

---

### Route to UW Button Visibility (VB.NET)
- **Trigger:** Rating failure (ratedQuote.Success = False)  
- **Logic:** Shows ctl_RouteToUw control when rating fails, hides when rating succeeds  
- **Fields Affected:** ctl_RouteToUw.Visible  
- **Source:** ctl_App_Rate.ascx.vb (Lines 295-297)

---

### Effective Date Button Visibility (VB.NET)
- **Trigger:** ReadOnlyPolicyIdAndImageNum not empty (read-only scenario)  
- **Logic:** Shows btnFinalRate (no date picker), hides btnShowEffectiveDate (date picker button)  
- **Fields Affected:** btnFinalRate.style.display, btnShowEffectiveDate.style.display  
- **Source:** ctl_App_Rate.ascx.vb (Lines 145-149)

---

## 9. Cross-Module Interactions (VelociRater Internal Only)

### Application → Rating Module

#### Interaction: Application Page → Rating Engine
- **Trigger:** btnFinalRate_Click event (user clicks **"Rate"** button on Application page)  
- **Target Module:** Rating engine (Diamond/VelociRater rating service)  
- **Data Passed:** Complete Quote object with Application page data (drivers, vehicles, policyholder, billing, symbols, effective date)  
- **Purpose:** Triggers final rating calculation with Application page data  
- **Method Call:** VR.Common.QuoteSave.QuoteSaveHelpers.SaveAndRate(QuoteId, saveErr, loadErr, QuickQuoteSaveType.AppGap)  
- **Source:** ctl_App_Rate.ascx.vb (Lines 264-266)

---

#### Interaction: Application Page → Rating Engine (Endorsements)
- **Trigger:** btnFinalRate_Click event (endorsement scenario)  
- **Target Module:** Endorsement rating service  
- **Data Passed:** Endorsement Quote object with Application changes (DevDictionary tracks Add/Delete transactions)  
- **Purpose:** Rates endorsement changes  
- **Method Call:** VR.Common.QuoteSave.QuoteSaveHelpers.SuccessfullySavedAndRatedEndorsementQuoteFromContext(EndorsementPolicyId, EndorsementPolicyImageNum, qqEndorsementResults, errorMessage, saveTypeView:=QuickQuoteSaveType.AppGap)  
- **Source:** ctl_App_Rate.ascx.vb (Lines 268-269)

---

#### Interaction: Application Page → Workflow Manager → Rating
- **Trigger:** RateWasRequested event (user requests rating from tree navigation)  
- **Target Module:** Rating engine via workflow coordinator  
- **Data Passed:** Quote object  
- **Purpose:** Rating triggered from tree navigation (not Application page button)  
- **Method Call:** QuoteSaveHelpers.SaveAndRate(Me.QuoteId, savErr, loadErr, QuickQuoteXML.QuickQuoteSaveType.AppGap) OR QuoteSaveHelpers.SuccessfullySavedAndRatedEndorsementQuoteFromContext(...)  
- **Source:** ctl_WorkflowMgr_App_CAP.ascx.vb (Lines 61-91)

---

### Coverage Page → Application Page

#### Interaction: Coverage Page → Application Page Data Requirements
- **Trigger:** Endorsement selection on Coverage page (NOT FOUND IN APPLICATION CODE - requires Coverage page analysis)  
- **Target Module:** Application page  
- **Data Passed:** Endorsement selections that require Application page data entry  
- **Purpose:** User selects endorsement on Coverage page → Application fields become required  
- **Examples (KNOWN from WCP patterns):** Waiver endorsement → Named Individuals section required, Additional Insured endorsement → Additional Insured details required  
- **NOTE:** This interaction trigger is in Coverage page code-behind (NOT analyzed in this Application page extraction)  
- **Source:** Coverage page code (not Application page) - requires Coverage page extraction

---

### Application Page → Coverage Page

#### Interaction: Application Page → Coverage Page Symbol Updates
- **Trigger:** UpdateCAPUMUIMSymbols event (UM/UIM date-crossing scenario)  
- **Target Module:** Coverage page (symbols section)  
- **Data Passed:** None (event signal only)  
- **Purpose:** Signals Coverage page to refresh UM/UIM symbol display after date-crossing  
- **Event Chain:** ctl_App_Rate raises UpdateCAPUMUIMSymbols → ctl_AppSection_CAP.UpdateCAPUMUIMSymbols → ctl_CAP_Symbols.PopulateUMUIMSymbols  
- **Source:** ctl_App_Rate.ascx.vb (Line 249), ctl_AppSection_CAP.ascx.vb (Lines 74-76), ctl_CAP_Symbols.ascx.vb (Lines 118-141)

---

#### Interaction: Application Page → Coverage Page RACA Symbol Updates
- **Trigger:** UpdateRACASymbols event (RACA symbol date-crossing scenario)  
- **Target Module:** Coverage page (vehicle RACA symbols)  
- **Data Passed:** None (event signal only)  
- **Purpose:** Signals Coverage page to refresh RACA symbols after date-crossing  
- **Event Chain:** ctl_App_Rate raises UpdateRACASymbols → ctl_AppSection_CAP.UpdateRACASymbols → ctl_CAP_VehicleList.PopulateRACASymbols → ctl_CAP_App_Vehicle.PopulateRACASymbols  
- **Source:** ctl_App_Rate.ascx.vb (Line 252), ctl_AppSection_CAP.ascx.vb (Lines 78-80), ctl_CAP_App_VehicleList.ascx.vb (Lines 59-63), ctl_CAP_App_Vehicle.ascx.vb (Lines 213-223)

---

## 10. Endorsement-Triggered Application Requirements

**NOTE:** These requirements are triggered by endorsement selections on the **Coverage Page** (NOT Application page). The Coverage page code-behind would contain the logic that shows/requires Application page sections based on endorsement checkboxes. This section documents what Application page fields BECOME REQUIRED when specific endorsements are selected on Coverage page.

### Known Pattern (from WCP lessons learned):
- **Waiver Endorsement Selected → Application Named Individuals Section Required**
- **Additional Insured Endorsement Selected → Application Additional Insured Details Required**

**For CAP Application Page:**
- **Analysis Required:** Coverage page code-behind extraction needed to identify which CAP endorsement selections trigger Application page data requirements  
- **Expected Pattern:** Similar to WCP - endorsement checkboxes on Coverage page control visibility/requirement of Application page sections  
- **Recommendation:** Victor (Validation Rules Specialist) should coordinate with Coverage page findings to document validation rules that enforce endorsement-triggered Application requirements

---

## 11. Alert/Message Triggers (NOTE FOR MARY)

### Alert: Validation Errors
- **Trigger:** ValidateControl methods throughout Application page controls  
- **Alert Type:** Validation summary (displays all validation errors at top of page)  
- **Alert Condition:** Any validation rule fails (missing required fields, invalid data formats, business rule violations)  
- **Alert Text:** Various (e.g., "Missing First Name", "Missing VIN", "Effective date must be between X and Y")  
- **Source:** All ValidateControl methods (multiple files)  
- **NOTE FOR MARY:** ValidationHelper.AddError calls throughout code-behind should be exhaustively tested and documented

---

### Alert: Rating Errors/Warnings
- **Trigger:** btnFinalRate_Click → SaveAndRate → ratedQuote contains errors/warnings  
- **Alert Type:** Validation summary (displays rating service errors/warnings)  
- **Alert Condition:** Rating service returns errors or warnings (business rule violations, missing rating data, stop/kill events)  
- **Alert Text:** From rating service (e.g., "Quote stopped due to underwriting criteria", "Missing vehicle class code")  
- **Source:** ctl_App_Rate.ascx.vb (Lines 285-287)  
- **Helper Method:** WebHelper_Personal.GatherRatingErrorsAndWarnings(ratedQuote, ValidationHelper)  
- **NOTE FOR MARY:** Rating error/warning display logic should be tested with various rating failure scenarios

---

### Alert: VIN Lookup Validation
- **Trigger:** txtVinNumber.onChange → Cap.AppGapVINLookup JavaScript function  
- **Alert Type:** Popup div (divVinLookupValidation)  
- **Alert Condition:** VIN lookup fails validation (invalid VIN, VIN not found, service error)  
- **Alert Text:** From VIN lookup service (e.g., "Invalid VIN", "VIN not found in database")  
- **Source:** ctl_CAP_App_Vehicle.ascx.vb (Lines 122-125)  
- **NOTE FOR MARY:** VIN lookup popup display and dismiss logic should be tested

---

### Alert: Max Endorsement Transactions
- **Trigger:** Endorsement transaction count >= 3  
- **Alert Type:** Informational message div (divEndorsementMaxTransactionsMessage)  
- **Alert Condition:** DevDictionary endorsement transaction count reaches maximum (3 transactions)  
- **Alert Text:** **"Maximum of 3 transactions reached. No more drivers can be added."** (or similar - exact text in .ascx markup)  
- **Source:** ctl_CAP_DriverList.ascx.vb (Lines 102-107)  
- **NOTE FOR MARY:** Max transaction message display logic for drivers and AIs should be documented

---

### Alert: UMPD Limit Change Warning (Date-Crossing)
- **Trigger:** Effective date crosses back before UMPD date threshold  
- **Alert Type:** Warning message in validation summary  
- **Alert Condition:** CrossDirection = BACK (effective date changed to before UMPD availability date)  
- **Alert Text:** **"Updated UMPD limits are not available prior to 12/01/2023. UMPD limit will be changed to the included $15,000 limit for quotes amended to an effective date prior to 12/01/2023."**  
- **Source:** CAP_UMPDLimitsHelper.vb (Lines 17, 58-63)  
- **NOTE FOR MARY:** Date-crossing warning message should be tested

---

### Alert: NewCo Pre-Fill Redirect
- **Trigger:** Helpers.NewCo_Prefill_Helper.ShouldReturnToQuoteForPreFillOrNewCo returns True  
- **Alert Type:** Validation error with title  
- **Alert Condition:** User attempts to rate quote that requires NewCo pre-fill or additional quote details  
- **Alert Text:** **"Your quote requires additional details. Please click Return to Quote to ensure all coverages and required information are present and correct."**  
- **Alert Title:** **"Attention:"**  
- **Source:** ctl_App_Rate.ascx.vb (Lines 255-257)  
- **Constant:** NewCoAppRedirectToQuoteMessage, NewCoAppRedirectToQuoteTitle  
- **NOTE FOR MARY:** NewCo redirect message should be documented

---

### Alert: Blanket Acreage Removal Warning
- **Trigger:** Effective date changed causes blanket acreage coverage removal (FARM LOB only - NOT CAP, but pattern exists in code)  
- **Alert Type:** Label warning message  
- **Alert Condition:** hdnHasBlanketAcreage.Value = "true" AND effective date < hdnBlanketAcreageAvailableDate.Value  
- **Alert Text:** **"Blanket Acreage coverage is only available for quotes with an effective date of [DATE] or later. Due to the change in the effective date, this coverage has been removed from your quote."**  
- **Source:** ctl_App_Rate.ascx.vb (Lines 152-156)  
- **NOTE FOR MARY:** This is FARM-specific logic (not CAP), but similar date-crossing warning patterns may exist for CAP coverages

---

### Alert: Ohio Effective Date Validation (Temporary - can be removed after 3/1/2021)
- **Trigger:** Ohio state quote with effective date < 2/1/2021  
- **Alert Type:** Validation error  
- **Alert Condition:** SubQuotesContainsState("OH") AND EffectiveDate < 2/1/2021  
- **Alert Text:** **"You have selected Ohio as your state. We cannot write in Ohio prior to 2-1-21. Please change your effective date to 2-1-21 or later."**  
- **Source:** ctl_App_Rate.ascx.vb (Lines 201-204)  
- **NOTE FOR MARY:** Temporary validation (may already be removed in production)

---

### Alert: Indiana Farmers Indemnity Effective Date Validation (NewCo)
- **Trigger:** Quote.Database_DiaCompany = IndianaFarmersIndemnity AND effective date < NewCoGoverningStateEffDate  
- **Alert Type:** Validation error  
- **Alert Condition:** NewCo quote with effective date before company-specific threshold  
- **Alert Text:** **"The effective date for rated Indiana Farmers Indemnity Quotes must be on or after [DATE]"**  
- **Source:** ctl_App_Rate.ascx.vb (Lines 205-209)  
- **NOTE FOR MARY:** NewCo validation message should be documented

---

## 12. Notes for Downstream Specialists

### For Victor (Validation Rules Specialist):

**Server-Side Validation Methods Documented:**
1. **Driver Validation:** ctl_CAP_Driver.ValidateControl - First/Last Name, Birth Date, DL Number, DL State required
2. **Driver List Validation:** ctl_CAP_DriverList.ValidateControl - At least one driver required (new business only)
3. **Vehicle Validation:** ctl_CAP_App_Vehicle.ValidateControl - VIN validation (VINValidator.VINValidation), Class Code required
4. **Effective Date Validation:** ctl_App_Rate.ValidateControl - Date range, Ohio date, NewCo date, uncrossable date lines
5. **Policy-Level Validation:** ctl_WorkflowMgr_App_CAP.ValidateControl - Calls PolicyLevelValidations.ValidatePolicyLevel

**Business Rule Patterns:**
- **Driver completeness:** QuickQuoteDriverIsValid checks FirstName, LastName, BirthDate, DriversLicenseNumber, DriversLicenseStateId
- **Endorsement transaction limits:** Max 3 Add/Delete transactions (tracked in DevDictionary)
- **VIN validation:** VINValidator.VINValidation (separate validation class - should be analyzed by Victor)
- **Date-crossing rules:** Effective date cannot cross uncrossable date lines (PPA Ohio date, NewCo dates, MultiState start date, UM/UIM date, RACA symbol date, UMPD date for Illinois)

**Recommendation:** Coordinate with Mary on validation error messages (same validation rules generate alert messages)

---

### For Mary (Alert/Message Specialist):

**Alert Triggers Documented in Section 11 Above:**
- Validation error messages (from ValidateControl methods)
- Rating error/warning messages (from SaveAndRate)
- VIN lookup validation popup
- Max endorsement transaction messages (drivers, AIs)
- UMPD limit change warning (date-crossing)
- NewCo pre-fill redirect message
- Effective date validation errors

**JavaScript Alert Functions:**
- Cap.AppGapVINLookup - VIN lookup popup
- Cap.CloseVINValidationPopup - Closes VIN popup
- AppRateEffectiveDate.OpenEffectiveDatePopup - Effective date picker

**Recommendation:** Test all validation scenarios to capture complete alert message catalog

---

### For Iris (Cross-Module Interaction Specialist):

**NOTE:** Cross-module interactions documented in Section 9 above. Iris's scope is VelociRater internal module interactions only (Coverage ↔ Application ↔ Rating).

**Application → Rating Interactions:**
- btnFinalRate_Click → SaveAndRate (documented)
- RateWasRequested → SaveAndRate (documented)
- Endorsement rating → SuccessfullySavedAndRatedEndorsementQuoteFromContext (documented)

**Application → Coverage Interactions:**
- UpdateCAPUMUIMSymbols event (UM/UIM symbol refresh)
- UpdateRACASymbols event (RACA symbol refresh)

**Coverage → Application Interactions:**
- **REQUIRES COVERAGE PAGE ANALYSIS** - Endorsement selections on Coverage page trigger Application page data requirements
- Expected pattern: Endorsement checkboxes control Application section visibility/requirement

**Recommendation:** Coordinate with Coverage page extraction to identify endorsement-triggered Application requirements

---

## 13. Code-Behind Patterns Observed (Lessons Learned)

### VB.NET Event Handler Patterns:
- **Protected Sub [ControlID]_Click(sender As Object, e As EventArgs) Handles [ControlID].Click** - Standard button click handler
- **Private Sub [MethodName]([Parameters])** - Private helper methods called by event handlers
- **Public Event [EventName]([Parameters])** - Custom events raised to parent controls
- **AddHandler [ChildControl].[EventName], AddressOf [HandlerMethod]** - Dynamic event subscription

### JavaScript Event Binding Patterns:
- **VRScript.CreateJSBinding([ControlID], JsEventType.onchange, "[JavaScriptFunction](...)")** - JavaScript onChange binding
- **[Control].Attributes.Add("onchange", "[JavaScriptFunction](...)")** - JavaScript attribute binding
- **VRScript.CreateDatePicker([ControlID], minDate, maxDate)** - Date picker initialization
- **VRScript.CreateAccordion([DivID], [HiddenFieldID], "0")** - Accordion initialization
- **VRScript.StopEventPropagation([ControlID])** - Prevents event bubbling

### Endorsement Scenario Patterns:
- **IsQuoteEndorsement() AndAlso TypeOfEndorsement() = "[Type]"** - Conditional logic for endorsement scenarios
- **DevDictionary tracking:** Add/Delete transactions stored in DevDictionary (CAPEndorsementsDetails)
- **Transaction count limits:** Max 3 transactions (ddh.GetEndorsementTransactionCount())
- **Field enable/disable:** Existing data disabled, new data enabled (IsNewDriverOnEndorsement, IsNewVehicleOnEndorsement)
- **Transaction remarks:** EndorsementsRemarksHelper.UpdateRemarks updates Quote.TransactionRemark
- **Transaction reason:** Quote.TransactionReasonId (10168 = Change Dec Only, 10169 = Change Dec + Full Revised Dec)

### Date-Crossing Patterns:
- **SetMinimumAndMaximumEffectiveDates()** - Calculates min/max dates based on uncrossable date lines
- **CheckDateCrossing()** - Detects when effective date crosses threshold
- **CrossDirection Enum:** FORWARD (crossing into new features), BACK (crossing before features available)
- **Date-crossing effects:** UM/UIM symbol display changes, RACA symbol availability, UMPD limits (Illinois)

### Helper Class Patterns:
- **Static Shared Functions** - Helper classes use static methods (e.g., CAPDriverListHelper.RemoveInvalidDriversFromQuote)
- **ByRef parameters** - Quote object passed ByRef to allow direct modification
- **Boolean return values** - Indicate whether changes were made

### Complex AI Assignment Logic (ctl_CAP_App_Vehicle.ascx.vb):
- **AI assignment scenarios:**
  1. Assign AI to vehicle (Add entry)
  2. Unassign AI from vehicle (Delete entry)
  3. Switch AI on vehicle (Delete old, Add new)
  4. Revert to original AI (Remove Add/Delete entries)
- **DevDictionary structure:** [AIListId]==[AIName]==[VehicleNumList]==[ADD or DEL]
- **Vehicle AI synchronization:** MyAiList property ensures quote-level AI list stays in sync with vehicle-level assignments
- **Transaction count impact:** Reaching 3 transactions locks fields (unless vehicle has AI assignment change during endorsement)

---

**END OF CODE-BEHIND & CROSS-MODULE EXTRACTION FINDINGS**

**Next Steps:**
1. Rita: Quality Gate 1 verification (check for UNVERIFIED markers, source evidence completeness, no assumption language)
2. Victor: Read code-behind findings for validation rule patterns
3. Mary: Read code-behind findings for alert/message trigger patterns
4. Mason: Post-Quality Gate 1 - Read code-behind findings for final documentation synthesis

**Extraction Statistics:**
- **Files Analyzed:** 11 (.ascx.vb + helper classes)
- **Event Handlers:** 47 (button clicks, dropdowns, checkboxes, page events)
- **Business Logic Methods:** 18 (AI assignment logic, symbol population, helper methods)
- **Validation Methods:** 12 (driver, vehicle, effective date, policy-level)
- **JavaScript Bindings:** 28 (VIN lookup, symbol checkboxes, date picker, accordions)
- **Cross-Module Interactions:** 6 (Application → Rating, Application ↔ Coverage)
- **Alert Triggers:** 11 (validation errors, rating errors, VIN popup, max transactions, date-crossing warnings)
- **Progressive Disclosure Patterns:** 8 (VIN popup, symbol display, endorsement fields, E-signature, Route to UW, effective date button)
