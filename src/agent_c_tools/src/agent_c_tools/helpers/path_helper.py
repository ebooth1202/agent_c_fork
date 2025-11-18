from typing import List, Tuple, Optional
import logging

from agent_c.agent_runtimes.models.interaction_context import InteractionContext
from agent_c.tools.base_workspace import WorkspacePath
from ..tools.workspace import WorkspaceTools

logger = logging.getLogger(__name__)

def normalize_path(path: str) -> str:
    """Normalize path separators and ensure consistency."""
    return path.replace('\\', '/')

def create_unc_path(workspace: str, relative_path: str) -> str:
    """Create a UNC path from workspace and relative path."""
    if not workspace:
        raise ValueError("Workspace name cannot be empty")

    normalized_path = normalize_path(relative_path).lstrip('/')
    formed_path = f"//{workspace}/{normalized_path}"
    return formed_path

def has_file_extension(filename: str, extensions: List[str]) -> bool:
    """Check if a file is a markdown file."""
    filename_lower = filename.lower()
    suffixes = tuple(ext.lower() for ext in extensions)
    return filename_lower.endswith(suffixes)

def ensure_file_extension(filename: str, extension: str) -> str:
    """Ensure filename has the specified extension."""
    filename = normalize_path(filename)

    # Normalize the extension to ensure it starts with a dot
    if not extension.startswith('.'):
        extension = f'.{extension}'

    # Check if filename already ends with the extension (case-insensitive)
    if not filename.lower().endswith(extension.lower()):
        return f"{filename}{extension}"
    return filename

def os_file_system_path(workspace_tool: WorkspaceTools, unc_path: str) -> str|None:
    w_path = WorkspacePath(unc_path, context)
    if w_path.error_message is not None:
        return w_path.error_message, None

    abs_path = w_path.os_path(mkdirs)
    if abs_path is not None:
        return f"Invalid path: {w_path.path!r}", abs_path

    return None, abs_path

def os_path(context: 'InteractionContext', workspace_tools: WorkspaceTools,
                        unc_path: str,
                        *,
                        mkdirs: bool = False) -> Tuple[Optional[str], Optional[str]]:
    """
    Resolve //WORKSPACE/relative/path -> absolute OS path safely.

    Returns (error, abs_path). If error is not None, abs_path is None.
    """
    w_path = WorkspacePath(unc_path, context)
    if w_path.error_message is not None:
        return w_path.error_message, None

    abs_path = w_path.os_path(mkdirs)
    if abs_path is not None:
        return f"Invalid path: {w_path.path!r}", abs_path

    return None, abs_path
