from typing import Dict, Any, Optional, Callable, TYPE_CHECKING
from . import StringOrTemplate

if TYPE_CHECKING:
    import asyncio
    from .tool_def import AbstractToolDefinition
    from .tool_call_result import AbstractToolCallResult
    from .interaction_context import AbstractInteractionContext


class AbstractCallableTool:
    definition: 'AbstractToolDefinition'
    func: Callable
    source_instance: Any = None
    valid: bool = True
    block: StringOrTemplate

    def __init__(self, definition: 'AbstractToolDefinition', instance: Optional[Any]):
        self.definition = definition
        if definition.tool_source is None:
            self.func = definition.func
        else:
            self.source_instance = instance
            if hasattr(self.source_instance, definition.func.__name__):
                self.func = getattr(self.source_instance, definition.func.__name__)
            elif hasattr(self.source_instance, definition.name):
                self.func = getattr(self.source_instance, definition.name)
            else:
                self.func = definition.func

    async def __call__(self, tool_call_id: str, context: Optional['AbstractInteractionContext'] = None, tool_request: Optional[Dict[str, Any]] = None,  *args, **kwargs) -> 'AbstractToolCallResult':
        raise NotImplementedError

    def call_sync(self, tool_call_id: str, context: Optional['AbstractInteractionContext'] = None, tool_request: Optional[Dict[str, Any]] = None, *args, **kwargs) -> 'AbstractToolCallResult':
       raise NotImplementedError

    def call_as_task(self, tool_call_id: str, context: Optional['AbstractInteractionContext'] = None, tool_request: Optional[Dict[str, Any]] = None,  *args, **kwargs) -> "asyncio.Task":
        raise NotImplementedError

    def register(self):
        pass

    @property
    def source_name(self) -> Optional[str]:
        if self.source_instance and hasattr(self.source_instance, 'name'):
            return self.source_instance.name

        return None

    @property
    def name(self) -> str:
        return self.definition.name

    @property
    def schemas(self) -> Dict[str, Dict[str, Any]]:
        return self.definition.schemas

    @property
    def block(self) -> Optional[str]:
        return self.definition.block
