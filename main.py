import os

import boto3
from dotenv import load_dotenv

load_dotenv()

REGION = os.getenv("REGION")
MEDIACONVERT_ENDPOINT = os.getenv("MEDIACONVERT_ENDPOINT")
ROLE_ARN = os.getenv("ROLE_ARN")
VIDEO_URL = os.getenv("VIDEO_URL")
OUTPUT_S3 = os.getenv("OUTPUT_S3")
START_TIMECODE = os.getenv("START_TIMECODE")
END_TIMECODE = os.getenv("END_TIMECODE")

client = boto3.client(
    "mediaconvert",
    region_name=REGION,
    endpoint_url=MEDIACONVERT_ENDPOINT
)

job = client.create_job(
    Role=ROLE_ARN,
    Settings={
        "Inputs": [
            {
                "FileInput": VIDEO_URL,
                "TimecodeSource": "ZEROBASED",
                "InputClippings": [
                    {
                        "StartTimecode": START_TIMECODE,
                        "EndTimecode": END_TIMECODE
                    }
                ]
            }
        ],
        "OutputGroups": [
            {
                "Name": "File Group",
                "OutputGroupSettings": {
                    "Type": "FILE_GROUP_SETTINGS",
                    "FileGroupSettings": {
                        "Destination": OUTPUT_S3
                    }
                },
                "Outputs": [
                    {
                        "ContainerSettings": {
                            "Container": "MP4"
                        },
                        "VideoDescription": {
                            "CodecSettings": {
                                "Codec": "H_264",
                                "H264Settings": {
                                    "Bitrate": 500000,
                                    "RateControlMode": "CBR"
                                }
                            }
                        }
                    }
                ]
            },

            # 2) FRAME CAPTURE (JPEG)
            {
                "Name": "Frame Capture",
                "OutputGroupSettings": {
                    "Type": "FILE_GROUP_SETTINGS",
                    "FileGroupSettings": {
                        "Destination": OUTPUT_S3
                    }
                },
                "Outputs": [
                    {
                        "ContainerSettings": {
                            "Container": "RAW"
                        },
                        "VideoDescription": {
                            "CodecSettings": {
                                "Codec": "FRAME_CAPTURE",
                                "FrameCaptureSettings": {
                                    "MaxCaptures": 1,
                                    "Quality": 90
                                }
                            }
                        }
                    }
                ]
            }
        ]
    }
)

print("Job ID:", job["Job"]["Id"])
