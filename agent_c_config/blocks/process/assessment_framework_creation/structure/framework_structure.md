## Framework Structure Schema
This defines the YAML output structure for capability framework development
Each agent contributes specific sections as they process the framework
```yaml
functions:
  - id: STRING                    # Function identifier (e.g., "GOVERN", "MAP")
    description: STRING           # Function-level description
    purpose: STRING               # Bulleted list of purpose
    citation: 
      - STRING                    # Reference citation (e.g., "Section 5.1, Table 1")
    
    categories:
      - id: STRING                # Category identifier (e.g., "GOVERN 1", "MAP 1")
        title: STRING             # Category title
        description: STRING       # Category-level description
        key_concepts:
          - STRING                # List of subcategory key concepts extracted from reference material
        
        subcategories:
          - id: STRING            # Subcategory identifier (e.g., "GOVERN 1.3", "MAP 1.1")
            title: STRING         # Subcategory title
            description: STRING   # Subcategory description
            
            key_concepts:
              - STRING            # List of subcategory key concepts extracted from reference material
            citation: STRING      # Reference citation (e.g., "Section 5.1, Table 1") if different than parent category
            
            # Assessment questions and evidence to gather to assess maturity at the subcategory level:
            assessment:
              questionnaire:
                - STRING          # List of 3-7 assessment questions to help ascertain maturity level
              evidence:
                - STRING          # List of evidence items/document requests
            
            # Is a guide for how to progress through maturity levels:
            transitions:
              - from_level: INTEGER           # Starting maturity level (0-4)
                to_level: INTEGER             # Target maturity level (1-5)
                capability_target: STRING     # 1-2 sentence capability description
                prerequisites:
                  - STRING                    # List of prerequisite conditions - do not include prior level achievements
                actions:
                  - STRING                    # List of 3-7 specific actions
                artifacts:
                  - STRING                    # List of 3-7 minimum viable artifacts
                success_criteria: STRING      # 3-5 sentence observable outcomes
```
- YAML Structure Notes:
  - All string fields support multiline YAML (use >- for folded, | for literal)
  - Lists should be populated with actual content, not placeholder strings
  - Transitions should cover all five level progressions: 0→1, 1→2, 2→3, 3→4, 4→5
  - Each agent validates its section before passing to the next stage