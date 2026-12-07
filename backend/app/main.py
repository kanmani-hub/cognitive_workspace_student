"""FastAPI application entry point."""

from fastapi import FastAPI

from app.api.router import api_router
from app.core.config import settings


app = FastAPI(
    title=settings.app_name,
    description=settings.api_description,
    version=settings.api_version,
)
app.include_router(api_router, prefix=settings.api_prefix)


@app.get("/", tags=["health"], summary="API welcome")
def root() -> dict[str, str]:
    """Return the API welcome message and useful links."""
    return {
        "message": settings.app_name,
        "health": "/health",
        "docs": "/docs",
    }


@app.get("/health", tags=["health"], summary="Check API status")
def health_check() -> dict[str, str]:
    """Return a small response that confirms the API is running."""
    return {"status": "ok", "service": settings.app_name}
