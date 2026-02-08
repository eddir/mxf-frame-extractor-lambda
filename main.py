import boto3

# s3_url = "https://web-download.s3.amazonaws.com/Sample%20Footage/nanoFlash/720p24_I_422_180Mbps_25s.mxf"
s3_url = "http://download.opencontent.netflix.com.s3.amazonaws.com/SolLevante/imf/SolLevante_IMF_DolbyVision_PQP3D65_UHD_24fps/VIDEO_e4da5fcd-5ffc-4713-bcdd-95ea579d790b.mxf"
output_path = "frame_100.jpg"

REGION = "eu-central-1"
MEDIACONVERT_ENDPOINT = "https://mediaconvert.eu-central-1.amazonaws.com"

ROLE_ARN = "arn:aws:iam::379621104655:role/mxf-frame-extractor"

VIDEO_URL = "http://download.opencontent.netflix.com.s3.amazonaws.com/SolLevante/imf/SolLevante_IMF_DolbyVision_PQP3D65_UHD_24fps/VIDEO_e4da5fcd-5ffc-4713-bcdd-95ea579d790b.mxf"
OUTPUT_S3 = "s3://aws.rostkov.me/previews/"

FPS = 25
FRAME_NUMBER = 100

START_TIMECODE = "00:00:03:24"
END_TIMECODE   = "00:00:04:00"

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
