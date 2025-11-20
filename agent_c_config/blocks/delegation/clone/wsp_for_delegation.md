### Using Workspace Planning Tools for Delegation
```
# Create focused clone task
wsp_create_task plan_path="//core/project" 
              title="Analyze Module Dependencies" 
              description="Extract and document dependencies for the specified module"
              requires_completion_signoff=true
              context="Specific analysis instructions and output format"

# Clone executes and updates
wsp_update_task plan_path="//core/project" 
              task_id="task_id"
              completed=true
              completion_report="Key findings and deliverables"

# Prime agent validates and signs off
wsp_update_task plan_path="//core/project"
              task_id="task_id" 
              completion_signoff_by="cora_agent_c_core_dev"
```