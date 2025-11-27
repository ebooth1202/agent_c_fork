import json
import logging
from enum import Enum
from typing import Dict, Any, List, Literal, Optional, TYPE_CHECKING
from datetime import datetime
from collections import Counter

import requests

from agent_c.tools import agentc_tool
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec
from ..base import YouTubeBase, YouTubeError

if TYPE_CHECKING:
    from agent_c.models import InteractionContext


class CommentOrderType(str, Enum):
    """Order types for comment retrieval."""
    RELEVANCE = "relevance"  # Top comments first
    TIME = "time"  # Most recent first


class YouTubeCommentsError(YouTubeError):
    """Exception for comment-related errors."""
    pass


class YoutubeCommentsTools(YouTubeBase):
    """YouTube video comment retrieval and analysis tools."""
    
    dependencies = [
        DependencySpec(package="requests", spec=">=2.28.0"),
    ]

    def __init__(self, **kwargs):
        super().__init__(**kwargs, name='youtube_comments')

    @agentc_tool()
    async def fetch_comments(
        self,
        context: 'InteractionContext',
        video_url: str,
        file_path: str,
        workspace_name: str = 'project',
        max_comments: int = 100,
        order: Literal['relevance', 'time'] = 'relevance',
        include_replies: bool = False,
        file_name: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Fetch comments from a YouTube video with sorting and filtering options.
        
        Use this to retrieve user comments from a YouTube video. The comments can be ordered by
        relevance (top comments) or time (most recent). Optionally include reply comments.

        Args:
            video_url: The URL of the YouTube video
            file_path: The path for saving the comments file in the workspace
            workspace_name: The name of the workspace to save comments (default: 'project')
            max_comments: Maximum number of comments to fetch (default: 100)
            order: Order of comments - "relevance" for top comments or "time" for most recent (default: 'relevance')
            include_replies: Whether to include reply comments (default: False)
            file_name: Optional custom name for the file (defaults to video_id_comments)

        Returns:
            Preview of comments (first 10), total count, and file path information
        """
        try:
            video_id = self._extract_video_id(video_url)
            if not video_id:
                error_msg = f'Invalid YouTube URL or Video ID could not be extracted: {video_url}'
                self.logger.error(error_msg)
                context.notifier.send_tool_error(self.name, error_msg)
                return error_msg

            # Get API key
            api_key = self._get_api_key(context)
            if not api_key:
                error_msg = "YouTube API key not configured. Set GOOGLE_YOUTUBE_API_KEY environment variable."
                context.notifier.send_tool_error(self.name, error_msg)
                return error_msg

            # Create a unique cache key based on the fetch parameters
            user_id = context.chat_user.user_id
            cache_key = f"{user_id}_comments_{video_id}_{order}_{include_replies}_{max_comments}"
            cached_comments = context.tool_cache.get(cache_key)

            if cached_comments:
                self.logger.debug(f'Found cached comments for video: {video_id}')
                comments = json.loads(cached_comments)
            else:
                self.logger.debug(f'Fetching comments for video: {video_id}')
                comments = await self._fetch_youtube_comments(
                    video_id=video_id,
                    api_key=api_key,
                    max_comments=max_comments,
                    order=order,
                    include_replies=include_replies,
                    context=context
                )
                # Cache the full results
                context.tool_cache.set(cache_key, json.dumps(comments), expire=self.cache_expire)

            # Save full results to file
            final_file_name = file_name if file_name else f"{video_id}_comments_{order}"

            # Save full results to file using helper
            from ..workspace_helper import save_to_workspace
            file_to_save = file_path or final_file_name
            data_str = json.dumps(comments, indent=2)

            try:
                saved_path = await save_to_workspace(
                    tool_instance=self,
                    context=context,
                    data=data_str,
                    file_path=file_to_save,
                    workspace_name=workspace_name,
                    extension='.json',
                    notification_emoji='💬',
                    notification_message=f'YouTube comments saved: **{len(comments)} comments**',
                    error_class=YouTubeCommentsError
                )
            except YouTubeCommentsError as e:
                error_msg = str(e)
                context.notifier.send_tool_error(self.name, error_msg)
                return error_msg

            self.logger.info(f'Fetched {len(comments)} comments for video: {video_id}')

            # Return limited preview in response
            preview_comments = comments[:10]  # Always return only first 10 for preview

            return {
                'instruction': 'Only a snippet of comments is returned for preview. Full comments are saved in workspace and cache.',
                'comments': preview_comments,
                'total_comments': len(comments),
                'order_type': order,
                'file_path': saved_path,
                'cache_key': cache_key
            }

        except YouTubeError as e:
            error_msg = str(e)
            self.logger.error(f'YouTube error in fetch_comments: {error_msg}')
            context.notifier.send_tool_error(self.name, error_msg)
            return error_msg
        except Exception as e:
            error_msg = f'Error in fetch_comments: {str(e)}'
            self.logger.error(error_msg)
            context.notifier.send_tool_error(self.name, error_msg)
            return error_msg

    async def _fetch_youtube_comments(
        self,
        video_id: str,
        api_key: str,
        max_comments: int,
        order: Literal['relevance', 'time'],
        include_replies: bool,
        context: 'InteractionContext'
    ) -> List[Dict[str, Any]]:
        """
        Fetch comments from YouTube API with enhanced ordering and reply support.

        Args:
            video_id: The YouTube video ID
            api_key: YouTube API key
            max_comments: Maximum number of comments to fetch
            order: 'relevance' for top comments or 'time' for most recent
            include_replies: Whether to fetch reply comments
            context: Interaction context

        Returns:
            List of comment dictionaries
        """
        comments = []
        page_token = ""
        base_url = "https://www.googleapis.com/youtube/v3/commentThreads"

        while len(comments) < max_comments:
            params = {
                "key": api_key,
                "part": "snippet,replies",
                "videoId": video_id,
                "maxResults": min(100, max_comments - len(comments)),
                "pageToken": page_token,
                "order": order,
                "textFormat": "plainText",
            }

            response = requests.get(base_url, params=params)
            if response.status_code == 200:
                data = response.json()

                for item in data.get("items", []):
                    # Get main comment
                    comment_data = item["snippet"]["topLevelComment"]["snippet"]
                    comment = {
                        "text": comment_data["textDisplay"],
                        "author": comment_data["authorDisplayName"],
                        "likes": comment_data["likeCount"],
                        "published_at": comment_data["publishedAt"],
                        "updated_at": comment_data["updatedAt"],
                        "reply_count": item["snippet"]["totalReplyCount"],
                        "is_reply": False
                    }
                    comments.append(comment)

                    # Get replies if requested and available
                    if include_replies and item["snippet"]["totalReplyCount"] > 0 and "replies" in item:
                        for reply in item["replies"]["comments"]:
                            reply_data = reply["snippet"]
                            reply_comment = {
                                "text": reply_data["textDisplay"],
                                "author": reply_data["authorDisplayName"],
                                "likes": reply_data["likeCount"],
                                "published_at": reply_data["publishedAt"],
                                "updated_at": reply_data["updatedAt"],
                                "is_reply": True,
                                "parent_author": comment["author"]
                            }
                            comments.append(reply_comment)

                    if len(comments) >= max_comments:
                        break

                page_token = data.get("nextPageToken")
                if not page_token:
                    break
            else:
                self._handle_api_error(response, context)

        return comments[:max_comments]

    @agentc_tool()
    async def analyze_comments(
        self,
        context: 'InteractionContext',
        video_url: str,
        file_path: str,
        workspace_name: str = 'project',
        max_comments: int = 100,
        order: Literal['relevance', 'time'] = 'relevance',
        include_replies: bool = False,
        file_name: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Analyze YouTube comments for insights including engagement metrics and trends.
        
        Use this to get statistical analysis of video comments including top commenters,
        engagement over time, most liked comments, and conversation trends.

        Args:
            video_url: The URL of the YouTube video
            file_path: The path for saving the analysis file in the workspace
            workspace_name: The name of the workspace to save analysis (default: 'project')
            max_comments: Maximum number of comments to analyze (default: 100)
            order: Order of comments - "relevance" or "time" (default: 'relevance')
            include_replies: Whether to include reply comments in analysis (default: False)
            file_name: Optional custom name for the analysis file (defaults to video_id_analysis)

        Returns:
            Analysis results including engagement metrics, top commenters, and trends
        """
        try:
            video_id = self._extract_video_id(video_url)
            if not video_id:
                error_msg = 'Invalid YouTube URL or Video ID could not be extracted.'
                context.notifier.send_tool_error(self.name, error_msg)
                return error_msg

            # Try to get from cache first
            user_id = context.chat_user.user_id
            cache_key = f"{user_id}_comments_{video_id}_{order}_{include_replies}_{max_comments}"
            cached_comments = context.tool_cache.get(cache_key)

            if cached_comments:
                self.logger.debug(f'Using cached comments for analysis: {video_id}')
                comments = json.loads(cached_comments)
            else:
                # If not in cache, fetch them (this will also cache them)
                comments_result = await self.fetch_comments(
                    context=context,
                    video_url=video_url,
                    file_path=file_path,
                    workspace_name=workspace_name,
                    max_comments=max_comments,
                    order=order,
                    include_replies=include_replies,
                    file_name=file_name
                )

                if isinstance(comments_result, str):
                    return comments_result  # Error message

                # Get from cache using the key returned by fetch_comments
                cached_comments = context.tool_cache.get(comments_result['cache_key'])
                comments = json.loads(cached_comments)

            analysis = await self._analyze_comments(comments, include_replies)

            # Save analysis to file using helper
            final_file_name = file_name if file_name else f"{video_id}_analysis_{order}"
            file_to_save = file_path or final_file_name
            data_str = json.dumps(analysis, indent=2)

            from ..workspace_helper import save_to_workspace
            try:
                saved_path = await save_to_workspace(
                    tool_instance=self,
                    context=context,
                    data=data_str,
                    file_path=file_to_save,
                    workspace_name=workspace_name,
                    extension='.json',
                    notification_emoji='📊',
                    notification_message=f'Comment analysis saved: **{len(comments)} comments analyzed**',
                    error_class=YouTubeCommentsError
                )
            except YouTubeCommentsError as e:
                error_msg = str(e)
                context.notifier.send_tool_error(self.name, error_msg)
                return error_msg

            self.logger.debug(f'Analyzed {len(comments)} comments for video: {video_id}')

            return {
                'analysis': analysis,
                'file_path': saved_path,
                'order_type': order
            }

        except Exception as e:
            error_msg = f'Error in analyze_comments: {str(e)}'
            self.logger.error(error_msg)
            context.notifier.send_tool_error(self.name, error_msg)
            return error_msg

    @staticmethod
    async def _analyze_comments(comments: List[Dict[str, Any]], include_replies: bool) -> Dict[str, Any]:
        """
        Analyze comments for insights with enhanced metrics.
        
        Args:
            comments: List of comment dictionaries
            include_replies: Whether replies are included in the data
            
        Returns:
            Dictionary containing analysis results
        """
        main_comments = [c for c in comments if not c.get("is_reply", False)]
        reply_comments = [c for c in comments if c.get("is_reply", False)] if include_replies else []

        analysis = {
            "total_comments": len(main_comments),
            "total_replies": len(reply_comments),
            "total_likes": sum(comment["likes"] for comment in comments),
            "top_commenters": Counter(comment["author"] for comment in main_comments).most_common(5),
            "engagement_over_time": {},
            "avg_likes_per_comment": 0,
            "most_liked_comments": sorted(main_comments, key=lambda x: x["likes"], reverse=True)[:5],
            "most_discussed_comments": sorted(
                main_comments,
                key=lambda x: x.get("reply_count", 0),
                reverse=True
            )[:5] if include_replies else []
        }

        # Calculate average likes
        if comments:
            analysis["avg_likes_per_comment"] = analysis["total_likes"] / len(comments)

        # Analyze engagement over time
        for comment in comments:
            date = datetime.fromisoformat(comment["published_at"].replace('Z', '+00:00')).strftime('%Y-%m-%d')
            if date not in analysis["engagement_over_time"]:
                analysis["engagement_over_time"][date] = {
                    "comments": 0,
                    "replies": 0,
                    "likes": 0
                }

            if comment.get("is_reply", False):
                analysis["engagement_over_time"][date]["replies"] += 1
            else:
                analysis["engagement_over_time"][date]["comments"] += 1

            analysis["engagement_over_time"][date]["likes"] += comment["likes"]

        return analysis
