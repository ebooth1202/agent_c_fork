from datetime import datetime
from typing import Optional

from pydantic import ConfigDict, Field, field_serializer, field_validator

from agent_c.models.async_observable import AsyncObservableModel


class BaseModel(AsyncObservableModel):
    model_config = ConfigDict(populate_by_name=True, extra="ignore", protected_namespaces=(), arbitrary_types_allowed=True,
                              ignored_types=(type,))

class PersistedModel(BaseModel):
    __saved_at: Optional[datetime] = datetime.min

    @property
    def saved_at(self) -> datetime:
        return self.__saved_at

    @saved_at.setter
    def saved_at(self, value: datetime) -> None:
        self.__saved_at = value

    def set_saved(self) -> None:
        self.__saved_at = datetime.now()


class UpdatableModel(PersistedModel):
    created_at: datetime = Field(default_factory=lambda: datetime.now())
    updated_at: datetime = Field(default_factory=lambda: datetime.now())

    @field_serializer('created_at', 'updated_at')
    def serialize_datetime(self, dt: datetime) -> Optional[str]:
        if dt is None:
            return None

        return dt.isoformat()

    @field_validator('created_at', 'updated_at', mode='before')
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

    @property
    def dirty(self) -> bool:
        return self.updated_at > self.saved_at