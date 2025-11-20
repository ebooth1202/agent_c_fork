import yaml
import feedparser

from pathlib import Path
from typing import List, TYPE_CHECKING

from agent_c.tools.tool_set import Toolset
from .feeds import RSSToolFeed, default_feeds
from .prompt import RSSSection
from agent_c.tools.tool_decorator import agentc_tool

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext

class RssTools(Toolset):
    """
    Allows your agent to stay updated with the latest news, blogs, and content from RSS feeds.
    Your agent can fetch and monitor RSS feeds from various sources to keep you informed about
    topics that matter to you, from news outlets to personal blogs and industry updates.
    """
    def __init__(self, **kwargs):
        super().__init__(**kwargs, name='rss')
        self.system_feeds: List[RSSToolFeed] = self._load_feeds()
        self.section = RSSSection(system_feeds=system_feeds)

    def _load_feeds(self):
        feed_path = Path(self.agent_c_config_path).joinpath("rss_feeds.yaml")
        if feed_path.exists():
            with open(feed_path, 'r') as f:
                feed_dicts = yaml.load(f, Loader=yaml.FullLoader)
                feeds = [RSSToolFeed(**feed_dict) for feed_dict in feed_dicts]
                return feeds
        else:
            with open(feed_path, 'w') as f:
                yaml.dump([feed.model_dump() for feed in default_feeds], f)

            return default_feeds


    @staticmethod
    def _fetch_rss_feed(feed_url, schema):
        feed = feedparser.parse(feed_url)
        extracted_info = [
            {key: entry.get(key, '') for key in schema}
            for entry in feed.entries
        ]

        return  yaml.dump(extracted_info)

    def __find_feed_by_id(self, context: 'InteractionContext',  id: str):

        try:
            user_feeds: List = context.chat_user.meta.get('rss_feeds', [])
            return next(feed for feed in self.system_feeds + user_feeds if feed.id == id)
        except StopIteration:
            self.logger.warning(f"No feed found with the ID: {id}")
            return None

    @agentc_tool()
    async def fetch(self, context: 'InteractionContext', feed_id: str) -> str:
        """
        Fetches the RSS feed for the given feed ID.

        Args:
            feed_id (str): The ID of the RSS feed to fetch.

        Returns:
            str: The extracted information from the RSS feed in YAML format, or an error message if the feed ID is not found.
        """
        feed = self.__find_feed_by_id(context, feed_id)

        if feed is None:
            return f"No feed with the ID `{feed_id}`"

        extracted_info = self.tool_cache.get(feed.url)
        if extracted_info is None:
            extracted_info = self._fetch_rss_feed(feed.url, feed.fields_wanted)
            self.tool_cache.set(feed.url, extracted_info)

        return extracted_info

Toolset.register(RssTools)
