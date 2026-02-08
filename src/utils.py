import hashlib
from urllib.parse import urlparse

import boto3


def video_url_to_output_id(video_url: str, length: int = 16) -> str:
    normalized = (video_url or "").strip()
    digest = hashlib.sha256(normalized.encode("utf-8")).hexdigest()
    return digest[: min(length, len(digest))]


def s3_prefix_has_objects(s3_uri: str, region: str = "us-east-1") -> bool:
    parsed = urlparse(s3_uri)

    if parsed.scheme != "s3" or not parsed.netloc:
        raise ValueError(f"Invalid S3 URI: {s3_uri}")

    bucket = parsed.netloc
    prefix = (parsed.path or "").lstrip("/")

    if prefix and not prefix.endswith("/"):
        prefix += "/"

    client = boto3.client("s3", region_name=region)
    response = client.list_objects_v2(Bucket=bucket, Prefix=prefix, MaxKeys=1)
    return bool(response.get("KeyCount", 0) > 0)


def list_s3_prefix_uris(s3_uri: str, region: str = "us-east-1") -> list[str]:
    parsed = urlparse(s3_uri)

    if parsed.scheme != "s3" or not parsed.netloc:
        raise ValueError(f"Invalid S3 URI: {s3_uri}")

    bucket = parsed.netloc
    prefix = (parsed.path or "").lstrip("/")

    if prefix and not prefix.endswith("/"):
        prefix += "/"

    client = boto3.client("s3", region_name=region)
    uris: list[str] = []
    paginator = client.get_paginator("list_objects_v2")

    for page in paginator.paginate(Bucket=bucket, Prefix=prefix):
        for obj in page.get("Contents") or []:
            key = obj.get("Key")
            if key:
                uris.append(f"s3://{bucket}/{key}")
    return uris
