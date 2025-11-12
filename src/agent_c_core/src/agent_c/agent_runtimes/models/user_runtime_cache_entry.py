from typing import Dict, Any, List

from agent_c.tools.base_workspace import BaseWorkspace
from agent_c.chat.models import ChatUser
from agent_c.tools import ToolChest, ToolCache
from agent_c.agent_runtimes.runtimes import ClaudeAgentRuntime, AzureGPTAgentRuntime, ClaudeBedrockAgentRuntime, GeminiAgentRuntime, GPTAgentRuntime, BaseAgentRuntime

from agent_c.agent_runtimes.models.agent_config import CurrentAgentConfiguration



class UserRuntimeCacheEntry:
    __vendor_agent_map = {
        "azure_openai": AzureGPTAgentRuntime,
        "openai": ClaudeAgentRuntime,
        "claude": ClaudeAgentRuntime,
        "bedrock": ClaudeBedrockAgentRuntime,
        "gemini": GeminiAgentRuntime,
    }

    user: 'ChatUser'
    tool_chest: 'ToolChest'
    tool_cache: 'ToolCache'
    model_configs: Dict[str, Any]
    runtime_cache: Dict[str, BaseAgentRuntime]

    def __init__(self,  user: 'ChatUser', tool_chest: 'ToolChest', tool_cache: 'ToolCache',
                    model_configs: Dict[str, Any]):
        self.user = user
        self.tool_chest = tool_chest
        self.tool_cache = tool_cache
        self.model_configs = model_configs
        self.runtime_cache = {}

    def runtime_for_agent(self, agent_config: CurrentAgentConfiguration):
        model_config = self.model_configs[agent_config.model_id]

        if model_config.vendor in self.runtime_cache:
            return self.runtime_cache[model_config.vendor]
        else:
            self.runtime_cache[model_config.vendor] = self._user_runtime_for_model(model_config)
            return self.runtime_cache[model_config.vendor]

    async def runtime_and_tools_for_agent(self, agent_config: CurrentAgentConfiguration):
        runtime = self.runtime_for_agent(agent_config)
        await self.tool_chest.instantiate_tools(agent_config.tools)
        return runtime


    def _user_runtime_for_model(self, model_config: Dict[str, any]) -> BaseAgentRuntime:
        runtime_cls = self.__vendor_agent_map[model_config["vendor"]]
        client = runtime_cls.client(self.user)
        return runtime_cls(client=client)

