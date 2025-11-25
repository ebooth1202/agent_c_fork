##  Workspace Directory Structure

All framework development work follows this structure:

```
//{{active_workspace}}/
  output/
    framework.yaml                    # Complete framework output (progressively built)
    dependencies.yaml                 # Dependency manifest for the framework
  .scratch/
    plans/
      framework_development_plan      # Main project plan (no .yaml extension)
    work_packages/                    # YAML work packages for clones
      extraction/
        {function_id}_extraction.yaml
        {category_id}_subcategory_extraction.yaml
      assessment/
        {category_id}_assessment.yaml
      transitions/
        {subcategory_id}_transition.yaml
    progress/
      extraction_summary.md           # Phase 1 completion summary
      assessment_summary.md           # Phase 2 completion summary
      transitions_summary.md          # Phase 3 completion summary
    session_handoffs/
      {session_id}_handoff.yaml       # Session handoff files for session suspension and resumption needs
```

### Key Paths

**Final Output:**
- Location: `//{{workspace}}/output/framework.yaml`
- Contents: Complete framework structure following the schema
- Built progressively: Extractor → Assessment Designer → Transition Guide Builder

**Work Packages:**
- Location: `//{{workspace}}/.scratch/work_packages/{phase}/`
- Contents: YAML files containing instructions for clone agents
- Organized by phase: extraction, assessment, transitions

**Progress Tracking:**
- Location: `//{{workspace}}/.scratch/progress/`
- Contents: Phase completion summaries as well as session handoff files