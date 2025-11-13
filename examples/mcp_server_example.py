from typing import List
from agent_c.tools.callable_rool import CallableTool,  CallableToolRegistry
from agent_c.tools.tool_source import ToolSource
from agent_c.tools.tool_decorator import agentc_tool
from mcp.server.fastmcp import FastMCP


class WeatherTools(ToolSource):
    @agentc_tool()
    def get_current(self, city: str):
        """
        Get current weather for a city.

        Args:
            city: The city name to get weather for
        """
        return f"Weather for {city} sync"

    @agentc_tool()
    async def get_forecast(self, city: str):
        """
        Get weather forcast for a city.

        Args:
            city: The city name to get weather for
        """
        return f"Forecast for {city} async"

    @classmethod
    @agentc_tool()
    def class_forecast(cls, city: str):
        """
        Get weather forcast for a city.

        Args:
            city: The city name to get weather for
        """
        return f"Forecast for {city} class"

# Get all the callable tools from the source
weather_tools: List[CallableTool] = CallableToolRegistry.get_or_instantiate_for_source("weather")

# Initialize FastMCP server
mcp = FastMCP("weather")

for tool in weather_tools:
    tool.register_with_fast_mcp(mcp)

async def main():
    # Initialize and run the server
    await mcp.run_stdio_async()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())