import asyncio
import threading
from pathlib import Path

from typing import Dict, Optional, List, Union, TYPE_CHECKING

from agent_c.agent_runtimes import RuntimeFactory
from agent_c.chat.models.user import ChatUser
from agent_c.agent_runtimes.models.runtime_events import SystemMessageEvent
from agent_c.interfaces.runtime_factory import RuntimeFactoryUserAdapter
from agent_c_api.api.rt.models.control_events import ErrorEvent, WorkspaceAddedEvent
from agent_c_api.core.realtime_bridge import RealtimeBridge
from agent_c.util.logging_utils import LoggingManager
from agent_c_api.models.realtime_session import RealtimeSession
from agent_c.config import locate_config_path


if TYPE_CHECKING:
    from agent_c.tools.base_workspace import WorkspaceDataEntry
    from agent_c.chat.session_manager import ChatSessionManager
    from agent_c.agent_runtimes.agent_config_loader import AgentConfigLoader
    from agent_c.config import ModelConfigurationLoader
    from agent_c_tools.tools.workspace.workspace_loader import WorkspaceLoader

from agent_c_tools.tools import *  # noqa


# Constants
DEFAULT_ENV_NAME = 'development'


class RealtimeSessionManager:
    """
    Maintains the connection between client UI
    """

    def __init__(self, state):
        logging_manager = LoggingManager(__name__)
        self.logger = logging_manager.get_logger()
        self.workspace_loader: 'WorkspaceLoader' = state.workspace_loader
        self.runtime_factory: 'RuntimeFactory' = state.runtime_factory
        self.agent_config_loader: 'AgentConfigLoader' = state.agent_config_loader
        self.model_config_loader:  'ModelConfigurationLoader' = state.model_config_loader
        self.chat_session_manager: 'ChatSessionManager' = state.chat_session_manager
        self.ui_sessions: Dict[str, RealtimeSession] = {}
        self._locks: Dict[str, asyncio.Lock] = {}
        self._cancel_events: Dict[str, threading.Event] = {}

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

    def _get_existing_session(self, ui_session_id: str, user_id: str) -> Optional[RealtimeSession]:
        if ui_session_id in self.ui_sessions:
            if self.ui_sessions[ui_session_id].user_id == user_id:
                self.logger.info(f"Found existing session {ui_session_id} for reconnection")
                return self.ui_sessions[ui_session_id]
            else:
                raise ValueError(f"Session ID {ui_session_id} already exists for a different user.")

        return None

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
        existing_session = self._get_existing_session(ui_session_id, user.user_id)
        if existing_session:
            return existing_session

        self._locks[ui_session_id] = asyncio.Lock()

        if not user.runtime_factory:
            user.runtime_factory = RuntimeFactoryUserAdapter(user=user, runtime_factory=self.runtime_factory)

        if not user.workspace_list:
            user.workspace_list = self.workspace_loader.load_user_workspaces(user.user_id)

        async with self._locks[ui_session_id]:
            agent_bridge = RealtimeBridge(self, user, ui_session_id, self.chat_session_manager)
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

    async def add_user_workspace(self, user: 'ChatUser', entry: 'WorkspaceDataEntry') -> bool:
        message = f"Error adding workspace `{entry.path_or_bucket}` does the directory exist?"
        try:
            workspace = self.workspace_loader.workspace_from_entry(entry)
        except Exception as e:
            workspace = None
            message = f"Error adding workspace {entry.path_or_bucket}: {e}"

        if workspace is None or not workspace.valid:
            self.logger.error(message)
            await self.send_to_all_user_sessions(user.user_id, ErrorEvent(message=message))
            return False

        user.workspace_list.append(workspace)
        user.workspaces[entry.name] = workspace
        await self.send_to_all_user_sessions(user.user_id, SystemMessageEvent(content=f"Added workspace `{entry.name}` mapped to `{entry.path_or_bucket}`",
                                                                         severity="info",
                                                                         session_id="all",
                                                                         user_session_id="all"))
        self.workspace_loader.save_user_workspaces(user.user_id, user.workspace_list)
        await self.send_to_all_user_sessions(user.user_id, WorkspaceAddedEvent(entry=workspace.entry))
        self.logger.info(f"Added local workspace {entry.path_or_bucket} for user {user.user_id}")
        return True
