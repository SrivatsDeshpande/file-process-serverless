from __future__ import annotations

import json
import logging
from typing import Any

import boto3
from botocore.exceptions import ClientError

from app.core.config import get_settings
from app.services.job_service import ProcessorService

logger = logging.getLogger(__name__)

settings = get_settings()


def lambda_handler(event: dict[str, Any], context: Any) -> dict[str, str]:
    records = event.get("Records", [])
    processor = ProcessorService()
    s3 = boto3.client("s3", region_name=settings.aws_region)

    for record in records:
        bucket = record["s3"]["bucket"]["name"]
        key = record["s3"]["object"]["key"]
        job_id = key.split("/")[-1].replace(".csv", "")

        try:
            processor.dispatch_processing(job_id=job_id, bucket=bucket, key=key)
        except ClientError as exc:
            logger.error("s3_processor_error", extra={"context": {"job_id": job_id, "error": str(exc)}})
            raise

    return {"status": "accepted"}
