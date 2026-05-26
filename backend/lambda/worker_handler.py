from __future__ import annotations

import json
import logging
import uuid
from datetime import datetime
from typing import Any

import boto3
from botocore.exceptions import ClientError

from app.core.config import get_settings
from app.models.result import RowStatus
from app.models.result import ResultItem
from app.repositories.job_repository import JobRepository
from app.repositories.result_repository import ResultRepository
from app.utils.csv import build_result_item, parse_csv
from app.utils.validation import validate_row

logger = logging.getLogger(__name__)
settings = get_settings()


def lambda_handler(event: dict[str, Any], context: Any) -> dict[str, Any]:
    s3 = boto3.client("s3", region_name=settings.aws_region)
    job_repo = JobRepository()
    result_repo = ResultRepository()

    job_counts: dict[str, dict[str, int]] = {}

    for record in event.get("Records", []):
        body = record.get("body")
        payload = json.loads(body or "{}")
        job_id = payload["job_id"]
        bucket = payload["bucket"]
        key = payload["key"]

        try:
            response = s3.get_object(Bucket=bucket, Key=key)
            raw = response["Body"].read().decode("utf-8")
            rows = list(parse_csv(raw))
            job_repo.increment_counters(job_id=job_id, total=len(rows))
            job_counts[job_id] = {"processed": 0, "failed": 0}

            for row in rows:
                errors = validate_row(row.get("name"), row.get("email"), row.get("amount"))
                row_id = str(uuid.uuid4())
                if errors:
                    error_message = "; ".join(errors)
                    item = build_result_item(job_id, row_id, row, RowStatus.failed, error=error_message)
                    result_repo.put_result(item)
                    job_counts[job_id]["failed"] += 1
                else:
                    item = build_result_item(job_id, row_id, row, RowStatus.success)
                    result_repo.put_result(item)
                    job_counts[job_id]["processed"] += 1

        except ClientError as exc:
            logger.error("worker_s3_download_failed", extra={"context": {"job_id": job_id, "error": str(exc)}})
            raise
        except Exception as exc:
            logger.error("worker_processing_failed", extra={"context": {"job_id": job_id, "error": str(exc)}})
            continue

    for job_id, counts in job_counts.items():
        job_repo.increment_counters(job_id=job_id, processed=counts["processed"], failed=counts["failed"])
        job_repo.update_job(job_id, {"status": "COMPLETED", "completed_at": datetime.utcnow().isoformat()})

    return {"status": "processed", "processed": processed_count, "failed": failed_count}
