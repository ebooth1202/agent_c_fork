from abc import ABC, abstractmethod
from typing import Dict, Any, Optional, Callable, TYPE_CHECKING

from .interaction_context import AbstractInteractionContext
from .jinjalike_template import StringOrTemplate
from .tool_call_result import AbstractToolCallResult
from .abstract_tool_def import AbstractToolDefinition

if TYPE_CHECKING:
    import asyncio


class AbstractCallableTool(ABC):
    definition: AbstractToolDefinition
    func: Callable
    source_instance: Any = None
    valid: bool = True
    block: StringOrTemplate

    def __init__(self, definition: AbstractToolDefinition, instance: Optional[Any]):
        self.definition = definition
        if definition.tool_source is None:
            self.func = definition.func
        else:
            self.source_instance = instance
            self.func = getattr(self.source_instance, definition.func.__name__)

    @abstractmethod
    async def __call__(self, tool_call_id: str, context: AbstractInteractionContext = None, *args, **kwargs) -> AbstractToolCallResult:
        pass

    @abstractmethod
    def call_sync(self, tool_call_id: str, context: AbstractInteractionContext = None, *args, **kwargs) -> AbstractToolCallResult:
       pass

    @abstractmethod
    def call_as_task(self, tool_call_id: str, context: AbstractInteractionContext = None, *args, **kwargs) -> "asyncio.Task":
        pass

    @abstractmethod
    def register(self):
        pass

    @property
    def name(self) -> str:
        return self.definition.name

    @property
    def schemas(self) -> Dict[str, Dict[str, Any]]:
        return self.definition.schemas

    @property
    def block(self) -> Optional[str]:
        return self.definition.block
