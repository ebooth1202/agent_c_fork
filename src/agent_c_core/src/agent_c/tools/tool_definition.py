from typing import Dict, Any, Optional, Callable, List

from agent_c.interfaces.tool_def import AbstractToolDefinition
from agent_c.util.registries.tool_defs import ToolDefRegistry
from agent_c.agent_runtimes.models.dependency_spec import DependencySpec

class ToolDefinition(AbstractToolDefinition):
    def __init__(self,
                 name: Optional[str] = None,
                 func: Optional[Callable] = None,
                 schemas: Optional[Dict[str, Dict[str, Any]]] = None,
                 tool_source: Any = None,
                 block: Optional[str] = None,
                 user_description: Optional[str] = None,
                 provider: str = "agent_c",
                 description: Optional[str] = None,
                 title: Optional[str] = None,
                 icons: Optional[List['Icon']] = None,
                 meta: Optional[Dict[str, Any]] = None,
                 structured_output: Optional[bool] = None,
                 annotations: Optional['ToolAnnotations'] = None,
                 is_async: Optional[bool] = None,
                 requires_context: Optional[bool] = None,
                 dependencies: List[DependencySpec] = None,
                 requires_tool_call_id: Optional[bool] = None,
                 register: bool = True,
                 multi_user: bool = True
                 ):

        super().__init__(name=name,
                         func=func,
                         schemas=schemas,
                         tool_source=tool_source,
                         block=block,
                         user_description=user_description,
                         provider=provider,
                         description=description,
                         title=title,
                         icons=icons,
                         meta=meta,
                         structured_output=structured_output,
                         annotations=annotations,
                         is_async=is_async,
                         requires_context=requires_context,
                         dependencies=dependencies,
                         requires_tool_call_id=requires_tool_call_id,
                         multi_user=multi_user)
        if register:
            ToolDefRegistry.register(self)

    def __format__(self, format_spec):
        if format_spec == "md":
            return self._to_md()
        elif format_spec == "short":
               return f"'{self.name}'\n{self.description}"
        else:
            return super().__format__(format_spec)

    def __repr__(self):
        return f"<ToolDefinition name={self.name} provider={self.provider}>"

    def _to_md(self) -> str:
        md = f"## `{self.name}`\n"
        if self.user_description:
            md += f"{self.user_description}\n\n"

        md += f"### Parameters:\n"
        for prop_name, val in self.schemas['claude'].get('input_schema', {}).get('properties', {}).items():
            md += f"- **{prop_name}** ({val.get('type', 'unknown')}): {val.get('description', '')}\n"

        md += "\n### Flags\n"
        md += f"- requires_context: {self.requires_context}\n"
        md += f"- is_async: {self.is_async}\n"
        if self.block:
            md += f"- Instruction Block: {self.block}\n"
        md += "\n"
        return md
