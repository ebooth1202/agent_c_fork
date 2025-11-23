from pathlib import Path
from typing import List, Dict, Any, Optional, TYPE_CHECKING

from agent_c.tools.tool_set import Toolset
from agent_c.tools.tool_decorator import agentc_tool
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec
from .feeds import RSSToolFeed, default_feeds

if TYPE_CHECKING:
    from agent_c.agent_runtimes.models.interaction_context import InteractionContext


class RssTools(Toolset):
    """
    Allows your agent to stay updated with the latest news, blogs, and content from RSS feeds.
    Your agent can fetch and monitor RSS feeds from various sources to keep you informed about
    topics that matter to you, from news outlets to personal blogs and industry updates.
    """
    
    dependencies = [
        DependencySpec(package="feedparser", spec=">=6.0.0"),
        DependencySpec(package="pyyaml", import_name="yaml", spec=">=6.0")
    ]
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs, name='rss')

    def _get_system_feeds(self, context: 'InteractionContext') -> List[RSSToolFeed]:
        """Get system-wide RSS feeds from config."""
        try:
            import yaml
        except ImportError:
            self.logger.error("PyYAML not installed. Cannot load RSS feeds.")
            return default_feeds
            
        # Use the project-level config path
        from agent_c.config import locate_config_path
        config_path = locate_config_path()
        feed_path = Path(config_path) / "rss_feeds.yaml"
        
        if feed_path.exists():
            with open(feed_path, 'r') as f:
                feed_dicts = yaml.safe_load(f)
                if feed_dicts:
                    feeds = [RSSToolFeed(**feed_dict) for feed_dict in feed_dicts]
                    return feeds
        else:
            # Create default feeds file
            try:
                feed_path.parent.mkdir(parents=True, exist_ok=True)
                with open(feed_path, 'w') as f:
                    yaml.safe_dump([feed.model_dump() for feed in default_feeds], f)
            except Exception as e:
                self.logger.warning(f"Could not create default feeds file: {e}")
                
        return default_feeds

    def _get_user_feeds(self, context: 'InteractionContext') -> List[RSSToolFeed]:
        """Get user-specific RSS feeds from tool config."""
        user_feed_dicts = context.chat_user.tool_config(self.full_name).get('feeds', [])
        return [RSSToolFeed(**feed_dict) for feed_dict in user_feed_dicts]

    def _get_all_feeds(self, context: 'InteractionContext') -> List[RSSToolFeed]:
        """Get all available feeds (system + user)."""
        return self._get_system_feeds(context) + self._get_user_feeds(context)

    def _find_feed_by_id(self, context: 'InteractionContext', feed_id: str) -> Optional[RSSToolFeed]:
        """Find a feed by its ID."""
        try:
            return next(feed for feed in self._get_all_feeds(context) if feed.id == feed_id)
        except StopIteration:
            self.logger.warning(f"No feed found with the ID: {feed_id}")
            return None

    @staticmethod
    def _fetch_rss_feed(feed_url: str, schema: List[str]) -> str:
        """Fetch and parse an RSS feed."""
        try:
            import feedparser
            import yaml
        except ImportError as e:
            return f"Error: Required library not available: {str(e)}"
            
        feed = feedparser.parse(feed_url)
        
        if feed.bozo:
            return f"Error parsing feed: {feed.bozo_exception}"
            
        extracted_info = [
            {key: entry.get(key, '') for key in schema}
            for entry in feed.entries
        ]

        return yaml.safe_dump(extracted_info, default_flow_style=False)

    def populate_render_variables(self, context: 'InteractionContext', data: Dict[str, Any]):
        """Provide RSS feed list for template rendering."""
        feeds = self._get_all_feeds(context)
        feed_list = "\n".join([f"- **{feed.id}**: {feed.desc}" for feed in feeds])
        data['rss_feed_list'] = feed_list
        data['rss_feed_count'] = len(feeds)

    @agentc_tool()
    async def fetch(self, context: 'InteractionContext', feed_id: str) -> str:
        """
        Fetch the latest entries from an RSS feed by its ID.
        
        Use this tool to retrieve current articles, blog posts, or news items from
        a specific RSS feed. The feed will be cached for performance. Use the
        available feed IDs listed in the tool instructions.
        
        Args:
            feed_id: The unique identifier of the RSS feed to fetch
            
        Returns:
            YAML-formatted string containing the feed entries with their metadata,
            or an error message if the feed is not found
        """
        feed = self._find_feed_by_id(context, feed_id)

        if feed is None:
            available_feeds = self._get_all_feeds(context)
            feed_ids = [f.id for f in available_feeds]
            return f"No feed with the ID `{feed_id}`. Available feed IDs: {', '.join(feed_ids)}"

        # Check cache first
        cache_key = f"{context.chat_user.user_id}:{feed.url}"
        extracted_info = context.tool_cache.get(cache_key)
        
        if extracted_info is None:
            # Fetch fresh data
            extracted_info = self._fetch_rss_feed(feed.url, feed.fields_wanted)
            
            # Cache for 1 hour (3600 seconds)
            context.tool_cache.set(cache_key, extracted_info, ttl=3600)
            self.logger.info(f"Fetched and cached RSS feed: {feed_id}")
        else:
            self.logger.info(f"Retrieved RSS feed from cache: {feed_id}")

        return extracted_info
    
    @agentc_tool()
    async def list_feeds(self, context: 'InteractionContext') -> Dict[str, Any]:
        """
        List all available RSS feeds with their IDs and descriptions.
        
        Use this to discover which RSS feeds are available to fetch. This includes
        both system-wide feeds and any user-specific feeds that have been configured.
        
        Returns:
            Dictionary containing lists of system and user feeds with their details
        """
        system_feeds = self._get_system_feeds(context)
        user_feeds = self._get_user_feeds(context)
        
        return {
            "system_feeds": [
                {"id": f.id, "description": f.desc, "url": f.url}
                for f in system_feeds
            ],
            "user_feeds": [
                {"id": f.id, "description": f.desc, "url": f.url}
                for f in user_feeds
            ],
            "total_count": len(system_feeds) + len(user_feeds)
        }
