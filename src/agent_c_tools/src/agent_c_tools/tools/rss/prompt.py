from typing import List, TYPE_CHECKING
from pydantic import Field

from agent_c.prompt_rendering import PromptSection, prompt_variable
from agent_c_tools.tools.rss.model import RSSToolFeed

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext


class RSSSection(PromptSection):
    """
    # RSS Tool
    The `rss_fetch` tool provides access multiple RSS feeds via a feed ID. The IDs for the validate feeds as well as their descriptions are listed below.

    Tip: You can use the web tool to fetch the full article if the user requests it.

    The feed IDs are snake case versions of the English feed names.

    ## Available RSS Feeds
    {{rss_feed_list}}
    """
    system_feeds: List[RSSToolFeed] = Field(default_factory=list, description="The list of RSS feeds available to the tool.")
    section_type: str = Field("rss_tool", description="The type of the prompt section, used for registration and identification.")

    @prompt_variable
    async def rss_feed_list(self, context: 'InteractionContext') -> str:
        feed_descriptions = []
        for feed in self.system_feeds:
            feed_descriptions.append(f"- {feed.id}: {feed.desc}")

        user_feeds: List = context.chat_user.meta.get('rss_feeds', [])
        for feed in user_feeds:
            feed_descriptions.append(f"- {feed.id}: {feed.desc}")

        return "\n".join(feed_descriptions)
