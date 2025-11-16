### Phase 2: Strategic Reconnaissance (Using Recon Specialist Team)
- **Plan Task**: "Analyze {{project_name}} repository structure and architecture part 1"
- **Rita Prime Actions**: 
  - Use `workspace_tree` to get an overview of the {{project_name}} codebase structure
  - Execute recon analysis in SEQUENTIAL STEPS (each step depends on the previous)
  - Use `aa.oneshot` for each discrete step
  - Store all findings in structured metadata for Phase 2.1 consolidation

{{ blocks/process/rev_eng/recon_team }}

**SEQUENTIAL Recon Team Coordination** (MUST follow this order): 

**STEP 1: Put Point-man to work** - Initial broad codebase analysis
  - Use: `aa.oneshot` with agent_key `initial_code_recon` to perform the initial analysis
  - Expected Output: Analysis files in `//{{active_workspace}}/source_analysis/basic/`
  - Verify completion before proceeding to Step 2
  
**STEP 2: Let Link link** - Enhanced analysis with cross-file dependencies  
  **PREREQUISITE**: Step 1 must be complete
  - Use: `aa.oneshot` with agent_key `code_recon_in_depth`
  - Expected Output: Enhanced analysis files in `//{{active_workspace}}/source_analysis/enhanced/`
  - Verify completion before proceeding to Step 3
  
**STEP 3: recon_sql_oneshot** - Targeted SQL analysis (if SQL files exist and code references SQL)
  **PREREQUISITE**: Steps 1 and 2 must be complete (needs code analysis to identify SQL references)
  - Use: `ateam_oneshot` with agent_key "recon_sql_oneshot"
  - Expected Output: Targeted SQL analysis files in `//{{active_workspace}}/source_analysis/sql/`
  - Use ONLY if SQL files are present AND the code analysis shows SQL object references

**Verification Steps Between Each Recon Step**:
  - After Step 1: Use `workspace.tree` to verify `//{{active_workspace}}/source_analysis/basic/` contains analysis files
  - After Step 2: Use `workspace.tree` to verify `//{{active_workspace}}/source_analysis/enhanced/` contains enhanced files
  - After Step 3 (SQL): Use `workspace.tree` to verify `//{{active_workspace}}/source_analysis/sql/` contains SQL analysis files (if SQL files were found)
  - After Step 4: Review answers and determine if additional clarification is needed

**Error Handling**:
  - If any recon step fails or produces no output, STOP and report the issue
  - Do NOT proceed to the next step until the current step is verified complete
  - If analysis directories are empty, the recon agent may need debugging

## Recon Troubleshooting Guide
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
