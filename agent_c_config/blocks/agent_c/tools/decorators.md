## Tool decorators
There are three decorators for declaring tools

### Primary
The primary decorators are located in: `//core/src/agent_c/tools/tool_decorator.py`

- `@tool()` transforms non-sourced methods into agent-callable tools with automatically generated JSON schemas.  Tools using this decorator are not automatically prefixed.
- `@agentc_tool()` decorator is for tools on a ToolSource, this decorator understands to look at the parent class for key fields like the prefix.

These have a signature of: 
```python
user_description: Optional[str] = None,
block: Optional[str] = None,
skip_params: Optional[List[str]] = None,
name_prefix: Optional[str] = None,
name_sep: Optional[str] = None,
use_prefix: Optional[bool] = None,
provider: Optional[str] = None,
name: Optional[str] = None,
force_schema: Optional[Dict[str, Any]] = None,
params: Optional[Dict[str, Any]] = None,
description: Optional[str] = None,
title: Optional[str] = None,
icons: Optional[List['Icon']] = None,
meta: Optional[Dict[str, Any]] = None,
structured_output: Optional[bool] = None,
annotations: Optional['ToolAnnotations'] = None,
```
## Secondary / legacy
The `@json_schema()` decorator `//core/src/agent_c/tools/json_schema.py` handles scenarios where where the parameters of your method can't be converted to a proper schema by the tool decorator.  In the past this was the only way to declare tools, but is being phased out for the less verbose decorators.

It has a much simpler signature that looks like this:

```python
description: str, 
params: Union[Dict[str, dict[str, Any]], None],
block: Optional[str] = None, 
user_description: Optional[str] = None
```

Most tools should use `@agentc_tool` or `@tool` over this.

### Basic Usage

```python
@tool()
def my_tool(self, param1: str, param2: int) -> str:
    """
    Brief description of what the tool does.
    
    Args:
        param1: Description of param1
        param2: Description of param2
    """
    return f"Result: {param1} x {param2}"
```

The decorator:
1. Extracts the description from the docstring
2. Parses parameter descriptions from the `Args:` section
3. Converts Python type hints to JSON schema types
4. Generates schemas for both OpenAI and Claude formats
5. Detects if the method is async
6. Determines if the tool requires an `InteractionContext`

### Supported Docstring Formats

The decorator supports multiple docstring styles:

**Google Style** (recommended):
```python
def my_tool(self, city: str, days: int):
    """
    Get weather forecast.
    
    Args:
        city: The city name
        days: Number of days to forecast
    """
    pass
```

**Sphinx Style**:
```python
def my_tool(self, city: str, days: int):
    """
    Get weather forecast.
    
    :param city: The city name
    :param days: Number of days to forecast
    """
    pass
```

### Type Hint to JSON Schema Conversion

Python types are automatically converted to JSON schema types:

```python
from typing import Optional, List, Dict

@tool()
def example(
    name: str,           # {"type": "string"}
    age: int,            # {"type": "integer"}
    score: float,        # {"type": "number"}
    active: bool,        # {"type": "boolean"}
    tags: List[str],     # {"type": "array"}
    data: Dict[str, Any],# {"type": "object"}
    optional: Optional[str] = None  # {"type": "string"}, not required
):
    pass
```

Parameters without defaults are marked as `required` in the schema.