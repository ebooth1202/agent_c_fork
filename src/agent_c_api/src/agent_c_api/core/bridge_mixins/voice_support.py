import asyncio
from contextlib import suppress
from typing import Optional, List, AsyncIterator, Any

from agent_c_api.api.rt.models.control_events import VoiceListEvent, AgentVoiceChangedEvent
from agent_c_api.core.voice.models import open_ai_voice_models, AvailableVoiceModel, heygen_avatar_voice_model, no_voice_model
from agent_c.agent_runtimes.models.runtime_events import BaseEvent


class VoiceSupportMixin:
    async def iter_interact(self, text: str, file_ids: Optional[List[str]] = None, max_buffer: int = 512) -> AsyncIterator[str]:
        """
        Wraps the interaction in an async generator to yield text chunks
        as they are received from the agent so that they can be processed
        by TTS system in real-time.

        Usage:
            async for chunk in iter_interact(agent, "Hello"):
                yield chunk  # -> pipe to TTS

        Backpressure policy: if producer is faster than consumer, we drop the oldest
        item to keep latency low (tweak as you like).
        """
        queue: asyncio.Queue[Any] = asyncio.Queue(maxsize=max_buffer)
        DONE = object()

        def on_event(event: BaseEvent):
            if event.type == "text_delta":
                try:
                    queue.put_nowait(event.content)
                except asyncio.QueueFull:
                    with suppress(Exception):
                        queue.get_nowait()
                    queue.put_nowait(event.content)

            self.runtime_callback(event)

        async def run_chat():
            try:
                await self.interact(text, file_ids, on_event)
            except Exception as e:
                # propagate runtime errors
                await queue.put(e)
            finally:
                await queue.put(DONE)

        # Run your chat in parallel while we consume the queue.
        task = asyncio.create_task(run_chat())

        try:
            while True:
                item = await queue.get()
                if item is DONE:
                    break
                if isinstance(item, BaseException):
                    raise item
                yield item  # item is a str chunk
        finally:
            # If the consumer stops early (barge-in, stop button), cancel the chat.
            if not task.done():
                task.cancel()
                with suppress(asyncio.CancelledError):
                    await task

    async def send_voices(self):
        voices = [no_voice_model, heygen_avatar_voice_model] + open_ai_voice_models
        await self.send_event(VoiceListEvent(voices=voices))

    async def set_agent_voice(self, voice_id: str) -> None:
        if voice_id == "none":
           voice = no_voice_model
        else:
            voice = next((v for v in self._voices if v.voice_id == voice_id), None)

        if not voice:
            await self.send_system_message(f"Voice '{voice_id}' not found", severity="error")
            return

        await self.set_agent_voice(voice)


        self.voice_io_manager.change_voice(voice)
        await self.send_event(AgentVoiceChangedEvent(voice=voice))