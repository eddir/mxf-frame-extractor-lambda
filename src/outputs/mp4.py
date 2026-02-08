from typing import Any

from .base import OutputStrategy


class Mp4Output(OutputStrategy):
    def __init__(self, bitrate: int = 5_000_000, rate_control: str = "CBR") -> None:
        self.bitrate = bitrate
        self.rate_control = rate_control

    @property
    def name(self) -> str:
        return "File Group"

    def build_output_group(self, destination: str) -> dict[str, Any]:
        return {
            "Name": self.name,
            "OutputGroupSettings": {
                "Type": "FILE_GROUP_SETTINGS",
                "FileGroupSettings": {"Destination": destination},
            },
            "Outputs": [
                {
                    "ContainerSettings": {"Container": "MP4"},
                    "VideoDescription": {
                        "CodecSettings": {
                            "Codec": "H_264",
                            "H264Settings": {
                                "Bitrate": self.bitrate,
                                "RateControlMode": self.rate_control,
                            },
                        }
                    },
                }
            ],
        }
