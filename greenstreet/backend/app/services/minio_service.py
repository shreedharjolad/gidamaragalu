import os
from datetime import timedelta
from urllib.parse import urlsplit, urlunsplit

from minio import Minio


MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "minio:9000")
MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY", "admin")
MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY", "password123")
MINIO_SECURE = os.getenv("MINIO_SECURE", "false").lower() == "true"
MINIO_BUCKET_NAME = os.getenv("MINIO_BUCKET_NAME", "tree-photos")
BUCKET_NAME = MINIO_BUCKET_NAME
MINIO_REGION = os.getenv("MINIO_REGION", "us-east-1")

MINIO_PRESIGNED_ENDPOINT = os.getenv("MINIO_PRESIGNED_ENDPOINT")

if not MINIO_PRESIGNED_ENDPOINT:
    raise RuntimeError("MINIO_PRESIGNED_ENDPOINT is not set")


client = Minio(
    MINIO_ENDPOINT,
    access_key=MINIO_ACCESS_KEY,
    secret_key=MINIO_SECRET_KEY,
    secure=MINIO_SECURE,
    region=MINIO_REGION
)


def get_presigned_url(
    object_name: str,
    expires_minutes: int = 2
) -> str:

    internal_url = client.presigned_get_object(
        bucket_name=MINIO_BUCKET_NAME,
        object_name=object_name,
        expires=timedelta(minutes=expires_minutes)
    )

    parsed_internal = urlsplit(internal_url)
    parsed_public = urlsplit(MINIO_PRESIGNED_ENDPOINT)

    return urlunsplit((
        parsed_public.scheme,
        parsed_public.netloc,
        parsed_internal.path,
        parsed_internal.query,
        parsed_internal.fragment
    ))