from textwrap import dedent

import yaml
from typing import List, Dict, Any, Optional, TYPE_CHECKING, TypeVar, Type

from agent_c.models.client_tool_info import ClientToolInfo
from agent_c.models.context.base import BaseContext
from agent_c.util.logging_utils import LoggingManager
from agent_c.agent_runtimes.models.runtime_events import RenderMediaEvent, BaseEvent
from .tool_source import ToolSource
from agent_c.config import locate_config_path
from agent_c.interfaces.interaction_context import AbstractInteractionContext
from ..util.registries.callable_tool import CallableToolRegistry

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext


T = TypeVar('T', bound='ToolSource')

class Toolset(ToolSource):
    tool_sep: str = "_"
    tool_dependencies: Dict[str, List[str]] = {}
    client_tool_registry: List[ClientToolInfo] = None
    provider: str = "agent_c"

    # Subclasses can define these
    use_prefix: bool = True
    tool_role: str = "assistant"
    needed_keys: Optional[List[str]] = []
    missing_keys: Optional[List[str]] = []
    required_tools: Optional[List[str]] = []

    @classmethod
    def register(cls, tool_cls: Any, required_tools: Optional[List[str]] = None) -> None:
        pass


    @classmethod
    def default_context(cls) -> Optional[BaseContext]:
        """
        Returns the default context for the toolset.

        Returns:
            Optional[BaseContext]: The default context, or None if not set.
        """
        return None

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.logger = LoggingManager(self.__class__.__name__).get_logger()
        self.agent_c_config_path: str = locate_config_path()
        self.valid = True
        self.name = self.name or self.__class__.name
        self.provider = self.provider or self.__class__.provider
        self.agent_instructions = self.agent_instructions or self.__class__.agent_instructions
        self.user_instructions = self.user_instructions or self.__class__.agent_instructions
        self.needed_keys = self.needed_keys or self.__class__.needed_keys

    def _safe_tool_memcache(self, context: Optional['InteractionContext'] = None) -> Dict[str, Any]:
        if context is not None and context.chat_user is not None and hasattr(context.chat_user, 'tool_memcache'):
            return context.chat_user.tool_memcache(self.name)

        if not hasattr(self, '_tool_memcache'):
            self._tool_cache = {}

        return self._tool_cache.setdefault(self.name, {})

    def _safe_tool_config(self, context: Optional['InteractionContext'] = None) -> Dict[str, Any]:
        if context is not None and context.chat_user is not None and hasattr(context.chat_user, 'tool_configuration'):
            if not self.name in context.chat_user.tool_configuration:
                context.chat_user.tool_configuration[self.name] = {}
            return context.chat_user.tool_configuration[self.name]

        if not hasattr(self, '_tool_config'):
            self._tool_config = {}

        return self._tool_config

    def get_dependency_as( self, tool_source_name: str,   expected_type: Type[T], context: Optional['InteractionContext']) -> Optional[T]:
        cached_instance: Optional['ToolSource'] = self._safe_tool_memcache(context).get(tool_source_name)
        if cached_instance is not None:
            return cached_instance

        instance = CallableToolRegistry.instantiate_source(tool_source_name, context.chat_user, context.chat_user.tool_providers)

        if instance is not None:
            if isinstance(instance, expected_type):
                context.chat_user.tool_memcache(self.name)[tool_source_name] = instance
                return instance
            raise TypeError(f"Expected {expected_type.__name__}, got {type(instance).__name__}")

        return None

    def get_dependency(self, tool_source_name: str, context: 'InteractionContext') -> Optional['ToolSource']:
        cached_instance: Optional['ToolSource'] = context.chat_user.tool_memcache(self.name).get(tool_source_name)
        if cached_instance is not None:
            return cached_instance  # type: ignore

        instance = CallableToolRegistry.instantiate_source(tool_source_name, context.chat_user, context.chat_user.tool_providers)
        if instance is not None:
            context.chat_user.tool_memcache(self.name)[tool_source_name] = instance
            return instance  # type: ignore

        return None

    def _count_tokens(self, text: str, context: AbstractInteractionContext) -> int:
        if not text or len(text) == 0:
            return 0

        return context.agent_runtime.count_tokens(text)

    def _serialize(self, data: Any) -> str:
        """
        Serializes data to a sting.

        Args:
            data (Any): The data to be serialized.
        Returns:
            str: The serialized data as a string.
        """
        # For simple types, convert directly to string
        if isinstance(data, (str, int, float, bool, type(None))):
            return str(data)

        # For complex objects (dict, list, custom objects, etc.), use YAML
        return yaml.dump(data, allow_unicode=True, sort_keys=False, indent=2)

    async def _render_media_markdown(self, context: AbstractInteractionContext, markdown_text: str, sent_by: str) -> None:
        await self._raise_render_media(context=context, sent_by_function=sent_by, content_type="text/markdown", content=markdown_text)

    async def _raise_render_media(self, context: AbstractInteractionContext, content_type: str, name: Optional[str] = None,
                                  url: Optional[str] = None, content: Optional[str] = None, content_bytes: Optional[bytes] = None,
                                  sent_by_class: Optional[str] = None, sent_by_function: Optional[str] = None, file_name: Optional[str] = None,
                                  foreign_content: bool = False) -> None:
        """
        Raises a render media event. Either content, content_bytes, or url must be provided.
        Will encode content_bytes to base64 if provided.

        Args:
            context (InteractionContext): The interaction context.
            content_type (str): The content type of the media.
            name (Optional[str]): The name of the media.
            url (Optional[str]): The URL of the media.
            content (Optional[str]): The content of the media as a base64 string.
            content_bytes (Optional[bytes]): The content of the media as raw bytes.
            sent_by_class (Optional[str]): The class name sending the event.
            sent_by_function (Optional[str]): The function name sending the event.
            file_name (Optional[str]): The file name of the media.
            foreign_content (bool): Whether the content is foreign.
        """

        if content is None and content_bytes is None and url is None:
            raise ValueError("Either content, content_bytes, or url must be provided for RenderMediaEvent.")

        if content is None and content_bytes is not None:
            import base64
            content = base64.b64encode(content_bytes).decode('utf-8')
            content_bytes = None  # Clear content_bytes to avoid duplication


        render_media_event = RenderMediaEvent(content_type=content_type,
                                              name=name,
                                              url=url,
                                              content=content,
                                              content_bytes=content_bytes,
                                              sent_by_class=sent_by_class or self.name,
                                              sent_by_function=sent_by_function,
                                              foreign_content=foreign_content,
                                              **context.event_opts)

        await context.notifier.send_event(render_media_event)

    @staticmethod
    async def send_event(event: BaseEvent, context: AbstractInteractionContext) -> None:
        """
        Sends a generic event through the streaming callback.

        Args:
            event (BaseEvent): The event to be sent.
            context (InteractionContext): The interaction context.
        """
        await context.notifier.send_event(event)

    async def post_init(self) -> None:
        """
        Optional post-initialization method that can be used for additional setup.
        """
        pass

    def _validate_env_keys(self, needed_keys: List[str]) -> bool:
        """
        Validates that certain environment keys are present and non-empty.

        Args:
            needed_keys (List[str]): List of keys to check in the environment.

        Returns:
            bool: True if all needed keys are present and non-empty, False otherwise.
        """
        return self.env_provider.validate_keys(needed_keys)
