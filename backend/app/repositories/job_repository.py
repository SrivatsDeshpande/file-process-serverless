from __future__ import annotations

from datetime import datetime
from typing import Any

import boto3
from boto3.dynamodb.conditions import Key

from app.core.config import get_settings
from app.models.job import JobItem, JobStatus


class JobRepository:
    def __init__(self) -> None:
        self._settings = get_settings()
        self._client = boto3.resource("dynamodb", region_name=self._settings.aws_region)
        self._table = self._client.Table(self._settings.jobs_table)

    def create_job(self, job_id: str) -> JobItem:
        now = datetime.utcnow()
        item = {
            "job_id": job_id,
            "status": JobStatus.pending.value,
            "created_at": now.isoformat(),
            "completed_at": None,
            "total_rows": 0,
            "processed_rows": 0,
            "failed_rows": 0,
        }
        self._table.put_item(Item=item)
        return JobItem(**item)

    def get_job(self, job_id: str) -> JobItem | None:
        response = self._table.get_item(Key={"job_id": job_id})
        item = response.get("Item")
        return JobItem(**item) if item else None

    def update_job(self, job_id: str, updates: dict[str, Any]) -> None:
        expression = "SET " + ", ".join(f"{k}=:{k}" for k in updates)
        values = {f":{k}": v for k, v in updates.items()}
        self._table.update_item(Key={"job_id": job_id}, UpdateExpression=expression, ExpressionAttributeValues=values)

    def increment_counters(self, job_id: str, processed: int = 0, failed: int = 0, total: int | None = None) -> None:
        update_expressions = []
        expression_values: dict[str, Any] = {}

        if total is not None:
            update_expressions.append("total_rows = :total")
            expression_values[":total"] = total

        if processed:
            update_expressions.append("processed_rows = processed_rows + :processed")
            expression_values[":processed"] = processed

        if failed:
            update_expressions.append("failed_rows = failed_rows + :failed")
            expression_values[":failed"] = failed

        if not update_expressions:
            return

        update_expression = "SET " + ", ".join(update_expressions)
        self._table.update_item(
            Key={"job_id": job_id},
            UpdateExpression=update_expression,
            ExpressionAttributeValues=expression_values,
        )
