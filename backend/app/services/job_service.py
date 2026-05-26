from __future__ import annotations

import json
import logging
import uuid
from typing import Any

import boto3

from app.core.config import get_settings
from app.models.job import JobItem, JobStatus
from app.models.result import ResultItem
from app.repositories.job_repository import JobRepository
from app.repositories.result_repository import ResultRepository
from app.utils.s3 import S3Client


logger = logging.getLogger(__name__)


class JobService:
    def __init__(self) -> None:
        self._settings = get_settings()
        self._job_repo = JobRepository()
        self._result_repo = ResultRepository()
        self._s3 = S3Client()
        self._sqs = boto3.client("sqs", region_name=self._settings.aws_region)

    def create_job(self) -> dict[str, Any]:
        job_id = str(uuid.uuid4())
        self._job_repo.create_job(job_id)
        presigned = self._s3.create_presigned_upload_url(f"jobs/{job_id}.csv")
        logger.info("created_job", extra={"context": {"job_id": job_id}})
        return {
            "job_id": job_id,
            "upload_url": presigned["url"],
            "expires_in": presigned["expires_in"],
        }

    def get_job_summary(self, job_id: str) -> dict[str, Any]:
        job = self._job_repo.get_job(job_id)
        if not job:
            raise KeyError(f"job {job_id} not found")
        return {
            "job_id": job.job_id,
            "status": job.status.value,
            "created_at": job.created_at.isoformat(),
            "completed_at": job.completed_at.isoformat() if job.completed_at else None,
            "total_rows": job.total_rows,
            "processed_rows": job.processed_rows,
            "failed_rows": job.failed_rows,
        }

    def get_job_results(self, job_id: str) -> dict[str, Any]:
        results = self._result_repo.query_results(job_id)
        return {
            "job_id": job_id,
            "rows": [result.model_dump() for result in results],
        }


class ProcessorService:
    def __init__(self) -> None:
        self._settings = get_settings()
        self._sqs = boto3.client("sqs", region_name=self._settings.aws_region)
        self._job_repo = JobRepository()

    def dispatch_processing(self, job_id: str, bucket: str, key: str) -> None:
        self._job_repo.update_job(job_id, {"status": JobStatus.processing.value})
        payload = {"job_id": job_id, "bucket": bucket, "key": key}
        self._sqs.send_message(QueueUrl=self._settings.sqs_queue_url, MessageBody=json.dumps(payload))
        logger.info("dispatch_processing", extra={"context": payload})
