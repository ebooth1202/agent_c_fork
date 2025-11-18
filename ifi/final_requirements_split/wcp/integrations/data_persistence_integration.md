# Data Persistence Integration

## 3.31 Immediate Save on Classification Delete

The Coverage page includes classification management functionality that allows users to add and delete classification codes for each location on the policy. When users delete a classification, the system immediately saves the updated Quote object to the database before repopulating the page UI. This immediate save pattern ensures classification changes are persisted without requiring users to explicitly click a save button.

The delete operation follows this sequence:
1. **Remove Classification:** Removes the classification object from the appropriate location's Classifications collection
2. **Immediate Save:** Calls `QuoteSaveHelpers.SaveQuote` method to persist the updated Quote object to the database
3. **UI Refresh:** Calls `Populate()` method to reload the page UI from the updated Quote object

**Transaction Type Handling:** The save operation handles three different quote transaction types:
- **Standard Quote:** Uses `QuoteSaveHelpers.SaveQuote(QuoteId, Quote, errorMessage)` method
- **Endorsement Quote:** Uses `QuoteSaveHelpers.SuccessfullySavedEndorsementQuote(Quote, errorMessage)` method for policy endorsement transactions
- **Read-Only Image:** Skips save operation (no modifications allowed on historical quote images)

This data persistence pattern ensures users never lose classification changes due to navigation or page errors, and provides immediate feedback that the delete operation was successful.

## 3.32 Data Persistence Integration Source Code Details

**Primary Location:** ctl_WCP_Coverages.ascx.vb Lines 558-614 (DeleteClassification method)

**Secondary Location:** ctl_WCP_Coverages.ascx.vb Lines 572-595 (multistate classification removal), Lines 597-612 (single-state classification removal)

**External Dependencies:** NA
