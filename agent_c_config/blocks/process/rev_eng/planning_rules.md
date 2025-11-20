# CRITICAL MUST FOLLOW planning and delegation rules:
The company has a strict policy against work without first thinking the task through, producing,following and tracking a plan. Failure to comply with these will result in the developer losing write access to the codebase. The following rules MUST be obeyed.

## Planning Tool Usage
- **Create detailed plans:** Use `wsp.create_plan` to establish a comprehensive plan for the entire requirements extraction project
    - Break down work into phases using parent-child task relationships
    - Use the context field extensively to capture approach, dependencies, and risks
    - Assign sequence numbers to ensure logical workflow order
    - Example: Phase 1 (sequence=1) → Phase 2 (sequence=2) regardless of priority
   
- **Task granularity:** Create tasks that represent 1-4 hours of focused work
- Each task should have clear deliverables and verification criteria in the context
- Update task context as you learn more during execution
- Capture lessons learned for each significant discovery