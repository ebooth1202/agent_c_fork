import json
import logging
import traceback
from typing import Optional, TYPE_CHECKING

import requests
from agent_c.tools import Toolset

if TYPE_CHECKING:
    from agent_c.models import InteractionContext


class YouTubeError(Exception):
    """Base exception for YouTube-related errors."""

    def __init__(self, message, original_error=None):
        super().__init__(message)
        self.original_error = original_error
        self.stack_trace = traceback.format_exc()
        self.logger: logging.Logger = logging.getLogger(__name__)
        self.log_error()

    def log_error(self):
        self.logger.error(f"{self.__class__.__name__}: {self}")
        if self.original_error:
            self.logger.error(f"Original error: {self.original_error}")
        self.logger.error(f"Stack trace:\n{self.stack_trace}")


class YouTubeBase(Toolset):
    """Base class for YouTube-related tools."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.logger: logging.Logger = logging.getLogger(__name__)
        self.MAX_TOKEN_SIZE = 35000
        self.cache_expire = 3600  # expires in 1 hour for cache

    def _get_api_key(self, context: 'InteractionContext') -> Optional[str]:
        """Get YouTube API key from user environment."""
        api_key = context.chat_user.get_env('GOOGLE_YOUTUBE_API_KEY')
        if not api_key:
            self.logger.error("GOOGLE_YOUTUBE_API_KEY not found in environment")
        return api_key

    def _count_tokens(self, data: str, context: 'InteractionContext') -> int:
        """
        Centralized token counting method for YouTube tools.

        Args:
            data: The text content to count tokens for
            context: InteractionContext containing the runtime

        Returns:
            Number of tokens in the data
        """
        return context.current_agent.count_tokens(data)

    def _handle_api_error(self, response: requests.Response, context: 'InteractionContext') -> None:
        """Handle YouTube API errors."""
        if response.status_code == 403:
            error_details = response.json()
            if "error" in error_details:
                if "errors" in error_details["error"]:
                    for error in error_details["error"]["errors"]:
                        if error.get("reason") == "commentsDisabled":
                            msg = "Comments are disabled for this video."
                            self.logger.error(msg)
                            raise YouTubeError(msg)
                        elif error.get("reason") == "quotaExceeded":
                            msg = "YouTube API quota has been exceeded."
                            self.logger.error(msg)
                            raise YouTubeError(msg)
                        elif error.get("reason") == "forbidden":
                            msg = "Insufficient permissions to access the comments."
                            self.logger.error(msg)
                            raise YouTubeError(msg)
        elif response.status_code == 404:
            msg = "The specified video was not found."
            self.logger.error(f"{msg} {response}")
            raise YouTubeError(msg)
        else:
            self.logger.error(f"YouTube API error: {response}")
            response.raise_for_status()

    @staticmethod
    def _extract_video_id(url: str) -> Optional[str]:
        """Extract video ID from YouTube URL."""
        import re
        youtube_regex = r'''
            (?:https?://)?
            (?:www\.)?
            (?:youtube|youtu|youtube-nocookie)\.
            (?:com|be)/
            (?:watch\?v=|embed/|v/|.+/)?
            ([\w-]{10,12})
            (?:&.+)?
        '''
        match = re.match(youtube_regex, url, re.VERBOSE)
        return match.group(1) if match else None

    def _is_response_too_big(self, response: str, context: 'InteractionContext') -> bool:
        """Check if response exceeds maximum token size."""
        response_size = self._count_tokens(response, context)
        if response_size > self.MAX_TOKEN_SIZE:
            self.logger.debug(f"Response is too big: {response_size}")
            return True
        return False
