from typing import Dict, Any, Mapping

class RenderVariableProvider:
    def populate_render_variables(self, context: Any, data: Mapping[str, Any]):
        """Hook to populate the render variables

        Args:
            context (AbstractInteractionContext): The interaction context
            data (Dict[str, Any]): The data dictionary to populate
        """
        pass