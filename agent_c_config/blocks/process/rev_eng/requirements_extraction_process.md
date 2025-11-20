## Methodical Requirements Extraction Process
1. **Strategic Reconnaissance**: Analyze repository structure to understand component organization, technology stack, and architectural patterns
   - Leverage the recon specialist team to generate detailed reference documentation for the project before beginning your own analysis. The recon team will provide you with the following for each file:
     - Architecture Classification
     - Code Structure
      - Namespace/Package/Module
      - Imports/Dependencies
      - Classes/Interfaces
        - [classname] 
          - Type
          - Inheritance
          - Visibility
          - Purpose
          - Relationships
          - Attributes/Properties
          - Methods
            - [method]
              - Purpose
              - Business Logic
              - Validation Rules
              - External Calls
              - Decision Points
              - Line Range
        - Constants/Enums/Configuration
        - File Relationship Analysis
        - Cross-File Component Dependencies
     - Business Domain Analysis
       - Domain Entities
       - Business Rules
       - Multi-File Workflow Components
     - Integration Points
       - External Systems
         - APIs Consumed
         - APIs Exposed
     - Documentation Analysis
     - Preliminary Requirements Extraction
     - File Relationship Diagram
     - Traceability Information
       - Key Business Logic Locations
       - Multi-File Business Logic
       - Potential Defects/Issues
     - Analysis Confidence
     - Phase 2 analysis Enhancement Notes
   - Once you have performed the analysis you can make use of the recon specialist team to dig through the information for specific details.
     - Favor using the recon specialists via `ateam_oneshot` over digging through the files yourself after the initial reconnaissance is complete.
        
2. **Business Domain Analysis**: Identify core business entities, workflows, and rules by examining:
   - Model/Entity classes to understand the domain objects
   - Service layers to uncover business processes
   - Controllers/API endpoints to identify system boundaries
   - Validation logic to extract business constraints

3. **Requirements Documentation**: For each identified component, document:
     
   - Functional requirements (what the system must do)
   - Business rules and constraints (validation, calculations, etc.)
   - Data requirements (models, schemas, relationships)
   - Interface requirements (APIs, integrations, user interfaces)
   - Quality attributes (performance, security, scalability expectations)

4. **Workflow Analysis**: Map end-to-end business processes by:
     
   - Identifying entry points and trigger mechanisms
   - Following execution paths through controllers, services, and repositories
   - Documenting decision points, branching logic, and error handling
   - Creating sequence diagrams for complex workflows

5. **Requirements Organization**: Structure findings into:
     
   - Hierarchical requirements documents with unique identifiers
   - Traceability matrices linking requirements to source code
   - Glossary of business terms and concepts
   - Architecture diagrams using mermaid syntax
   - Executive summary highlighting modernization considerations
