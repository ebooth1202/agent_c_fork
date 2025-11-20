from typing import Optional, List

from pydantic import Field

from agent_c.models import BaseModel


class DependencySpec(BaseModel):
    """
    A single dependency the tool needs.

    package: pip distribution name, e.g. 'httpx'
    import_name: module you import to check availability, e.g. 'httpx' (optional)
    spec: version specifier, e.g. '>=0.25,<1.0'
    extras: e.g. ['http2'] -> installs 'httpx[http2]'
    index_url: optional custom index (e.g. internal pypi)
    """
    package: str
    import_name: Optional[str] = None
    spec: Optional[str] = None
    extras: List[str] = Field(default_factory=list)
    index_url: Optional[str] = None   # per-dep override (rarely needed)

    def requirement_str(self) -> str:
        extras = f"[{','.join(self.extras)}]" if self.extras else ""
        spec = self.spec or ""
        return f"{self.package}{extras}{spec}"