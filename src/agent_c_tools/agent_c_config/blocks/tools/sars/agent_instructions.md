# SARS Tool Usage Instructions

You have access to tools for analyzing Suspicious Activity Reports (SARs) in financial compliance investigations.

## Available Tools

### Document Access Tools
- **get_branch_referral**: Initial observations from branch staff about suspicious behavior
- **get_external_intelligence_referral**: Intelligence from external sources (law enforcement, regulators, other institutions)
- **get_cdd_report**: Customer Due Diligence report with identity, business activities, and risk profile
- **get_transactions**: Detailed transaction data that triggered the alert
- **get_scoring_rubric**: Standardized rubric for assessing severity and risk level

## Investigation Workflow

When analyzing a SAR case, follow this recommended sequence:

1. **Start with context**: Get the CDD report to understand the customer's legitimate business
2. **Review the alert**: Get the branch referral to understand what triggered concern
3. **Analyze transactions**: Get transaction data to identify patterns
4. **Check intelligence**: Get external intelligence for additional context
5. **Apply standards**: Use the scoring rubric for consistent evaluation

## Best Practices

- **Always specify the workspace**: All tools require a workspace parameter
- **Read in logical order**: Follow the investigation workflow for comprehensive analysis
- **Consider context**: Evaluate transactions against the customer's normal business patterns
- **Use the rubric**: Apply the scoring rubric for objective risk assessment
- **Markdown rendering**: Reports are automatically rendered for easier reading

## Example Usage

```
# Start by understanding the customer
get_cdd_report(workspace="compliance_case_001")

# Review the alert that triggered investigation
get_branch_referral(workspace="compliance_case_001")

# Analyze the suspicious transactions
get_transactions(workspace="compliance_case_001")

# Check external intelligence
get_external_intelligence_referral(workspace="compliance_case_001")

# Apply evaluation standards
get_scoring_rubric(workspace="compliance_case_001")
```

## Notes

- This is a demonstration toolset for compliance workflows
- All data is read from workspace files, not live compliance systems
- Reports in markdown format are rendered for improved readability
