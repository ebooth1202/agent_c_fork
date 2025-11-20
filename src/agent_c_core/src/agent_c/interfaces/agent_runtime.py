from typing import Any, TYPE_CHECKING
from abc import ABC, abstractmethod

if TYPE_CHECKING:
    from agent_c.interfaces.env_provider import AbstractEnvProvider
    from agent_c.interfaces.interaction_context import AbstractInteractionContext


class AbstractAgentRuntime(ABC):
    env_provider: 'AbstractEnvProvider'
    vendor: str
    client: Any
    concurrency_limit: int

    def __init__(self, vendor: str, env_provider: 'AbstractEnvProvider', client: Any = None, concurrency_limit: int = -1, **kwargs) -> None:
        self.env_provider = env_provider
        self.vendor: str = vendor
        self.client: Any = client
        self.concurrency_limit: int =concurrency_limit

    @classmethod
    def client(cls, env_provider: 'AbstractEnvProvider', **kwargs) -> Any:
        pass

    @abstractmethod
    def count_tokens(self, text: str) -> int:
        pass

    @abstractmethod
    async def chat(self, context: 'AbstractInteractionContext'):
        pass