from .builders import MediaConvertJobBuilder
from .config import AppConfig
from .outputs import FrameCaptureOutput, Mp4Output, OutputStrategy
from .processors import JobResult, MediaProcessor, MediaConvertProcessor
from .utils import list_s3_prefix_uris, s3_prefix_has_objects, video_url_to_output_id


def create_default_outputs() -> list[OutputStrategy]:
    return [
        Mp4Output(bitrate=500_000, rate_control="CBR"),
        FrameCaptureOutput(max_captures=1, quality=90),
    ]


class MediaExtractionPipeline:
    def __init__(
        self,
        config: AppConfig,
        output_strategies: list[OutputStrategy] | None = None,
        processor: MediaProcessor | None = None,
    ) -> None:
        self._config = config
        self._output_strategies = output_strategies or create_default_outputs()
        self._processor = processor or MediaConvertProcessor(
            region=config.mediaconvert.region,
            endpoint_url=config.mediaconvert.endpoint_url,
        )

    def run(self) -> JobResult:
        base = self._config.output_s3.rstrip("/")
        url_id = video_url_to_output_id(self._config.input.video_url)
        output_destination = f"{base}/{url_id}/"

        region = self._config.mediaconvert.region
        output_files = list_s3_prefix_uris(output_destination, region=region)
        if s3_prefix_has_objects(output_destination, region=region):
            return JobResult(
                job_id="",
                status="SKIPPED",
                raw_response=None,
                skipped=True,
                output_s3_prefix=output_destination,
                output_files=output_files,
            )

        builder = MediaConvertJobBuilder(
            input_config=self._config.input,
            output_strategies=self._output_strategies,
            output_destination=output_destination,
        )
        settings = builder.build_settings()

        role_arn = self._config.mediaconvert.role_arn
        if not role_arn:
            raise ValueError("ROLE_ARN is required for MediaConvert jobs")

        result = self._processor.submit_job(settings=settings, role_arn=role_arn)
        return JobResult(
            job_id=result.job_id,
            status=result.status,
            raw_response=result.raw_response,
            skipped=result.skipped,
            output_s3_prefix=output_destination,
            output_files=output_files,
        )
