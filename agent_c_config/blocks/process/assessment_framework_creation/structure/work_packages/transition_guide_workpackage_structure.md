### Transition Guide Work Package
```yaml
work_package:
  package_id: "phase_4_[category]_[subcategory]_transition"
  task_type: "transition_guide_development"
  
  task_instructions: |
    Create transition guides for ALL five maturity level progressions
    (0→1, 1→2, 2→3, 3→4, 4→5) for the provided subcategory.
    
    Each transition must include all five required sections:
    - 🎯 Capability Target
    - ✅ Behavioral Prerequisites  
    - 📋 Actions to Build Capability
    - 📄 Minimum Viable Artifacts
    - 🎓 Success Criteria
    
    Content must be specific to this subcategory (not generic).
    Focus on DOING, not HAVING.
    Build progressively on prior level accomplishments.
  
  subcategory_context: |
    Category: [ID and Title]
    Category Description: [...]
    Category Key Concepts: [...]
    
    Subcategory: [ID and Title]
    Subcategory Description: [...]
    Subcategory Key Concepts: [...]
  
  assessment_context: |
    [Assessment questions and evidence for this subcategory]
  
  dependency_context: |
    [Dependencies affecting this subcategory]
  
  maturity_scale_reference: |
    [Full maturity scale 0-5 definitions]
  
  transition_logic_reference: |
    [Progression principles for each level]
  
  output_specification:
    format: "yaml"
    location: "//[workspace]/.scratch/work_packages/phase_4/[category]_[subcategory]_transition_output.yaml"
    schema: |
      subcategory:
        id: "[SUBCAT-ID]"
        title: "[from framework.yaml]"
        
        transitions:
          - from_level: 0
            to_level: 1
            capability_target: "[1-2 sentences, present tense]"
            prerequisites:
              - "[Observable condition or 'None (starting point)']"
            actions:
              - "[Concrete, sequenced action]"
            artifacts:
              - "[Tangible proof point]"
            success_criteria: "[3-5 sentences, observable outcomes]"
          
          [Repeat for levels 1→2, 2→3, 3→4, 4→5]
  
  validation_criteria:
    - All five transitions documented (0→1 through 4→5)
    - Each transition has all five required sections
    - Content is specific to subcategory (not generic)
    - Actions are concrete and actionable
    - Artifacts are minimum viable proof points
    - Success criteria are observable
    - Progression logic is maintained

  completion_report_format: |
    ## Transition Guide Completion Report
    
    **Task ID**: [package_id]
    **Status**: COMPLETE / PARTIAL / FAILED
    
    **Development Summary**:
    - Subcategory: [ID and Title]
    - Transitions created: [count, should be 5]
    - Total actions specified: [count across all transitions]
    - Total artifacts identified: [count across all transitions]
    
    **Output Location**: [full path]
    
    **Quality Self-Assessment**:
    - Completeness (5×5): [PASS/FAIL] - [note]
    - Specificity: [PASS/FAIL] - [note]
    - Actionability: [PASS/FAIL] - [note]
    - Progression logic: [PASS/FAIL] - [note]
    
    **Issues Encountered**: [description]
    **Validation Criteria Met**: [YES/NO]
```