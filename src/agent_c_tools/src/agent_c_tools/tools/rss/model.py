from typing import List

from pydantic import Field

from agent_c.models.base import BaseModel


class RSSToolFeed(BaseModel):
    """
    This class represents an RSS feed configuration for the RSS tool.

    Attributes:
        id (str): The unique identifier for the RSS feed.
        url (str): The URL of the RSS feed.
        fields_wanted (List[str]): A list of fields that are desired from the RSS feed.
        desc (str): A description of the RSS feed.
    """
    id: str = Field(..., description="The unique identifier for the RSS feed.")
    url: str = Field(..., description="The URL of the RSS feed.")
    fields_wanted: List[str] = Field(..., description="A list of fields that are desired from the RSS feed.")
    desc: str = Field(..., description="A description of the RSS feed.")

