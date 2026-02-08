from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any


@dataclass
class JobResult:
    job_id: str
    status: str
    raw_response: dict[str, Any] | None = None
    skipped: bool = False
    output_s3_prefix: str | None = None
    output_files: list[str] | None = None


class MediaProcessor(ABC):
    @abstractmethod
    def submit_job(self, settings: dict[str, Any], role_arn: str) -> JobResult:
        ...