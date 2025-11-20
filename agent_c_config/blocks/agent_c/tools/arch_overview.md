## Architecture Overview

The tool system has several key components that work together:

```
ToolSource (class)
  └─> @agentc_tool() decorated methods
       └─> ToolDefinition (metadata + schemas)
            └─> CallableTool (executable instance)
```

- **ToolSource**: A class that groups related tools together
- **@agentc_tool() decorator**: Automatically generates JSON schemas from your method signatures
- **ToolDefinition**: Metadata about a tool (name, schemas, description, instruction block path)
- **CallableTool**: An executable instance of a tool, bound to a ToolSource instance
- **Registries**: Global and per-user registries that track available tools

## Tool locations
- Tools should be added to the `agent_c_tools` project under the `//tools/src/agent_c_tools/tools` tree.
- The standard is to create a `toolnname` subfolder, with a `tool.py` file containing the implementation
- The tool class should be imported in `//tools/src/agent_c_tools/src/agent_c_tools/tools/full.py`