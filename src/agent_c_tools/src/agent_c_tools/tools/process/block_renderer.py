"""
Instruction Block Renderer for Process Tools

Handles loading and rendering instruction blocks from both system and workspace locations.
Supports Jinja template rendering with full process context.
"""
from typing import Optional, Dict, Any, TYPE_CHECKING
from pathlib import Path
import logging

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext
    from agent_c.models.process import ProcessDefinition, ProcessInstance
    from agent_c.models.process.step import ProcessStep

logger = logging.getLogger(__name__)


class ProcessBlockRenderer:
    """
    Renders instruction blocks for process steps with template support.
    
    Block locations (in order of precedence):
    1. Workspace blocks: //[workspace]/.agent_c/blocks/processes/{process_name}/
    2. System blocks: //project/agent_c_config/blocks/processes/{process_name}/
    
    Block types:
    - overview.md - Shown when process starts
    - steps/{step_name}.md - Shown for each step
    - completion.md - Shown when process completes successfully
    - error.md - Shown when process fails
    """
    
    def __init__(self, context: 'InteractionContext'):
        """
        Initialize the block renderer.
        
        Args:
            context: The interaction context for rendering
        """
        self.context = context
        self.logger = logger
    
    def _find_block_file(self, process_name: str, block_path: str) -> Optional[str]:
        """
        Find a block file, checking workspace then system locations.
        
        Args:
            process_name: Name of the process
            block_path: Relative path within the process blocks directory
        
        Returns:
            Full path to block file if found, None otherwise
        """
        # Check workspace blocks first
        if self.context.chat_session.active_workspace:
            workspace_path = f"//{self.context.chat_session.active_workspace}/.agent_c/blocks/processes/{process_name}/{block_path}"
            try:
                from agent_c.tools.workspace_path import WorkspacePath
                ws_path = WorkspacePath(workspace_path, self.context)
                if ws_path.workspace and ws_path.os_path and Path(ws_path.os_path).exists():
                    return workspace_path
            except Exception as e:
                self.logger.debug(f"Error checking workspace block: {e}")
        
        # Check system blocks
        system_path = f"//project/agent_c_config/blocks/processes/{process_name}/{block_path}"
        try:
            from agent_c.tools.workspace_path import WorkspacePath
            ws_path = WorkspacePath(system_path, self.context)
            if ws_path.workspace and ws_path.os_path and Path(ws_path.os_path).exists():
                return system_path
        except Exception as e:
            self.logger.debug(f"Error checking system block: {e}")
        
        return None
    
    async def _load_block(self, block_path: str) -> Optional[str]:
        """
        Load a block file's contents.
        
        Args:
            block_path: Full workspace path to block file
        
        Returns:
            Block content if found, None otherwise
        """
        try:
            from agent_c.tools.base_workspace import WorkspacePath
            ws_path = WorkspacePath(block_path, self.context)
            
            if ws_path.error_message:
                self.logger.debug(f"Block path error: {ws_path.error_message}")
                return None
            
            content = await ws_path.workspace.read_internal(ws_path.path)
            return content
        except Exception as e:
            self.logger.warning(f"Failed to load block {block_path}: {e}")
            return None
    
    def _create_render_context(
        self,
        process_def: 'ProcessDefinition',
        instance: 'ProcessInstance',
        current_step: Optional['ProcessStep'] = None
    ) -> Dict[str, Any]:
        """
        Create the context dictionary for template rendering.
        
        Args:
            process_def: The process definition
            instance: The process instance
            current_step: The current step if applicable
        
        Returns:
            Dictionary of variables for template rendering
        """
        # Calculate progress
        total_steps = len(process_def.steps)
        completed_count = len(instance.completed_steps)
        remaining_steps = [s.name for s in process_def.steps if s.name not in instance.completed_steps]
        
        render_context = {
            # Process info
            'process': instance,
            'process_def': process_def,
            'process_name': instance.process_name,
            'instance_id': instance.instance_id,
            
            # Current step info
            'step': current_step,
            'current_step_name': instance.current_step,
            
            # Progress tracking
            'completed_steps': instance.completed_steps,
            'remaining_steps': remaining_steps,
            'progress': {
                'completed': completed_count,
                'total': total_steps,
                'remaining': total_steps - completed_count,
                'percentage': int((completed_count / total_steps) * 100) if total_steps > 0 else 0
            },
            
            # Input/Output data
            'inputs': instance.inputs,
            'outputs': instance.outputs,
            'context_vars': instance.context.data if hasattr(instance.context, 'data') else {},
            
            # Status info
            'status': instance.status,
            'is_completed': instance.is_completed(),
            'is_active': instance.is_active(),
            'error_message': instance.error_message,
            
            # Timing
            'started_at': instance.started_at,
            'completed_at': instance.completed_at,
            
            # Full context for advanced use
            'interaction_context': self.context,
            'user': self.context.chat_user,
            'session': self.context.chat_session,
        }
        
        return render_context
    
    async def _render_template(self, template_content: str, render_context: Dict[str, Any]) -> str:
        """
        Render a template using the prompt builder.
        
        Args:
            template_content: The template string
            render_context: Variables for rendering
        
        Returns:
            Rendered content
        """
        try:
            # Use the prompt builder for consistent rendering
            rendered = await self.context.prompt_builder.render_template(
                template_content,
                render_context
            )
            return rendered
        except Exception as e:
            self.logger.error(f"Template rendering failed: {e}")
            # Return the raw template on error
            return template_content
    
    async def render_overview(
        self,
        process_def: 'ProcessDefinition',
        instance: 'ProcessInstance'
    ) -> str:
        """
        Render the process overview block.
        
        Args:
            process_def: The process definition
            instance: The process instance
        
        Returns:
            Rendered overview content
        """
        # Try to load overview block
        block_path = self._find_block_file(process_def.name, "overview.md")
        
        if block_path:
            content = await self._load_block(block_path)
            if content:
                render_context = self._create_render_context(process_def, instance)
                return await self._render_template(content, render_context)
        
        # Fallback to default overview
        result = [
            f"# Process Started: {process_def.name}",
            f"**Instance ID:** `{instance.instance_id}`",
            ""
        ]
        
        if process_def.description:
            result.append(process_def.description)
            result.append("")
        
        result.append(f"**Total Steps:** {len(process_def.steps)}")
        result.append(f"**Initial Step:** {process_def.initial_step}")
        
        return "\n".join(result)
    
    async def render_step(
        self,
        process_def: 'ProcessDefinition',
        instance: 'ProcessInstance',
        step: 'ProcessStep'
    ) -> str:
        """
        Render a process step's instructions.
        
        Args:
            process_def: The process definition
            instance: The process instance
            step: The step to render
        
        Returns:
            Rendered step content
        """
        # Try to load step block
        block_path = self._find_block_file(process_def.name, f"steps/{step.name}.md")
        
        if block_path:
            content = await self._load_block(block_path)
            if content:
                render_context = self._create_render_context(process_def, instance, step)
                return await self._render_template(content, render_context)
        
        # Fallback to inline instructions
        if step.instructions:
            # Still render as template in case it has variables
            render_context = self._create_render_context(process_def, instance, step)
            return await self._render_template(step.instructions, render_context)
        
        # Absolute fallback
        return f"**Step:** {step.name}\n\n{step.description or 'No instructions provided.'}"
    
    async def render_completion(
        self,
        process_def: 'ProcessDefinition',
        instance: 'ProcessInstance'
    ) -> str:
        """
        Render the process completion block.
        
        Args:
            process_def: The process definition
            instance: The process instance
        
        Returns:
            Rendered completion content
        """
        # Try to load completion block
        block_path = self._find_block_file(process_def.name, "completion.md")
        
        if block_path:
            content = await self._load_block(block_path)
            if content:
                render_context = self._create_render_context(process_def, instance)
                return await self._render_template(content, render_context)
        
        # Fallback to default completion
        result = [
            f"# Process Complete! 🎉",
            f"**Process:** {instance.process_name}",
            f"**Instance ID:** `{instance.instance_id}`",
            f"**Total Steps Completed:** {len(instance.completed_steps)}",
            ""
        ]
        
        if instance.outputs:
            result.append("## Outputs")
            for key, value in instance.outputs.items():
                result.append(f"- **{key}:** {value}")
        
        return "\n".join(result)
    
    async def render_error(
        self,
        process_def: 'ProcessDefinition',
        instance: 'ProcessInstance'
    ) -> str:
        """
        Render the process error block.
        
        Args:
            process_def: The process definition
            instance: The process instance
        
        Returns:
            Rendered error content
        """
        # Try to load error block
        block_path = self._find_block_file(process_def.name, "error.md")
        
        if block_path:
            content = await self._load_block(block_path)
            if content:
                render_context = self._create_render_context(process_def, instance)
                return await self._render_template(content, render_context)
        
        # Fallback to default error
        result = [
            f"# Process Failed",
            f"**Process:** {instance.process_name}",
            f"**Instance ID:** `{instance.instance_id}`",
            ""
        ]
        
        if instance.error_message:
            result.append(f"## Error\n{instance.error_message}")
        
        return "\n".join(result)
