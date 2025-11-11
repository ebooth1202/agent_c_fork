import yaml
from typing import List, Dict, Any, Optional, TYPE_CHECKING

from agent_c.models.client_tool_info import ClientToolInfo
from agent_c.models.context.base import BaseContext
from agent_c.util.logging_utils import LoggingManager
from agent_c.agent_runtimes.models.runtime_events import RenderMediaEvent, BaseEvent
from .tool_source import ToolSource
from agent_c.util import to_snake_case

from agent_c.util.registries.tool_source import ToolSourceRegistry
from agent_c.config import locate_config_path
from agent_c.interfaces.env_provider import AbstractEnvProvider
from agent_c.interfaces.interaction_context import AbstractInteractionContext

if TYPE_CHECKING:
    from agent_c.models.context.interaction_context import InteractionContext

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

    def __init__(self, name: Optional[str] = None,  env_provider: Optional[AbstractEnvProvider] = None) -> None:
        super(name, env_provider)
        """
        Initializes the Toolset with the provided options.

        Args:
            kwargs:
                name (str): The name of the toolset.

        """
        self.logger = LoggingManager(self.__class__.__name__).get_logger()
        self.agent_c_config_path: str = locate_config_path()

        if self.name is None:
            self.name = to_snake_case(self.__class__.__name__).removesuffix("tools").removesuffix("toolset")

        if self.agent_instructions is None:
            self.agent_instructions = f"blocks/tools/{self.name}/agent_instructions.md"

        if self.user_instructions is None:
            self.user_instructions = self.__class__.__doc__

        if self.needed_keys:
            self.valid = self.env_provider.validate_keys(self.needed_keys)

        # Log environment validation failure
        if not self.valid and self.needed_keys:
            missing_keys = [key for key in self.needed_keys if not self.env_provider.get_env(key)]
            self.logger.warning(f"Toolset {self.name} marked invalid - missing required environment variables: {missing_keys}")

    def get_env(self, val: str, default: Optional[str] = None) -> Optional[str]:
        """
        Retrieves an environment variable using the env_provider.

        Args:
            val (str): The name of the environment variable to retrieve.
            default (Optional[str]): The default value to return if the variable is not found.

        Returns:
            Optional[str]: The value of the environment variable or the default.
        """
        return self.env_provider.get_env(val, default)

    def _count_tokens(self, text: str, context: AbstractInteractionContext) -> int:
        if not text or len(text) == 0:
            return 0

        return context.agent_runtime.count_tokens(text)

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

    def _yaml_dump(self, data: Any) -> str:
        """
        Dumps data to a YAML formatted string.

        Args:
            data (Any): The data to be dumped.

        Returns:
            str: The YAML formatted string.
        """
        return yaml.dump(data, allow_unicode=True, sort_keys=False)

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
                                              **context.callback_opts)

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
