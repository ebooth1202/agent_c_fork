from typing import Any, Optional, List, Mapping
from abc import ABC, abstractmethod

class AbstractEnvProvider(ABC):
    """Interface for providing environment key-value pairs."""

    @property
    @abstractmethod
    def env(self) -> Mapping[str, Any]:
        """Returns the environment as a dictionary."""
        pass

    @abstractmethod
    def get_env(self, key_name: str, default: str = None) -> Optional[str]:
        """Retrieves an environment variable."""
        pass

    @abstractmethod
    def set_env(self, key_name: str, key_value: str) -> None:
        """Sets an environment variable."""
        pass

    def set(self, key_name: str, key_value: str) -> None:
        """Alias for set_env to set an environment variable."""
        self.set_env(key_name, key_value)

    def get(self, key_name: str, default: str = None) -> Optional[str]:
        """Alias for get_env to retrieve an environment variable."""
        return self.get_env(key_name, default)

    # Small helper method to determine if certain keys are present
    def validate_keys(self, needed_keys: List[str]) -> bool:
        """
        Validates that certain environment keys are present and non-empty.

        Args:
            needed_keys (List[str]): List of keys to check in the environment.

        Returns:
            bool: True if all needed keys are present and non-empty, False otherwise.
        """
        memo = self.env
        for key in needed_keys:
            if key not in memo or not memo[key]:
                return False

        return True