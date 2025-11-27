from typing import List, Any

from pydantic import Field

from agent_c.agent_runtimes.models.releasable.releaseable_content import ReleasableContent
from agent_c.models import BaseModel


class ReleasableManager(BaseModel):
    content: List[ReleasableContent] = Field(default_factory=list)
    _last_rendered_prompt: str = ""
    _pending_additions: List[ReleasableContent] = []
    _total_tokens: int = 0

    def model_post_init(self, __context: Any) -> None:
        if self.content is None:
            self.content = []
        self._total_tokens: int = sum(c.tokens_in_content for c in self.unreleased_content)
        self._last_rendered_prompt: str = ""
        self._pending_additions: List[ReleasableContent] = []

    @property
    def unreleased_content(self) -> List[ReleasableContent]:
        return [c for c in self.content if not c.released]

    def add_content(self, content: ReleasableContent):
        self._pending_additions.append(content)
        self._total_tokens += content.tokens_in_content

    def release_content(self, content_id: str):
        for c in self.content:
            if c.content_id == content_id and not c.released:
                c.release()
                self._total_tokens -= c.tokens_in_content
                break

    def restore_content(self, content_id: str):
        for c in self.content:
            if c.content_id == content_id and c.released:
                c.restore()
                self._total_tokens += c.tokens_in_content
                break

    @property
    def dirty(self) -> bool:
        return any(c.dirty for c in self.content)

    @property
    def has_pending_additions(self) -> bool:
        return len(self._pending_additions) > 0

    @property
    def total_tokens(self) -> int:
        if self._total_tokens == 0:
            self._total_tokens = sum(c.tokens_in_content for c in self.content)
        return self._total_tokens

    @property
    def render(self):
        if self.dirty:
            self.content.extend(self._pending_additions)
            self._last_rendered_prompt = "\n".join([c.rendered_content for c in self.content])
            self._pending_additions = []
        elif len(self._pending_additions) > 0:
            self.content.extend(self._pending_additions)
            self._last_rendered_prompt += "\n".join([c.rendered_content for c in self._pending_additions])
            self._pending_additions = []

        return self._last_rendered_prompt
