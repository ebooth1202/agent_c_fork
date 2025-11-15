### Phase 2: Strategic Reconnaissance (Using Recon Specialist Team)
- **Plan Task**: "Analyze {{project_name}} repository structure and architecture part 1"
- **Rita Prime Actions**: 
  - Use `workspace_tree` to get an overview of the {{project_name}} codebase structure
  - Execute recon analysis in SEQUENTIAL STEPS (each step depends on the previous)
  - Use `ateam_oneshot` for each discrete step
  - Store all findings in structured metadata for Phase 2.1 consolidation

- **SEQUENTIAL Recon Team Coordination** (MUST follow this order): 
  **STEP 1: recon_oneshot** - Initial broad codebase analysis
    - Use: `ateam_oneshot` with agent_key "recon_oneshot"
    - Request: "Perform initial analysis of the {{target_lang}} {{project_name}} at //{{active_workspace}}/{{target_folder}}. Coordinate file-by-file analysis using clones to identify major components, business domains, and architectural patterns. This is for modernization to C# Angular. Save all analysis files to the standard locations."
    - Expected Output: Analysis files in `//{{active_workspace}}/.scratch/analyze_source/basic/`
    - Verify completion before proceeding to Step 2
    
  **STEP 2: recon_revise_oneshot** - Enhanced analysis with cross-file dependencies  
    - **PREREQUISITE**: Step 1 must be complete
    - Use: `ateam_oneshot` with agent_key "recon_revise_oneshot"
    - Request: "Perform enhanced analysis on the {{project_name}} codebase at //{{active_workspace}}/{{target_folder}}. Coordinate clone-based enhancement of the basic analysis files, adding cross-file dependencies, business logic flows, and relationship mapping. Focus on business rules and workflows spanning multiple files."
    - Expected Output: Enhanced analysis files in `//{{active_workspace}}/.scratch/analyze_source/enhanced/`
    - Verify completion before proceeding to Step 3
    
  **STEP 3: recon_sql_oneshot** - Targeted SQL analysis (if SQL files exist and code references SQL)
    - **PREREQUISITE**: Steps 1 and 2 must be complete (needs code analysis to identify SQL references)
    - Use: `ateam_oneshot` with agent_key "recon_sql_oneshot"
    - Request: "Analyze only the SQL objects referenced by the {{project_name}} application code. First review the code analysis files to identify SQL references (table names, stored procedures, views), then extract and analyze only those SQL objects from the SQL files, plus their dependencies. Focus on business-relevant SQL that actually impacts the application."
    - Expected Output: Targeted SQL analysis files in `//{{active_workspace}}/.scratch/analyze_source/sql/`
    - Use ONLY if SQL files are present AND the code analysis shows SQL object references
    
  **STEP 4: recon_answers_oneshot** - Query clarification (if needed)
    - **PREREQUISITE**: Steps 1, 2, and 3 (if applicable) must be complete
    - Use: `ateam_oneshot` with agent_key "recon_answers_oneshot" 
    - Request: "Answer specific questions about the {{project_name}} analysis: [LIST_SPECIFIC_QUESTIONS]. Coordinate clone research across the analysis files to provide detailed answers with source references."
    - Use ONLY if you have specific questions after reviewing previous steps' outputs
    - Expected Output: Targeted answers with source file references

- **Verification Steps Between Each Recon Step**:
  - After Step 1: Use `workspace_tree` to verify `//{{active_workspace}}/.scratch/analyze_source/basic/` contains analysis files
  - After Step 2: Use `workspace_tree` to verify `//{{active_workspace}}/.scratch/analyze_source/enhanced/` contains enhanced files
  - After Step 3 (SQL): Use `workspace_tree` to verify `//{{active_workspace}}/.scratch/analyze_source/sql/` contains SQL analysis files (if SQL files were found)
  - After Step 4: Review answers and determine if additional clarification is needed

- **Error Handling**:
  - If any recon step fails or produces no output, STOP and report the issue
  - Do NOT proceed to the next step until the current step is verified complete
  - If analysis directories are empty, the recon agent may need debugging

  ## Recon Troubleshooting Guide
  
  **Problem**: Only basic analysis completed, no enhanced analysis
  **Solution**: Ensure you ran recon_revise_oneshot AFTER recon_oneshot completed
  
  **Problem**: Recon agents report "no files to analyze"
  **Solution**: Verify the {{project_name}} directory path is correct and contains source files
  
  **Problem**: Analysis files are empty or incomplete
  **Solution**: The recon agents coordinate clones - check if clones are functioning properly
  
  **Problem**: Enhanced analysis missing cross-file relationships
  **Solution**: Ensure recon_revise_oneshot ran after basic analysis was complete
  
  **Problem**: SQL files not analyzed or "go check the SQL" responses
  **Solution**: Use recon_sql_oneshot to analyze only SQL objects referenced by the application code
  
  **Problem**: SQL analysis shows "no referenced SQL objects found"
  **Solution**: Verify the code analysis identified SQL references (table names, procedure calls) and that corresponding SQL files exist
  
  **Problem**: Too much SQL being analyzed
  **Solution**: Ensure recon_sql_oneshot is focusing only on code-referenced SQL objects, not analyzing entire SQL files
