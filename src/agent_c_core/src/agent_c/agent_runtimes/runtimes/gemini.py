from openai import AsyncOpenAI
from agent_c.agent_runtimes.runtimes.gpt import GPTChatAgentRuntime

class GeminiChatAgent(GPTChatAgentRuntime):
    @classmethod
    def client(cls, env_loader):
        return AsyncOpenAI(api_key=env_loader.get_env("GEMINI_API_KEY"),
                           base_url="https://generativelanguage.googleapis.com/v1beta/openai/")
