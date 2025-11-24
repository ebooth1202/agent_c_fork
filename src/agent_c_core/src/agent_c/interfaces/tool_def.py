from typing import Callable, Any, Optional, Dict, List

from agent_c.interfaces import StringOrTemplate
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec

default_schema_dict = {'claude': {}, 'openai': {}}

class AbstractToolDefinition:
    name: str = ''                                  # The agent-facing name of the tool
    func: Callable = lambda *args, **kwargs: None   # The function that implements the tool's behavior
    schemas: Dict[str, Dict[str, Any]] = default_schema_dict  # The JSON schemas for different vendors
    tool_source: Optional[Any] = None               # The source or origin of the tool
    block: Optional[str] = None                     # The Instruction block with extra agent instructions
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


    def __init__(self,
                 name: Optional[str] = None,
                 func: Optional[Callable] = None,
                 schemas: Optional[Dict[str, Dict[str, Any]]] = None,
                 tool_source: Any = None,
                 block: Optional[str] = None,
                 user_description: Optional[str] = None,
                 provider: Optional[str] = None,
                 description: Optional[str] = None,
                 title: Optional[str] = None,
                 icons: Optional[List['Icon']] = None,
                 meta: Optional[Dict[str, Any]] = None,
                 structured_output: Optional[bool] = None,
                 annotations: Optional['ToolAnnotations'] = None,
                 is_async: Optional[bool] = None,
                 requires_context: Optional[bool] = None,
                 dependencies: List[DependencySpec] = None,
                 requires_tool_call_id: Optional[bool] = None,
                 multi_user: Optional[bool] = None):

        self.name = name if name is not None else self.__class__.name
        self.func = func if func is not None else self.__class__.func
        self.schemas = schemas if schemas is not None else self.__class__.schemas
        self.tool_source = tool_source if tool_source is not None else self.__class__.tool_source
        self.user_description = user_description if user_description is not None else self.__class__.user_description
        self.provider = provider if provider is not None else self.__class__.provider
        self.description = description if description is not None else self.__class__.description
        self.is_async = is_async if is_async is not None else self.__class__.is_async
        self.requires_context = requires_context if requires_context is not None else self.__class__.requires_context
        self.requires_tool_call_id = requires_tool_call_id if requires_tool_call_id is not None else self.__class__.requires_tool_call_id
        self.dependencies = dependencies if dependencies is not None else self.__class__.dependencies
        self.title = title if title is not None else self.__class__.title
        self.icons = icons if icons is not None else self.__class__.icons
        self.meta = meta if meta is not None else self.__class__.meta
        self.structured_output = structured_output if structured_output is not None else self.__class__.structured_output
        self.annotations = annotations if annotations is not None else self.__class__.annotations
        self.multi_user = multi_user if multi_user is not None else self.__class__.multi_user
        if block is None:
            self.block = f"blocks/tools/tool_{self.name}_agent_instructions"
        else:
            self.block = block
