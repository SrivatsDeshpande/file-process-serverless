from __future__ import annotations

from typing import Any

from pydantic import BaseModel, EmailStr, Field


class CreateJobResponse(BaseModel):
    job_id: str
    upload_url: str
    expires_in: int


class JobSummaryResponse(BaseModel):
    job_id: str
    status: str
    created_at: str
    completed_at: str | None
    total_rows: int
    processed_rows: int
    failed_rows: int


class RowPayload(BaseModel):
    name: str = Field(..., min_length=1)
    email: EmailStr
    amount: float


class JobResultsResponse(BaseModel):
    job_id: str
    rows: list[dict[str, Any]]


class HealthResponse(BaseModel):
    status: str
    timestamp: str
