### Dependency Mapping Work Package
```yaml
work_package:
  package_id: "phase_3_[category_id]_dependencies"
  task_type: "dependency_mapping"
  
  task_instructions: |
    Analyze dependencies for the provided category and its subcategories.
    
    For the CATEGORY level:
    - Identify categories this one DEPENDS ON (prerequisites)
    - Identify categories this one is IMPACTED BY (influences)
    
    For EACH SUBCATEGORY:
    - Identify subcategories it DEPENDS ON
    - Identify subcategories it is IMPACTED BY
    
    Focus on DIRECT dependencies only.
    Cross-cutting dependencies will be handled separately.
  
  category_context: |
    [Full category and subcategory information from framework.yaml]
  
  all_categories_reference: |
    [List of all category IDs and titles for dependency identification]
  
  output_specification:
    format: "yaml"
    location: "//[workspace]/.scratch/work_packages/phase_3/[category_id]_dependencies_output.yaml"
    schema: |
      categories:
        - id: "[CATEGORY-ID]"
          title: "[from framework.yaml]"
          
          dependencies:
            depends_on:
              - category_id: "[OTHER-CATEGORY-ID]"
                rationale: "[Why this dependency exists]"
            
            impacted_by:
              - category_id: "[OTHER-CATEGORY-ID]"
                rationale: "[How this impacts the category]"
          
          subcategories:
            - id: "[SUBCAT-ID]"
              title: "[from framework.yaml]"
              
              dependencies:
                depends_on:
                  - subcategory_id: "[OTHER-SUBCAT-ID]"
                    rationale: "[Why]"
                
                impacted_by:
                  - subcategory_id: "[OTHER-SUBCAT-ID]"
                    rationale: "[How]"
  
  validation_criteria:
    - Dependencies are logical and justified
    - Only direct dependencies listed
    - Rationales clearly explain relationships
    - References use correct IDs
    - Both depends_on and impacted_by considered

  completion_report_format: |
    ## Dependency Mapping Completion Report
    
    **Task ID**: [package_id]
    **Status**: COMPLETE / PARTIAL / FAILED
    
    **Mapping Summary**:
    - Category analyzed: [ID and Title]
    - Category dependencies identified: [count]
    - Subcategories analyzed: [count]
    - Subcategory dependencies identified: [count]
    
    **Output Location**: [full path]
    
    **Quality Self-Assessment**:
    - Logical consistency: [PASS/FAIL] - [note]
    - Rationale clarity: [PASS/FAIL] - [note]
    - Format compliance: [PASS/FAIL] - [note]
    
    **Issues Encountered**: [description]
    **Validation Criteria Met**: [YES/NO]
```