from typing import Any

import boto3

from .base import JobResult, MediaProcessor


class MediaConvertProcessor(MediaProcessor):
    def __init__(
        self,
        region: str,
        endpoint_url: str | None = None,
    ) -> None:
        self._client = boto3.client(
            "mediaconvert",
            region_name=region,
            endpoint_url=endpoint_url,
        )

    def submit_job(self, settings: dict[str, Any], role_arn: str) -> JobResult:
        response = self._client.create_job(Role=role_arn, Settings=settings)
        job = response["Job"]
        return JobResult(
            job_id=job["Id"],
            status=job.get("Status", "SUBMITTED"),
            raw_response=response,
        )
