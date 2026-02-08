import os
from dataclasses import dataclass
from typing import Optional

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class MediaConvertConfig:
    region: str
    endpoint_url: Optional[str] = None
    role_arn: Optional[str] = None

    @classmethod
    def from_env(cls) -> "MediaConvertConfig":
        return cls(
            region=os.getenv("REGION", "us-east-1"),
            endpoint_url=os.getenv("MEDIACONVERT_ENDPOINT"),
            role_arn=os.getenv("ROLE_ARN"),
        )


@dataclass(frozen=True)
class JobInputConfig:
    video_url: str
    start_timecode: str = "00:00:00:00"
    end_timecode: Optional[str] = None
    timecode_source: str = "ZEROBASED"

    @classmethod
    def from_env(cls, video_url_override: Optional[str] = None) -> "JobInputConfig":
        video_url = video_url_override if video_url_override else os.getenv("VIDEO_URL", "")
        return cls(
            video_url=video_url,
            start_timecode=os.getenv("START_TIMECODE", "00:00:00:00"),
            end_timecode=os.getenv("END_TIMECODE"),
            timecode_source=os.getenv("TIMECODE_SOURCE", "ZEROBASED"),
        )


def _video_url_from_event(event: dict) -> Optional[str]:
    """Extract video URL from API Gateway query string parameters."""
    params = event.get("queryStringParameters") or event.get("queryParameters") or {}
    return params.get("video_url") or params.get("url")


@dataclass(frozen=True)
class AppConfig:
    mediaconvert: MediaConvertConfig
    input: JobInputConfig
    output_s3: str

    @classmethod
    def from_env(cls) -> "AppConfig":
        output_s3 = os.getenv("OUTPUT_S3", "")
        return cls(
            mediaconvert=MediaConvertConfig.from_env(),
            input=JobInputConfig.from_env(),
            output_s3=output_s3,
        )

    @classmethod
    def from_event(cls, event: dict) -> "AppConfig":
        output_s3 = os.getenv("OUTPUT_S3", "")
        video_url_override = _video_url_from_event(event)
        return cls(
            mediaconvert=MediaConvertConfig.from_env(),
            input=JobInputConfig.from_env(video_url_override=video_url_override),
            output_s3=output_s3,
        )
