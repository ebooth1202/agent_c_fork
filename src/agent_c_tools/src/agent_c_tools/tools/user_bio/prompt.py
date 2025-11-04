from typing import Any, Dict, TYPE_CHECKING

from agent_c.prompting.prompt_section import PromptSection, property_bag_item

if TYPE_CHECKING:
    from agent_c.models.chat_history.user import ChatUser



class UserBioSection(PromptSection):
    def __init__(self, **data: Any):
        TEMPLATE = ("This section provides information about the user that you can use to customize your responses.\n"
                    "It includes information from the user database as well as any biodata you have recorded about the user.\n"
                    "\n### System provided data (User)\n- Username: ${user_username}\n- First Name: ${user_first_name}\n- Last Name: ${user_last_name}\n- Email: ${user_email}\n\n"
                    "\n### Additional Bio Data\n"
                    "```yaml\n${user_additional_bio_data}\n```\nIf asked to display the user bio data or assistant data for the user, give the user this ccode block.\n")
        data['template'] = data.get('template', TEMPLATE)
        super().__init__(required=True, name="User Information", render_section_header=True, **data)

    @property_bag_item
    async def user_additional_bio_data(self, data: Dict[str, Any]) -> str:
        user: 'ChatUser' = data.get('chat_user')
        header = "\n### Additional User Bio Data\n"
        if len(user.biodata.keys()) == 0:
            return header + "No additional bio data saved.\n"

        for k, v in user.biodata.items():
            header += f"- {k}: {v}\n"

        return header

    @property_bag_item
    async def user_username(self, data: Dict[str, Any]) -> str:
        user: 'ChatUser' = data.get('chat_user')
        return user.user_name

    @property_bag_item
    async def user_last_name(self, data: Dict[str, Any]) -> str:
        user: 'ChatUser' = data.get('chat_user')
        return user.last_name

    @property_bag_item
    async def user_first_name(self, data: Dict[str, Any]) -> str:
        user: 'ChatUser' = data.get('chat_user')
        return user.first_name

    @property_bag_item
    async def user_email(self, data: Dict[str, Any]) -> str:
        user: 'ChatUser' = data.get('chat_user')
        return user.email


