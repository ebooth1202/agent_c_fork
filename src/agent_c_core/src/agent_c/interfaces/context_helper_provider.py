from typing import TYPE_CHECKING, Dict, Any

if TYPE_CHECKING:
    from agent_c.interfaces.interaction_context import AbstractInteractionContext


class ContextHelperProvider:
    """
    Interface for providing context helper methods.
    """

    def extend_context(self, interaction_context: 'InteractionContext', globals: Dict[str, Any]) -> None:
        """
        Override this to attach helper methods / namespaces to `context`.
        Default implementation does nothing.
        """
        pass