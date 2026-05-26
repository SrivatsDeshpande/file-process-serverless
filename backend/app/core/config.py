from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Optional

from pydantic import BaseSettings, Field, HttpUrl


class Settings(BaseSettings):
    environment: str = Field("dev", env="ENVIRONMENT")
    aws_region: str = Field("us-east-1", env="AWS_REGION")
    s3_bucket: str = Field(..., env="S3_BUCKET")
    jobs_table: str = Field(..., env="JOBS_TABLE")
    results_table: str = Field(..., env="RESULTS_TABLE")
    upload_url_ttl: int = Field(900, env="UPLOAD_URL_TTL_SECONDS")
    sqs_queue_url: str = Field(..., env="SQS_QUEUE_URL")
    processor_lambda_name: str = Field(..., env="PROCESSOR_LAMBDA_NAME")

    class Config:
        env_file = Path(__file__).resolve().parents[2] / ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    return Settings()
