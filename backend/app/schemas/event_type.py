from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


EVENT_NAME_PATTERN = (
    r"^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+$"
)


class EventTypeCreate(BaseModel):
    """Request schema for registering an event type."""

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )

    name: str = Field(
        ...,
        min_length=3,
        max_length=100,
        pattern=EVENT_NAME_PATTERN,
        description="Unique dot-separated event type name.",
        examples=["order.created"],
    )

    description: str | None = Field(
        default=None,
        max_length=1000,
        description="Human-readable description of the event type.",
        examples=["Triggered when a new order is placed."],
    )


class EventTypeResponse(BaseModel):
    """Response schema for a registered event type."""

    model_config = ConfigDict(
        from_attributes=True,
    )

    id: UUID
    name: str
    description: str | None
    is_active: bool
    created_at: datetime
    updated_at: datetime


class EventTypeListResponse(BaseModel):
    """Paginated response for registered event types."""

    items: list[EventTypeResponse]
    total: int = Field(ge=0)
    limit: int = Field(ge=1, le=100)
    offset: int = Field(ge=0)