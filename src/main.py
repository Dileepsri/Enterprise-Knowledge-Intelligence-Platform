from fastapi import FastAPI

from src.api.router import api_router
from src.config.settings import settings
from src.core.logger import logger
from src.core.tracing import tracer

logger.info("Application initialized successfully.")

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Enterprise Multi-Agent Knowledge Platform",
)

app.include_router(
    api_router,
    prefix="/api/v1",
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to AI Knowledge Operations Platform",
        "docs": "/docs",
        "health": "/health",
    }