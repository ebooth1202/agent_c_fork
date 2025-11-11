import os
from typing import Any, Dict, Optional
from agent_c.interfaces.env_provider import EnvProvider

class OSEnvProvider(EnvProvider):
    """Environment provider that uses the operating system environment variables."""
    @property
    def env(self) -> Dict[str, Any]:
        return dict(os.environ)

    def get_env(self, key_name: str, default: str = None) -> Optional[str]:
        return os.environ.get(key_name, default)

    def set_env(self, key_name: str, key_value: str) -> None:
        os.environ[key_name] = key_value