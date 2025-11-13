import os
from typing import Any, Dict, Optional
from agent_c.interfaces.env_provider import AbstractEnvProvider

class OSEnvProvider(AbstractEnvProvider):
    """Environment provider that uses the operating system environment variables."""
    @property
    def env(self) -> Dict[str, Any]:
        return dict(os.environ)

    def get_env(self, key_name: str, default: str = None) -> Optional[str]:
        return os.environ.get(key_name, default)

    def set_env(self, key_name: str, key_value: str) -> None:
        os.environ[key_name] = key_value


def ensure_env_provider(provider: Optional[AbstractEnvProvider] = None) -> AbstractEnvProvider:
    """Ensures that an environment provider is available.

    Args:
        provider (Optional[AbstractEnvProvider]): An optional environment provider.
            If None, a default OSEnvProvider will be created.
    Returns:
        AbstractEnvProvider: The provided or newly created environment provider.
    """
    if provider is None:
        provider = OSEnvProvider()

    return provider