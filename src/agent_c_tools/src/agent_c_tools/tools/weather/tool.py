from typing import TYPE_CHECKING
import logging

from agent_c.tools import agentc_tool, Toolset
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext

from .util import Weather


class WeatherTools(Toolset):
    """
    Provides your agent with current weather information and forecasts for any location worldwide.
    Your agent can check current conditions, temperature, humidity, and weather patterns to help you
    plan activities, make travel decisions, or simply stay informed about the weather.
    """

    dependencies = [
        DependencySpec(package="httpx", spec=">=0.27,<1"),
        DependencySpec(package="pyyaml", import_name="yaml", spec=">=6.0,<7")
    ]

    def __init__(self, **kwargs):
        super().__init__(**kwargs, name='weather', use_prefix=False)
        self.logger: logging.Logger = logging.getLogger(__name__)

    @agentc_tool()
    async def get_current_weather(self, context: 'InteractionContext', location_name: str) -> str:
        """
        Get current weather conditions and forecast for a location.
        
        Use this when the user asks about weather conditions, temperature, or forecasts
        for any city or location worldwide. Always confirm the location before calling.
        Returns current conditions including temperature, feels-like, humidity, wind,
        visibility, UV index, and a multi-day forecast.
        
        Args:
            location_name: The city, region, or location to get weather for (e.g., "London", "New York, NY", "Tokyo")
        """
        try:
            # Use the existing Weather class with the new formatted method
            weather_client = Weather(locale='en', unit='imperial')
            return await weather_client.get_formatted_weather_data(location_name)
        except Exception as e:
            error_msg = f"Unable to retrieve weather for '{location_name}': {str(e)}"
            self.logger.error(error_msg, exc_info=True)
            context.notifier.send_tool_error(
                tool_name='get_current_weather',
                error=error_msg
            )
            return error_msg
