from __future__ import annotations

import logging

from app.core.config import get_settings


def record_metric(name: str, value: int, dimensions: dict[str, str] | None = None) -> None:
    logging.getLogger("metrics").info(
        "metric",
        extra={
            "context": {"metric_name": name, "value": value, "dimensions": dimensions or {}},
        },
    )


def get_correlation_id(headers: dict[str, str]) -> str | None:
    return headers.get("x-correlation-id")
