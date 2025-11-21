from typing import Dict, List, Optional, Literal


class TogglesMixin:
    def get_toggle_state(self, name: str, default: Optional[Literal['open', 'closed']] = 'closed') -> str:
        return self.chat_session.get_toggle_state(name, default)

    def get_machine_state(self, name: str) -> str:
        return self.chat_session.get_machine_state(name)

    def set_toggle_open(self, name: str, open_for: int = 0) -> None:
        return self.chat_session.set_toggle_open(name, open_for)

    def set_toggle_closed(self, name: str) -> None:
        return self.chat_session.set_toggle_closed(name)

    def toggle_switch(self, name: str) -> str:
        return self.chat_session.toggle_switch(name)

    def list_toggles(self) -> List[str]:
        return self.chat_session.list_toggles()

    def get_all_toggle_states(self) -> Dict[str, str]:
        return self.chat_session.get_all_toggle_states()
