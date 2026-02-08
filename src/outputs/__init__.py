from .base import OutputStrategy
from .frame_capture import FrameCaptureOutput
from .mp4 import Mp4Output

__all__ = [
    "OutputStrategy",
    "Mp4Output",
    "FrameCaptureOutput",
]
