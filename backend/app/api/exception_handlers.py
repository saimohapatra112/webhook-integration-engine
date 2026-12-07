
import logging

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from backend.app.core.exceptions import (
    ApplicationError,
    ConflictError,
    ResourceNotFoundError,
)
from backend.app.schemas.error import ErrorDetail, ErrorResponse


logger = logging.getLogger(__name__)


def build_error_response(
    *,
    status_code: int,
    code: str,
    message: str,
) -> JSONResponse:
    """Construct a standardized application error response."""

    response = ErrorResponse(
        error=ErrorDetail(
            code=code,
            message=message,
        )
    )

    return JSONResponse(
        status_code=status_code,
        content=response.model_dump(mode="json"),
    )


async def application_exception_handler(
    request: Request,
    exc: ApplicationError,
) -> JSONResponse:
    """Translate application exceptions into HTTP responses."""

    if isinstance(exc, ConflictError):
        status_code = status.HTTP_409_CONFLICT

    elif isinstance(exc, ResourceNotFoundError):
        status_code = status.HTTP_404_NOT_FOUND

    else:
        logger.error(
            "Unhandled application error: %s",
            exc.code,
        )

        return build_error_response(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            code="INTERNAL_SERVER_ERROR",
            message="An unexpected error occurred.",
        )

    return build_error_response(
        status_code=status_code,
        code=exc.code,
        message=exc.message,
    )


async def unexpected_exception_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    """Handle unexpected application failures."""

    logger.error(
        "Unexpected application error: %s",
        type(exc).__name__,
        exc_info=exc,
    )

    return build_error_response(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        code="INTERNAL_SERVER_ERROR",
        message="An unexpected error occurred.",
    )


def register_exception_handlers(app: FastAPI) -> None:
    """Register global application exception handlers."""

    app.add_exception_handler(
        ApplicationError,
        application_exception_handler,
    )

    app.add_exception_handler(
        Exception,
        unexpected_exception_handler,
    )
