from typing import List

from . import BaseEvent
from pydantic import Field
from agent_c.agent_runtimes.models.workspace_defintion  import WorkspaceDefinition

class AddWorkspaceEvent(BaseEvent):
    """
    Event to add a workspace for the current user

    Any errors will be sent as a system message to tu user.

    Attributes:
        entry (WorkspaceDefinition): The data for the workspace to add.
    """
    entry: WorkspaceDefinition = Field(..., description="The workspace data to add.")

class WorkspaceAddedEvent(BaseEvent):
    """
    Event to notify that a workspace has been added for the current user

    Attributes:
        entry (WorkspaceDefinition): The data for the workspace that was added.
    """
    entry: WorkspaceDefinition = Field(..., description="The workspace data that was added.")

class RemoveWorkspaceEvent(BaseEvent):
    """
    Event to remove a workspace from the current user.

    Attributes:
        name (str): The name of the workspace to remove.
    """
    name: str

class ListWorkspacesEvent(BaseEvent):
    """
    Event to request a list of workspaces for the current agent.

    This event does not require any additional data.
    """
    pass

class WorkspaceListEvent(BaseEvent):
    """
    Event to send a list of workspaces for the current user

    Attributes:
        workspaces (list): A list of available workspaces.
    """
    workspaces: List[WorkspaceDefinition] = Field(default_factory=list, description="The list of workspaces available to the current user")