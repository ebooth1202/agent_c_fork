from agent_c.tools.tool_decorator import agentc_tool
from agent_c.tools.tool_source import ToolSource

class ClaudeWebSearchTools(ToolSource):
    """The web search tool gives Claude direct access to real-time web content, allowing it to answer questions with up-to-date information beyond its knowledge cutoff. Claude automatically cites sources from search results as part of its answer.."""
    __schema={
            "type": "web_search_20250305",
            "name": "web_search",
            "max_uses": 5
    }

    @agentc_tool(name="web_search", force_schema=__schema, use_prefix=False)
    def web_search(self, command: str) -> str:
        pass