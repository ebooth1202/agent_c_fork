import mcp as mcp
from agent_c.tools import tool


def create_mcp_proxy(mcp_session: mcp.ClientSession, mcp_tool: mcp.Tool):
    """
    Create a CallableTool that proxy to the given MCP client session tool.
    """

    @tool(name_prefix='mcp', name=mcp_tool.name, description=mcp_tool.description, params=mcp_tool.inputSchema)
    async def mcp_tool_proxy(*args, **kwargs):
        return await mcp_session.call_tool(name=mcp_tool.name, *args, **kwargs)