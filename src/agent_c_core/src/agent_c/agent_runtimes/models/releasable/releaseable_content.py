from datetime import datetime
from typing import Optional, Any, MutableMapping

from agent_c.models.base import BaseModel

from pydantic import Field, field_serializer, field_validator, model_validator
from agent_c.util import MnemonicSlugs, to_snake_case


class ReleasableContent(BaseModel):
    """
    A model representing content that can be released or restored by an agent.
    This content will be rendered in the system prompt in markdown format.
    The primary use case is for tool call results, so they can be removed from
    the context window if not in use
    """
    content: str = Field(...)
    content_id: str = Field(None)
    tokens_in_content: int = Field(0)
    created_at: datetime = Field(default_factory=lambda: datetime.now())
    updated_at: datetime = Field(default_factory=lambda: datetime.now())
    released_at: Optional[datetime] = Field(None)
    content_class: str = Field(None)
    interaction_id: Optional[str] = Field(None)
    content_name: Optional[str] = Field(None)
    code_block_language: Optional[str] = Field("")
    dirty: bool = Field(True, exclude=True)
    rendered_content_cache: Optional[str] = Field(None, exclude=True)

    @property
    def rendered_content(self) -> str:
        if self.rendered_content_cache is None or self.dirty:
            if self.released:
                self.rendered_content_cache = self.to_md_released()

            self.rendered_content_cache = self.to_md_live()
            self.dirty = False

        return self.rendered_content_cache

    def _header(self):
        if not self.content_name:
            return f"### `{self.content_id}` {self.content_class.title()}:"

        return f"### `{self.content_id}` {self.content_class.title()} - {self.content_name}:"

    def to_md_released(self) -> str:
        header = self._header()

        return f"{header} (RELEASED)\n- **Use `restore({self.content_id})` to restore this content*\n\n---\n"

    def to_md_live(self) -> str:
        header = self._header()

        footer = f"*Use `release({self.content_id})` to release this content"
        if self.tokens_in_content > 0:
            footer += f" and save {self.tokens_in_content} tokens"

        return f"{header}\n```{self.code_block_language}\n{self.content}\n```\n{footer}.*\n\n---\n"

    def to_md(self) -> str:
        return self.rendered_content

    def __format__(self, format_spec):
        if format_spec == 'md':
            return self.rendered_content

        return super().__format__(format_spec)

    @model_validator(mode='before')
    @classmethod
    def set_content_id_and_content_class(cls, data: MutableMapping[str, Any]):
        if 'content_id' not in data:
            data['content_id'] = MnemonicSlugs.generate_slug(3)

        if 'content_class' not in data:
            data['content_class'] = to_snake_case(cls.__name__, remove_prefixes="releasable")

        return data

    @property
    def released(self) -> bool:
        return self.released_at is not None

    @field_serializer('created_at', 'updated_at', 'released_at')
    def serialize_datetime(self, dt: datetime) -> Optional[str]:
        if dt is None:
            return None

        return dt.isoformat()

    @field_validator('created_at', 'updated_at', 'released_at', mode='before')
    @classmethod
    def parse_datetime(cls, value):
        if isinstance(value, str):
            return datetime.fromisoformat(value)

        return value

    def touch(self) -> None:
        """
        Updates the updated_at timestamp to the current time.
        """
        self.updated_at = datetime.now()

    def release(self):
        if self.released:
            return

        self.dirty = True
        self.released_at = datetime.now()
        self.trigger("released")

    def restore(self):
        if not self.released:
            return
        self.dirty = True
        self.released_at = None
        self.trigger("restored")