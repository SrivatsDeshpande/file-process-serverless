from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from typing import Any

from pydantic import BaseModel, Field


class RowStatus(StrEnum):
    success = "SUCCESS"
    failed = "FAILED"


class ResultItem(BaseModel):
    job_id: str
    row_id: str
    name: str
    email: str
    amount: float
    tax: float
    status: RowStatus
    error: str | None = None
    processed_at: datetime


class ResultResponse(BaseModel):
    row_id: str
    name: str
    email: str
    amount: float
    tax: float
    status: RowStatus
    error: str | None = None
    processed_at: datetime
