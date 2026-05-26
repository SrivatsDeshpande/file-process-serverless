from __future__ import annotations

from typing import Any

import boto3
from boto3.dynamodb.conditions import Key

from app.core.config import get_settings
from app.models.result import ResultItem


class ResultRepository:
    def __init__(self) -> None:
        self._settings = get_settings()
        self._client = boto3.resource("dynamodb", region_name=self._settings.aws_region)
        self._table = self._client.Table(self._settings.results_table)

    def put_result(self, result: ResultItem) -> None:
        self._table.put_item(Item=result.model_dump())

    def query_results(self, job_id: str) -> list[ResultItem]:
        response = self._table.query(KeyConditionExpression=Key("job_id").eq(job_id))
        return [ResultItem(**item) for item in response.get("Items", [])]

    def count_results(self, job_id: str) -> dict[str, int]:
        response = self._table.query(KeyConditionExpression=Key("job_id").eq(job_id))
        counts = {"success": 0, "failed": 0}
        for item in response.get("Items", []):
            status = item.get("status")
            if status == "SUCCESS":
                counts["success"] += 1
            elif status == "FAILED":
                counts["failed"] += 1
        return counts
