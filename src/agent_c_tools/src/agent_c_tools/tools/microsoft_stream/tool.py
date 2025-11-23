from datetime import datetime
from pathlib import Path
from typing import Optional, TYPE_CHECKING

from agent_c.tools import Toolset, agentc_tool
from agent_c.serializers import get_default_serializer

from ...helpers.path_helper import os_file_system_path, ensure_file_extension

from .helpers.login import perform_manual_login
from .helpers.config import SlimConfig
from .helpers.video_capture import setup_interception, capture_video_url
from .helpers.ytdlp_command import YtdlpDownloader

if TYPE_CHECKING:
    from agent_c.models import InteractionContext
    from ..workspace.tool import WorkspaceTools



class MicrosoftStreamTools(Toolset):
    """
    A toolset for capturing Microsoft Stream videos by intercepting video URLs and downloading them as MP4 files.
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs, name='msft_stream_capture', use_prefix=False)
        self.config = SlimConfig()
        self.browser_path = self.config.get_browser_path()
        self.browser_options = self.config.get_browser_launch_options()


    def _get_workspace_tool(self, context: 'InteractionContext') -> Optional['WorkspaceTools']:
        """Get the WorkspaceTools dependency."""
        return self.get_dependency('WorkspaceTools', context)

    @agentc_tool()
    async def capture_stream(
        self,
        context: 'InteractionContext',
        stream_url: str,
        output_path: Optional[str] = None,
        headless: bool = False,
        timeout: int = 90,
        keep_open: bool = False
    ) -> dict:
        """
        Capture a Microsoft Stream video and save it as an MP4 file.
        
        This tool launches a browser to authenticate with Microsoft Stream,
        intercepts the video URL, and downloads it using yt-dlp.
        
        Args:
            stream_url: A fully qualified Microsoft Stream video URL
            output_path: A full UNC path and filename for the mp4 file (defaults to //project/videos/{timestamp}.mp4)
            headless: Whether to run the browser in headless mode (default False for manual authentication)
            timeout: Time in seconds to wait for user authentication (default 90)
            keep_open: Whether to keep the browser open after capturing (default False)
        
        Returns:
            A dictionary with success status, message, and file details
        """
        # Set default output path if not provided
        if output_path is None:
            output_path = f"//project/videos/{datetime.now().strftime('%y%m%d_%H%M%S')}.mp4"
        
        # Use config timeout if default used
        if timeout == 90:
            timeout = self.config.get_timeout()
        
        # Get workspace tool dependency
        workspace_tool = self._get_workspace_tool(context)
        if not workspace_tool:
            return {"success": False, "error": "WorkspaceTools dependency not available"}

        # Find output path
        try:
            # Parse the output_path UNC path using the existing robust workspace parser
            error, workspace_obj, relative_path = workspace_tool._parse_unc_path(output_path)

            if error:
                return {"success": False, "error": f"Invalid workspace path '{output_path}': {error}"}

            if not workspace_obj:
                return {"success": False, "error": f"Workspace not found for path '{output_path}'"}

            output_full_os_path = os_file_system_path(workspace_tool, output_path)

        except Exception as e:
            return {"success": False, "error": f"Error processing output path '{output_path}': {e}"}

        self.logger.info(f"Capturing stream from {stream_url} to {output_path}")
        
        # Notify user about browser launch
        message = f":::IMPORTANT\n\n*Browser Launch* - A browser window is being launched, you may need to login within {timeout} seconds to complete authorization to capture stream\n:::"
        await context.render_media_markdown(message)

        # Step 1: Launch browser and handle authentication
        try:
            from pyppeteer import launch
        except ImportError:
            context.notifier.send_tool_error(
                "msft_stream_capture",
                "pyppeteer package is required. Install with: pip install pyppeteer"
            )
            return {"success": False, "error": "pyppeteer package not available"}
        
        browser = await launch(**self.browser_options)
        page = await browser.newPage()
        viewport = self.config.get_viewport()
        await page.setViewport(viewport)
        self.logger.info("✓ Browser launched successfully")
        
        interceptor = await setup_interception(page)
        auth_success = await perform_manual_login(page, stream_url, timeout=timeout)
        
        if not auth_success:
            self.logger.error("❌ Authentication failed or timed out")
            self.logger.error("   Make sure you complete login and the video player loads")
            message = ":::CAUTION\n\n*Authentication Failed* - Authentication failed or timed out. You may want to try again\n:::"
            await context.render_media_markdown(message)
            await browser.close()
            return {"success": False, "error": "Authentication failed or timed out"}
        
        self.logger.info("✓ Authentication successful\n")

        # Step 2: Capture video URL via SharePoint API interception
        self.logger.info("=== STEP 2: Video URL Capture ===")
        video_info = await capture_video_url(page, stream_url, interceptor)

        if not video_info:
            self.logger.error("❌ Failed to capture video info.  SharePoint API interception did not capture video manifest")
            await browser.close()
            return {"success": False, "error": "Failed to capture video info from SharePoint API"}
        
        video_url = video_info.get('video_url')
        if video_url:
            self.logger.info("✓ Video URL captured successfully")

        if keep_open:
            message = ":::Important\n\n*Browser Left Open* - The browser has been left open per your request. You can close it manually when done.\n:::"
        else:
            message = ":::Note\n\n*Browser Closed* - The browser has been automatically closed. The video should be downloading in the background now.\n:::"
            try:
                await browser.close()
                self.logger.info("✓ Browser closed")
            except Exception as cleanup_error:
                self.logger.warning(f"Browser cleanup warning (ignoring): {cleanup_error}")
        await context.render_media_markdown(message)
        # Step 3: Download video with yt-dlp
        self.logger.info("=== STEP 3: Video Download ===")

        # Prepare output path
        filename = ensure_file_extension(output_full_os_path, '.mp4')
        self.logger.info(f"Downloading to: {filename}")
        
        client = YtdlpDownloader()
        download_result = await client.download_video(video_url, Path(filename))

        if not download_result or not download_result.get('success'):
            self.logger.error("❌ Video download failed")
            if download_result and 'error' in download_result:
                self.logger.error(f"   Error: {download_result['error']}")
            return {"success": False, "error": "Video download failed"}

        self.logger.info("✓ Video download completed successfully!")
        self.logger.info(f"  Output file: {download_result['output_file']}")
        self.logger.info(f"  File size: {download_result.get('file_size_mb', 0):.2f} MB")

        return {
            "success": True,
            "message": "Stream captured successfully",
            "filename": output_path,
            "file_size_mb": round(download_result.get('file_size_mb', 0), 2)
        }
