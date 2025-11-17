from typing import Optional, Literal

from pydantic import Field, model_validator

from agent_c.models import BaseModel


class WorkspaceDefinition(BaseModel):
    name: Optional[str] = Field(None, description="The name of the workspace to add.")
    path_or_bucket: str = Field(..., description="The path (for local), bucket name (for s3), or blob container (azure)  of the workspace to add.")
    description: Optional[str] = Field(None, description="The description of the workspace to add.")
    type: Literal["local", "azure", "s3"] = Field("local", description="The type of the workspace to add.")
    read_only: bool = Field(False, description="Whether the workspace should be added as read-only.")
    prefix: Optional[str] = Field('', description="The prefix to prepend to all Azure / S3 paths.")

    @model_validator(mode="after")
    def validate_name(self) -> "WorkspaceDefinition":
        if self.name is None:
            if self.type != "local":
                self.name = self.path_or_bucket
            else:
                self.name = self.path_or_bucket.replace("\\", "/").rstrip("/").split("/")[-1]

        self.name = self.name.lower()

        if self.description is None:
            self.description = f"{self.type} workspace mapped to {self.path_or_bucket}"

        return self

    def __format__(self, format_spec):
        if format_spec == "md":
            return self._to_md()

        return f"{self.name}: {self.description}"

    def _to_md(self) -> str:
        md = f"`{self.name}` ({self.type})\n"
        if self.description:
            md += f"{self.description}\n"
        md += f"Mapped to: {self.path_or_bucket}\n"
        return md