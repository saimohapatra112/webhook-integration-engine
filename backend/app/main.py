
import logging
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.api.exception_handlers import (
    register_exception_handlers,
)
from backend.app.api.v1.router import api_router
from backend.app.core.config import get_settings
from backend.app.db.session import engine, get_db


settings = get_settings()

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        yield
    finally:
        await engine.dispose()


app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
    lifespan=lifespan,
)


# Register global exception handlers
register_exception_handlers(app)


# Register versioned API routes
app.include_router(api_router)


@app.get("/")
async def root():
    return {
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
    }


@app.get("/health", tags=["Health"])
async def health_check():
    return {
        "status": "healthy",
    }


@app.get("/health/ready", tags=["Health"])
async def readiness_check(
    db: Annotated[AsyncSession, Depends(get_db)],
):
    try:
        await db.execute(text("SELECT 1"))

    except (SQLAlchemyError, OSError, TimeoutError) as exc:
        logger.warning(
            "Database readiness check failed: %s",
            type(exc).__name__,
        )

        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database unavailable",
        ) from exc

    return {
        "status": "ready",
        "database": "connected",
    }
