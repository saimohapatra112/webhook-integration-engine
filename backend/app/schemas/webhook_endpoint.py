
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, HttpUrl


class WebhookEndpointCreate(BaseModel):
    """Request schema for registering a webhook endpoint."""

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )

    name: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Human-readable webhook endpoint name.",
        examples=["Order Notification Service"],
    )

    url: HttpUrl = Field(
        ...,
        description="Destination URL for webhook deliveries.",
        examples=["https://example.com/webhooks/orders"],
    )


class WebhookEndpointResponse(BaseModel):
    """Response schema for a registered webhook endpoint."""

    model_config = ConfigDict(
        from_attributes=True,
    )

    id: UUID
    name: str
    url: str
    is_active: bool
    created_at: datetime
    updated_at: datetime


class WebhookEndpointListResponse(BaseModel):
    """Paginated response for registered webhook endpoints."""

    items: list[WebhookEndpointResponse]
    total: int = Field(ge=0)
    limit: int = Field(ge=1, le=100)
    offset: int = Field(ge=0)
