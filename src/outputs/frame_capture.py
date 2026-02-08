from typing import Any

from .base import OutputStrategy


class FrameCaptureOutput(OutputStrategy):
    def __init__(self, max_captures: int = 1, quality: int = 90) -> None:
        self.max_captures = max_captures
        self.quality = quality

    @property
    def name(self) -> str:
        return "Frame Capture"

    def build_output_group(self, destination: str) -> dict[str, Any]:
        return {
            "Name": self.name,
            "OutputGroupSettings": {
                "Type": "FILE_GROUP_SETTINGS",
                "FileGroupSettings": {"Destination": destination},
            },
            "Outputs": [
                {
                    "ContainerSettings": {"Container": "RAW"},
                    "VideoDescription": {
                        "CodecSettings": {
                            "Codec": "FRAME_CAPTURE",
                            "FrameCaptureSettings": {
                                "MaxCaptures": self.max_captures,
                                "Quality": self.quality,
                            },
                        }
                    },
                }
            ],
        }
