"""
State Machine Bridge for Process Tools

Integrates process execution with the state machine system for:
- Conditional rendering based on process state
- State-aware instruction blocks
- Automatic state transitions aligned with process steps
"""
from typing import Optional, TYPE_CHECKING
import logging

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext
    from agent_c.models.process import ProcessDefinition, ProcessInstance
    from agent_c.state_machines.models.base import StateMachineTemplate

logger = logging.getLogger(__name__)


class ProcessStateMachineBridge:
    """
    Manages the lifecycle of state machines for process instances.
    
    Each process instance gets its own state machine that mirrors the process flow.
    This enables conditional rendering and state-aware behavior in instruction blocks.
    """
    
    def __init__(self, context: 'InteractionContext'):
        """
        Initialize the state machine bridge.
        
        Args:
            context: The interaction context
        """
        self.context = context
        self.logger = logger
    
    def _generate_machine_name(self, instance_id: str) -> str:
        """
        Generate a state machine name for a process instance.
        
        Args:
            instance_id: The process instance ID
        
        Returns:
            State machine name
        """
        return f"process_{instance_id}_machine"
    
    async def create_machine_for_process(
        self,
        process_def: 'ProcessDefinition',
        instance: 'ProcessInstance'
    ) -> Optional[str]:
        """
        Create and initialize a state machine for a process instance.
        
        Args:
            process_def: The process definition
            instance: The process instance
        
        Returns:
            State machine name if successful, None otherwise
        """
        try:
            # Generate or use custom state machine template
            if process_def.auto_generate_state_machine:
                machine_template = process_def.generate_state_machine_template()
            elif process_def.state_machine_template:
                machine_template = process_def.state_machine_template
            else:
                self.logger.info(f"Process {process_def.name} has no state machine configuration")
                return None
            
            # Create machine instance name
            machine_name = self._generate_machine_name(instance.instance_id)
            
            # Get the state machine orchestrator
            orchestrator = self.context.machines
            
            # Create the machine instance
            # Note: This assumes the state machine system supports dynamic creation
            # If not, we may need to pre-register templates
            await orchestrator.create_machine(
                machine_name=machine_name,
                template=machine_template,
                initial_context=instance.context.data if hasattr(instance.context, 'data') else {}
            )
            
            # Set initial state
            await orchestrator.set_state(machine_name, instance.current_step)
            
            self.logger.info(f"Created state machine {machine_name} for process {instance.instance_id}")
            return machine_name
            
        except Exception as e:
            self.logger.error(f"Failed to create state machine for process {instance.instance_id}: {e}")
            return None
    
    async def transition_machine(
        self,
        instance: 'ProcessInstance',
        from_step: str,
        to_step: str
    ) -> bool:
        """
        Transition the state machine when a process step changes.
        
        Args:
            instance: The process instance
            from_step: The step being exited
            to_step: The step being entered
        
        Returns:
            True if transition succeeded, False otherwise
        """
        try:
            machine_name = self._generate_machine_name(instance.instance_id)
            orchestrator = self.context.machines
            
            # Check if machine exists
            if not await orchestrator.machine_exists(machine_name):
                self.logger.warning(f"State machine {machine_name} not found for process {instance.instance_id}")
                return False
            
            # Determine trigger name
            trigger = f"proceed_from_{from_step}"
            
            # Execute transition
            await orchestrator.trigger(machine_name, trigger)
            
            self.logger.info(f"Transitioned machine {machine_name} from {from_step} to {to_step}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to transition state machine for process {instance.instance_id}: {e}")
            return False
    
    async def update_machine_context(
        self,
        instance: 'ProcessInstance',
        context_updates: dict
    ) -> bool:
        """
        Update the state machine's context variables.
        
        Args:
            instance: The process instance
            context_updates: Dictionary of context updates
        
        Returns:
            True if update succeeded, False otherwise
        """
        try:
            machine_name = self._generate_machine_name(instance.instance_id)
            orchestrator = self.context.machines
            
            # Check if machine exists
            if not await orchestrator.machine_exists(machine_name):
                return False
            
            # Update context
            await orchestrator.update_context(machine_name, context_updates)
            
            self.logger.debug(f"Updated context for machine {machine_name}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to update machine context: {e}")
            return False
    
    async def get_machine_state(self, instance: 'ProcessInstance') -> Optional[str]:
        """
        Get the current state of the process's state machine.
        
        Args:
            instance: The process instance
        
        Returns:
            Current state name if available, None otherwise
        """
        try:
            machine_name = self._generate_machine_name(instance.instance_id)
            orchestrator = self.context.machines
            
            if not await orchestrator.machine_exists(machine_name):
                return None
            
            state = await orchestrator.get_state(machine_name)
            return state
            
        except Exception as e:
            self.logger.error(f"Failed to get machine state: {e}")
            return None
    
    async def cleanup_machine(self, instance: 'ProcessInstance') -> bool:
        """
        Clean up the state machine when a process completes or is abandoned.
        
        Args:
            instance: The process instance
        
        Returns:
            True if cleanup succeeded, False otherwise
        """
        try:
            machine_name = self._generate_machine_name(instance.instance_id)
            orchestrator = self.context.machines
            
            if await orchestrator.machine_exists(machine_name):
                await orchestrator.remove_machine(machine_name)
                self.logger.info(f"Cleaned up machine {machine_name}")
            
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to cleanup machine: {e}")
            return False
    
    def add_machine_to_render_context(
        self,
        instance: 'ProcessInstance',
        render_context: dict
    ) -> dict:
        """
        Add state machine information to the render context.
        
        Args:
            instance: The process instance
            render_context: The existing render context
        
        Returns:
            Updated render context with machine info
        """
        machine_name = self._generate_machine_name(instance.instance_id)
        
        # Add machine reference for conditional rendering
        render_context['machine_name'] = machine_name
        render_context['has_machine'] = True
        
        # Note: Actual machine state should be retrieved async
        # This is a synchronous method so we just add the name
        # The template can use machine helpers to query state
        
        return render_context
