from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from agent_c.interfaces.interaction_context import AbstractInteractionContext


class ContextHelperProvider:
    """
    Interface for providing context helper instances.
    """

    def extend_context(self, context: 'AbstractInteractionContext') -> None:
        """
        Override this to attach helper methods / namespaces to `context`.
        Default implementation does nothing.
        """
        pass