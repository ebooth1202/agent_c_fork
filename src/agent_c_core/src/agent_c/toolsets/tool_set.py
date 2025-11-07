import os
import re
import copy
import yaml
import inspect
import markdown

from typing import Union, List, Dict, Any, Optional, TYPE_CHECKING, Callable

from agent_c.models.client_tool_info import ClientToolInfo
from agent_c.toolsets.tool_cache import ToolCache
from agent_c.models.context.base import BaseContext
from agent_c.util.logging_utils import LoggingManager
from agent_c.models.events import RenderMediaEvent, BaseEvent
from agent_c_api.core.util.env_provider import EnvProvider

from .tool_source import ToolSource
from .provider import ToolProvider
from .tool_decorator import tool # noqa
from ..util import to_snake_case

from agent_c.util.registries.tool_source import ToolSourceRegistry

if TYPE_CHECKING:
    from agent_c.models.context.interaction_context import InteractionContext

class Toolset(ToolSource):
    tool_sep: str = "_"
    tool_dependencies: Dict[str, List[str]] = {}
    client_tool_registry: List[ClientToolInfo] = None

    # Subclasses can define these
    use_prefix: bool = True
    tool_role: str = "assistant"
    needed_keys: Optional[List[str]] = []
    missing_keys: Optional[List[str]] = []
    required_tools: Optional[List[str]] = []

    @classmethod
    def register(cls, tool_cls: Any, _: Optional[List[str]] = None) -> None:
        ToolSourceRegistry.register(tool_cls)


    @classmethod
    def default_context(cls) -> Optional[BaseContext]:
        """
        Returns the default context for the toolset.

        Returns:
            Optional[BaseContext]: The default context, or None if not set.
        """
        return None

    def __init__(self,
                 env_loader: EnvProvider,
                 agent_c_config_path: str,
                 tool_provider: ToolProvider,
                 tool_cache: ToolCache,
                 send_to_all_user_sessions_proc: Optional[Callable] = None,
                 **kwargs: Any) -> None:
        """
        Initializes the Toolset with the provided options.

        Args:
            kwargs:
                name (str): The name of the toolset.

        """
        self.logger = LoggingManager(self.__class__.__name__).get_logger()
        self.env_loader: EnvProvider = env_loader
        self.send_to_all_user_sessions_proc: Optional[Callable] = send_to_all_user_sessions_proc
        self.agent_c_config_path: str = agent_c_config_path
        self._schemas: list[Dict[str, Any]] = []

        if self.name is None:
            self.name = to_snake_case(self.__class__.__name__).removesuffix("tools").removesuffix("toolset")

        if self.agent_instructions is None:
            self.agent_instructions = f"blocks/tools/{self.name}/agent_instructions.md"

        if self.user_instructions is None:
            self.user_instructions = self.__class__.__doc__

        self.tool_chest: ToolProvider = tool_provider
        self.tool_cache: ToolCache = tool_cache

        if self.needed_keys:
            self.valid = self._validate_env_keys(self.needed_keys)

        # Log environment validation failure
        if not self.valid and self.needed_keys:
            missing_keys = [key for key in self.needed_keys if not env_loader.get_env_key(key)]
            self.logger.warning(f"Toolset {self.name} marked invalid - missing required environment variables: {missing_keys}")


    async def send_to_all_user_sessions(self, user_id: str, event: BaseEvent) -> None:
        """
        Sends an event to all user sessions using the ui_session_manager.

        Args:
            user_id (str): The ID of the user.
            event (BaseEvent): The event to be sent.
        """
        if self.send_to_all_user_sessions_proc:
            await self.send_to_all_user_sessions_proc(user_id, event)

    def get_env(self, val: str, default: Optional[str] = None) -> Optional[str]:
        """
        Retrieves an environment variable using the env_loader.

        Args:
            val (str): The name of the environment variable to retrieve.
            default (Optional[str]): The default value to return if the variable is not found.

        Returns:
            Optional[str]: The value of the environment variable or the default.
        """
        return self.env_loader.get_env_key(val, default)

    def _count_tokens(self, text: str, context: 'InteractionContext') -> int:
        if not text or len(text) == 0:
            return 0

        return context.agent_runtime.count_tokens(text)

    def get_dependency(self, toolset_name: str) -> Optional['Toolset']:
        """
        Safely get a dependency toolset by name.
        This is a safer way to access dependencies than going through tool_chest.active_tools directly.
        
        Args:
            toolset_name: Name of the dependency toolset to get
            
        Returns:
            The toolset instance if found, None otherwise
            
        Example:
            base_toolset = self.get_dependency('BaseToolset')
            if base_toolset:
                # Use the toolset safely
                pass
        """
        if not self.tool_chest:
            raise RuntimeError(f"Toolset {self.name} attempted to access dependency {toolset_name} but no tool_chest is available")


        return self.tool_chest.available_tools.get(toolset_name)

    @property
    def prefix(self) -> str:
        """
        Returns the prefix for the toolset.

        Returns:
            str: The prefix for the toolset.
        """
        if self.use_prefix:
            return f"{self.name}{Toolset.tool_sep}"

        return ""

    async def call(self, tool_name: str, context: 'InteractionContext', args: Dict[str, Any]) -> str:
        """
        Calls a tool on this toolset with the given name and arguments.

        Args:
            tool_name (str): The name of the tool to call.
            args (dict[str, Any]): The arguments to pass to the tool.

        Returns:
            Any: The result of the tool call.
        """
        function_name = tool_name.removeprefix(self.prefix)
        function_to_call: Any = getattr(self, function_name)
        return await function_to_call(context=context, **args)

    def _yaml_dump(self, data: Any) -> str:
        """
        Dumps data to a YAML formatted string.

        Args:
            data (Any): The data to be dumped.

        Returns:
            str: The YAML formatted string.
        """
        return yaml.dump(data, allow_unicode=True, sort_keys=False)

    async def _render_media_markdown(self, context: 'InteractionContext', markdown_text: str, sent_by: str) -> None:
        await self._raise_render_media(context=context, sent_by_function=sent_by, content_type="text/markdown", content=markdown_text)

    async def _raise_render_media(self, context: 'InteractionContext', content_type: str, name: Optional[str] = None,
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
                                              **context.callback_opts)

        await context.streaming_callback(render_media_event)

    @staticmethod
    async def send_event(event: BaseEvent, context: 'InteractionContext') -> None:
        """
        Sends a generic event through the streaming callback.

        Args:
            event (BaseEvent): The event to be sent.
            context (InteractionContext): The interaction context.
        """
        await context.streaming_callback(event)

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
        for key in needed_keys:
            if not self.env_loader.get_env_key(key):
                return False

        return True

    def tool_schemas(self, vendor: str) -> List[Dict[str, Any]]:
        """
        Returns the tool schemas for the Toolset, in vendor format

        Returns:
            List[Dict[str, Any]]: A list of tool schemas.
        """
        openai_schemas = self._tool_schemas()
        if vendor != "claude":
            return openai_schemas

        schemas = []
        for schema in openai_schemas:
            # Note: Claude server tools have a non-function schema
            if "function" in schema:
                new_schema = copy.deepcopy(schema['function'])
                new_schema['input_schema'] = new_schema.pop('parameters')
                schemas.append(new_schema)
            else:
                schemas.append(schema)

        return schemas


    def _base_schemas(self) -> List[Dict[str, Any]]:
        """
        Generate OpenAI-compatible JSON schemas based on method metadata.

        Returns:
            List[Dict[str, Any]]: A list of JSON schemas for the registered methods in the Toolset.
        """
        if len(self._schemas) > 0:
            return self._schemas

        for name in dir(self):
            if name.startswith('_') or name == 'tool_schemas':
                continue
            try:
                attr = getattr(self, name)
                if inspect.ismethod(attr) and hasattr(attr, 'schema'):
                    schema = copy.deepcopy(attr.schema)
                    if self.use_prefix:
                        schema['function']['name'] = f"{self.prefix}{schema['function']['name']}"
                    self._schemas.append(schema)
            except (AttributeError, RecursionError):
                # Skip attributes that cause issues
                continue

        return self._schemas

    @classmethod
    def get_tool_schemas(cls) -> List[Dict[str, Any]]:
        """
        Generate OpenAI-compatible JSON schemas for this toolset class.
        Returns schemas without prefixes for discovery purposes.

        Returns:
            List[Dict[str, Any]]: A list of JSON schemas for the registered methods.
        """
        schemas = []

        # Use class-level introspection instead of instance
        for name, method in inspect.getmembers(cls, predicate=inspect.isfunction):
            if name.startswith('_') or name == 'tool_schemas':
                continue

            if hasattr(method, 'schema'):
                schema = copy.deepcopy(method.schema)
                schemas.append(schema)

        return schemas