from typing import Dict, Any, Mapping
from abc import abstractmethod

class RenderVariableProvider:
    def populate_render_variables(self, context, data: Mapping[str, Any]):
        """Hook to populate the render variables

        Args:
            data (Dict[str, Any]): The data dictionary to populate
        """
        pass