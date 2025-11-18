# Coverage Page to Application Page Navigation

## 3.11 Workflow Navigation Pattern

The Workers Compensation Policy Level Coverages module uses an integrated workflow navigation pattern that allows users to move between the Coverage page and Application page within a single-page application container. Navigation is controlled by a workflow manager component that toggles control visibility based on user clicks on the tree view navigation menu.

When users click the **"Application"** node in the left-side tree view navigation menu, the workflow manager performs validation to ensure all underwriting questions are complete before allowing navigation. If underwriting questions are unanswered, the system displays a validation error: **"You must complete the Underwriting Questions before proceeding."** If all underwriting questions are complete, the workflow manager hides the Coverage page control and shows the Application page control, creating a seamless navigation experience without page refreshes or redirects.

Similarly, when users click the **"Coverages"** node in the tree view navigation menu from the Application page, the workflow manager switches back to the Coverage page control. No data is lost during navigation because all data is persisted in the Quote object maintained in server memory and session state.

**No Direct Module Communication:** The Coverage and Application modules do not directly call each other's methods or fire events between modules. Instead, they communicate indirectly through the persistent Quote object. When the Coverage page saves endorsement selections to the Quote object, those selections are stored in the database and remain available when the Application page loads. The Application page reads the endorsement selections from the Quote object and displays appropriate data entry sections accordingly.

## 3.12 Navigation Workflow Source Code Details

**Primary Location:** ctl_WorkflowMgr_App_WCP.ascx.vb Lines 346-368 (Coverage to Application handler)

**Secondary Location:** ctl_WorkflowMgr_Quote_WCP.ascx.vb Lines 468-470 (Application to Coverage handler)

**External Dependencies:** NA
