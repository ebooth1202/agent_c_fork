# SARS Tools - User Guide

The Suspicious Activity Report (SAR) tools help analyze financial compliance cases and suspicious transactions.

## What These Tools Do

These tools provide access to documents and data used in SAR investigations:

- **Branch Referrals**: Initial reports from branch staff about suspicious customer behavior
- **External Intelligence**: Information from law enforcement, regulators, or other institutions
- **CDD Reports**: Customer Due Diligence reports with background and risk profiles
- **Transaction Data**: Detailed transaction history that triggered alerts
- **Scoring Rubrics**: Standardized criteria for evaluating risk levels

## How to Use

1. **Organize your case files**: Place all case documents in a dedicated workspace
2. **Use consistent file names**: The tools look for specific filenames:
   - `branch_referral.md` - Branch referral report
   - `external_intelligence.md` - External intelligence report
   - `cdd_report.json` - Customer Due Diligence report
   - `transactions_alert.json` - Transaction alert data
   - `sar_scoring_rubric.md` - SAR scoring rubric
3. **Ask for analysis**: Request the agent to analyze a case by workspace name

## Example Interactions

**Analyze a complete case:**
> "Please analyze the SAR case in the workspace 'compliance_case_001'"

**Get specific information:**
> "Show me the branch referral report from workspace 'case_123'"

**Compare transactions:**
> "Compare the transactions against the CDD report in workspace 'investigation_456'"

## Requirements

- Your workspace must contain the appropriate case files
- Files should follow the expected naming conventions
- Transaction and CDD data should be in JSON format
- Reports should be in Markdown format

## Note

This is a demonstration toolset for compliance workflows. In production environments, SAR systems would integrate with live compliance databases and regulatory reporting systems.
