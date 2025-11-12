from typing import Dict, Any, Mapping, TYPE_CHECKING

if TYPE_CHECKING:
    from agent_c.interfaces.interaction_context import AbstractInteractionContext


class RenderVariableProvider:
    def populate_render_variables(self, context: 'AbstractInteractionContext', data: Mapping[str, Any]):
        """Hook to populate the render variables

        Args:
            context (AbstractInteractionContext): The interaction context
            data (Dict[str, Any]): The data dictionary to populate
        """
        pass