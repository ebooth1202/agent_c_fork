"""Web content fetching and formatting tools for Agent C."""

import logging
import re
from typing import Optional, Dict, List, Tuple, TYPE_CHECKING

from agent_c.agent_runtimes.models.dependency_spec import DependencySpec
from agent_c.agent_runtimes.models.interaction_context import InteractionContext
from agent_c.tools.base_workspace import WorkspacePath
from agent_c.tools.tool_set import Toolset
from agent_c.tools.tool_decorator import agentc_tool

if TYPE_CHECKING:
    from selenium import webdriver
    from agent_c_tools.tools.web.formatters import ContentFormatter

from ..workspace.tool import WorkspaceTools

logger = logging.getLogger(__name__)


class WebTools(Toolset):
    """
    Allows your agent to browse the web and retrieve content from websites. Your agent can fetch web pages,
    extract readable content, handle different formats, and save web content to your workspace for later use.
    This enables your agent to research topics, gather information, and stay updated with online content.
    """

    dependencies = [
        DependencySpec(package="httpx", spec=">=0.27,<1"),
        DependencySpec(package="markdownify", spec=">=0.11"),
        DependencySpec(package="readability-lxml", import_name="readability", spec=">=0.8"),
        # Selenium is optional - only needed for 403 fallback
        DependencySpec(package="selenium", spec=">=4.0"),
    ]

    def __init__(self, **kwargs):
        super().__init__(**kwargs, name='web', use_prefix=False)
        # Formatter configuration (these are passed in kwargs for customization)
        self.default_formatter_pattern = kwargs.get('wt_default_formatter_pattern', r".*")
        self.custom_formatters = kwargs.get('wt_formatters', [])

    def _get_formatters(self, context: InteractionContext) -> Tuple[List['ContentFormatter'], 'ContentFormatter']:
        """Get or create formatters (cached per user)."""
        cache = context.chat_user.tool_memcache(self.name)
        
        if 'formatters' not in cache:
            try:
                from agent_c_tools.tools.web.formatters import ReadableFormatter, ContentFormatter
                
                # Default formatter uses readability
                default_formatter = ReadableFormatter(re.compile(self.default_formatter_pattern))
                
                # Custom formatters if provided
                formatters = self.custom_formatters.copy() if self.custom_formatters else []
                
                cache['formatters'] = formatters
                cache['default_formatter'] = default_formatter
            except ImportError as e:
                logger.error(f"Failed to import formatters: {e}")
                raise ImportError(f"Required packages not available: {e}")
        
        return cache['formatters'], cache['default_formatter']

    def _get_webdriver(self, context: InteractionContext) -> Optional['webdriver.Chrome']:
        """
        Get or create WebDriver instance (cached per user).
        Returns None if selenium not available or initialization fails.
        """
        cache = context.chat_user.tool_memcache(self.name)
        
        if 'webdriver_checked' not in cache:
            cache['webdriver_checked'] = True
            cache['webdriver'] = None
            
            try:
                from selenium import webdriver
                from selenium.webdriver.chrome.options import Options
                
                options = Options()
                options.add_argument("--headless=new")
                options.add_argument('--ignore-certificate-errors-spki-list')
                options.add_argument('--ignore-certificate-errors')
                options.add_argument('--ignore-ssl-errors')
                options.add_argument('--no-sandbox')
                options.add_argument('--log-level=3')
                options.add_argument('--disable-dev-shm-usage')
                options.add_argument('--disable-gpu')
                
                driver = webdriver.Chrome(options=options)
                cache['webdriver'] = driver
                logger.info("WebDriver initialized successfully")
            except ImportError:
                logger.info("Selenium not available - WebDriver fallback disabled")
            except Exception as e:
                logger.warning(f"Failed to initialize WebDriver: {e}")
        
        return cache.get('webdriver')

    def _format_content(self, content: str, url: str, context: InteractionContext) -> str:
        """
        Find a suitable formatter for the given URL and format the content.

        Args:
            content: HTML content to be formatted
            url: URL of the content
            context: Interaction context

        Returns:
            Formatted content in Markdown
        """
        try:
            formatters, default_formatter = self._get_formatters(context)
            formatter = next((f for f in formatters if f.match(url)), default_formatter)
            return formatter.format(content, url)
        except Exception as e:
            logger.exception(f"Error formatting content: {e}")
            # Fallback to returning raw content
            return content

    async def _fetch_content(
        self,
        url: str,
        expire_secs: int,
        headers: Dict[str, str],
        context: InteractionContext
    ) -> Tuple[Optional[str], Optional[str]]:
        """
        Fetch content from URL with caching.

        Args:
            url: URL to fetch
            expire_secs: Cache expiration in seconds
            headers: Additional headers
            context: Interaction context

        Returns:
            Tuple of (error_message, content)
        """
        # Check cache first
        cache_key = f"{url}_RAW"
        cached_content = context.tool_cache.get(cache_key)
        if cached_content is not None:
            logger.debug(f'URL found in cache: {cache_key}')
            return None, cached_content

        try:
            import httpx
        except ImportError:
            return "Error: httpx package not installed", None

        # Set default User-Agent
        if "User-Agent" not in headers:
            headers["User-Agent"] = (
                "Mozilla/5.0 (iPad; CPU OS 12_2 like Mac OS X) "
                "AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148"
            )

        async with httpx.AsyncClient(follow_redirects=True, timeout=30.0) as client:
            try:
                response = await client.get(url, headers=headers)
                
                # Handle 403 with WebDriver fallback
                if response.status_code == 403:
                    driver = self._get_webdriver(context)
                    if driver is not None:
                        logger.info(f"Using WebDriver fallback for 403 response: {url}")
                        driver.get(url)
                        response_content = driver.page_source
                        expires_in = 600  # Default cache time for WebDriver responses
                    else:
                        return (
                            f"HTTP 403 Forbidden: Access denied to {url}. "
                            "WebDriver fallback not available.",
                            None
                        )
                else:
                    response.raise_for_status()
                    encoding = response.encoding or 'utf-8'
                    response_content = response.content.decode(encoding, errors='replace')
                    
                    # Try to get cache time from headers
                    expires_header = response.headers.get('expires')
                    if expires_header:
                        from agent_c_tools.tools.web.util.expires_header import expires_header_to_cache_seconds
                        expires_in = expires_header_to_cache_seconds(expires_header)
                        if expires_in is not None:
                            logger.debug(f'URL cache time from Expires header: {expires_in}s')
                    else:
                        expires_in = None

                # Cache the content
                cache_time = expires_in if expires_in is not None else expire_secs
                context.tool_cache.set(cache_key, response_content, expire=cache_time)
                logger.debug(f'URL cached: {cache_key} (expires in {cache_time}s)')

                return None, response_content

            except httpx.HTTPStatusError as e:
                error_msg = f'HTTP error {e.response.status_code}: {url}'
                logger.error(error_msg)
                return error_msg, None
            except httpx.RequestError as e:
                error_msg = f'Request error: {url} - {str(e)}'
                logger.error(error_msg)
                return error_msg, None
            except Exception as e:
                error_msg = f'Unexpected error fetching {url}: {str(e)}'
                logger.exception(error_msg)
                return error_msg, None

    @agentc_tool()
    async def get(
        self,
        context: InteractionContext,
        url: str,
        save_to_path: Optional[str] = None,
        save_only: bool = False,
        raw_output: bool = False,
        max_tokens: int = 20000,
        expire_secs: int = 3600,
        additional_headers: Optional[Dict[str, str]] = None
    ) -> str:
        """
        Fetch a web page and return its content in markdown format or raw HTML.
        
        Retrieves web page content, formats it as readable markdown (by default),
        and optionally saves it to a workspace. Can handle various websites with
        automatic formatting and fallback to Selenium WebDriver for blocked requests.
        
        Args:
            url: The URL of the web page to fetch
            save_to_path: Optional workspace UNC path to save the content (e.g., '//uploads/page.md')
            save_only: If true, save to workspace but don't return content (default: False)
            raw_output: If true, return raw HTML instead of formatted markdown (default: False)
            max_tokens: Maximum number of tokens to return (default: 20000)
            expire_secs: Cache expiration time in seconds (default: 3600)
            additional_headers: Additional HTTP headers as a dictionary
        """
        # Validate inputs
        if not url or not url.strip():
            await context.send_tool_error(self.name, "URL is required")
            return "Error: URL is required."

        if save_only and not save_to_path:
            await context.send_tool_error(self.name, "save_to_path must be provided when save_only is True")
            return "Error: save_to_path must be provided if save_only is True."

        # Validate workspace path if provided
        workspace_path = None
        if save_to_path:
            workspace_path = WorkspacePath(save_to_path, context)
            if workspace_path.error_message:
                await context.send_tool_error(self.name, workspace_path.error_message)
                return f"Invalid save path: {workspace_path.error_message}"

        # Fetch content
        headers = additional_headers if additional_headers else {}
        error_message, content = await self._fetch_content(
            url=url,
            expire_secs=expire_secs,
            headers=headers,
            context=context
        )
        
        if error_message:
            await context.send_tool_error(self.name, error_message)
            return error_message

        # Format content unless raw output requested
        if not raw_output:
            try:
                content = self._format_content(content, url, context)
                # Show formatted content to user
                await context.render_media_markdown(
                    content,
                    sent_by_class=self.__class__.__name__,
                    sent_by_function='get'
                )
            except Exception as e:
                logger.exception("Error formatting content")
                await context.send_tool_warning(
                    self.name,
                    f"Content formatting failed, using raw output: {str(e)}"
                )

        # Count tokens
        token_count = self._count_tokens(content, context)

        # Save to workspace if requested
        if workspace_path:
            try:
                workspace = workspace_path.workspace
                file_path = workspace_path.path
                await workspace.write(file_path, mode='write', data=content)
                
                if save_only:
                    return (
                        f"Content from {url} saved to {save_to_path}. "
                        f"Content contains {token_count:,} tokens."
                    )
            except Exception as e:
                error_msg = f"Failed to save content: {str(e)}"
                logger.exception(error_msg)
                await context.send_tool_error(self.name, error_msg)
                return f"Error: {error_msg}"

        # Check token limit
        if token_count > max_tokens:
            error_msg = (
                f"ERROR: The content of this URL exceeds max_tokens limit of {max_tokens:,}. "
                f"Content token count: {token_count:,}."
            )
            
            if workspace_path:
                error_msg += (
                    f"\n\nContent has been saved to {save_to_path}. "
                    "You can use workspace tools to read it in smaller chunks."
                )
            
            if not raw_output:
                error_msg += "\n\nNOTE: The formatted content HAS been displayed to the user."
            
            return error_msg

        return content
