from fnmatch import fnmatch
from typing import Optional, List, Any, Union, Literal, Dict, TYPE_CHECKING, Mapping
from pydantic import Field, computed_field, field_serializer, field_validator, ConfigDict, model_validator
from sympy.combinatorics.rewritingsystem_fsm import StateMachine

from agent_c.interfaces.render_variable_provider import RenderVariableProvider
from agent_c.models.base import BaseModel, PersistedModel
from agent_c.agent_runtimes.models.completion import CompletionParams
from agent_c.prompt_rendering.jinjalike_template import JinjaLikeTemplate
from agent_c.state_machines.models.base import StateMachineTemplate
from agent_c.util.has_proxy import HasProxy

if TYPE_CHECKING:
    from agent_c.tools.tool_definition import CallableTool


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

    def tool_name_filter(self, tool_name: str) -> bool:
        """Check if a tool name is allowed based on the block/allow patterns."""
        is_blocked = any(fnmatch(tool_name, pattern) for pattern in self.blocked_tool_patterns)
        if is_blocked:
            is_allowed = any(fnmatch(tool_name, pattern) for pattern in self.allowed_tool_patterns)
            return is_allowed
        return True

class AgentConfigurationV1(AgentConfigurationBase):
    """Version 1 of the Agent Configuration"""
    version: Literal[1] = Field(1, description="Configuration version")
    model_id: str = Field(..., description="ID of the LLM model being used by the agent")
    agent_params: Optional[CompletionParams] = Field(None, description="Parameters for the interaction with the agent")
    prompt_metadata: Optional[dict[str, Any]] = Field(None, description="Metadata for the prompt, such as versioning or author information")
    persona: str = Field(..., description="Persona prompt of the persona defining the agent's behavior")
    uid: Optional[str] = Field(None, description="Unique identifier for the configuration")


class AgentConfigurationV2(AgentConfigurationBase, RenderVariableProvider):
    """Version 2 of the Agent Configuration - example with new fields

        Events emitted:
            - state_machine_added(item, index): Emitted when a state machine is added.
            - state_machine_removed(item, index): Emitted when a state machine is removed.
            - state_machine_set(old, new, index): Emitted when a state machine is set
            - state_machine_extended(item, start_index, end_index): Emitted when state machines are extended.
    """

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
    tool_names: List[str] = Field(default_factory=list,  description="List of enabled tool names the agent can use")
    state_machine_templates: Dict[str, Union[StateMachineTemplate, str]] = Field(default_factory=dict, description="state machine templates by name")

    _has_proxy_tool_names: Optional[HasProxy] = None
    _has_proxy_tool_source_names: Optional[HasProxy] = None
    _has_proxy_category: Optional[HasProxy] = None

    @property
    def has_tool(self) -> HasProxy:
        if self._has_proxy_tool_names is None:
            self._has_proxy_tool_names = HasProxy(self.tool_names, yes='has_tool_{name}', no='no_tool_{name}')

        return self._has_proxy_tool_names

    @property
    def has_tool_source(self) -> HasProxy:
        if self._has_proxy_tool_source_names is None:
            self._has_proxy_tool_source_names = HasProxy(self.tools, yes='has_tool_source_{name}', no='no_tool_source_{name}')

        return self._has_proxy_tool_source_names

    @property
    def in_category(self) -> HasProxy:
        if self._has_proxy_category is None:
            self._has_proxy_category = HasProxy(self.category, yes='in_cat_{name}', no='not_in_cat_{name}')

        return self._has_proxy_category


    @property
    def tool_source_names(self) -> List[str]:
        return self.tools

    @tool_source_names.setter
    def tool_source_names(self, value: List[str]) -> None:
        self.tools = value

    @field_serializer('template', 'persona')
    def serialize_template(self, template: JinjaLikeTemplate) -> Optional[str]:
        if template is None:
            return None

        if hasattr(template, 'template'):
            return template.template

        return str(template)

    @field_validator('template', 'persona', mode='before')
    @classmethod
    def parse_template(cls, value):
        if isinstance(value, str):
            return JinjaLikeTemplate(value)

        return value

    @model_validator(mode='before')
    @classmethod
    def ensure_key(cls, data: Mapping[str, Any]) -> Mapping[str, Any]:
        if 'key' not in data and 'name' in data:
            data = dict(data)
            data['key'] = data['name']
        return data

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

    def populate_render_variables(self, _, data: Mapping[str, Any]):
        data["agent_long_name"] = self.name
        data["agent_name"] = self.short_name
        data["agent_key"] = self.key

    def on_state_machine_added(self, item, index: int) -> None:
        """
        Callback when a state machine is added to the agent.
        This can be used to ensure that the context bag has sections for the new state machine.
        """
        self.trigger('state_machine_added', item, index)

    def on_state_machine_removed(self, item, index: int) -> None:
        """
        Callback when a state machine is removed from the agent.
        This can be used to ensure that the context bag has sections for the removed state machine.
        """
        self.trigger('state_machine_removed', item, index)

    def on_state_machine_set(self, old, new, index: int) -> None:
        """
        Callback when a state machine is set in the agent.
        This can be used to ensure that the context bag has sections for the new state machine.
        """
        self.trigger('state_machine_set', old, new, index)

    def on_state_machine_extended(self, _the_list,  start_index: int, end_index: int) -> None:
        """
        Callback when state machines are extended in the agent.
        This can be used to ensure that the context bag has sections for the new state machines.
        """
        for index in range(start_index, end_index + 1):
            state_machine_name = self.state_machines[index]
            self.trigger('state_machine_extended', state_machine_name, index)


# Union type for all versions
current_agent_configuration_version: int = 2
AgentConfiguration = Union[AgentConfigurationV1, AgentConfigurationV2]

# Current version alias for convenience
CurrentAgentConfiguration = AgentConfigurationV2