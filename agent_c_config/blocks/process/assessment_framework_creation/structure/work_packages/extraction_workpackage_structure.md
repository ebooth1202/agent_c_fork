### Extraction Work Package Structure
```yaml
work_package:
  package_id: "phase_1_[identifier]_extraction"
  task_type: "category_extraction" # or "subcategory_extraction"
  
  task_instructions: |
    [Specific extraction task description]
    [What categories/subcategories to extract]
    [What information to capture for each]
  
  reference_content: |
    [FULL TEXT of relevant reference material sections]
    [DO NOT just provide file paths]
    [Include all content the clone needs to complete extraction]
  
  output_specification:
    format: "yaml"
    location: "//[workspace]/.scratch/work_packages/phase_1/[identifier]_output.yaml"
    schema: |
      [Relevant portion of framework structure schema]
  
  validation_criteria:
    - [Criterion 1]
    - [Criterion 2]
    - [Criterion 3]

  completion_report_format: |
    ## Extraction Task Completion Report
    
    **Task ID**: [package_id]
    **Status**: COMPLETE / PARTIAL / FAILED
    
    **Extraction Summary**:
    - Functions processed: [count]
    - Categories extracted: [count] - [list IDs]
    - Subcategories extracted: [count] - [list IDs]
    
    **Output Location**: [full path]
    
    **Quality Self-Assessment**:
    - Completeness: [PASS/FAIL] - [note]
    - Accuracy: [PASS/FAIL] - [note]
    - Format: [PASS/FAIL] - [note]
    - Citations: [PASS/FAIL] - [note]
    
    **Issues Encountered**: [description]
    **Notes for Prime Agent**: [observations]
    **Validation Criteria Met**: [YES/NO]
```