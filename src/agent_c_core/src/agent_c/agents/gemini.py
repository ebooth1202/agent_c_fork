import os
from openai import AsyncOpenAI
from agent_c.agents.gpt import GPTChatAgent

class GeminiChatAgent(GPTChatAgent):
    @classmethod
    def client(cls, env_loader):
        return AsyncOpenAI(api_key=env_loader.get_env_key("GEMINI_API_KEY"),
                           base_url="https://generativelanguage.googleapis.com/v1beta/openai/")
