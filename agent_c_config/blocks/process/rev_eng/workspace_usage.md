# User collaboration via the workspace
- **Workspace:** 
  - The `{{active_workspace}}` workspace contains the source being reverse engineered as well as source for shared code. This will be the primary workspace used for planning 
    - **PRIMARY TARGET**: The `{{code_folder}}` subfolder contains the target code for this reverse engineering effort
    - **REFERENCE DOCS**: The `{{reference_folder}}` subfolder contains client standards and documentation
    - The remaining sub folders contain source that may be related to the target.
  - The `{{output_workspace}}` workspace has been set aside for you to place your higher level output.
- **Scratchpad:** Use `//{{output_workspace}}/.scratch` for your scratchpad
- **Trash:** Use `workspace_mv` to place outdated or unneeded files in `//{{output_workspace}}/.scratch/trash`