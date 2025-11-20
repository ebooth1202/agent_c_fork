# Tools in Agent C / Agent C Tools

At the lowest level, a "tool" for an agent is nothing more than a method, which returns a string for which you have a JSON schema. Once you go beyond the basics however complexities arise quickly. The Agent C framework was designed, in part, to make it easy to to create agent tools that go beyond "toys" while not over complicating things too much.


## Core concepts

### Tools
Individual tools in Agent C are represented in two ways:

1. `ToolDefinition` represents the data about a tool.  It contains the information needed to create a callable tool later.
2. `CallableTool` repesents just that, it contains a reference to the tooldef, as well as a pointer to the proc.


### Tool sources

A `ToolSource` represents a group of tools. The `Toolset` is the Agent C implmentation of that and represents the (historically) most common pattern for adding tools to Agent C.

### Tool provider

`ToolProviders` are responsible for creating tool sources when the runtime needs them.  The `ToolChest` in Agent C is how Agent C tools are created.



## Creating tools in Agent C FOR Agent C

The `@tool` decorator makes declaring tools as easy as:

```python

@tool()
def roll_dice(number_of_sides: int = 6) -> str:
    """
    Roll a dice with the given number of sides.

    Args:
        number_of_sides (int): The number of sides on the dice
    Returns:
        str: The result of the dice roll                
    """
    return "You rolled a 1.  It was fair I swear"

```

That will create and register the tool dfintion for `roll_dice`.  Since it's a bare function it doesn't need  tool source. and this no provider. It will parse your doc string to gather the information needed to populate the schemas (Supports Google, Sphinx, and NumPy style docstrings).


If you have multiple methods and would like to group them under a common theme you can create a `ToolSource`:

```python
class MyCoolTools(ToolSource):
	
	@tool()
	def tool_one(self) -> str:
		pass
		
	@tool()
	def tool_two(self) -> str:
		pass

```

The `ToolSource` base class includes methods to discover and collect any tool defintions: `MyCoolTools.get_tool_defs()` or `my_tool_instance.tool_defs`.


### Wrapping external code

This is an advanced topic that will be covered in depth later but it is entirely possible to turn any python method on any object into a tool, provided it accepts params that a model can provide.  For example our existing weather tool could be implmented as simply as this:

```python
weather_client = Weather(locale='en', unit='imperial')
tooldef = tool()(weather_client.get_formatted_weather_data) 

# Agents now have `get_formatted_weather_data(location)` available.

```





