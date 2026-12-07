from pydantic import BaseModel, Field


class ErrorDetail(BaseModel):
    """Details of an application error."""

    code: str = Field(
        description="Machine-readable application error code.",
    )

    message: str = Field(
        description="Human-readable error message.",
    )


class ErrorResponse(BaseModel):
    """Standard application error response."""

    error: ErrorDetail