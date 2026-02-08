from typing import Any

from ..config import JobInputConfig
from ..outputs import OutputStrategy


class MediaConvertJobBuilder:
    def __init__(
        self,
        input_config: JobInputConfig,
        output_strategies: list[OutputStrategy],
        output_destination: str,
    ) -> None:
        self._input_config = input_config
        self._output_strategies = output_strategies
        self._output_destination = output_destination

    def build_inputs(self) -> list[dict[str, Any]]:
        input_clipping: dict[str, Any] = {
            "StartTimecode": self._input_config.start_timecode,
        }
        if self._input_config.end_timecode:
            input_clipping["EndTimecode"] = self._input_config.end_timecode

        return [
            {
                "FileInput": self._input_config.video_url,
                "TimecodeSource": self._input_config.timecode_source,
                "InputClippings": [input_clipping],
            }
        ]

    def build_output_groups(self) -> list[dict[str, Any]]:
        return [
            strategy.build_output_group(self._output_destination)
            for strategy in self._output_strategies
        ]

    def build_settings(self) -> dict[str, Any]:
        return {
            "Inputs": self.build_inputs(),
            "OutputGroups": self.build_output_groups(),
        }
