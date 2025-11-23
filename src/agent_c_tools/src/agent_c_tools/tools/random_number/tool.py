from typing import TYPE_CHECKING, Optional
from agent_c.tools import Toolset
from agent_c.tools.tool_decorator import agentc_tool

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext


class RandomNumberTools(Toolset):
    """
    Provides your agent with random number generation capabilities for games, simulations, sampling,
    and any situation where you need unpredictable values. Your agent can generate random numbers
    within specified ranges and use seeds for reproducible results.
    """

    def __init__(self, **kwargs):
        """
        Initialize the RandomNumberTools.

        Args:
            **kwargs: Keyword arguments passed to parent Toolset class.
        """
        super().__init__(**kwargs, name='rng')

    @agentc_tool()
    async def generate_random_number(
        self, 
        context: 'InteractionContext',
        min_value: int = 0,
        max_value: int = 100,
        seed: Optional[int] = None
    ) -> dict:
        """
        Generate a random integer within the specified range (inclusive).
        
        Use this when you need unpredictable values for games, simulations, sampling,
        or any situation requiring randomness. You can optionally provide a seed
        for reproducible results.
        
        Args:
            min_value: Minimum number to generate (default is 0)
            max_value: Maximum number to generate (default is 100)
            seed: Optional seed for reproducible random number generation
            
        Returns:
            Dictionary containing the generated number and a success message
        """
        import random
        
        try:
            # Set seed if provided for reproducibility
            if seed is not None:
                random.seed(seed)
                self.logger.debug(f"Random seed set to {seed}")

            # Generate random number
            number = random.randint(min_value, max_value)
            self.logger.info(f"Generated random number between {min_value} and {max_value}: {number}")
            
            # Send a visual notification to the user
            await context.render_media_markdown(
                f"🎲 **Random Number Generated**: {number}",
                sent_by_class=self.__class__.__name__,
                sent_by_function='generate_random_number'
            )

            return {
                "number": number,
                "min": min_value,
                "max": max_value,
                "seed": seed,
                "message": "Random number generated successfully"
            }

        except Exception as e:
            error_msg = f"Error generating random number: {str(e)}"
            self.logger.error(error_msg)
            context.notifier.send_tool_error(
                tool_name="rng_generate_random_number",
                error=error_msg
            )
            return {
                "error": error_msg
            }
