import os
import tempfile
import uuid
from datetime import datetime
from typing import Any, Dict, Optional, List, Union, TYPE_CHECKING

from agent_c.agent_runtimes.models.dependency_spec import DependencySpec
from agent_c.agent_runtimes.models.interaction_context import InteractionContext
from agent_c.tools.tool_set import Toolset
from agent_c.tools.tool_decorator import agentc_tool

from agent_c_tools.tools.browser_playwright.models import (
    BrowserSessionModel, SnapshotModel, TabModel, ElementModel
)

if TYPE_CHECKING:
    from playwright.async_api import async_playwright, Browser, BrowserContext, Page, Playwright
    from agent_c_tools.tools.workspace.tool import WorkspaceTools


class BrowserPlaywrightTools(Toolset):
    """
    Gives your agent the ability to control a web browser to interact with websites, fill out forms,
    take screenshots, and automate web tasks. Your agent can navigate pages, click buttons, type in forms,
    and extract information from web pages as if it were using a real browser.
    """
    name = "browser"
    agent_instructions = "{{ blocks/tools/browser/agent_instructions }}"
    
    dependencies = [
        DependencySpec(
            package="playwright",
            spec=">=1.40.0",
            import_name="playwright"
        ),
    ]
    
    def _get_sessions(self, context: InteractionContext) -> Dict[str, Any]:
        """Get the browser sessions dictionary for the current user."""
        cache = context.chat_user.tool_memcache(self.name)
        if 'sessions' not in cache:
            cache['sessions'] = {}
        return cache['sessions']
    
    def _get_current_session_id(self, context: InteractionContext) -> Optional[str]:
        """Get the current session ID for the user."""
        cache = context.chat_user.tool_memcache(self.name)
        return cache.get('current_session_id')
    
    def _set_current_session_id(self, context: InteractionContext, session_id: Optional[str]) -> None:
        """Set the current session ID for the user."""
        cache = context.chat_user.tool_memcache(self.name)
        cache['current_session_id'] = session_id
    
    def _get_temp_dir(self, context: InteractionContext) -> str:
        """Get or create the temp directory for this user's browser screenshots."""
        cache = context.chat_user.tool_memcache(self.name)
        if 'temp_dir' not in cache:
            cache['temp_dir'] = tempfile.mkdtemp(prefix=f"browser_{context.chat_user.user_name}_")
        return cache['temp_dir']
    
    async def _initialize_playwright(self):
        """
        Initialize the Playwright engine and verify it's available.
        
        Returns True if successful, False otherwise.
        """
        try:
            from playwright.async_api import async_playwright
            self.playwright_module = async_playwright
            return True
        except ImportError:
            return False

    @agentc_tool()
    async def initialize_browser(
        self,
        context: InteractionContext,
        browser_type: str,
        headless: bool = False,
        user_agent: Optional[str] = None,
        viewport_width: int = 1280,
        viewport_height: int = 720
    ) -> Union[Dict[str, Any], str]:
        """
        Initialize a new browser session with the specified parameters.
        
        Creates a new browser instance that can be used to navigate websites,
        interact with pages, and automate web tasks. The browser runs in a
        sandboxed environment for security.
        
        Args:
            browser_type: Type of browser to launch: 'chromium', 'firefox', or 'webkit'
            headless: Whether to run browser in headless mode (no visible window)
            user_agent: Custom user agent string to identify the browser
            viewport_width: Width of the browser viewport in pixels
            viewport_height: Height of the browser viewport in pixels
        """
        if browser_type not in ['chromium', 'firefox', 'webkit']:
            return f"ERROR: Invalid browser_type. Must be one of: chromium, firefox, webkit"
        
        # Verify Playwright is available
        if not hasattr(self, 'playwright_module'):
            init_success = await self._initialize_playwright()
            if not init_success:
                return ("ERROR: Playwright is not installed. Install it with: "
                       "pip install playwright && playwright install")
        
        try:
            # Start a new browser instance
            from playwright.async_api import async_playwright
            
            playwright = await async_playwright().__aenter__()
            browser_obj = getattr(playwright, browser_type)
            
            # Set up browser launch options
            launch_options = {"headless": headless}
            browser = await browser_obj.launch(**launch_options)
            
            # Create a context with viewport and user agent if provided
            context_options = {
                "viewport": {"width": viewport_width, "height": viewport_height}
            }
            if user_agent:
                context_options["user_agent"] = user_agent
            
            browser_context = await browser.new_context(**context_options)
            
            # Create an initial page
            page = await browser_context.new_page()
            
            # Generate a unique session ID
            session_id = str(uuid.uuid4())
            
            # Store the session information
            sessions = self._get_sessions(context)
            sessions[session_id] = {
                "playwright": playwright,
                "browser": browser,
                "context": browser_context,
                "page": page
            }
            
            # Create a session model
            session_model = BrowserSessionModel(
                id=session_id,
                tabs=[TabModel(index=0, title="New Tab", url="about:blank", is_active=True)],
                active_tab_index=0
            )
            
            # Set this as the current session
            self._set_current_session_id(context, session_id)
            
            return {
                "success": True,
                "session": session_model.model_dump(),
                "message": f"Browser session initialized with {browser_type}"
            }
        except ImportError:
            return ("ERROR: Playwright browsers not installed. Run: playwright install")
        except Exception as e:
            return f"ERROR: Failed to initialize browser: {str(e)}"

    @agentc_tool()
    async def navigate(
        self,
        context: InteractionContext,
        url: str,
        session_id: Optional[str] = None,
        wait_until: str = "load"
    ) -> Union[Dict[str, Any], str]:
        """
        Navigate to a URL in the current browser session.
        
        Loads a web page in the browser and waits for it to be ready.
        You can control how long to wait using the wait_until parameter.
        
        Args:
            url: URL to navigate to (e.g., 'https://example.com')
            session_id: ID of the browser session to use (optional, uses current session if not specified)
            wait_until: When to consider navigation succeeded: 'load' (page loaded), 
                       'domcontentloaded' (DOM ready), 'networkidle' (no network activity),
                       or 'commit' (navigation committed)
        """
        if wait_until not in ['load', 'domcontentloaded', 'networkidle', 'commit']:
            return f"ERROR: Invalid wait_until value. Must be one of: load, domcontentloaded, networkidle, commit"
        
        sessions = self._get_sessions(context)
        if not session_id:
            session_id = self._get_current_session_id(context)
        
        if not session_id or session_id not in sessions:
            return "ERROR: No active browser session. Initialize a browser first."
        
        try:
            # Get the current page
            session = sessions[session_id]
            page: 'Page' = session["page"]
            
            # Navigate to the URL
            await page.goto(url, wait_until=wait_until)
            
            # Update the session model's active tab information
            title = await page.title()
            current_url = page.url
            
            return {
                "success": True,
                "url": current_url,
                "title": title,
                "message": f"Navigated to {url}"
            }
        except Exception as e:
            return f"ERROR: Failed to navigate to {url}: {str(e)}"

    @agentc_tool()
    async def get_snapshot(
        self,
        context: InteractionContext,
        session_id: Optional[str] = None,
        include_hidden: bool = False
    ) -> Union[Dict[str, Any], str]:
        """
        Get a snapshot of the current page with accessibility information.
        
        Creates a structured representation of all interactive elements on the page
        including buttons, links, inputs, and text. Each element gets a reference ID
        that can be used with other tools like click() or type_text().
        
        Args:
            session_id: ID of the browser session to use (optional, uses current session if not specified)
            include_hidden: Whether to include hidden elements in the snapshot
        """
        sessions = self._get_sessions(context)
        if not session_id:
            session_id = self._get_current_session_id(context)
        
        if not session_id or session_id not in sessions:
            return "ERROR: No active browser session. Initialize a browser first."
        
        try:
            # Get the current page
            session = sessions[session_id]
            page: 'Page' = session["page"]
            
            # Get the page title and URL
            title = await page.title()
            url = page.url
            
            # Get the accessibility snapshot
            snapshot = await page.accessibility.snapshot(interestingOnly=not include_hidden)
            
            # Process the snapshot to create our model
            elements = []
            
            # Helper function to process nodes recursively
            def process_node(node, parent_ref=""):
                node_elements = []
                
                # Create a reference ID for this element
                ref = f"{parent_ref}/{len(node_elements)}" if parent_ref else str(len(elements))
                
                # Determine element type
                element_type = "other"
                role = node.get("role", "").lower()
                
                if role == "link":
                    element_type = "link"
                elif role in ["button", "menuitem"]:
                    element_type = "button"
                elif role in ["textbox", "searchbox"]:
                    element_type = "input"
                elif role == "img":
                    element_type = "image"
                elif role == "checkbox":
                    element_type = "checkbox"
                elif role == "radio":
                    element_type = "radio"
                elif role == "combobox":
                    element_type = "select"
                elif role in ["text", "paragraph", "heading"]:
                    element_type = "text"
                
                # Create the element model
                element = ElementModel(
                    ref=ref,
                    element_type=element_type,
                    description=node.get("name", ""),
                    text=node.get("name", ""),
                    value=node.get("value", ""),
                    attributes={},
                    accessible_name=node.get("name", ""),
                    is_visible=True,
                    is_enabled=not node.get("disabled", False)
                )
                
                node_elements.append(element)
                
                # Process child nodes
                if "children" in node:
                    for child in node["children"]:
                        child_elements = process_node(child, ref)
                        node_elements.extend(child_elements)
                
                return node_elements
            
            # Process the root node
            if snapshot:
                elements.extend(process_node(snapshot))
            
            # Create the snapshot model
            snapshot_model = SnapshotModel(
                url=url,
                title=title,
                elements=elements
            )
            
            return {
                "success": True,
                "snapshot": snapshot_model.model_dump()
            }
        except Exception as e:
            return f"ERROR: Failed to get page snapshot: {str(e)}"

    @agentc_tool()
    async def click(
        self,
        context: InteractionContext,
        element_ref: str,
        session_id: Optional[str] = None,
        force: bool = False,
        modifiers: Optional[List[str]] = None
    ) -> Union[Dict[str, Any], str]:
        """
        Click on an element in the page.
        
        Simulates a user clicking on a button, link, or other interactive element.
        Use the element reference from a snapshot to identify which element to click.
        
        Args:
            element_ref: Reference to the element to click (from snapshot)
            session_id: ID of the browser session to use (optional, uses current session if not specified)
            force: Whether to bypass actionability checks (use with caution)
            modifiers: Modifier keys to press while clicking (e.g., ['Control', 'Shift'])
        """
        if modifiers:
            valid_modifiers = ['Alt', 'Control', 'Meta', 'Shift']
            for mod in modifiers:
                if mod not in valid_modifiers:
                    return f"ERROR: Invalid modifier '{mod}'. Must be one of: {', '.join(valid_modifiers)}"
        
        sessions = self._get_sessions(context)
        if not session_id:
            session_id = self._get_current_session_id(context)
        
        if not session_id or session_id not in sessions:
            return "ERROR: No active browser session. Initialize a browser first."
        
        try:
            # Get the current page
            session = sessions[session_id]
            page: 'Page' = session["page"]
            
            # Try to find element by data-ref attribute first
            element = await page.query_selector(f"[data-ref='{element_ref}']")
            
            if not element:
                # Try to use element_ref as an index into all interactive elements
                try:
                    element_index = int(element_ref.split('/')[-1])
                    elements = await page.query_selector_all("*[role]:not([role='none']), button, a, input, select, textarea")
                    if 0 <= element_index < len(elements):
                        element = elements[element_index]
                except (ValueError, IndexError):
                    pass
            
            if not element:
                return f"ERROR: Element with reference {element_ref} not found"
            
            # Set up click options
            click_options = {"force": force}
            if modifiers:
                click_options["modifiers"] = modifiers
            
            # Click the element
            await element.click(**click_options)
            
            # Wait a moment for any page updates
            try:
                await page.wait_for_load_state("networkidle", timeout=5000)
            except:
                # Timeout is OK, page might not have network activity
                pass
            
            return {
                "success": True,
                "message": f"Clicked element with reference {element_ref}"
            }
        except Exception as e:
            return f"ERROR: Failed to click element: {str(e)}"

    @agentc_tool()
    async def type_text(
        self,
        context: InteractionContext,
        element_ref: str,
        text: str,
        session_id: Optional[str] = None,
        delay: int = 0,
        clear_first: bool = True
    ) -> Union[Dict[str, Any], str]:
        """
        Type text into an input element.
        
        Simulates typing text into a form field, search box, or other text input.
        Use the element reference from a snapshot to identify which field to type into.
        
        Args:
            element_ref: Reference to the input element (from snapshot)
            text: Text to type into the element
            session_id: ID of the browser session to use (optional, uses current session if not specified)
            delay: Delay between keystrokes in milliseconds (makes typing more human-like)
            clear_first: Whether to clear the input field before typing
        """
        sessions = self._get_sessions(context)
        if not session_id:
            session_id = self._get_current_session_id(context)
        
        if not session_id or session_id not in sessions:
            return "ERROR: No active browser session. Initialize a browser first."
        
        try:
            # Get the current page
            session = sessions[session_id]
            page: 'Page' = session["page"]
            
            # Try to find element by data-ref attribute first
            element = await page.query_selector(f"[data-ref='{element_ref}']")
            
            if not element:
                # Try to use element_ref as an index into all input elements
                try:
                    element_index = int(element_ref.split('/')[-1])
                    elements = await page.query_selector_all("input, textarea, [contenteditable='true']")
                    if 0 <= element_index < len(elements):
                        element = elements[element_index]
                except (ValueError, IndexError):
                    pass
            
            if not element:
                return f"ERROR: Input element with reference {element_ref} not found"
            
            # Clear the input first if requested
            if clear_first:
                await element.fill("")
            
            # Type the text
            await element.type(text, delay=delay)
            
            return {
                "success": True,
                "message": f"Typed text into element with reference {element_ref}"
            }
        except Exception as e:
            return f"ERROR: Failed to type text: {str(e)}"

    @agentc_tool()
    async def take_screenshot(
        self,
        context: InteractionContext,
        session_id: Optional[str] = None,
        element_ref: Optional[str] = None,
        full_page: bool = False,
        quality: int = 80,
        file_format: str = "png"
    ) -> Union[Dict[str, Any], str]:
        """
        Take a screenshot of the current page or a specific element.
        
        Captures a visual image of the browser window or a specific element.
        The screenshot is displayed in the chat and saved to a temporary file.
        
        Args:
            session_id: ID of the browser session to use (optional, uses current session if not specified)
            element_ref: Reference to the element to screenshot (optional, captures full viewport if not specified)
            full_page: Whether to capture the full page or just the viewport
            quality: JPEG quality (0-100) for the screenshot (only applies to JPEG format)
            file_format: Format of the screenshot: 'png' or 'jpeg'
        """
        if file_format not in ['png', 'jpeg']:
            return f"ERROR: Invalid file_format. Must be one of: png, jpeg"
        
        sessions = self._get_sessions(context)
        if not session_id:
            session_id = self._get_current_session_id(context)
        
        if not session_id or session_id not in sessions:
            return "ERROR: No active browser session. Initialize a browser first."
        
        try:
            # Get the current page
            session = sessions[session_id]
            page: 'Page' = session["page"]
            
            # Set up screenshot options
            screenshot_options = {
                "full_page": full_page,
                "type": file_format
            }
            
            if file_format == "jpeg":
                screenshot_options["quality"] = quality
            
            # Take the screenshot
            if element_ref:
                # Find the element first
                element = await page.query_selector(f"[data-ref='{element_ref}']")
                
                if not element:
                    try:
                        element_index = int(element_ref.split('/')[-1])
                        elements = await page.query_selector_all("*[role]:not([role='none']), button, a, input, select, textarea, div, span")
                        if 0 <= element_index < len(elements):
                            element = elements[element_index]
                    except (ValueError, IndexError):
                        pass
                
                if not element:
                    return f"ERROR: Element with reference {element_ref} not found"
                
                # Take a screenshot of just this element
                screenshot_bytes = await element.screenshot(**screenshot_options)
            else:
                # Take a screenshot of the page
                screenshot_bytes = await page.screenshot(**screenshot_options)
            
            # Save the screenshot to a temp file
            temp_dir = self._get_temp_dir(context)
            timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
            filename = f"screenshot_{timestamp}.{file_format}"
            filepath = os.path.join(temp_dir, filename)
            
            with open(filepath, "wb") as f:
                f.write(screenshot_bytes)

            # Get the media type
            media_type = f"image/{file_format}"
            
            # Display the screenshot in the chat
            await context.render_media(
                content_type=media_type,
                name=filename,
                content_bytes=screenshot_bytes
            )
            
            return {
                "success": True,
                "file_path": filepath,
                "message": f"Screenshot saved to {filepath}"
            }
        except Exception as e:
            return f"ERROR: Failed to take screenshot: {str(e)}"

    @agentc_tool()
    async def close_browser(
        self,
        context: InteractionContext,
        session_id: Optional[str] = None
    ) -> Union[Dict[str, Any], str]:
        """
        Close the browser session and clean up resources.
        
        Shuts down the browser and releases all associated resources.
        Any unsaved work in the browser will be lost.
        
        Args:
            session_id: ID of the browser session to close (optional, uses current session if not specified)
        """
        sessions = self._get_sessions(context)
        if not session_id:
            session_id = self._get_current_session_id(context)
        
        if not session_id or session_id not in sessions:
            return "ERROR: No active browser session to close."
        
        try:
            # Get the session
            session = sessions[session_id]
            
            # Close the browser
            await session["browser"].close()
            
            # Close the playwright instance
            await session["playwright"].__aexit__(None, None, None)
            
            # Remove the session from our storage
            del sessions[session_id]
            
            # If this was the current session, clear or update the current session ID
            if session_id == self._get_current_session_id(context):
                new_session_id = next(iter(sessions)) if sessions else None
                self._set_current_session_id(context, new_session_id)
            
            return {
                "success": True,
                "message": f"Browser session {session_id} closed successfully"
            }
        except Exception as e:
            return f"ERROR: Failed to close browser session: {str(e)}"

    @agentc_tool()
    async def manage_tabs(
        self,
        context: InteractionContext,
        action: str,
        session_id: Optional[str] = None,
        url: Optional[str] = None,
        tab_index: Optional[int] = None
    ) -> Union[Dict[str, Any], str]:
        """
        Manage browser tabs: create, close, select, or list tabs.
        
        Allows you to work with multiple tabs in a browser session, similar to
        how a user would manage tabs in their browser.
        
        Args:
            action: Tab action to perform: 'new' (create tab), 'close' (close tab), 
                   'select' (switch to tab), or 'list' (show all tabs)
            session_id: ID of the browser session to use (optional, uses current session if not specified)
            url: URL to navigate to when creating a new tab (optional, for 'new' action)
            tab_index: Index of the tab to operate on (required for 'close' and 'select' actions)
        """
        if action not in ['new', 'close', 'select', 'list']:
            return f"ERROR: Invalid action. Must be one of: new, close, select, list"
        
        sessions = self._get_sessions(context)
        if not session_id:
            session_id = self._get_current_session_id(context)
        
        if not session_id or session_id not in sessions:
            return "ERROR: No active browser session. Initialize a browser first."
        
        try:
            # Get the session
            session = sessions[session_id]
            browser_context: 'BrowserContext' = session["context"]
            
            # Helper to get all pages and update the session model
            async def update_tabs_model():
                pages = browser_context.pages
                tabs = []
                
                for i, p in enumerate(pages):
                    is_active = p == session["page"]
                    page_title = await p.title() or "New Tab"
                    page_url = p.url or "about:blank"
                    
                    tabs.append(TabModel(
                        index=i,
                        title=page_title,
                        url=page_url,
                        is_active=is_active
                    ))
                
                # Update the active tab index
                active_index = next((i for i, tab in enumerate(tabs) if tab.is_active), 0)
                
                return tabs, active_index
            
            # Perform the requested action
            if action == "new":
                # Create a new tab
                new_page = await browser_context.new_page()
                
                # If a URL was provided, navigate to it
                if url:
                    await new_page.goto(url)
                
                # Set this as the active page
                session["page"] = new_page
                
                # Update the tabs model
                tabs, active_tab_index = await update_tabs_model()
                
                return {
                    "success": True,
                    "tabs": [tab.model_dump() for tab in tabs],
                    "active_tab_index": active_tab_index,
                    "message": "New tab created"
                }
            
            elif action == "close":
                # Close a tab
                if tab_index is None:
                    return "ERROR: Tab index must be provided for 'close' action"
                
                # Get all pages
                pages = browser_context.pages
                
                if tab_index < 0 or tab_index >= len(pages):
                    return f"ERROR: Invalid tab index: {tab_index}"
                
                # Close the page
                page_to_close = pages[tab_index]
                await page_to_close.close()
                
                # If we closed the active page, set a new active page
                if page_to_close == session["page"]:
                    pages = browser_context.pages
                    if pages:
                        session["page"] = pages[0]
                
                # Update the tabs model
                tabs, active_tab_index = await update_tabs_model()
                
                return {
                    "success": True,
                    "tabs": [tab.model_dump() for tab in tabs],
                    "active_tab_index": active_tab_index,
                    "message": f"Tab {tab_index} closed"
                }
            
            elif action == "select":
                # Select a tab
                if tab_index is None:
                    return "ERROR: Tab index must be provided for 'select' action"
                
                # Get all pages
                pages = browser_context.pages
                
                if tab_index < 0 or tab_index >= len(pages):
                    return f"ERROR: Invalid tab index: {tab_index}"
                
                # Set the active page
                session["page"] = pages[tab_index]
                
                # Update the tabs model
                tabs, active_tab_index = await update_tabs_model()
                
                return {
                    "success": True,
                    "tabs": [tab.model_dump() for tab in tabs],
                    "active_tab_index": active_tab_index,
                    "message": f"Tab {tab_index} selected"
                }
            
            elif action == "list":
                # List all tabs
                tabs, active_tab_index = await update_tabs_model()
                
                return {
                    "success": True,
                    "tabs": [tab.model_dump() for tab in tabs],
                    "active_tab_index": active_tab_index
                }
            
            else:
                return f"ERROR: Invalid action: {action}"
        except Exception as e:
            return f"ERROR: Failed to manage tabs: {str(e)}"
