import json
import logging
from typing import Dict, Any, Optional, TYPE_CHECKING

from agent_c.tools import agentc_tool
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec
from agent_c_tools.helpers.workspace_helpers import WorkspaceHelper
from ..base import YouTubeBase, YouTubeError

if TYPE_CHECKING:
    from agent_c.models import InteractionContext
    from youtube_transcript_api import YouTubeTranscriptApi
    from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound, VideoUnavailable


class YouTubeTranscriptError(YouTubeError):
    """Exception for transcript-related errors."""
    pass


class YoutubeTranscriptTools(YouTubeBase):
    """YouTube video transcript retrieval and management tools."""
    
    dependencies = [
        DependencySpec(package="youtube-transcript-api", import_name="youtube_transcript_api", spec=">=0.6.0"),
    ]

    def __init__(self, **kwargs):
        super().__init__(**kwargs, name='youtube_transcript')
        self.logger: logging.Logger = logging.getLogger(__name__)
        self._transcript_api: Optional['YouTubeTranscriptApi'] = None

    @property
    def transcript_api(self) -> 'YouTubeTranscriptApi':
        """Lazy load the YouTube Transcript API."""
        if self._transcript_api is None:
            try:
                from youtube_transcript_api import YouTubeTranscriptApi
                self._transcript_api = YouTubeTranscriptApi()
            except ImportError as e:
                raise YouTubeTranscriptError(
                    "youtube-transcript-api package not installed. "
                    "Install with: pip install youtube-transcript-api"
                ) from e
        return self._transcript_api

    @agentc_tool()
    async def retrieve_and_save_transcript(
        self,
        context: 'InteractionContext',
        video_url: str,
        file_path: str,
        workspace_name: str = 'project',
        include_timestamps: bool = False
    ) -> str:
        """
        Retrieve and save a YouTube video transcript to a workspace file.
        
        Use this tool when the user wants to get the full text of what was said in a YouTube video.
        The transcript will be saved as a text file that can be analyzed or summarized.

        Args:
            video_url: The URL of the YouTube video
            file_path: The relative file path and name in the workspace for saving (e.g., 'transcripts/video.txt')
            workspace_name: The name of the workspace to save the transcript (default: 'project')
            include_timestamps: Whether to include timestamps in the transcript (default: False)

        Returns:
            Information about the saved transcript including file path and video ID
        """
        try:
            video_id = self._extract_video_id(video_url)
            if not video_id:
                error_msg = f"Invalid YouTube URL or Video ID could not be extracted: {video_url}"
                self.logger.error(error_msg)
                return error_msg

            transcript = await self._get_transcript(video_id, include_timestamps, context)
            saved_path = await self._save_transcript(
                transcript=transcript,
                file_path=file_path,
                include_timestamps=include_timestamps,
                workspace_name=workspace_name,
                context=context
            )

            return {
                'transcript': transcript,
                'file_path': saved_path,
                'video_id': video_id,
                'message': f"Transcript saved successfully to {saved_path}"
            }

        except Exception as e:
            # Handle specific youtube-transcript-api exceptions
            error_type = type(e).__name__
            if 'TranscriptsDisabled' in error_type:
                error_msg = "Transcripts are disabled for this video"
            elif 'NoTranscriptFound' in error_type:
                error_msg = "No transcript found for this video"
            elif 'VideoUnavailable' in error_type:
                error_msg = "The video is unavailable"
            else:
                error_msg = f"Error retrieving transcript: {str(e)}"
            
            self.logger.error(f"{error_msg}: {e}")
            context.notifier.send_tool_error(self.name, error_msg)
            return error_msg

    @agentc_tool()
    async def only_save_transcript(
        self,
        context: 'InteractionContext',
        video_url: str,
        file_path: str,
        workspace_name: str = 'project',
        include_timestamps: bool = False
    ) -> str:
        """
        Save a YouTube transcript without returning its content (more efficient for large transcripts).
        
        Use this when you only need to save the transcript file and don't need to see the content.
        This is more efficient for long videos as it doesn't return the full transcript text.

        Args:
            video_url: The URL of the YouTube video
            file_path: The relative file path and name in the workspace for saving
            workspace_name: The name of the workspace to save the transcript (default: 'project')
            include_timestamps: Whether to include timestamps in the transcript (default: False)

        Returns:
            File path where the transcript was saved and video ID
        """
        result = await self.retrieve_and_save_transcript(
            context=context,
            video_url=video_url,
            file_path=file_path,
            workspace_name=workspace_name,
            include_timestamps=include_timestamps
        )
        
        # If result is a dict (success), extract just the file path info
        if isinstance(result, dict) and 'file_path' in result:
            return {
                'file_path': result['file_path'],
                'video_id': result.get('video_id'),
                'message': result.get('message')
            }
        
        # Otherwise it's an error message string
        return result

    @agentc_tool()
    async def list_transcript_languages(
        self,
        context: 'InteractionContext',
        video_url: str
    ) -> str:
        """
        List all available transcript languages for a YouTube video.
        
        Use this to check what language options are available before retrieving a transcript.
        Some videos have multiple languages available, and some are auto-generated.

        Args:
            video_url: The URL of the YouTube video

        Returns:
            List of available languages with their codes and whether they're auto-generated
        """
        try:
            video_id = self._extract_video_id(video_url)
            if not video_id:
                error_msg = "Invalid YouTube URL or Video ID could not be extracted."
                context.notifier.send_tool_error(self.name, error_msg)
                return error_msg

            transcript_list = self.transcript_api.list_transcripts(video_id)
            languages = [{
                'language_code': t.language_code,
                'language': t.language,
                'is_generated': t.is_generated
            } for t in transcript_list]

            return {
                'languages': languages,
                'video_id': video_id,
                'count': len(languages)
            }

        except Exception as e:
            error_msg = f"Error listing transcript languages: {str(e)}"
            self.logger.error(error_msg)
            context.notifier.send_tool_error(self.name, error_msg)
            return error_msg

    async def _get_transcript(
        self,
        video_id: str,
        include_timestamps: bool,
        context: 'InteractionContext'
    ) -> Dict[str, Any]:
        """
        Get transcript for a video with optional caching.

        Args:
            video_id: The video ID
            include_timestamps: Whether to include timestamps
            context: The interaction context

        Returns:
            Dictionary containing transcript data
        """
        cache_key = f"transcript_{video_id}_{include_timestamps}"
        cached_transcript = context.tool_cache.get(cache_key)
        
        if cached_transcript is not None:
            self.logger.debug(f'Found cached transcript for video: {video_id}')
            return json.loads(cached_transcript)

        self.logger.debug(f'Fetching transcript for video: {video_id}')
        try:
            transcript = self.transcript_api.get_transcript(video_id)
        except Exception as e:
            self.logger.error(f'Error fetching transcript for video {video_id}: {e}')
            raise YouTubeTranscriptError(f"Unable to fetch transcript: {str(e)}") from e

        if include_timestamps:
            stripped_transcript = {
                'transcript': [{
                    'text': item['text'],
                    'start': item['start'],
                    'duration': item['duration']
                } for item in transcript]
            }
        else:
            stripped_transcript = {
                'transcript': [item['text'] for item in transcript]
            }

        context.tool_cache.set(cache_key, json.dumps(stripped_transcript), expire=self.cache_expire)
        return stripped_transcript

    async def _save_transcript(
        self,
        transcript: Dict[str, Any],
        workspace_name: str,
        file_path: str,
        include_timestamps: bool,
        context: 'InteractionContext'
    ) -> str:
        """
        Save transcript to a file.

        Args:
            transcript: Transcript data
            workspace_name: Name of the workspace to save the transcript
            file_path: Relative path and file name for the saved file
            include_timestamps: Whether to include timestamps
            context: The interaction context

        Returns:
            UNC path to the saved file
        """
        transcript_data = transcript['transcript']
        if not isinstance(transcript_data, list):
            raise YouTubeTranscriptError(f"Transcript data is not a list: {type(transcript_data)}")

        if include_timestamps:
            if not isinstance(transcript_data[0], dict):
                raise YouTubeTranscriptError(
                    f"Unexpected transcript data format with timestamps: {type(transcript_data[0])}"
                )
            # Format with timestamps: [00:00:00] Text
            save_data = '\n'.join(
                f"[{self._format_timestamp(item['start'])}] {item['text']}"
                for item in transcript_data
            )
        else:
            if isinstance(transcript_data[0], str):
                save_data = ' '.join(transcript_data)
            elif isinstance(transcript_data[0], dict):
                save_data = ' '.join(item['text'] for item in transcript_data)
            else:
                raise YouTubeTranscriptError(
                    f"Unexpected transcript data format: {type(transcript_data[0])}"
                )

        # Get workspace tools dependency
        workspace_tools_src = self.get_dependency('WorkspaceTools', context)
        if workspace_tools_src is None:
            raise YouTubeTranscriptError("WorkspaceTools dependency not available")
        
        workspace_tools = WorkspaceHelper(workspace_tools_src)

        # Save the transcript
        unc_path = await workspace_tools.write_and_notify(
            workspace_name=workspace_name,
            file_path=file_path,
            data=save_data,
            extension='txt',
            context=context,
            notification_message="YouTube transcript saved"
        )

        self.logger.debug(f'Saved transcript to workspace: {unc_path}')
        return unc_path

    @staticmethod
    def _format_timestamp(seconds: float) -> str:
        """Convert seconds to HH:MM:SS format."""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
