from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any

import boto3

from app.core.config import get_settings


class S3Client:
    def __init__(self) -> None:
        settings = get_settings()
        self._client = boto3.client("s3", region_name=settings.aws_region)
        self._bucket = settings.s3_bucket
        self._ttl = settings.upload_url_ttl

    def create_presigned_upload_url(self, key: str) -> dict[str, Any]:
        expires_in = self._ttl
        url = self._client.generate_presigned_url(
            ClientMethod="put_object",
            Params={"Bucket": self._bucket, "Key": key, "ContentType": "text/csv"},
            ExpiresIn=expires_in,
        )
        return {"url": url, "expires_in": expires_in, "bucket": self._bucket, "key": key}
