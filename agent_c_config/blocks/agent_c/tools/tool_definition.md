### ToolDefinition

The `AbstractToolDefinition` contains all the fields that define a tool in our tool system as well as additional support fields for MCP (Model Context Protocol). It's constructor accepts all params as optional `None`, and will set it's instance properties to the class value for a field if not provided in the constructor.

```python
# //core/src/agent_c/interfaces/tool_def.py
class AbstractToolDefinition:
    name: str = ''                                  # The agent-facing name of the tool
    func: Callable = lambda *args, **kwargs: None   # The function that implements the tool's behavior
    schemas: Dict[str, Dict[str, Any]] = default_schema_dict  # The JSON schemas for different vendors
    tool_source: Optional[Any] = None               # The source or origin of the tool
    block: Optional[StringOrTemplate] = None        # The Instance block with extra agent instructions
    description: Optional[str] = None               # The agent-facing description of the tool
    user_description: Optional[str] = None          # The user-facing description of the tool
    provider: str = None                            # The tool provider name, or None for no provider
    requires_context = False                        # Set during schema building, if the tool function has a context parameter
    is_async = False                                # Set during initialization, if the tool function is async
    requires_tool_call_id = False                   # Set during schema building, if the tool function has a tool_call_id parameter
    dependencies: List[DependencySpec] = []         # List of dependencies required by the tool
    multi_user: bool = True                         # Identifies if the tool supports multi-user contexts
                                                    # if false a copy of the tool should be created per user
    # MCP support fields
    title: Optional[str] = None  # An optional title for the tool
    icons: Optional[List] = None
    meta: Optional[Dict[str, Any]] = None
    structured_output: Optional[bool] = None
    annotations: Optional['ToolAnnotations'] = None
```

#### Declaring dependencies
The 'DependencySpec' model allows tools to declare their dependencies so that the framework can detect missing dependencies for tools and install them if needed

```python
# from agent_c.agent_runtimes.models.dependency_spec import DependencySpec
class DependencySpec(BaseModel):
    """
    A single dependency the tool needs.

    package: pip distribution name, e.g. 'httpx'
    import_name: module you import to check availability, e.g. 'httpx' (optional)
    spec: version specifier, e.g. '>=0.25,<1.0'
    extras: e.g. ['http2'] -> installs 'httpx[http2]'
    index_url: optional custom index (e.g. internal pypi)
    """
    package: str
    import_name: Optional[str] = None
    spec: Optional[str] = None
    extras: List[str] = Field(default_factory=list)
    index_url: Optional[str] = None   # per-dep override (rarely needed)

# Example usage
dependencies=[
        DependencySpec(package="httpx", spec=">=0.27,<1"),
        DependencySpec(package="selectolax", import_name="selectolax"),
    ]
```

#### Dependency best practices
- Use "just in time imports"
  - If your code needs to instantiate and object from a package delay your import until the tool is used
    - Wrap your import in a `try` block and use `context.notifier.send_tool_error` to report the missing dependencies 
  - Use quotes around types from external sources if you're not creating them yourself
    - i.e. `def some_method(client: 'ExtrenalClientObj')` not `def some_method(client: ExtrenalClientObj)`
    - Import them at the top of the file under `if TYPE_CHECKKING:` to keep your IDE happy.

### `ToolDefinition`
The concrete version of this which our tool system uses located in `//core/src/agent_c/tools/tool_definition.py`. The only difference between them is that the `ToolDefinition` constructor accepts an additional parameter `register` that controls if the definition should register itself in the `ToolDefRegistry` and a `__format__` method that allows the definition to represented as Markdown text.

### `ToolDescriptor`
This subclass of the tool `ToolDefinition` is used by the tool decorators. It is capable of automatically generating the JSON schemas for tool methods via inspection and docstring parsing.