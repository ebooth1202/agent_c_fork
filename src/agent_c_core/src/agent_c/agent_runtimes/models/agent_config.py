from fnmatch import fnmatch
from typing import Optional, List, Any, Union, Literal, Dict, TYPE_CHECKING, Mapping
from pydantic import Field, computed_field, field_serializer, field_validator, ConfigDict

from agent_c.interfaces.agent_configuration import AbstractAgentConfiguration
from agent_c.interfaces.render_variable_provider import RenderVariableProvider
from agent_c.models.base import BaseModel, PersistedModel
from agent_c.agent_runtimes.models.completion import CompletionParams
from agent_c.prompt_rendering.jinjalike_template import JinjaLikeTemplate

if TYPE_CHECKING:
    from agent_c.tools.tool import CallableTool


class AgentCatalogEntry(BaseModel):
    """A catalog entry for an agent configuration"""
    name: str = Field(..., description="Name of the agent configuration")
    key: str = Field(..., description="Key for the agent configuration, used for identification")
    agent_description: Optional[str] = Field(None, description="A description of the agent's purpose and capabilities")
    category: List[str] = Field(default_factory=list, alias="categories", description="A list of categories this agent belongs to from most to least general")
    toolsets: List[str] = Field(default_factory=list, alias="tools", description="List of enabled toolset names the agent can use")

class AgentConfigurationBase(PersistedModel):
    model_config = ConfigDict(ignored_types=(type,))
    version: int = Field(..., description="Configuration version")
    name: str = Field(..., description="Name of the agent")
    agent_description: Optional[str] = Field(None, description="A description of the agent's purpose and capabilities")
    tools: List[str] = Field(default_factory=list, description="List of enabled toolset names the agent can use")
    blocked_tool_patterns: List[str] = Field(default_factory=list, description="A list of patterns for blocking individual tools like `run_*`")
    allowed_tool_patterns: List[str] = Field(default_factory=list, description="A list of patterns for allowing individual tools like `run_pnpm` (overrides blocks)")

    @computed_field
    def short_name(self) -> str:
        """Generate a short name by lowercasing and replacing spaces with underscores"""
        return self.name.split(",", 1)[0]

    def filter_allowed_tools(self, tools: List['CallableTool']) -> List['CallableTool']:
        """
        Filter tools based on name patterns.

        A tool is removed if:
        - Its name matches any blocked pattern AND
        - Its name does not match any allowed pattern

        Args:
            tools (List[CallableTool]): List of tool definitions to filter

        Returns:
            Filtered list of tools
        """

        def matches_any_pattern(name: str, patterns: List[str]) -> bool:
            """Check if name matches any of the given patterns."""
            return any(fnmatch(name, pattern) for pattern in patterns)

        filtered_tools = []

        for tool in tools:
            # Check if tool matches any blocked pattern
            is_blocked = matches_any_pattern(tool.name, self.blocked_tool_patterns)

            if is_blocked:
                # If blocked, check if it's also allowed (allowed overrides blocked)
                is_allowed = matches_any_pattern(tool.name, self.allowed_tool_patterns)
                if is_allowed:
                    filtered_tools.append(tool)
                # If blocked and not allowed, skip this tool
            else:
                # If not blocked, keep the tool
                filtered_tools.append(tool)

        return filtered_tools

class AgentConfigurationV1(AgentConfigurationBase):
    """Version 1 of the Agent Configuration"""
    version: Literal[1] = Field(1, description="Configuration version")
    model_id: str = Field(..., description="ID of the LLM model being used by the agent")
    agent_params: Optional[CompletionParams] = Field(None, description="Parameters for the interaction with the agent")
    prompt_metadata: Optional[dict[str, Any]] = Field(None, description="Metadata for the prompt, such as versioning or author information")
    persona: str = Field(..., description="Persona prompt of the persona defining the agent's behavior")
    uid: Optional[str] = Field(None, description="Unique identifier for the configuration")


class AgentConfigurationV2(AgentConfigurationBase, RenderVariableProvider):
    """Version 2 of the Agent Configuration - example with new fields"""

    @property
    def description(self) -> str:
        return self.agent_description or ""

    version: Literal[2] = Field(2, description="Configuration version")
    key: str = Field(..., description="Key for the agent configuration, used for identification")
    model_id: str = Field(..., description="ID of the model being used by the agent, looked up from the model configs on the server side")
    agent_params: Optional[CompletionParams] = Field(None, description="Parameters for the interaction with the agent")
    prompt_metadata: Dict[str, Any] = Field(default_factory=dict, description="Metadata for prompt generation, allows for `$variable` in the person, that are replaced with content from this table. Also used by some tools")
    persona: JinjaLikeTemplate = Field(..., description="The core instructions for the agent.")
    template: JinjaLikeTemplate = Field("{{blocks/agent_master}}", description="The prompt template defining how to structure the prompt for the agent.")
    uid: Optional[str] = Field(None, description="Unique identifier for the configuration in slug form")
    category: List[str] = Field(default_factory=list, description="A list of categories this agent belongs to from most to least general" )
    #tool_names: List[str] = Field(default_factory=list,  description="List of enabled tool names the agent can use")

    @field_serializer('template', 'persona')
    def serialize_template(self, template: JinjaLikeTemplate) -> Optional[str]:
        if template is None:
            return None

        return template.template

    @field_validator('template', 'persona', mode='before')
    @classmethod
    def parse_template(cls, value):
        if isinstance(value, str):
            return JinjaLikeTemplate(value)

        return value

    @property
    def agent_instructions(self) -> JinjaLikeTemplate:
        return self.persona

    @agent_instructions.setter
    def agent_instructions(self, value: Union[JinjaLikeTemplate]) -> None:
        if isinstance(value, str):
            self.persona = JinjaLikeTemplate(value)
        else:
            self.persona = value

    @property
    def metadata(self) -> Dict[str, Any]:
        return self.prompt_metadata

    def as_catalog_entry(self) -> AgentCatalogEntry:
        """Convert this configuration to a catalog entry"""
        return AgentCatalogEntry(
            name=self.name,
            key=self.key,
            agent_description=self.agent_description,
            category=self.category,
            toolsets=self.tools
        )

    def __init__(self, **data) -> None:
        # Ensure the key is set if not provided
        if 'key' not in data:
            data['key'] = data['name']

        super().__init__(**data)


    def populate_render_variables(self, _, data: Mapping[str, Any]):
        data["agent_long_name"] = self.name
        data["agent_name"] = self.short_name
        data["agent_key"] = self.key



# Union type for all versions
current_agent_configuration_version: int = 2
AgentConfiguration = Union[AgentConfigurationV1, AgentConfigurationV2]

# Current version alias for convenience
CurrentAgentConfiguration = AgentConfigurationV2