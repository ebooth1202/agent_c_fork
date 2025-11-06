from typing import Dict, Any, Optional


class EnvProvider:
    """Interface for providing environment key-value pairs."""
    @property
    def env_keys(self) -> Dict[str, Any]:
        return {}

    def get_env_key(self, key_name: str, default: str = None) -> Optional[str]:
        pass

    def set_env_key(self, key_name: str, key_value: str) -> None:
        pass