from typing import Optional

from agent_c_api.api.rt.models.control_events.avatars import AvatarConnectionChangedEvent, AvatarListEvent
from agent_c_api.core.voice.models import heygen_avatar_voice_model


class HeyGenAvatarSupportMixin:
    """Mixin providing HeyGen avatar support functionalities."""
    heygen_key: Optional[str] = None
    _heygen_client: Optional['HeyGenStreamingClient'] = None
    _avatar_client: Optional['HeyGenStreamingClient'] = None
    avatar_session: Optional['HeygenAvatarSessionData'] = None
    avatar_session_id: Optional[str] = None
    avatar_session_token: Optional[str] = None
    _avatar_did_think = False

    @property
    def heygen_client(self) -> Optional['HeyGenStreamingClient']:
        if self._heygen_client is None and self.heygen_key is not None:
            try:
                from agent_c.util.heygen_streaming_avatar_client import HeyGenStreamingClient
                self._heygen_client = HeyGenStreamingClient(api_key=self.heygen_key)
            except Exception as e:
                self.logger.error(f"Failed to initialize HeyGen client: {e}")
                self._heygen_client = None
        return self._heygen_client

    @heygen_client.setter
    def heygen_client(self, client: 'HeyGenStreamingClient') -> None:
        self._heygen_client = client

    @property
    def avatar_client(self) -> Optional['HeyGenStreamingClient']:
        if self._avatar_client is None:
            return self.heygen_client

        return self._avatar_client


    async def send_avatar_list(self) -> None:
        if self.heygen_client:
            resp = await self.heygen_client.list_avatars()
            await self.send_event(AvatarListEvent(avatars=resp.data))
        else:
            await self.send_event(AvatarListEvent(avatars=[]))

    async def end_avatar_session(self) -> None:
        """End the current avatar session if it exists"""
        if self.avatar_session:
            try:
                await self.heygen_client.close_session()
                self.logger.info(f"Avatar session {self.avatar_session.session_id} ended successfully")
                self.voice_io_manager.close()
            except Exception as e:
                self.logger.error(f"Failed to end avatar session {self.avatar_session.session_id}: {e}")
            finally:
                self.avatar_session = None
                self.heygen_client = None

    async def set_avatar(self, avatar_id: str, quality: str = "medium", video_encoding: str = "H264") -> None:
        """Set the avatar for the current session by creating a HeyGen session"""
        if self.avatar_session is not None:
            await self.end_avatar_session()

        self.avatar_client = self.heygen_client
        from agent_c.models.heygen import NewSessionRequest
        session_request = NewSessionRequest(avatar_id=avatar_id, quality=quality, video_encoding=video_encoding)
        self.avatar_session = await self.heygen_client.create_new_session(session_request)
        await self.send_event(AvatarConnectionChangedEvent(avatar_session=self.avatar_session,
                                                           avatar_session_request=session_request))
        self.voice_io_manager.start(heygen_avatar_voice_model)

    async def set_avatar_session(self, access_token: str, avatar_session_id: str) -> None:
        """Set the avatar session for the current session"""
        if self.avatar_session is not None:
            await self.end_avatar_session()
        from agent_c_api.api.rt.models.control_events.voice import AgentVoiceChangedEvent
        self.avatar_session_id = avatar_session_id
        self.avatar_session_token = access_token
        from agent_c.util.heygen_streaming_avatar_client import HeyGenStreamingClient
        self.avatar_client = HeyGenStreamingClient(api_key=access_token)
        self.avatar_client.session_id = avatar_session_id
        await self.send_event(AgentVoiceChangedEvent(voice=heygen_avatar_voice_model))
        self.voice_io_manager.start(heygen_avatar_voice_model)
        await self.avatar_say("Avtar bridge connected to avatar session", role="system")

    @property
    def avatar_think_message(self) -> str:
        # Placeholder for avatar thinking message
        return "Let me think about that..."

    async def avatar_say(self, text: str, role: str = "assistant"):
        if not self.avatar_session and not self.avatar_session_id:
            self.logger.error(f"RealtimeBridge {self.ui_session_id}: No active avatar session to send message")
            return
        try:
            await self.avatar_client.send_task(text)
        except Exception as e:
            self.logger.error(f"RealtimeBridge {self.ui_session_id}: Failed to send message to avatar: {e}")
            await self.send_error(f"Failed to send message to avatar: {str(e)}")
        from agent_c.agent_runtimes.models.runtime_events.chat import TextDeltaEvent
        await self.send_event(TextDeltaEvent(
            content=text,
            session_id=self.chat_session.session_id,
            role=role
        ))