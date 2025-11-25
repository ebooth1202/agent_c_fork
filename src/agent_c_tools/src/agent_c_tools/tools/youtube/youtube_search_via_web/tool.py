import json
import logging
import re
from enum import Enum
from typing import Dict, Any, List, Literal, Optional, TYPE_CHECKING

from agent_c.tools import agentc_tool
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec
from ..base import YouTubeBase, YouTubeError

if TYPE_CHECKING:
    from agent_c.models import InteractionContext


class SearchOrderType(str, Enum):
    """Order types for search results (limited compared to API version)."""
    RELEVANCE = "relevance"  # Most relevant first (default)
    VIEW_COUNT = "viewcount"  # Most viewed first


class YouTubeSearchScraperError(YouTubeError):
    """Exception for search-related errors using web scraping."""
    pass


class YoutubeSearchViaWebTools(YouTubeBase):
    """YouTube video search using web scraping (no API quota required)."""
    
    dependencies = [
        DependencySpec(
            package="youtube-search-python",
            import_name="youtubesearchpython",
            spec=">=1.6.0"
        ),
    ]

    def __init__(self, **kwargs):
        super().__init__(**kwargs, name='youtube_search_web')
        self.logger: logging.Logger = logging.getLogger(__name__)
        self._youtube_search = None

    def _get_youtube_search(self):
        """Lazy load the YouTube search class."""
        if self._youtube_search is None:
            try:
                from .web_scrape_util.youtube_search import YoutubeSearch
                self._youtube_search = YoutubeSearch
            except ImportError as e:
                raise YouTubeSearchScraperError(
                    "youtube-search-python package not installed. "
                    "Install with: pip install youtube-search-python"
                ) from e
        return self._youtube_search

    @agentc_tool()
    async def search_for_videos(
        self,
        context: 'InteractionContext',
        query: str,
        file_path: str,
        workspace_name: str = 'project',
        max_results: int = 10,
        order: Literal['relevance', 'viewcount'] = 'relevance',
        return_type: Literal['both', 'agent', 'ui_only'] = 'agent'
    ) -> Dict[str, Any]:
        """
        Search for YouTube videos using web scraping (no API quota consumption).
        
        Use this as an alternative to the API search when you want to conserve API quota.
        Provides basic metadata including title, description, views, duration, and channel info.
        Note: Limited metadata compared to API version (no likes, comments, tags, or caption info).

        Search query format:
        - Hashtags: Include # symbol (e.g. #AI)
        - Tags: Use tag: prefix (e.g. tag:news or tag:'AI News')
        - Regular terms: Add directly
        - Example: "#AI tag:'machine learning' latest developments"

        Args:
            query: Search term with optional hashtags (#) and tags (tag:)
            file_path: The path for saving the search results file in the workspace
            workspace_name: The name of the workspace to save results (default: 'project')
            max_results: Maximum number of videos to return, max 50 (default: 10)
            order: Order of results - 'relevance' or 'viewcount' (default: 'relevance')
            return_type: How to return results - 'agent', 'ui_only', or 'both' (default: 'agent')

        Returns:
            Video results with basic metadata including views and duration
        """
        try:
            # Cap max_results at 50
            max_results = min(max_results, 50)

            self.logger.info(f'Searching for YouTube videos via web with query: {query}')

            # Create cache key
            user_id = context.chat_user.user_id
            sanitized_query = query.replace(' ', '_').replace('#', 'hash_').replace(':', '_').replace('"', '').replace("'", '')
            cache_key = f"{user_id}_web_search_{sanitized_query}_{max_results}_{order}"
            cached_results = context.tool_cache.get(cache_key)

            if cached_results:
                self.logger.debug(f'Found cached search results for query: {query}')
                videos = json.loads(cached_results)
            else:
                self.logger.debug(f'Performing web search for query: {query}')
                videos = await self._search_youtube_videos(
                    query=query,
                    max_results=max_results,
                    order=order,
                    context=context
                )
                context.tool_cache.set(cache_key, json.dumps(videos), expire=self.cache_expire)

            # Save search results to file using helper
            from ..workspace_helper import save_to_workspace
            data_str = json.dumps(videos, indent=2)

            try:
                saved_path = await save_to_workspace(
                    tool_instance=self,
                    context=context,
                    data=data_str,
                    file_path=file_path,
                    workspace_name=workspace_name,
                    extension='.json',
                    notification_emoji='🌐',
                    notification_message=f'YouTube web search results saved: **{len(videos)} videos**',
                    error_class=YouTubeSearchScraperError
                )
            except YouTubeSearchScraperError as e:
                error_msg = str(e)
                context.notifier.send_tool_error(self.name, error_msg)
                return error_msg

            # Create a user-friendly message
            ui_message = f"<h3>Found {len(videos)} videos for query '{query}'</h3>"
            for video in videos:
                tags_str = f" | Tags: {', '.join(video['tags'])}" if video['tags'] else ""
                ui_message += (
                    f"<p><strong><a href='{video['url']}' target='_blank'>{video['title']}</a></strong> "
                    f"({video['duration']}) - {video['channel_title']}<br>"
                    f"Views: {video['view_count']:,}{tags_str}</p>"
                )

            await context.render_media(
                content_type="text/html",
                content=ui_message
            )

            if return_type == 'ui_only':
                return "Results sent to user."
            else:
                return {
                    'videos': videos,
                    'total_results': len(videos),
                    'query': query,
                    'file_path': saved_path
                }

        except YouTubeError as e:
            error_msg = str(e)
            self.logger.error(f'YouTube error in search_for_videos: {error_msg}')
            context.notifier.send_tool_error(self.name, error_msg)
            return error_msg
        except Exception as e:
            error_msg = f'Error in search_for_videos: {str(e)}'
            self.logger.error(error_msg)
            context.notifier.send_tool_error(self.name, error_msg)
            return error_msg

    async def _search_youtube_videos(
        self,
        query: str,
        max_results: int,
        order: str,
        context: 'InteractionContext'
    ) -> List[Dict[str, Any]]:
        """
        Search YouTube videos using web scraping.

        Args:
            query: Search term
            max_results: Maximum number of results to return
            order: 'relevance' or 'viewcount'
            context: Interaction context

        Returns:
            List of video dictionaries with basic metadata
        """
        YoutubeSearch = self._get_youtube_search()
        results = YoutubeSearch(query, max_results=max_results).to_dict()

        # Convert to a format similar to the API version
        videos = []
        try:
            for item in results:
                video_id = item.get('id', '')
                url = (
                    f"https://www.youtube.com/watch?v={video_id}"
                    if video_id
                    else f"https://www.youtube.com{item['url_suffix']}"
                )
                thumbnail = item['thumbnails'][0] if item.get('thumbnails') else ''

                # Convert views from string like "1,234 views" to int
                view_count = self._parse_view_count(item.get('views', '0 views'))

                # Duration is already in human-readable format like "4:32"
                duration_str = item.get('duration', '')

                # Limited metadata compared to API version
                video = {
                    "title": item.get('title', ''),
                    "description": item.get('long_desc') or "",
                    "url": url,
                    "thumbnail": thumbnail,
                    "published_at": item.get('publish_time', ''),
                    "channel_title": item.get('channel', ''),
                    "channel_id": '',  # Not provided by web scraping
                    "channel_url": '',  # Not provided by web scraping
                    "duration": duration_str,
                    "view_count": view_count,
                    "like_count": 0,  # Not available via web scraping
                    "comment_count": 0,  # Not available via web scraping
                    "definition": "",  # Not available via web scraping
                    "has_caption": False,  # Not available via web scraping
                    "tags": []  # Not available via web scraping
                }
                videos.append(video)
        except Exception as e:
            raise YouTubeSearchScraperError(f"Error parsing web search results: {str(e)}") from e

        # Sort by view count if requested
        if order.lower() == 'viewcount':
            videos.sort(key=lambda v: v['view_count'], reverse=True)

        return videos[:max_results]

    @staticmethod
    def _parse_view_count(views_str: str) -> int:
        """
        Parse view count from human-readable string.
        
        Args:
            views_str: View count string (e.g., "12,345 views")
            
        Returns:
            Integer view count
        """
        # Remove all non-digit characters and convert to int
        digits = re.sub(r'[^\d]', '', views_str)
        return int(digits) if digits else 0
