from agent_c.tools import Toolset,  agentc_tool


class ThinkTools(Toolset):
    """
    Provides your agent with a dedicated space for reflection and complex reasoning. The agent can use this
    to work through difficult problems step-by-step, organize its thoughts, and maintain context for
    multi-step tasks without cluttering the main conversation.
    """

    @agentc_tool(use_prefix=False)
    async def think(self, thought: str) -> str:
        """
        Use this tool to think about something. It will not obtain new information or change the database, Use it when complex reasoning or some cache memory is needed.
        """
        return ''
