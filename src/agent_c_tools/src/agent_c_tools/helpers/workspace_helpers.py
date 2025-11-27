"""Helper utilities for workspace operations in tools."""

import json
from typing import Optional, Any, TYPE_CHECKING

if TYPE_CHECKING:
    from agent_c.models import InteractionContext


class WorkspaceHelper:
    """Helper class for common workspace operations used by tools."""

    def __init__(self, workspace_tools):
        """
        Initialize workspace helper.
        
        Args:
            workspace_tools: Instance of WorkspaceTools
        """
        self.workspace_tools = workspace_tools

    async def write_and_notify(
        self,
        workspace_name: str,
        file_path: str,
        data: Any,
        extension: str,
        context: 'InteractionContext',
        notification_message: str = "File saved",
        content_type: str = "text/html"
    ) -> str:
        """
        Write data to workspace and send notification to user.
        
        Args:
            workspace_name: Name of the workspace
            file_path: Relative file path in the workspace
            data: Data to write (string or will be JSON serialized)
            extension: File extension (without dot)
            context: Interaction context
            notification_message: Message to show in notification
            content_type: MIME type for notification
            
        Returns:
            UNC path to the saved file
            
        Raises:
            Exception: If write fails
        """
        from agent_c_tools.helpers.path_helper import ensure_file_extension, create_unc_path, os_file_system_path
        from agent_c_tools.helpers.media_file_html_helper import get_file_html
        
        # Ensure proper file extension
        file_path = ensure_file_extension(file_path, extension)
        unc_path = create_unc_path(workspace_name, file_path)
        
        # Validate path
        error, workspace, relative_path = self.workspace_tools.validate_and_get_workspace_path(unc_path)
        if error:
            raise ValueError(f"Invalid path: {error}")
        
        # Serialize data if needed
        if isinstance(data, (dict, list)):
            data = json.dumps(data, indent=2)
        
        # Write the file
        result = await self.workspace_tools.write(path=unc_path, mode='write', data=data)
        result_data = json.loads(result)
        if 'error' in result_data:
            raise Exception(f"Error writing file: {result_data['error']}")

        # Get the full OS path
        os_path = os_file_system_path(context, unc_path)

        # Send notification to user
        await context.render_media(
            content_type=content_type,
            content=get_file_html(
                os_path=os_path,
                unc_path=unc_path,
                additional_html=notification_message
            )
        )
        
        return unc_path

    def validate_and_get_workspace_path(self, unc_path: str):
        """
        Validate a UNC workspace path.
        
        Args:
            unc_path: UNC-style path (//workspace/path)
            
        Returns:
            Tuple of (error, workspace, relative_path)
        """
        return self.workspace_tools.validate_and_get_workspace_path(unc_path)
