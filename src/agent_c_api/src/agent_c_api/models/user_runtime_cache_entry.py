from typing import Dict, Any, List

from agent_c.tools.base import BaseWorkspace
from pydantic import Field

from agent_c.models import BaseModel, ChatUser
from agent_c.tools import ToolChest, ToolCache
from agent_c.agents import ClaudeChatAgent, BaseAgent
from agent_c.agent_runtimes.runtimes.claude import ClaudeBedrockChatAgent
from agent_c.agent_runtimes.runtimes.gpt import AzureGPTChatAgent, GPTChatAgentRuntime
from agent_c.agent_runtimes.models.agent_config import CurrentAgentConfiguration



class UserRuntimeCacheEntry(BaseModel):
    __vendor_agent_map = {
        "azure_openai": AzureGPTChatAgent,
        "openai": GPTChatAgentRuntime,
        "claude": ClaudeChatAgent,
        "bedrock": ClaudeBedrockChatAgent
    }

    user: ChatUser = Field(..., description="The user ID associated with the cache entry")
    tool_chest: ToolChest = Field(..., description="The tool chest instance for the user")
    tool_cache: ToolCache = Field(..., description="The tool cache instance for the user")
    model_configs: Dict[str, Any] = Field(..., description="The model configurations available to the user")
    runtime_cache: Dict[str, BaseAgent] = Field(default_factory=dict, description="Cache of runtime agents by model ID")
    workspaces: List[BaseWorkspace] = Field(default_factory=list, description="The list of workspaces associated with the user")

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


    def _user_runtime_for_model(self, model_config: Dict[str, any]) -> BaseAgent:
        runtime_cls = self.__vendor_agent_map[model_config["vendor"]]
        client = runtime_cls.client(self.user)
        return runtime_cls(model_configs=self.model_configs, client=client)

