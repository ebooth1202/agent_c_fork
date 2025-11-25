### Framework Development Work Package
```yaml
work_package:
  package_id: "phase_2_[category_id]_framework"
  task_type: "framework_development"
  
  task_instructions: |
    Develop assessment framework for the provided category and its subcategories.
    
    For the CATEGORY level:
    - Specify 3-7 document requests (artifacts to request from assessed organization)
    
    For EACH SUBCATEGORY:
    - Develop 3-7 assessment questions using funnel approach
    - Identify 3-7 evidence items to observe/verify
    
    Questions should enable differentiation across maturity levels 0-5.
    Evidence items should be specific, observable, and verifiable.
  
  category_context: |
    [FULL extraction of category and all subcategories from categories.yaml]
    
    Category ID: [...]
    Category Title: [...]
    Category Description: [...]
    Category Key Concepts: [...]
    
    Subcategories:
    [Full list with descriptions and key concepts]
  
  maturity_scale_reference: |
    [Full maturity scale 0-5 definitions]
  
  assessment_methodology_reference: |
    [Reference to funnel approach and question design principles]
  
  output_specification:
    format: "yaml"
    location: "//[workspace]/.scratch/work_packages/phase_2/[category_id]_framework_output.yaml"
    schema: |
      categories:
        - id: "[CATEGORY-ID]"
          title: "[from Phase 1]"
          description: "[from Phase 1]"
          key_concepts: [from Phase 1]
          
          document_requests:
            - "[Document/artifact description]"
          
          subcategories:
            - id: "[SUBCAT-ID]"
              title: "[from Phase 1]"
              description: "[from Phase 1]"
              key_concepts: [from Phase 1]
              
              assessment:
                questionnaire:
                  - "[Assessment question]"
                
                evidence:
                  - "[Observable indicator or artifact]"
  
  validation_criteria:
    - 3-7 assessment questions per subcategory
    - Questions follow funnel approach progression
    - Questions enable maturity level differentiation
    - Evidence items are specific and observable
    - Document requests are relevant and practical
    - Output follows YAML schema exactly

  completion_report_format: |
    ## Framework Development Completion Report
    
    **Task ID**: [package_id]
    **Status**: COMPLETE / PARTIAL / FAILED
    
    **Development Summary**:
    - Category processed: [ID and Title]
    - Subcategories processed: [count and IDs]
    - Total questions developed: [count]
    - Total evidence items identified: [count]
    - Document requests specified: [count]
    
    **Output Location**: [full path]
    
    **Quality Self-Assessment**:
    - Question quality: [PASS/FAIL] - [note]
    - Funnel approach: [PASS/FAIL] - [note]
    - Evidence specificity: [PASS/FAIL] - [note]
    - Format compliance: [PASS/FAIL] - [note]
    
    **Issues Encountered**: [description]
    **Recommendations**: [suggestions for prime agent]
    **Validation Criteria Met**: [YES/NO]
```