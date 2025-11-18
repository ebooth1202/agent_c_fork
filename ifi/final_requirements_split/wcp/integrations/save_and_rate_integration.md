# Save and Rate Integration

## 3.21 Rating Engine Integration

The Coverage page includes a **"Save and Rate"** button that allows users to save all Coverage page selections and immediately trigger premium calculation by the rating engine. When users click the **"Save and Rate"** button, the system performs the following sequence:

1. **Session Variable Configuration:** Sets session variable "valuationValue" to "False" to control rating behavior
2. **Data Persistence:** Calls `Save_FireSaveEvent(False)` to save all Coverage page data to the Quote object and database without performing validation (False parameter bypasses validation)
3. **Rating Request Broadcast:** Fires a generic broadcast event with type `BroadCastEventType.RateRequested` to notify the workflow manager that rating is requested

The workflow manager handles the `RateRequested` broadcast event by calling the `QuoteSaveHelpers.SaveAndRate` method, which invokes the rating engine module. The rating engine calculates premium based on all Coverage page selections (Employer's Liability limits, Experience Modification, endorsements) and returns a rated Quote object with premium amounts populated. The workflow manager then displays the Quote Summary page showing the calculated premium.

**Data Flow:** Coverage selections → Quote object → QuoteSaveHelpers.SaveAndRate → Rating engine → Rated Quote object with premium → Quote Summary display

**Rating Engine Integration Pattern:** The rating engine integration uses an abstraction layer (`QuoteSaveHelpers` helper class in the `IFM.VR.Common.QuoteSave` namespace) that encapsulates rating logic. This abstraction allows the Coverage page to trigger rating without directly referencing rating engine implementation details.

## 3.22 Rating Integration Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 907-911 (Save and Rate button handler)

**Secondary Location:** ctl_WorkflowMgr_Quote_WCP.ascx.vb Lines 375-445 (RateWasRequested method)

**External Dependencies:** NA
