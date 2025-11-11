from agent_c.interfaces.input.base import BaseInput

class TextInput(BaseInput):
    """Model representing text input with content.

    Attributes:
        content (str): The actual content of the text input
    """
    content: str
