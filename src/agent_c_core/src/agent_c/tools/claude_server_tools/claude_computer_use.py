from agent_c.tools.tool_decorator import agentc_tool
from agent_c.tools.tool_source import ToolSource


class ClaudeComputerUseTools(ToolSource):
    """Claude can analyze data, create visualizations, perform complex calculations, run system commands, create and edit files, and process uploaded files directly within the API conversation. The code execution tool allows Claude to run Bash commands and manipulate files, including writing code, in a secure, sandboxed environment."""
    __schema={
            "type": "computer_20250124",
            "name": "computer",
            "display_width_px": 3840,
            "display_height_px": 2160,
            "display_number": 1,
        }
    @agentc_tool(name="computer", force_schema=__schema, use_prefix=False)
    def computer(self, command: str) -> str:
        pass