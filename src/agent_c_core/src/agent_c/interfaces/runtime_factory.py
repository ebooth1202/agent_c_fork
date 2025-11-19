from typing import Optional, TYPE_CHECKING

from agent_c.interfaces import UserOrUserID
from agent_c.interfaces.agent_configuration import AbstractAgentConfiguration

if TYPE_CHECKING:
    from agent_c.agent_runtimes.agent_config_loader import AgentConfigLoader


class AbstractRuntimeFactory:
    def runtime_for_user_agent(self, agent_config: AbstractAgentConfiguration, user_or_user_id: Optional[UserOrUserID] = "global"):
        """Get or create a runtime instance for the given agent configuration."""
        raise NotImplementedError()

    def clear_runtime_for_user_agent(self, agent_config: AbstractAgentConfiguration, user_or_user_id: Optional[UserOrUserID] = "global") -> None:
        """Clear the runtime associated with the given agent configuration."""
        raise NotImplementedError()

    def get_vendor_runtime_for_user(self, vendor_name: str, user_or_user_id: Optional[UserOrUserID] = "global"):
        """Get or create a vendor-specific runtime instance for the given user."""
        raise NotImplementedError()

    def clear_vendor_runtime_for_user(self, vendor_name: str, user_or_user_id: Optional[UserOrUserID] = "global") -> None:
        """Clear the vendor-specific runtime associated with the given user."""
        raise NotImplementedError()

    def clear_all_runtimes_for_user(self, user_or_user_id: Optional[UserOrUserID] = "global") -> None:
        """Clear all runtimes associated with the given user."""
        raise NotImplementedError()

    def clear_all_runtimes(self) -> None:
        """Clear all runtimes managed by this factory."""
        raise NotImplementedError()

class AbstractRuntimeFactoryUserAdapter():
    def __init__(self, user: UserOrUserID, runtime_factory: AbstractRuntimeFactory, agent_config_loader: 'AgentConfigLoader'):
        self.user = user
        self.runtime_factory = runtime_factory
        self.agent_config_loader: 'AgentConfigLoader' = agent_config_loader

    def runtime_for_agent(self, agent_config: AbstractAgentConfiguration):
        """Get or create a runtime instance for the given agent configuration."""
        return self.runtime_factory.runtime_for_user_agent(agent_config, self.user)

    def clear_runtime_for_agent(self, agent_config: AbstractAgentConfiguration) -> None:
        """Clear the runtime associated with the given agent configuration."""
        return self.runtime_factory.clear_runtime_for_user_agent(agent_config, self.user)

    def get_vendor_runtime(self, vendor_name: str):
        """Get or create a vendor-specific runtime instance for the given user."""
        return self.runtime_factory.get_vendor_runtime_for_user(vendor_name, self.user)

    def clear_vendor_runtime(self, vendor_name: str) -> None:
        """Clear the vendor-specific runtime associated with the given user."""
        return self.runtime_factory.clear_vendor_runtime_for_user(vendor_name, self.user)

    def clear_runtimes(self) -> None:
        """Clear all runtimes associated with the given user."""
        return self.runtime_factory.clear_all_runtimes_for_user(self.user)






