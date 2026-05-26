from __future__ import annotations

from fastapi import FastAPI
from mangum import Mangum

from app.api.routes import router
from app.core.logging import configure_logging

configure_logging()
app = FastAPI(title="File Processing Platform", version="1.0.0")
app.include_router(router)
handler = Mangum(app)
