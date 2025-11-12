from agent_c.agent_runtimes.runtimes.gpt import GPTAgentRuntime

class GeminiAgentRuntime(GPTAgentRuntime):
    @classmethod
    def client(cls, env_loader, **kwargs) -> 'AsyncOpenAI':
        from openai import AsyncOpenAI
        return AsyncOpenAI(api_key=env_loader.get_env("GEMINI_API_KEY"),
                           base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
                           **kwargs)
