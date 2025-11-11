from agent_c.tools.tool_decorator import agentc_tool
from agent_c.tools.tool_source import ToolSource

class ClaudeWebFetchTools(ToolSource):
    """The web fetch tool allows Claude to retrieve full content from specified web pages and PDF documents."""
    __schema = {
            "type": "web_fetch_20250910",
            "name": "web_fetch",
            "max_uses": 5
        }

    @agentc_tool(name="web_fetch", force_schema=__schema, use_prefix=False)
    def web_fetch(self, command: str) -> str:
        pass