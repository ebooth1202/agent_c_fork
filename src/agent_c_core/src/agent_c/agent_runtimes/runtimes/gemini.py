from typing import Optional

from agent_c.agent_runtimes.runtimes.gpt import GPTAgentRuntime
from agent_c.interfaces.env_provider import AbstractEnvProvider
from agent_c.util.os_env_provider import ensure_env_provider


class GeminiAgentRuntime(GPTAgentRuntime):
    @classmethod
    def client(cls, env_provider: Optional[AbstractEnvProvider] = None, **kwargs) -> 'AsyncOpenAI':
        from openai import AsyncOpenAI
        env_provider = ensure_env_provider(env_provider)
        return AsyncOpenAI(api_key=kwargs.get('api_key',  env_provider.get_env("GEMINI_API_KEY")),
                           base_url=kwargs.get('base_url', env_provider.get_env("GEMINI_BASE_URL","https://generativelanguage.googleapis.com/v1beta/openai/")),
                           **kwargs)
