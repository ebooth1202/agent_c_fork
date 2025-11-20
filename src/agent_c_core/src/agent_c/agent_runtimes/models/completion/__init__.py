from typing import Annotated, Union
from pydantic import Field

from .common import CommonCompletionParams
from .claude import (
    ClaudeNonReasoningParams,
    ClaudeReasoningParams,
)
from .gpt import (
    GPTNonReasoningCompletionParams,
    GPTReasoningCompletionParams,
)

CompletionParams = Annotated[
    Union[
        ClaudeNonReasoningParams,
        ClaudeReasoningParams,
        GPTNonReasoningCompletionParams,
        GPTReasoningCompletionParams,
    ],
    Field(discriminator='type')
]