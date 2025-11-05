from typing import Any

from agent_c.prompting.prompt_section import PromptSection, property_bag_item


class AgentInstructionSection(PromptSection):
    def __init__(self, **data: Any) -> None:
        super().__init__(template="{{agent_instructions}}", name="Instructions, RULES and context", render_section_header=True, **data)

    @property_bag_item
    async def agent_instructions(self, context) -> str:
        return context['chat_session'].agent_config.persona
