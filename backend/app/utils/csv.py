from __future__ import annotations

import csv
from datetime import datetime
from io import StringIO
from typing import Iterable

from app.models.result import RowStatus
from app.models.result import ResultItem


def normalize_name(name: str) -> str:
    return " ".join(part.capitalize() for part in name.strip().split())


def normalize_email(email: str) -> str:
    return email.strip().lower()


def calculate_tax(amount: float) -> float:
    return round(amount * 0.08, 2)


def parse_csv(content: str) -> Iterable[dict[str, str]]:
    reader = csv.DictReader(StringIO(content))
    for row in reader:
        yield {k.strip(): v.strip() for k, v in row.items() if v is not None}


def build_result_item(job_id: str, row_id: str, row: dict[str, str], status: RowStatus, error: str | None = None) -> ResultItem:
    processed_at = datetime.utcnow()
    amount = float(row.get("amount", "0") or "0")
    return ResultItem(
        job_id=job_id,
        row_id=row_id,
        name=normalize_name(row.get("name", "")),
        email=normalize_email(row.get("email", "")),
        amount=amount,
        tax=calculate_tax(amount),
        status=status,
        error=error,
        processed_at=processed_at,
    )
