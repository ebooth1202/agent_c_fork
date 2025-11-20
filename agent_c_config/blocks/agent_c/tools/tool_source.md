## Tool sources

### An `AbstractToolSource` represents a group of related tools

```python
# //core/src/agent_c/interfaces/tool_source.py
class AbstractToolSource(RenderVariableProvider, ContextHelperProvider):
    """
    Interface for a source of tools that can be called by an agent.
    """
    name: str                                   # This will be prefixed on all tools from this source, if prefix_tool_names is True 
    valid: bool                                 # Tools can be conditionally valid/invalid based on env, config, etc.
    provider: str                               # Tools which require a special initialization can use a provider to create them
    env_provider: AbstractEnvProvider = None    # Used to get environment variables for tool configuration
    agent_instructions: Optional[str] = None    # Instructions shown to the agent about how/when to use this tool source
    user_instructions: Optional[str] = None     # Instructions shown to the user about how/when this tool source is used
    prefix_tool_names: bool = True              # Add the tool source name as a prefix to all tool names
    tool_sep: str = DEFAULT_TOOL_SOURCE_SEPARATOR # Used when prefixing tool names
```

### RenderVariableProvider
Our system uses an "Jinja like" templating system. This mixin provides `def populate_render_variables(self, context: Any, data: Mapping[str, Any])` so that tool sources can add variables for template expressions to render.

### ContextHelperProvider
This interface also provides a way for tools to influence the prompt rendering process. Before rendering the system prompt the `InteractionContext` will call this method on any tool sources that are providing active tools for the agent.  This allows them to attach helper methods for use in the prompt rendering process.  For example:

```python
    def extend_context(self, context: 'InteractionContext') -> None:
        ns = context.get_or_create_namespace("workspace_tool")

        def render_workspace_info(self: 'InteractionContext', name: Optional[str]) -> str:
            if name is None:
                name = context.chat_session.active_workspace

            workspace = context.chat_user.workspaces.get(name)
            if workspace is not None:
                return f"{workspace:md}"

            return ""

        # Attach methods to the namespace; they still have `self` as RenderContext
        ns.render_workspace_info = MethodType(render_workspace_info, context)
```

### A `ToolSource` is a concrete implementation that gets registered.
Location: `//core/src/agent_c/tools/tool_source.py`

### A `Toolset` is the common base class for our tools
Location: `//core/src/agent_c/tools/tool_set.py`

This provides several helpers:
- `get_dependency(self, tool_source_name: str, context: 'InteractionContext') -> Optional['ToolSource']`
  - Obtain an instance of a tool source, if not already instantiated it will be.
- `get_dependency_as( self, tool_source_name: str,   expected_type: Type[T], context: Optional['InteractionContext']) -> Optional[T]`
  - Same as above but cast to a specific Type.
- `_count_tokens(self, text: str, context: AbstractInteractionContext) -> int:`
  - Provides an easy way to count the number of tokens in a string for the current model being used.