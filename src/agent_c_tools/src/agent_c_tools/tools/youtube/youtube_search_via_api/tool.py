import json
import logging
from enum import Enum
from typing import Dict, Any, List, Literal, Optional, TYPE_CHECKING
from datetime import datetime, timedelta, timezone
import re

import requests

from agent_c.tools import agentc_tool
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec
from agent_c_tools.helpers.workspace_helpers import WorkspaceHelper
from ..base import YouTubeBase, YouTubeError

if TYPE_CHECKING:
    from agent_c.models import InteractionContext


class SearchOrderType(str, Enum):
    """Order types for search results."""
    DATE = "date"  # Most recent first
    RATING = "rating"  # Highest rated first
    RELEVANCE = "relevance"  # Most relevant first
    TITLE = "title"  # Alphabetical
    VIEW_COUNT = "viewCount"  # Most viewed first


class SearchTimeFrame(str, Enum):
    """Time frame options for search filtering."""
    LAST_HOUR = "last_hour"
    TODAY = "today"
    THIS_WEEK = "this_week"
    THIS_MONTH = "this_month"
    THIS_YEAR = "this_year"
    ALL_TIME = "all_time"


class YouTubeSearchError(YouTubeError):
    """Exception for search-related errors."""
    pass


class YoutubeSearchViaApiTools(YouTubeBase):
    """YouTube video search using the official YouTube Data API v3."""
    
    dependencies = [
        DependencySpec(package="requests", spec=">=2.28.0"),
    ]

    def __init__(self, **kwargs):
        super().__init__(**kwargs, name='youtube_search_api')
        self.logger: logging.Logger = logging.getLogger(__name__)

    @agentc_tool()
    async def search_for_videos(
        self,
        context: 'InteractionContext',
        query: str,
        file_path: str,
        workspace_name: str = 'project',
        max_results: int = 10,
        order: Literal['date', 'rating', 'relevance', 'title', 'viewCount'] = 'relevance',
        time_frame: Literal['last_hour', 'today', 'this_week', 'this_month', 'this_year', 'all_time'] = 'this_month',
        return_type: Literal['both', 'agent', 'ui_only'] = 'agent'
    ) -> Dict[str, Any]:
        """
        Search for YouTube videos using the official YouTube Data API.
        
        Use this to search for videos with comprehensive metadata including views, likes, comments,
        duration, definition (HD/SD), and tags. Supports multiple search criteria and ordering options.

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
            order: Order of results - date, rating, relevance, title, or viewCount (default: 'relevance')
            time_frame: Time period to search - last_hour, today, this_week, this_month, this_year, or all_time (default: 'this_month')
            return_type: How to return results - 'agent', 'ui_only', or 'both' (default: 'agent')

        Returns:
            Video results with detailed metadata including views, likes, duration, and tags
        """
        try:
            # Cap max_results at 50 (API limitation)
            max_results = min(max_results, 50)

            # Get API key
            api_key = self._get_api_key(context)
            if not api_key:
                error_msg = "YouTube API key not configured. Set GOOGLE_YOUTUBE_API_KEY environment variable."
                context.notifier.send_tool_error(self.name, error_msg)
                return error_msg

            self.logger.info(f'Searching for YouTube videos via API with query: {query}')

            # Create cache key
            user_id = context.chat_user.user_id
            sanitized_query = query.replace(' ', '_').replace('#', 'hash_').replace(':', '_').replace('"', '').replace("'", '')
            cache_key = f"{user_id}_search_{sanitized_query}_{max_results}_{order}_{time_frame}"
            cached_results = context.tool_cache.get(cache_key)

            if cached_results:
                self.logger.debug(f'Found cached search results for query: {query}')
                videos = json.loads(cached_results)
            else:
                self.logger.debug(f'Performing search for query: {query}')
                videos = await self._search_youtube_videos(
                    query=query,
                    api_key=api_key,
                    max_results=max_results,
                    order=order,
                    time_frame=time_frame,
                    context=context
                )
                context.tool_cache.set(cache_key, json.dumps(videos), expire=self.cache_expire)

            # Get workspace tools dependency
            workspace_tools_src = self.get_dependency('WorkspaceTools', context)
            if workspace_tools_src is None:
                error_msg = "WorkspaceTools dependency not available"
                context.notifier.send_tool_error(self.name, error_msg)
                return error_msg
            
            workspace_tools = WorkspaceHelper(workspace_tools_src)

            # Save results to file
            saved_path = await workspace_tools.write_and_notify(
                workspace_name=workspace_name,
                file_path=file_path,
                data=videos,
                extension='json',
                context=context,
                notification_message=f"YouTube search results saved ({len(videos)} videos)"
            )

            # Create a user-friendly message
            ui_message = f"<h3>Found {len(videos)} videos for query '{query}'</h3>"
            for video in videos:
                tags_str = f" | Tags: {', '.join(video['tags'][:3])}" if video['tags'] else ""
                ui_message += (
                    f"<p><strong><a href='{video['url']}' target='_blank'>{video['title']}</a></strong> "
                    f"({video['duration']}) - {video['channel_title']}<br>"
                    f"Views: {video['view_count']:,} | Likes: {video['like_count']:,}{tags_str}</p>"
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
        api_key: str,
        max_results: int,
        order: str,
        time_frame: str,
        context: 'InteractionContext'
    ) -> List[Dict[str, Any]]:
        """
        Search YouTube videos using the Data API with enhanced metadata.

        Args:
            query: Search term or hashtag
            api_key: YouTube API key
            max_results: Maximum number of results to return
            order: Order of results
            time_frame: Time frame to search within
            context: Interaction context

        Returns:
            List of video dictionaries with metadata
        """
        videos = []
        page_token = None
        base_url = "https://www.googleapis.com/youtube/v3/search"

        # Convert time_frame to publishedAfter parameter
        published_after = self._get_published_after(time_frame)

        while len(videos) < max_results:
            params = {
                "key": api_key,
                "part": "snippet,id",
                "q": query,
                "type": "video",
                "maxResults": min(50, max_results - len(videos)),
                "order": order,
                "pageToken": page_token,
                "videoEmbeddable": True,
                "safeSearch": "none",
                "videoType": "any",
                "relevanceLanguage": "en"
            }

            if published_after:
                params["publishedAfter"] = published_after

            response = requests.get(base_url, params=params)
            if response.status_code == 200:
                data = response.json()

                # Get video statistics and content details in batch
                video_ids = [item['id']['videoId'] for item in data['items']]
                details = await self._get_video_details(video_ids, api_key, context)

                for item in data['items']:
                    video_id = item['id']['videoId']
                    video_details = details.get(video_id, {})
                    snippet = item['snippet']
                    statistics = video_details.get('statistics', {})
                    content_details = video_details.get('contentDetails', {})

                    # Parse duration into readable format
                    duration = content_details.get('duration', 'PT0M0S')
                    duration_str = self._format_duration(duration)

                    video = {
                        "title": snippet['title'],
                        "description": snippet['description'],
                        "url": f"https://www.youtube.com/watch?v={video_id}",
                        "thumbnail": self._get_best_thumbnail(snippet['thumbnails']),
                        "published_at": snippet['publishedAt'],
                        "channel_title": snippet['channelTitle'],
                        "channel_id": snippet['channelId'],
                        "channel_url": f"https://www.youtube.com/channel/{snippet['channelId']}",
                        "duration": duration_str,
                        "view_count": int(statistics.get('viewCount', 0)),
                        "like_count": int(statistics.get('likeCount', 0)),
                        "comment_count": int(statistics.get('commentCount', 0)),
                        "definition": content_details.get('definition', '').upper(),  # HD or SD
                        "has_caption": content_details.get('caption', '').lower() == 'true',
                        "tags": video_details.get('snippet', {}).get('tags', [])
                    }
                    videos.append(video)

                if len(videos) >= max_results:
                    break

                page_token = data.get('nextPageToken')
                if not page_token:
                    break
            else:
                self._handle_api_error(response, context)

        # Sort by view count if that was requested
        if order == 'viewCount':
            videos.sort(key=lambda x: x['view_count'], reverse=True)

        return videos[:max_results]

    async def _get_video_details(
        self,
        video_ids: List[str],
        api_key: str,
        context: 'InteractionContext'
    ) -> Dict[str, Dict[str, Any]]:
        """
        Get detailed information for a batch of videos.
        
        Args:
            video_ids: List of video IDs
            api_key: YouTube API key
            context: Interaction context
            
        Returns:
            Dictionary mapping video IDs to their details
        """
        details = {}
        base_url = "https://www.googleapis.com/youtube/v3/videos"

        # Process in batches of 50 (API limit)
        for i in range(0, len(video_ids), 50):
            batch = video_ids[i:i + 50]
            params = {
                "key": api_key,
                "part": "snippet,statistics,contentDetails",
                "id": ",".join(batch)
            }

            response = requests.get(base_url, params=params)
            if response.status_code == 200:
                data = response.json()
                for item in data['items']:
                    details[item['id']] = item
            else:
                self._handle_api_error(response, context)

        return details

    @staticmethod
    def _format_duration(duration: str) -> str:
        """
        Convert YouTube duration format (PT1H2M10S) to readable format (1:02:10).
        
        Args:
            duration: ISO 8601 duration string
            
        Returns:
            Human-readable duration string
        """
        # Extract hours, minutes, and seconds
        hours = re.search(r'(\d+)H', duration)
        minutes = re.search(r'(\d+)M', duration)
        seconds = re.search(r'(\d+)S', duration)

        # Convert to integers, default to 0 if not found
        h = int(hours.group(1)) if hours else 0
        m = int(minutes.group(1)) if minutes else 0
        s = int(seconds.group(1)) if seconds else 0

        # Format the duration string
        if h > 0:
            return f"{h}:{m:02d}:{s:02d}"
        else:
            return f"{m}:{s:02d}"

    @staticmethod
    def _get_best_thumbnail(thumbnails: Dict[str, Any]) -> str:
        """
        Get the highest quality thumbnail available.
        
        Args:
            thumbnails: Dictionary of thumbnail options
            
        Returns:
            URL of the best quality thumbnail
        """
        # Priority order from highest to lowest quality
        priorities = ['maxres', 'high', 'medium', 'standard', 'default']

        for quality in priorities:
            if quality in thumbnails:
                return thumbnails[quality]['url']

        # Fallback to default if nothing else is available
        return thumbnails.get('default', {}).get('url', '')

    @staticmethod
    def _get_published_after(time_frame: str) -> Optional[str]:
        """
        Convert time frame to ISO 8601 timestamp for publishedAfter parameter.
        
        Args:
            time_frame: Time frame string (e.g., 'last_hour', 'today', 'this_week')
            
        Returns:
            ISO 8601 timestamp string or None for 'all_time'
        """
        if time_frame == 'all_time':
            return None

        # Use timezone-aware datetime
        now = datetime.now(timezone.utc)

        time_deltas = {
            'last_hour': timedelta(hours=1),
            'today': timedelta(days=1),
            'this_week': timedelta(weeks=1),
            'this_month': timedelta(days=30),
            'this_year': timedelta(days=365)
        }

        delta = time_deltas.get(time_frame)
        if delta:
            published_after = (now - delta).isoformat()
            return published_after

        return None
