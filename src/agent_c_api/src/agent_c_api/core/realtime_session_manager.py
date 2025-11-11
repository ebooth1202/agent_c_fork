import os
import asyncio
import json
import threading
from pathlib import Path

from typing import Dict, Optional, List, Any, Union, TYPE_CHECKING

from agent_c.models import ChatUser
from agent_c.models.events import SystemMessageEvent
from agent_c.tools import ToolCache, ToolChest
from agent_c_api.api.rt.models.control_events import ErrorEvent, WorkspaceAddedEvent
from agent_c_api.core.realtime_bridge import RealtimeBridge
from agent_c.util.logging_utils import LoggingManager
from agent_c_api.models.realtime_session import RealtimeSession
from agent_c_tools.tools.workspace import LocalStorageWorkspace, S3StorageWorkspace
from agent_c.tools.base import BaseWorkspace, WorkspaceDataEntry
from agent_c_api.models.user_runtime_cache_entry import UserRuntimeCacheEntry
from agent_c.config import locate_config_path
from agent_c_tools.tools.workspace.local_project import LocalProjectWorkspace

if TYPE_CHECKING:
    from agent_c.chat.session_manager import ChatSessionManager
    from agent_c.agent_runtimes.agent_config_loader import AgentConfigLoader
    from agent_c.config import ModelConfigurationLoader

from agent_c_tools import *  # noqa
from agent_c_tools.tools.in_process import * # noqa
from agent_c_tools.tools.workspace.blob_storage import BlobStorageWorkspace

# Constants
LOCAL_WORKSPACES_FILE = '.local_workspaces.json'
DEFAULT_ENV_NAME = 'development'
OPENAI_REASONING_MODELS = ['o1', 'o1-mini', 'o3', 'o3-mini']

DEFAULT_TOOLSETS = "ThinkTools,WorkspaceTools,AgentCloneTools,AgentAssistTools,AgentTeamTools,WorkspacePlanningTools,BridgeTools,MarkdownToHtmlReportTools,DynamicCommandTools"


