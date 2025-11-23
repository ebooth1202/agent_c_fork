from typing import TYPE_CHECKING

from agent_c.tools.tool_set import Toolset
from agent_c.tools.tool_decorator import agentc_tool
from agent_c.tools.base_workspace import WorkspacePath

if TYPE_CHECKING:
    from agent_c.interfaces import AbstractInteractionContext

from .css_navigator import CssNavigator


class CssExplorerTools(Toolset):
    """
    CssExplorerTools provides methods for working with CSS files in workspaces.
    It enables efficient navigation and manipulation of large CSS files with component-based structure.
    """

    def __init__(self, **kwargs):
        super().__init__(name='css', **kwargs)

    @agentc_tool()
    async def overview(self, context: 'AbstractInteractionContext', path: str) -> str:
        """
        Obtain an overview of the CSS file structure and components in a token efficient manner.
        
        Args:
            path: UNC-style path (//WORKSPACE/path) to the CSS file
        """
        ws_path = WorkspacePath(path, context)
        if ws_path.error_message:
            return ws_path.error_message
        
        navigator = CssNavigator(ws_path.workspace)
        return await navigator.scan_css_file(ws_path.path)

    @agentc_tool()
    async def get_component(self, context: 'AbstractInteractionContext', path: str, component: str) -> str:
        """
        Get detailed information about a specific component styles from a CSS file.
        
        Args:
            path: UNC-style path (//WORKSPACE/path) to the CSS file
            component: Name of the component to extract styles for
        """
        ws_path = WorkspacePath(path, context)
        if ws_path.error_message:
            return ws_path.error_message
        
        navigator = CssNavigator(ws_path.workspace)
        return await navigator.get_component_styles(ws_path.path, component)

    @agentc_tool()
    async def update_style(
        self, 
        context: 'AbstractInteractionContext', 
        path: str, 
        component: str, 
        class_name: str, 
        new_style: str
    ) -> str:
        """
        Update a specific CSS class within a component section.
        
        Args:
            path: UNC-style path (//WORKSPACE/path) to the CSS file
            component: Name of the component containing the style
            class_name: Name of the CSS class to update (selector)
            new_style: New style definition (including the selector and braces)
        """
        ws_path = WorkspacePath(path, context)
        if ws_path.error_message:
            return ws_path.error_message
        
        navigator = CssNavigator(ws_path.workspace)
        return await navigator.update_style(ws_path.path, component, class_name, new_style)
    
    @agentc_tool()
    async def get_component_source(
        self, 
        context: 'AbstractInteractionContext', 
        path: str, 
        component: str
    ) -> str:
        """
        Get the raw CSS source for a component, including its header comment and all styles.
        
        Args:
            path: UNC-style path (//WORKSPACE/path) to the CSS file
            component: Name of the component to extract source for
        """
        ws_path = WorkspacePath(path, context)
        if ws_path.error_message:
            return ws_path.error_message
        
        navigator = CssNavigator(ws_path.workspace)
        return await navigator.get_component_source(ws_path.path, component)

    @agentc_tool()
    async def get_style_source(
        self, 
        context: 'AbstractInteractionContext', 
        path: str, 
        component: str, 
        class_name: str
    ) -> str:
        """
        Get the raw CSS source for a specific style within a component, including its preceding comment.
        
        Args:
            path: UNC-style path (//WORKSPACE/path) to the CSS file
            component: Name of the component containing the style
            class_name: Name of the CSS class to get source for (selector)
        """
        ws_path = WorkspacePath(path, context)
        if ws_path.error_message:
            return ws_path.error_message
        
        navigator = CssNavigator(ws_path.workspace)
        return await navigator.get_style_source(ws_path.path, component, class_name)
