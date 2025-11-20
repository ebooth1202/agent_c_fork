from typing import Any
from agent_c.prompt_rendering.prompt_section import PromptSection

class WorkspacePlanningSection(PromptSection):
    """{{blocks_tools_wsp_base_instructions}}"""
    def __init__(self, **data: Any):
        super().__init__(required=True, name="Workspace Planning", render_section_header=False, **data)
