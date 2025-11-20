import json
from typing import List, Dict, Any, Optional
from agent_c.agent_runtimes.models.workspace_defintion import WorkspaceDefinition
from agent_c.interfaces import UserOrUserID, ensure_user_id
from agent_c.tools.base_workspace import BaseWorkspace
from agent_c.util.logging_utils import LoggingManager
from agent_c_tools.tools.workspace.local_storage import LocalStorageWorkspace

class WorkspaceLoader:

    def __init__(self, workspaces_file: str) -> None:
        self.workspaces_file = workspaces_file
        self.logger = LoggingManager(self.__class__.__name__).get_logger()


    @staticmethod
    def _migrate_old_workspaces(workspaces: List[Dict[str, Any]]) -> List[WorkspaceDefinition]:
        return [WorkspaceDefinition(name=ws['name'],
                                   description=ws['description'],
                                   path_or_bucket=ws['workspace_path'],
                                   read_only=ws.get('read_only', False),
                                   type='local') for ws in workspaces]

    def save_user_workspaces(self, user_or_user_id: UserOrUserID, entries: Optional[List[BaseWorkspace]] = None) -> None:
        user_id: str = ensure_user_id(user_or_user_id)
        entries = [ws.entry.model_dump(exclude_defaults=True) for ws in entries if ws.entry.name not in ['uploads', 'project']]

        try:
            with open(self.workspaces_file, 'w', encoding='utf-8') as json_file:
                json.dump(entries, json_file, indent=4)
        except Exception as e:
            self.logger.error(f"Error saving local workspaces to '{self.workspaces_file}': {e}")

    def load_user_workspaces(self, user_or_user_id: UserOrUserID, user_uploads_path: Optional[str] = None) -> List[BaseWorkspace]:
        user_id: str = ensure_user_id(user_or_user_id)
        if user_uploads_path is None:
            user_uploads_path = f"./uploads/{user_id}"

        workspaces: List[BaseWorkspace] = [LocalStorageWorkspace(WorkspaceDefinition(path_or_bucket=user_uploads_path, name="Uploads", description="Files the user had uploaded"))]

        did_migrate = False
        try:
            with open(self.workspaces_file, 'r', encoding='utf-8') as json_file:
                local_workspaces = json.load(json_file)

            if isinstance(local_workspaces, dict):
                local_workspaces = self._migrate_old_workspaces(local_workspaces['local_workspaces'])
                did_migrate = True

            for entry in local_workspaces:
                try:
                    workspace = self.workspace_from_entry(WorkspaceDefinition.model_validate(entry))
                except Exception as e:
                    continue

                if workspace and workspace.valid:
                    workspaces.append(workspace)
        except FileNotFoundError:
            # Local workspaces file is optional
            pass

        if did_migrate:
            self.save_user_workspaces(user_id, workspaces)

        return workspaces

    def create_s3_from_entry(self, entry: WorkspaceDefinition) -> Optional[BaseWorkspace]:
        try:
            from agent_c_tools.tools.workspace.s3_storage import S3StorageWorkspace
            workspace = S3StorageWorkspace(entry)
            return workspace
        except Exception as e:
            self.logger.error(f"Error creating S3 workspace from entry {entry.path_or_bucket}: {e}")
            raise e

    def create_azure_from_entry(self, entry: WorkspaceDefinition) -> Optional[BaseWorkspace]:
        try:
            from agent_c_tools.tools.workspace.blob_storage import BlobStorageWorkspace
            workspace = BlobStorageWorkspace(entry)
            return workspace
        except Exception as e:
            self.logger.error(f"Error creating Azure Blob Storage workspace from entry {entry.path_or_bucket}: {e}")
            raise e

    def workspace_from_entry(self, entry: WorkspaceDefinition) -> Optional[BaseWorkspace]:
        try:
            if entry.type == 's3':
                workspace = self.create_s3_from_entry(entry)
            elif entry.type == 'azure':
                workspace = self.create_azure_from_entry(entry)
            else:
                workspace = LocalStorageWorkspace(entry)
            return workspace
        except Exception as e:
            self.logger.error(f"Error creating workspace from entry {entry.path_or_bucket}: {e}")
            raise e

