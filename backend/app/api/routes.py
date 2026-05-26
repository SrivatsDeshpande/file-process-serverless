from __future__ import annotations

import logging
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import JSONResponse

from app.core.config import get_settings
from app.models.schemas import CreateJobResponse, HealthResponse, JobResultsResponse, JobSummaryResponse
from app.services.job_service import JobService

router = APIRouter()
logger = logging.getLogger(__name__)
settings = get_settings()


def get_job_service() -> JobService:
    return JobService()


@router.post("/jobs", response_model=CreateJobResponse)
async def create_job(service: JobService = Depends(get_job_service)) -> dict[str, str | int]:
    return service.create_job()


@router.get("/jobs/{job_id}", response_model=JobSummaryResponse)
async def get_job(job_id: str, service: JobService = Depends(get_job_service)) -> dict[str, str | int | None]:
    try:
        return service.get_job_summary(job_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.get("/jobs/{job_id}/results", response_model=JobResultsResponse)
async def get_results(job_id: str, service: JobService = Depends(get_job_service)) -> dict[str, object]:
    return service.get_job_results(job_id)


@router.get("/health", response_model=HealthResponse)
async def health() -> dict[str, str]:
    return {"status": "ok", "timestamp": __import__("datetime").datetime.utcnow().isoformat()}


@router.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
    logger.error("http_exception", extra={"context": {"path": request.url.path, "detail": exc.detail}})
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})
