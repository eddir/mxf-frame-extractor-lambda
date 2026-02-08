"""
Entry point for the MXF Frame Extractor.

Usage:
    python main.py                    # Uses VIDEO_URL from environment
    # Lambda via API Gateway HTTP:    # video_url overridden from GET param
    #   ?video_url=s3://bucket/video.mxf   or   ?url=s3://bucket/video.mxf

Environment variables (see .env.example):
    REGION, MEDIACONVERT_ENDPOINT, ROLE_ARN
    VIDEO_URL, OUTPUT_S3
    START_TIMECODE, END_TIMECODE
"""

import json
from typing import Any

from src.config import AppConfig
from src.pipeline import MediaExtractionPipeline


def _run_pipeline(config: AppConfig) -> dict[str, Any]:
    pipeline = MediaExtractionPipeline(config=config)
    result = pipeline.run()
    return {
        "job_id": result.job_id or None,
        "status": result.status,
        "skipped": result.skipped,
        "output_s3": result.output_s3_prefix,
        "output_files": result.output_files or [],
    }


def main() -> None:
    config = AppConfig.from_env()
    output = _run_pipeline(config)
    print(json.dumps(output, indent=2))


def lambda_handler(event: dict[str, Any], context: Any) -> dict[str, Any]:
    config = AppConfig.from_event(event)
    output = _run_pipeline(config)
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(output, indent=2),
    }


if __name__ == "__main__":
    main()
