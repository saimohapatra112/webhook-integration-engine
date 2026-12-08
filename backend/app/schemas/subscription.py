
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class SubscriptionCreate(BaseModel):
    """Request schema for creating a webhook subscription."""

    model_config = ConfigDict(
        extra="forbid",
    )

    event_type_id: UUID = Field(
        ...,
        description="ID of the registered event type.",
    )

    endpoint_id: UUID = Field(
        ...,
        description="ID of the registered webhook endpoint.",
    )


class SubscriptionResponse(BaseModel):
    """Response schema for a webhook subscription."""

    model_config = ConfigDict(
        from_attributes=True,
    )

    id: UUID
    event_type_id: UUID
    endpoint_id: UUID
    is_active: bool
    created_at: datetime
    updated_at: datetime


class SubscriptionListResponse(BaseModel):
    """Paginated response for webhook subscriptions."""

    items: list[SubscriptionResponse]
    total: int = Field(ge=0)
    limit: int = Field(ge=1, le=100)
    offset: int = Field(ge=0)
