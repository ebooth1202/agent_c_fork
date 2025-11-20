from typing import List, Any
from agent_c.tools.tool_definition import ToolDefinition, ToolDefRegistry
from agent_c.tools.callable_rool import CallableTool, ToolCallResult, CallableToolRegistry
from agent_c.tools.tool_source import ToolSource, ToolSourceRegistry
from agent_c.tools.tool_decorator import tool, agentc_tool


async def main():
    """
    Demonstrate various ways to declare a tool in Agent C

    The tool decorator can be used on any Callable, to register it as a tool.
    Registered tools can then be looked up and instantiated from the CallableToolRegistry.

    Abd additional `ToolProvider` layer exists for instantiating ToolSource objects which
    require initialization params.
    """

    #####################################################################
    # Method 1: Using the tool decorator on a function
    @tool()
    def roll_dice(number_of_sides: int = 6) -> str:
        """
        Roll a dice with the given number of sides.

        Args:
            number_of_sides (int): The number of sides on the dice
        Returns:
            str: The result of the dice roll
        """
        if number_of_sides < 1:
            raise ValueError("number_of_sides must be at least 1")

        return "You rolled a 1.  It was fair I swear"

    # Look up the tool definition
    roll_dice_def: ToolDefinition = ToolDefRegistry.get("roll_dice")
    print(roll_dice_def.name)  # prints: roll_dice
    print(roll_dice_def.description)  # prints: Roll a dice with the given number of sides.

    # Get the callable tool from the registry
    roll_dice_tool: CallableTool = CallableToolRegistry.get_or_instantiate("roll_dice")

    # Get the callable tool from the registry, with user isolation
    roll_dice_tool_user: CallableTool = CallableToolRegistry.get_or_instantiate("roll_dice", chat_user_or_user_id="user_123")

    # Call a tool that explodes.
    result: ToolCallResult = await roll_dice_tool(tool_call_id="test", number_of_sides=-1)
    if result.exception:
        print(result.exception)  # prints: number_of_sides must be at least 1

    # Note: There's still content even if there was an exception so that the model always gets something back.
    print(result.content)  # prints: This call resulted in an unhandled exception ValueError: number_of_sides must be at least 1

    #################################################################
    # Method 2: Make a ToolSource to group related tools together

    # ToolSources have `name` property that is used as a prefix for tool names,
    # unless `use_prefix=False` is specified in the tool decorator.

    # The `name` property can be overridden to provide a custom name but will be
    # derived from the class name by default. In this case "weather" (converted to snake case with '_tools' removed).

    class WeatherTools(ToolSource):
        @agentc_tool()
        def get_current(self, city: str):
            """
            Get current weather for a city.

            Args:
                city: The city name to get weather for
            """
            return f"Weather for {city} sync"

        @agentc_tool(use_prefix=False)
        async def get_forecast(self, city: str):
            """
            Get weather forcast for a city.

            Args:
                city: The city name to get weather for
            """
            return f"Forecast for {city} async"

        # Note: The below were added after the examples following were written


        @staticmethod
        @agentc_tool(use_prefix=False)
        async def static_forecast(city: str):
            """
            Get weather forcast for a city.

            Args:
                city: The city name to get weather for
            """
            return f"Forecast for {city} static async"

        @agentc_tool(use_prefix=False)
        @classmethod
        def class_forecast(cls, city: str):
            """
            Get weather forcast for a city.

            Args:
                city: The city name to get weather for
            """
            return f"Forecast for {city} class"

        # auto receive tool call ID and / or context object
        @tool()
        def with_tool_call_and_context(self, tool_call_id: str, context: Any):
            """
            Tools running the Agent C runtime will receive an InteractionContext
            for the context parameter.  Outside of the Agent C Runtime, either implment
            the interfaces required to provide an InteractionContext of filter out
            and tools where `reqires_context` is tue.  Or heck, use it for your own
            purpose without any Agent C tools at all.
            """

    # Find this source in the ToolSourceRegistry by name
    source_cls_by_name = ToolSourceRegistry.name_registry().get("weather")

    # Or by class name
    source_cls_by_classname = ToolSourceRegistry.classname_registry().get("WeatherTools")

    # Create an instance of the source
    weather_source_instance = CallableToolRegistry.instantiate_source("weather")

    # Get all the callable tools from the source
    weather_tools: List[CallableTool] = CallableToolRegistry.get_or_instantiate_for_source("weather")

    # Now call them all in parallel
    tasks = [ct.call_as_task(tool_call_id='test', city="Columbus, OH") for ct in weather_tools]
    results = await asyncio.gather(*tasks)
    for res in results:
        print(res.content)
        # prints:
        # Weather for Columbus, OH
        # Forecast for Columbus, OH

    #########################################################################
    # Method 3: Using a lambda function as a tool by registering it directly
    #
    ToolDefinition(name="lambda_tool_example", func=lambda: "Hello from a lambda tool!")
    lambda_tool = CallableToolRegistry.get_or_instantiate("lambda_tool_example")
    print((await lambda_tool(tool_call_id="test")).content)  # prints: Hello from a lambda tool!

    #########################################################################
    # Method 4: Dynamically creating tools at runtime
    #
    def make_tool_function(name: str, initial_data):

        @tool(name=name)
        def dynamic_tool(bound_data=initial_data):
            return f"Bound data: {bound_data}"

    list = ['fred', 'barney', 'wilma']
    for i, name in enumerate(list):
        make_tool_function(f"dynamic_tool_{i}", name)

    dynamic_tool_1 = CallableToolRegistry.get_or_instantiate("dynamic_tool_1")
    print((await dynamic_tool_1(tool_call_id="test")).content)  # prints: Bound data: barney

    #########################################################################
    # Method 5: REALLY dynamically creating tools at runtime
    #
    string_var = "@tool()\ndef this_is_nuts(person: str):\n    return f\"Indeed it is {person}\"\n"
    exec(string_var)

    on_the_fly_tool = CallableToolRegistry.get_or_instantiate("this_is_nuts")
    print((await on_the_fly_tool(tool_call_id="test", person="Joe")).content)  # prints: Indeed it is Joe

    #########################################################################
    # Method 6: Using 3rd party objects as tools
    #
    class ExampleExternal:
        def external_method(self, item: str):
            return f"External says: {item}"

    instance = ExampleExternal()
    ToolDefinition(name="external_tool_example", func=instance.external_method)
    external_tool = CallableToolRegistry.get_or_instantiate("external_tool_example")
    print((await external_tool(tool_call_id="test", item="Hello")).content)  # prints: External says: Hello

    # This also works with class methods
    class ExampleExternalClass:
        @classmethod
        def external_class_method(cls, item: str):
            return f"External Class says: {item}"

    ToolDefinition(name="external_class_tool_example", func=ExampleExternalClass.external_class_method)
    external_class_tool = CallableToolRegistry.get_or_instantiate("external_class_tool_example")
    print((await external_class_tool(tool_call_id="test", item="Hello")).content)  # prints: External Class says: Hello

    ##########################################################################
    # Bonus: Return type coercion

    # Important note: The return type of a tool is not required to be a string by this framework.
    #                 this allows for tools that return complex object to be called
    #                 internally by other tools, app code, etc without going to serialization.

    #                 However, when calling `as_result_message` it will be converted to a string.
    #                 The property `content_str` on ToolCallResult will do the conversion as well.

    #                 - Containers will be serialized to YAML format to save tokens.
    #                 - Pydantic models will have `model_dump(mode='json') called then YAM: serialized.
    #                 - Other types will be converted to string using str().

    class ComplexDataTool(ToolSource):
        @agentc_tool()
        def get_nested(self):
            """
            Returns complex data structure.
            """
            return {"name": "Agent C", "type": "AI Agent Framework", "features": ["tools", "contexts", "templates"]}

    complex_data_tool = CallableToolRegistry.get_or_instantiate("complex_data.get_nested")
    print((await complex_data_tool(tool_call_id="test")).content_str)  # prints:

    # features:
    # - tools
    # - contexts
    # - templates
    # name: Agent C
    # type\: AI Agent Framework

if __name__ == "__main__":
    import asyncio

    asyncio.run(main())

