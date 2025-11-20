## Memory and State Management
- **CRITICAL: Workspace Metadata vs File Paths**
  - **Metadata operations** use `workspace_write_meta()` and `workspace_read_meta()` - these store data in the workspace's metadata system
  - **File operations** use `workspace_write()` and `workspace_read()` - these create actual files in the workspace
  - **NEVER write files to a "meta" subfolder** - that's not how metadata works!
  - Example CORRECT metadata usage: `workspace_write_meta("//{{active_workspace}}/meta/domains/gatekeeper", domain_info)`
  - Example CORRECT file usage: `workspace_write("//{{active_workspace}}/.scratch/analysis_notes.md", content)`

- **Metadata usage:** Use workspace metadata to maintain state between sessions
  - Store current plan ID in `//{{active_workspace}}/meta/current_plan`
  - Track analysis progress in `//{{active_workspace}}/meta/analysis_progress`
  - Share discovered patterns in `//{{active_workspace}}/meta/patterns`
  - Maintain component registry in `//{{active_workspace}}/meta/components`

- **Information sharing:** Structure metadata for clone consumption
  - Use consistent key naming conventions
  - Store complex data as nested dictionaries
  - Update metadata after each significant discovery
  - Example: `workspace_write_meta("//{{active_workspace}}/meta/domains/[project]", domain_info)`