"""
Process Management Tools

Provides tools for agents to follow defined processes with progressive disclosure
and selective rendering.
"""
from typing import Optional, Dict, Any, List, TYPE_CHECKING
from datetime import datetime

from agent_c.tools import agentc_tool, Toolset
from agent_c.models.process import ProcessDefinition
from agent_c.models.process.instance import ProcessInstance
from agent_c.models.process.step import StepStatus, StepType
from agent_c.util.registries.process_registry import ProcessRegistry
from agent_c.util.string import platform_timestamp

from .block_renderer import ProcessBlockRenderer
from .state_machine_bridge import ProcessStateMachineBridge

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext


class ProcessTools(Toolset):
    """
    Tools for managing and following structured processes.
    
    Processes provide a way to guide agents through multi-step workflows with
    state management, conditional branching, and subprocess support.
    """
    
    name = "process"
    prefix_tool_names = True
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._active_processes_key = "active_process_instances"
    
    def _get_active_processes(self, context: 'InteractionContext') -> Dict[str, ProcessInstance]:
        """Get active process instances from chat session metadata."""
        if self._active_processes_key not in context.chat_session.metadata:
            context.chat_session.metadata[self._active_processes_key] = {}
        return context.chat_session.metadata[self._active_processes_key]
    
    def _save_process_instance(self, context: 'InteractionContext', instance: ProcessInstance) -> None:
        """Save a process instance to chat session metadata."""
        active_processes = self._get_active_processes(context)
        active_processes[instance.instance_id] = instance.model_dump()
        context.chat_session.metadata[self._active_processes_key] = active_processes
    
    def _load_process_instance(self, context: 'InteractionContext', instance_id: str) -> Optional[ProcessInstance]:
        """Load a process instance from chat session metadata."""
        active_processes = self._get_active_processes(context)
        if instance_id not in active_processes:
            return None
        
        try:
            return ProcessInstance(**active_processes[instance_id])
        except Exception as e:
            self.logger.error(f"Failed to load process instance {instance_id}: {e}")
            return None
    
    def _get_process_definition(self, process_name: str) -> Optional[ProcessDefinition]:
        """Get a process definition from the registry."""
        return ProcessRegistry.get_template_instance(process_name)
    
    def _get_renderer(self, context: 'InteractionContext') -> ProcessBlockRenderer:
        """Get or create a block renderer for this context."""
        return ProcessBlockRenderer(context)
    
    def _get_machine_bridge(self, context: 'InteractionContext') -> ProcessStateMachineBridge:
        """Get or create a state machine bridge for this context."""
        return ProcessStateMachineBridge(context)
    
    def populate_render_variables(self, context: 'InteractionContext', data: Dict[str, Any]) -> None:
        """Add process-related variables to the rendering context."""
        active_processes = self._get_active_processes(context)
        
        # Add list of active process IDs
        data['active_process_ids'] = list(active_processes.keys())
        data['has_active_processes'] = len(active_processes) > 0
        
        # Add current step info for each active process
        for instance_id, instance_data in active_processes.items():
            try:
                instance = ProcessInstance(**instance_data)
                process_def = self._get_process_definition(instance.process_name)
                
                if process_def:
                    current_step = process_def.get_step(instance.current_step)
                    if current_step:
                        # Make current step instructions available
                        key = f"process_{instance_id}_current_step"
                        data[key] = {
                            'name': current_step.name,
                            'description': current_step.description,
                            'instructions': current_step.instructions,
                            'type': current_step.step_type,
                            'status': instance.status
                        }
            except Exception as e:
                self.logger.warning(f"Failed to add render variables for process {instance_id}: {e}")
    
    @agentc_tool()
    def list_processes(self, context: 'InteractionContext') -> str:
        """
        List all available process templates that can be started.
        
        Returns:
            A formatted list of available processes with descriptions
        """
        templates = ProcessRegistry.list_templates()
        
        if not templates:
            return "No process templates are currently available."
        
        result = ["# Available Processes\n"]
        
        for template_name in templates:
            process_def = ProcessRegistry.get_template_instance(template_name)
            if process_def:
                result.append(f"## {process_def.name}")
                if process_def.description:
                    result.append(f"{process_def.description}\n")
                result.append(f"**Steps:** {len(process_def.steps)}")
                result.append(f"**Initial Step:** {process_def.initial_step}\n")
                
                if process_def.tags:
                    result.append(f"**Tags:** {', '.join(process_def.tags)}\n")
        
        return "\n".join(result)
    
    @agentc_tool()
    async def start_process(
        self,
        context: 'InteractionContext',
        process_name: str,
        inputs: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        Start a new process instance.
        
        Args:
            process_name: Name of the process template to start
            inputs: Optional input parameters for the process
        
        Returns:
            Confirmation with process instance ID and first step details
        """
        # Get process definition
        process_def = self._get_process_definition(process_name)
        if not process_def:
            return f"Error: Process '{process_name}' not found. Use list_processes to see available processes."
        
        # Generate instance ID
        from agent_c.util.slugs import MnemonicSlugs
        instance_id = f"{process_name}_{MnemonicSlugs.generate_slug(2)}"
        
        # Create process instance
        instance = ProcessInstance(
            process_name=process_name,
            instance_id=instance_id,
            current_step=process_def.initial_step,
            status=StepStatus.IN_PROGRESS,
            inputs=inputs or {},
            started_at=platform_timestamp()
        )
        
        # Save instance
        self._save_process_instance(context, instance)
        
        # Create state machine if configured
        machine_bridge = self._get_machine_bridge(context)
        machine_name = await machine_bridge.create_machine_for_process(process_def, instance)
        if machine_name:
            self.logger.info(f"Created state machine {machine_name} for process {instance_id}")
        
        # Render overview using block renderer
        renderer = self._get_renderer(context)
        overview = await renderer.render_overview(process_def, instance)
        
        # Get initial step and render it
        initial_step = process_def.get_step(process_def.initial_step)
        step_instructions = await renderer.render_step(process_def, instance, initial_step)
        
        # Combine overview and step instructions
        result = [
            overview,
            "",
            f"## Current Step: {initial_step.name}",
            step_instructions,
            "",
            f"**Next:** Use `complete_step('{instance_id}')` when this step is done."
        ]
        
        return "\n".join(result)
    
    @agentc_tool()
    async def get_current_step(self, context: 'InteractionContext', instance_id: str) -> str:
        """
        Get details about the current step in a process.
        
        Args:
            instance_id: The process instance ID
        
        Returns:
            Current step details including instructions
        """
        # Load instance
        instance = self._load_process_instance(context, instance_id)
        if not instance:
            return f"Error: Process instance '{instance_id}' not found."
        
        # Get process definition
        process_def = self._get_process_definition(instance.process_name)
        if not process_def:
            return f"Error: Process definition '{instance.process_name}' not found."
        
        # Get current step
        current_step = process_def.get_step(instance.current_step)
        if not current_step:
            return f"Error: Step '{instance.current_step}' not found in process."
        
        # Render step instructions using block renderer
        renderer = self._get_renderer(context)
        step_content = await renderer.render_step(process_def, instance, current_step)
        
        # Build header
        result = [
            f"# Current Step: {current_step.name}",
            f"**Process:** {instance.process_name} (`{instance_id}`)",
            f"**Status:** {instance.status}",
            ""
        ]
        
        # Add rendered content
        result.append(step_content)
        result.append("")
        
        # Show step type specific info
        if current_step.step_type == StepType.DECISION:
            result.append("### Decision Branches")
            for condition, target in current_step.branches.items():
                result.append(f"- **{condition}** → {target}")
            result.append("")
        elif current_step.step_type == StepType.SUBPROCESS:
            result.append(f"### Subprocess")
            result.append(f"This step will call subprocess: `{current_step.subprocess_name}`\n")
        
        # Show progress
        total_steps = len(process_def.steps)
        completed_count = len(instance.completed_steps)
        result.append(f"**Progress:** {completed_count}/{total_steps} steps completed")
        
        if instance.completed_steps:
            result.append(f"**Completed:** {', '.join(instance.completed_steps)}")
        
        result.append(f"\n**Next:** Use `complete_step('{instance_id}')` to proceed.")
        
        return "\n".join(result)
    
    @agentc_tool()
    async def complete_step(
        self,
        context: 'InteractionContext',
        instance_id: str,
        outputs: Optional[Dict[str, Any]] = None,
        branch: Optional[str] = None
    ) -> str:
        """
        Mark the current step as complete and advance to the next step.
        
        Args:
            instance_id: The process instance ID
            outputs: Optional outputs from this step to add to context
            branch: For decision steps, which branch to take
        
        Returns:
            Confirmation and next step details, or completion message
        """
        # Load instance
        instance = self._load_process_instance(context, instance_id)
        if not instance:
            return f"Error: Process instance '{instance_id}' not found."
        
        if instance.is_completed():
            return f"Error: Process '{instance_id}' is already completed with status: {instance.status}"
        
        # Get process definition
        process_def = self._get_process_definition(instance.process_name)
        if not process_def:
            return f"Error: Process definition '{instance.process_name}' not found."
        
        # Get current step
        current_step = process_def.get_step(instance.current_step)
        if not current_step:
            return f"Error: Current step '{instance.current_step}' not found."
        
        # Mark step as completed
        if instance.current_step not in instance.completed_steps:
            instance.completed_steps.append(instance.current_step)
        
        # Update outputs
        if outputs:
            instance.outputs.update(outputs)
        
        # Determine next step
        next_step_name = None
        
        if current_step.step_type == StepType.DECISION:
            if not branch:
                return f"Error: Decision step '{current_step.name}' requires a branch parameter. Available branches: {', '.join(current_step.branches.keys())}"
            
            if branch not in current_step.branches:
                return f"Error: Invalid branch '{branch}'. Available branches: {', '.join(current_step.branches.keys())}"
            
            next_step_name = current_step.branches[branch]
        else:
            next_step_name = current_step.next_step
        
        # Get renderer for block rendering
        renderer = self._get_renderer(context)
        
        # Check if process is complete
        if not next_step_name:
            instance.status = StepStatus.COMPLETED
            instance.completed_at = platform_timestamp()
            self._save_process_instance(context, instance)
            
            # Cleanup state machine
            machine_bridge = self._get_machine_bridge(context)
            await machine_bridge.cleanup_machine(instance)
            
            # Render completion block
            completion_content = await renderer.render_completion(process_def, instance)
            
            result = [
                completion_content,
                "",
                f"Use `get_process_status('{instance_id}')` to see full details."
            ]
            
            return "\n".join(result)
        
        # Move to next step
        next_step = process_def.get_step(next_step_name)
        if not next_step:
            instance.status = StepStatus.FAILED
            instance.error_message = f"Next step '{next_step_name}' not found"
            self._save_process_instance(context, instance)
            return f"Error: Next step '{next_step_name}' not found in process definition."
        
        # Transition state machine
        machine_bridge = self._get_machine_bridge(context)
        await machine_bridge.transition_machine(instance, current_step.name, next_step_name)
        
        # Update machine context with new outputs
        if outputs:
            await machine_bridge.update_machine_context(instance, outputs)
        
        instance.current_step = next_step_name
        self._save_process_instance(context, instance)
        
        # Render next step
        next_step_content = await renderer.render_step(process_def, instance, next_step)
        
        # Build result
        result = [
            f"# Step Completed: {current_step.name} ✓",
            f"**Process:** {instance.process_name} (`{instance_id}`)",
            "",
            f"## Next Step: {next_step.name}",
            next_step_content,
            ""
        ]
        
        # Show progress
        total_steps = len(process_def.steps)
        completed_count = len(instance.completed_steps)
        result.append(f"**Progress:** {completed_count}/{total_steps} steps completed")
        
        result.append(f"\n**Next:** Use `complete_step('{instance_id}')` when ready to proceed.")
        
        return "\n".join(result)
    
    @agentc_tool()
    def get_process_status(self, context: 'InteractionContext', instance_id: str) -> str:
        """
        Get the full status and details of a process instance.
        
        Args:
            instance_id: The process instance ID
        
        Returns:
            Complete process status including all steps and progress
        """
        # Load instance
        instance = self._load_process_instance(context, instance_id)
        if not instance:
            return f"Error: Process instance '{instance_id}' not found."
        
        # Get process definition
        process_def = self._get_process_definition(instance.process_name)
        if not process_def:
            return f"Error: Process definition '{instance.process_name}' not found."
        
        result = [
            f"# Process Status: {instance.process_name}",
            f"**Instance ID:** `{instance_id}`",
            f"**Status:** {instance.status}",
            f"**Current Step:** {instance.current_step}",
            ""
        ]
        
        if process_def.description:
            result.append(f"**Description:** {process_def.description}\n")
        
        # Timing info
        if instance.started_at:
            result.append(f"**Started:** {instance.started_at}")
        if instance.completed_at:
            result.append(f"**Completed:** {instance.completed_at}")
        
        result.append("")
        
        # Progress
        total_steps = len(process_def.steps)
        completed_count = len(instance.completed_steps)
        result.append(f"## Progress: {completed_count}/{total_steps} steps")
        
        # Step details
        result.append("\n## Steps")
        for step in process_def.steps:
            if step.name in instance.completed_steps:
                status_icon = "✓"
            elif step.name == instance.current_step:
                status_icon = "▶"
            else:
                status_icon = "○"
            
            result.append(f"{status_icon} **{step.name}**")
            if step.description:
                result.append(f"  {step.description}")
        
        result.append("")
        
        # Inputs/Outputs
        if instance.inputs:
            result.append("## Inputs")
            for key, value in instance.inputs.items():
                result.append(f"- **{key}:** {value}")
            result.append("")
        
        if instance.outputs:
            result.append("## Outputs")
            for key, value in instance.outputs.items():
                result.append(f"- **{key}:** {value}")
            result.append("")
        
        # Error info
        if instance.error_message:
            result.append(f"## Error\n{instance.error_message}\n")
        
        return "\n".join(result)
    
    @agentc_tool()
    async def abandon_process(self, context: 'InteractionContext', instance_id: str) -> str:
        """
        Abandon/cancel a process instance.
        
        Args:
            instance_id: The process instance ID to abandon
        
        Returns:
            Confirmation message
        """
        # Load instance
        instance = self._load_process_instance(context, instance_id)
        if not instance:
            return f"Error: Process instance '{instance_id}' not found."
        
        # Mark as failed/abandoned
        instance.status = StepStatus.FAILED
        instance.error_message = "Process abandoned by user"
        instance.completed_at = platform_timestamp()
        
        # Cleanup state machine
        machine_bridge = self._get_machine_bridge(context)
        await machine_bridge.cleanup_machine(instance)
        
        # Remove from active processes
        active_processes = self._get_active_processes(context)
        if instance_id in active_processes:
            del active_processes[instance_id]
            context.chat_session.metadata[self._active_processes_key] = active_processes
        
        return f"Process '{instance.process_name}' (instance `{instance_id}`) has been abandoned."
    
    @agentc_tool()
    def list_active_processes(self, context: 'InteractionContext') -> str:
        """
        List all currently active process instances.
        
        Returns:
            List of active processes with their current status
        """
        active_processes = self._get_active_processes(context)
        
        if not active_processes:
            return "No active processes. Use `start_process()` to begin a new process."
        
        result = ["# Active Processes\n"]
        
        for instance_id, instance_data in active_processes.items():
            try:
                instance = ProcessInstance(**instance_data)
                process_def = self._get_process_definition(instance.process_name)
                
                result.append(f"## {instance.process_name}")
                result.append(f"**Instance ID:** `{instance_id}`")
                result.append(f"**Current Step:** {instance.current_step}")
                result.append(f"**Status:** {instance.status}")
                
                if process_def:
                    total_steps = len(process_def.steps)
                    completed_count = len(instance.completed_steps)
                    result.append(f"**Progress:** {completed_count}/{total_steps} steps")
                
                result.append("")
                
            except Exception as e:
                result.append(f"## {instance_id}")
                result.append(f"*Error loading instance: {e}*\n")
        
        return "\n".join(result)
