from typing import List, Dict, TYPE_CHECKING

if TYPE_CHECKING:
    from agent_c.tools.base_workspace import BaseWorkspace


class WorkspaceProviderMixin:
    """
    Mixin class that provides workspace-related functionalities.
    """

    @property
    def workspace_list(self) -> List['BaseWorkspace']:
        """Get the list of workspaces associated with the user."""
        if not hasattr(self, '_workspace_list'):
            return []

        return self._workspace_list

    @workspace_list.setter
    def workspace_list(self, value: List['BaseWorkspace']) -> None:
        """Set the list of workspaces associated with the user."""
        self._workspace_list = value
        self._workspaces = {ws.name: ws for ws in value}

    @property
    def workspaces(self) -> Dict[str, 'BaseWorkspace']:
        """
        Get the dictionary of workspaces associated with the user, keyed by workspace name.
        These allow your tool to access local / remote files systems

        Key is the workspace name.
        """
        if not hasattr(self, '_workspaces'):
            return {}

        return self._workspaces