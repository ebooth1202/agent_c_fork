from typing import Union

from .base import BaseInput
from .file_input import FileInput
from .text_input import TextInput
from .image_input import ImageInput
from .audio_input import AudioInput
from .video_input import VideoInput
from .multimodal_input import MultimodalInput, AnyInputType
from .interaction_inputs import InteractionInputs



__all__ = [
    "BaseInput",
    "FileInput",
    "TextInput",
    "ImageInput",
    "AudioInput",
    "VideoInput",
    "MultimodalInput",
    "InteractionInputs",
    "AnyInputType"
    ]