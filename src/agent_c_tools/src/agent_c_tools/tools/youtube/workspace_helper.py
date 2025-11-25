"""Helper utilities for workspace file operations in YouTube tools."""
import logging
from typing import TYPE_CHECKING, Optional, Tuple

if TYPE_CHECKING:
    from agent_c.models import InteractionContext
    from agent_c_tools.tools.workspace import WorkspaceTools
    from .base import YouTubeBase


logger = logging.getLogger(__name__)


async def save_to_workspace(
    tool_instance: 'YouTubeBase',
    context: 'InteractionContext',
    data: str,
    file_path: str,
    workspace_name: str,
    extension: str,
    notification_emoji: str,
    notification_message: str,
    error_class: type = Exception
) -> str:
    """
    Save data to a workspace file with standardized handling.

    This helper centralizes the common pattern of:
    1. Getting workspace tools dependency
    2. Ensuring file path has correct extension
    3. Building UNC path
    4. Validating and getting workspace path
    5. Writing to workspace
    6. Sending notification

    Args:
        tool_instance: The YouTube tool instance (for dependency access)
        context: The interaction context
        data: The content to write to the file
        file_path: The relative file path in the workspace
        workspace_name: The name of the workspace
        extension: The file extension to ensure (e.g., '.txt', '.json')
        notification_emoji: Emoji for the notification message (e.g., '📄', '💬')
        notification_message: The notification message to display
        error_class: The exception class to raise on errors (default: Exception)

    Returns:
        The UNC path where the file was saved

    Raises:
        error_class: If any step fails (workspace not available, invalid path, etc.)
    """
    # Get workspace tools dependency
    from agent_c_tools.tools.workspace import WorkspaceTools
    workspace_tool = tool_instance.get_dependency_as('WorkspaceTools', WorkspaceTools, context)
    if workspace_tool is None:
        raise error_class("WorkspaceTools dependency not available")

    # Ensure file path has correct extension
    if not file_path.endswith(extension):
        file_path = f'{file_path}{extension}'

    # Build UNC path
    unc_path = f'//{workspace_name}/{file_path}'

    # Parse UNC path to get workspace and relative path
    error, workspace_obj, relative_path = workspace_tool.validate_and_get_workspace_path(context, unc_path)
    if error:
        raise error_class(f"Invalid workspace path: {error}")

    # Save the data
    await workspace_obj.write(relative_path, 'write', data)

    # Send notification
    await context.render_media_markdown(
        f"{notification_emoji} {notification_message} → `{unc_path}`",
        sent_by_class=tool_instance.__class__.__name__
    )

    logger.debug(f'Saved file to workspace: {unc_path}')
    return unc_path