class RealtimeSessionManager:
    """
    Maintains the connection between client UI
    """

    def __init__(self, state):
        logging_manager = LoggingManager(__name__)
        self.logger = logging_manager.get_logger()
        self.user_workspaces: Dict[str, List[BaseWorkspace]] = {}
        self.agent_config_loader: 'AgentConfigLoader' = state.agent_config_loader
        self.model_config_loader:  'ModelConfigurationLoader' = state.model_config_loader
        self.chat_session_manager: 'ChatSessionManager' = state.chat_session_manager
        self.model_configs: Dict[str, Any] = state.model_configs
        self.tool_cache_dir = str(Path(locate_config_path()).joinpath(".tool_cache"))

        self.user_runtime_cache: Dict[str, UserRuntimeCacheEntry] = {}
        self.ui_sessions: Dict[str, RealtimeSession] = {}
        self._locks: Dict[str, asyncio.Lock] = {}
        self._cancel_events: Dict[str, threading.Event] = {}

    @staticmethod
    def _migrate_old_workspaces(workspaces: List[Dict[str, Any]]) -> List[WorkspaceDataEntry]:
        return [WorkspaceDataEntry(name=ws['name'],
                                   description=ws['description'],
                                   path_or_bucket=ws['workspace_path'],
                                   read_only=ws.get('read_only', False),
                                   type='local') for ws in workspaces]

    def _save_user_workspaces(self, user_id: str, entries: Optional[List[BaseWorkspace]] = None) -> None:
        if entries is None:
            if user_id not in self.user_workspaces:
                return

            entries = self.user_workspaces[user_id]

        entries = [ws.entry.model_dump(exclude_defaults=True) for ws in entries if ws.entry.name not in ['uploads', 'project'] ]

        try:
            with open(LOCAL_WORKSPACES_FILE, 'w', encoding='utf-8') as json_file:
                json.dump(entries, json_file, indent=4)
        except Exception as e:
            self.logger.error(f"Error saving local workspaces to '{LOCAL_WORKSPACES_FILE}': {e}")

    def _init__user_workspaces(self, user_id: str) -> List[BaseWorkspace]:
        user_uploads = LocalStorageWorkspace(WorkspaceDataEntry(path_or_bucket=f"uploads/{user_id}", name="Uploads", description="Files the user had uploaded"))
        if os.environ.get('RUNNING_IN_DOCKER', "false").lower() == "false":
            workspaces: List[BaseWorkspace] = [LocalProjectWorkspace(), user_uploads]
        else:
            workspaces: List[BaseWorkspace] = [user_uploads]
        did_migrate = False
        try:
            with open(LOCAL_WORKSPACES_FILE, 'r', encoding='utf-8') as json_file:
                local_workspaces = json.load(json_file)

            if isinstance(local_workspaces, dict):
                local_workspaces = self._migrate_old_workspaces(local_workspaces['local_workspaces'])
                did_migrate = True

            for entry in local_workspaces:
                try:
                    workspace = self._workspace_from_entry(WorkspaceDataEntry.model_validate(entry))
                except Exception as e:
                    continue

                if workspace and workspace.valid:
                    workspaces.append(workspace)
        except FileNotFoundError:
            # Local workspaces file is optional
            pass

        if did_migrate:
            self._save_user_workspaces(user_id, workspaces)

        return workspaces


    def get_session_data(self, ui_session_id: str) -> Optional[RealtimeSession]:
        """
        Retrieve session data for a given session ID.

        Args:
            ui_session_id (str): The unique identifier for the session

        Returns:
            Optional[RealtimeSession]: The session data if found, else None
        """
        return self.ui_sessions.get(ui_session_id, None)

    def get_user_session_data(self, ui_session_id: str, user_id: str) ->  Optional[RealtimeSession]:
        session = self.get_session_data(ui_session_id)

        if not session or session.user_id != user_id:
            return None

        return session

    async def get_or_create_realtime_session(self, user: ChatUser, session_id: Optional[str] = None) -> RealtimeSession:
        """
        Retrieve an existing session or create a new one if it doesn't exist.

        Args:
            user: The chat user for the session
            session_id: Optional existing session ID to retrieve
        Returns:
            RealtimeSession: The existing or newly created session
        """
        if session_id and session_id in self.ui_sessions:
            return self.ui_sessions[session_id]

        return await self.create_realtime_session(user)


    async def create_realtime_session(self, user: ChatUser, session_id: Optional[str] = None,
                                      chat_session_id: Optional[str] = None,
                                      agent_key: Optional[str] = None) -> RealtimeSession:
        """
        Create a new session or return existing session for reconnection.

        Args:
            user: The chat user for the session
            session_id: Optional session ID to use; if None, a new ID is generated
            chat_session_id: Optional chat session ID to resume
            agent_key: Optional agent key to initialize the session with a specific agent

        Returns:
            RealtimeSession: The session (new or existing)
            
        Note:
            If session already exists for this user, returns it for reconnection.
            The caller should then call bridge.reconnect(websocket) before bridge.run().
        """
        ui_session_id = session_id if session_id else RealtimeSession.generate_session_id(user.user_id)

        if ui_session_id in self.ui_sessions:
            if self.ui_sessions[ui_session_id].user_id == user.user_id:
                self.logger.info(f"Found existing session {ui_session_id} for reconnection")
                return self.ui_sessions[ui_session_id]
            else:
                raise ValueError(f"Session ID {ui_session_id} already exists for a different user.")

        self._locks[ui_session_id] = asyncio.Lock()

        runtime_cache_entry = await self.create_user_runtime_cache_entry(user)

        async with self._locks[ui_session_id]:
            agent_bridge = RealtimeBridge(self, user, ui_session_id, self.chat_session_manager, runtime_cache_entry)
            await agent_bridge.initialize(chat_session_id, agent_key)
            self.ui_sessions[ui_session_id] = RealtimeSession(session_id=ui_session_id, user_id=user.user_id, bridge=agent_bridge)

            self.logger.info(f"Session {ui_session_id} created")
            return self.ui_sessions[ui_session_id]

    async def cleanup_session(self, ui_session_id: str):
        """
        Clean up resources associated with a specific session.

        Removes session data and releases associated locks. Any errors during
        cleanup are logged but don't halt execution.

        Args:
            ui_session_id (str): The unique identifier of the session to clean up

        Note:
            This method is safe to call multiple times on the same session ID
        """
        if ui_session_id in self.ui_sessions:
            try:
                del self.ui_sessions[ui_session_id]
                if ui_session_id in self._locks:
                    del self._locks[ui_session_id]

            except Exception as e:
                self.logger.error(f"Error cleaning up session {ui_session_id}: {e}")

    def cancel_interaction(self, ui_session_id: str) -> bool:
        """
        Cancel an ongoing interaction for the specified session.

        Args:
            ui_session_id: The session identifier

        Returns:
            bool: True if cancellation was triggered, False if session not found
        """
        if ui_session_id not in self.ui_sessions:
            return False

        # Set the event to signal cancellation
        self.logger.info(f"Cancelling interaction for session: {ui_session_id}")
        self.ui_sessions[ui_session_id].bridge.client_wants_cancel.set()
        return True

    async def send_to_all_user_sessions(self, user_id: str, event):
        """
        Send and event to all sessions associated with a specific user.

        Args:
            user_id (str): The user ID to send the message to
            event: The event to send
        """
        sessions: List[RealtimeSession] = [session for session in self.ui_sessions.values() if session.user_id == user_id]
        for session in sessions:
            await session.bridge.send_event(event)

    def _workspace_from_entry(self, entry: WorkspaceDataEntry) -> Optional[BaseWorkspace]:
        try:
            if entry.type == 's3':
                workspace = S3StorageWorkspace(entry)
            elif entry.type == 'azure':
                workspace = BlobStorageWorkspace(entry)
            else:
                workspace = LocalStorageWorkspace(entry)
            return workspace
        except Exception as e:
            self.logger.error(f"Error creating workspace from entry {entry.path_or_bucket}: {e}")
            raise e

    async def add_user_workspace(self, user_id: str, entry: WorkspaceDataEntry ) -> bool:
        message = f"Error adding workspace `{entry.path_or_bucket}` does the directory exist?"
        try:
           workspace = self._workspace_from_entry(entry)
        except Exception as e:
            workspace = None
            message = f"Error adding workspace {entry.path_or_bucket}: {e}"

        if workspace is None or not workspace.valid:
            self.logger.error(message)
            await self.send_to_all_user_sessions(user_id, ErrorEvent(message=message))
            return False

        self.user_workspaces[user_id].append(workspace)
        await self.send_to_all_user_sessions(user_id, SystemMessageEvent(content=f"Added workspace `{entry.name}` mapped to `{entry.path_or_bucket}`",
                                                                         severity="info",
                                                                         session_id="all",
                                                                         user_session_id="all"))
        self._save_user_workspaces(user_id)
        await self.send_to_all_user_sessions(user_id, WorkspaceAddedEvent(entry=workspace.entry))
        self.logger.info(f"Added local workspace {entry.path_or_bucket} for user {user_id}")
        return True


    async def create_user_runtime_cache_entry(self, user: ChatUser, hotload_toolsets: Optional[Union[str, List[str]]] = None) -> UserRuntimeCacheEntry:
        """
        Create or retrieve a runtime cache entry for a user.

        Args:
            user (ChatUser): The user for whom to create the cache entry
            hotload_toolsets (Optional[Union[str, List[str]]]): Toolsets to hotload; if None, defaults are used
        Returns:
            UserRuntimeCacheEntry: The created or existing cache entry
        """
        if user.user_id in self.user_runtime_cache:
            return self.user_runtime_cache[user.user_id]

        if hotload_toolsets is None:
            hotload_toolsets = user.meta.get("HOTLOAD_TOOLSETS", DEFAULT_TOOLSETS)

        if isinstance(hotload_toolsets, str):
            hotload_toolsets = [ts.strip() for ts in hotload_toolsets.split(",")]

        self.user_workspaces[user.user_id] = self._init__user_workspaces(user.user_id)
        user.workspace_list = self.user_workspaces[user.user_id]
        tool_cache = ToolCache(cache_dir=self.tool_cache_dir)

        tool_opts = {
            'env_provider': user,
            'agent_c_config_path': locate_config_path(),
            'tool_provider': None,
            'tool_cache': tool_cache,
            'chat_user': user,
            'send_to_all_user_sessions_proc': self.send_to_all_user_sessions,
            'workspaces': self.user_workspaces[user.user_id],
            'model_configs': self.model_config_loader.get_cached_config(),
            'agent_config_loader': self.agent_config_loader,
            'model_config_loader': self.model_config_loader,
            'chat_session_manager': self.chat_session_manager,
        }

        tool_chest = ToolChest(tool_opts)
        user.tool_providers['agent_c'] = tool_chest
        cache_entry = UserRuntimeCacheEntry(
            user=user,
            tool_chest=tool_chest,
            tool_cache=tool_cache,
            model_configs=self.model_configs,
            workspaces=self.user_workspaces[user.user_id]
        )

        tool_chest.tool_opts['runtime_factory'] = cache_entry.runtime_for_agent
        tool_chest.tool_opts['runtime_factory_with_tools'] = cache_entry.runtime_and_tools_for_agent

        await tool_chest.instantiate_tools(hotload_toolsets)

        self.user_runtime_cache[user.user_id] = cache_entry
        return cache_entry