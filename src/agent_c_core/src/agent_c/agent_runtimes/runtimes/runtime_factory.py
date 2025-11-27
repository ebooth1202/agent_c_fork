import os
from pathlib import Path
from typing import Dict, Any, Optional, Union, Type, TYPE_CHECKING
from agent_c.interfaces.runtime_factory import AbstractRuntimeFactoryUserAdapter
from agent_c.interfaces import UserOrUserID, ensure_user_id
from agent_c.interfaces.env_provider import AbstractEnvProvider
from agent_c.interfaces.runtime_factory import AbstractRuntimeFactory
from agent_c.util.os_env_provider import OSEnvProvider
from agent_c.config import locate_config_path
from agent_c.tools.tool_cache import ToolCache

if TYPE_CHECKING:
    from agent_c.agent_runtimes.agent_config_loader import AgentConfigLoader


class RuntimeFactoryUserAdapter(AbstractRuntimeFactoryUserAdapter):
    def __init__(self,
                 user: UserOrUserID,
                 runtime_factory: 'RuntimeFactory',
                 agent_config_loader: 'AgentConfigLoader'):
        super().__init__(user, runtime_factory)
        user_id: str = ensure_user_id(user)
        self.tool_cache_path = runtime_factory.tool_cache_path.joinpath(f"{user_id}")
        os.makedirs(self.tool_cache_path, exist_ok=True)
        self.tool_cache: ToolCache = ToolCache(cache_path=self.tool_cache_path)
        self.agent_config_loader = agent_config_loader


class RuntimeFactory(AbstractRuntimeFactory):

    def __init__(self,
                 model_configs: Optional[Dict[str, Any]] = None,
                 default_vendor: str = "claude",
                 agent_config_loader: Optional['AgentConfigLoader'] = None,
                 extra_runtimes: Optional[Dict[str, Type['BaseAgentRuntime']]] = None,
                 tool_cache_dir: Optional[Union[str, Path]] = None) -> None:
        super().__init__()
        self._vendor_agent_map = self.build_vendor_map(extra=extra_runtimes)
        self.model_configs: Dict[str, Any] = model_configs
        if self.model_configs is None:
            from agent_c.agent_runtimes.model_config_loader import ModelConfigurationLoader
            self.model_configs = ModelConfigurationLoader.instance().flattened_config()

        self.runtime_cache: Dict[str, Dict[str, 'BaseAgentRuntime']] = {}
        self.default_vendor = default_vendor
        if tool_cache_dir:
            if isinstance(tool_cache_dir, Path):
                self.tool_cache_path: Path =tool_cache_dir
            else:
                self.tool_cache_path: Path = Path(tool_cache_dir)
        else:
            self.tool_cache_path: Path = Path(locate_config_path()).joinpath(".tool_cache")

        self.tool_cache: ToolCache = ToolCache(cache_path=self.tool_cache_path)

        self.agent_config_loader = agent_config_loader


    def build_vendor_map(self, extra: Optional[Dict[str, Type['BaseAgentRuntime']]]) -> Dict[str, Type['BaseAgentRuntime']]:
        from .gpt import AzureGPTAgentRuntime, GPTAgentRuntime
        from .gpt_conversations import GPTConversationsRuntime, AzureGPTConversationsRuntime
        from .gemini import GeminiAgentRuntime
        from .claude import ClaudeAgentRuntime, ClaudeBedrockAgentRuntime

        vendor_agent_map = {
            "azure_openai": AzureGPTAgentRuntime,
            "openai": GPTAgentRuntime,
            "openai_conversations": GPTConversationsRuntime,
            "azure_openai_conversations": AzureGPTConversationsRuntime,
            "claude": ClaudeAgentRuntime,
            "bedrock": ClaudeBedrockAgentRuntime,
            "gemini": GeminiAgentRuntime,
        }

        self._vendor_agent_map = vendor_agent_map
        if extra:
            self._vendor_agent_map.update(extra)
        return self._vendor_agent_map

    def _vendor_for_agent_config(self, agent_config: 'AbstractAgentConfiguration', default: Optional[str] = None) -> str:
        default = default or self.default_vendor
        if not hasattr(agent_config, 'model_id') or agent_config.model_id not in self.model_configs:
            return default

        model_config = self.model_configs.get(agent_config.model_id)
        if not model_config or "vendor" not in model_config:
            return default

        return model_config["vendor"]


    def runtime_for_user_agent(self, agent_config: 'AbstractAgentConfiguration', user_or_user_id: Optional[UserOrUserID] = "global", default_vendor: Optional[str] = None):
        """Get or create a runtime instance for the given agent configuration."""
        return self.get_vendor_runtime_for_user(self._vendor_for_agent_config(agent_config, default_vendor), user_or_user_id)

    def clear_runtime_for_agent(self, agent_config: 'AbstractAgentConfiguration', user_or_user_id: Optional[UserOrUserID] = "global") -> None:
        """Clear the runtime associated with the given agent configuration."""
        vendor_name = self._vendor_for_agent_config(agent_config)
        self.clear_vendor_runtime_for_user(vendor_name, user_or_user_id)

    def get_vendor_runtime_for_user(self, vendor: str, user_or_user_id: Optional[UserOrUserID] = "global"):
        """Get or create a vendor-specific runtime instance for the given user."""
        user_id: str = ensure_user_id(user_or_user_id)
        runtime_cls = self._vendor_agent_map[vendor]

        if hasattr(user_or_user_id, 'get_env'):
            env_provider: AbstractEnvProvider = user_or_user_id
        else:
            env_provider = OSEnvProvider()

        client = runtime_cls.client(env_provider=env_provider)
        return runtime_cls(client=client, env_provider=env_provider, model_configs=self.model_configs)

    def clear_vendor_runtime_for_user(self, vendor_name: str, user_or_user_id: Optional[UserOrUserID] = "global") -> None:
        """Clear the vendor-specific runtime associated with the given user."""
        user_id = ensure_user_id(user_or_user_id)
        if user_id in self.runtime_cache and vendor_name in self.runtime_cache[user_id]:
            del self.runtime_cache[user_id][vendor_name]


    def clear_all_runtimes_for_user(self, user_or_user_id: Optional[UserOrUserID] = "global") -> None:
        """Clear all runtimes associated with the given user."""
        user_id = ensure_user_id(user_or_user_id)
        if user_id in self.runtime_cache:
            del self.runtime_cache[user_id]

    def clear_all_runtimes(self) -> None:
        """Clear all runtimes managed by this factory."""
        self.runtime_cache = {}

    def adapt_for_user(self, user_or_user_id: UserOrUserID, agent_config_loader: Optional['AgentConfigLoader'] = None) -> RuntimeFactoryUserAdapter:
        """Create a user-specific adapter for this runtime factory."""
        if hasattr(user_or_user_id, 'runtime_factory') and user_or_user_id.runtime_factory is not None:
            return user_or_user_id.runtime_factory

        if agent_config_loader is None:
            agent_config_loader = self.agent_config_loader

        user_id = ensure_user_id(user_or_user_id)
        adapter = RuntimeFactoryUserAdapter(user=user_id, runtime_factory=self, agent_config_loader=agent_config_loader)

        if hasattr(user_or_user_id, 'runtime_factory'):
            user_or_user_id.runtime_factory = adapter

        return adapter