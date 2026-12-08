
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.api.pagination import (
    DEFAULT_PAGE_SIZE,
    PageLimit,
    PageOffset,
)
from backend.app.api.responses import (
    INTERNAL_SERVER_ERROR_RESPONSE,
    WEBHOOK_ENDPOINT_NOT_FOUND_RESPONSE,
)
from backend.app.db.session import get_db
from backend.app.schemas.webhook_endpoint import (
    WebhookEndpointCreate,
    WebhookEndpointListResponse,
    WebhookEndpointResponse,
)
from backend.app.services.webhook_endpoint import (
    WebhookEndpointService,
)


router = APIRouter(
    prefix="/webhook-endpoints",
    tags=["Webhook Endpoints"],
    responses={
        500: INTERNAL_SERVER_ERROR_RESPONSE,
    },
)


def get_webhook_endpoint_service(
    db: Annotated[AsyncSession, Depends(get_db)],
) -> WebhookEndpointService:
    """Provide a webhook endpoint service for the current request."""

    return WebhookEndpointService(db)


WebhookEndpointServiceDep = Annotated[
    WebhookEndpointService,
    Depends(get_webhook_endpoint_service),
]


@router.post(
    "",
    response_model=WebhookEndpointResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a webhook endpoint",
)
async def create_webhook_endpoint(
    payload: WebhookEndpointCreate,
    service: WebhookEndpointServiceDep,
) -> WebhookEndpointResponse:
    """Register a destination for webhook deliveries."""

    endpoint = await service.create_webhook_endpoint(payload)

    return WebhookEndpointResponse.model_validate(endpoint)


@router.get(
    "",
    response_model=WebhookEndpointListResponse,
    status_code=status.HTTP_200_OK,
    summary="List registered webhook endpoints",
)
async def list_webhook_endpoints(
    service: WebhookEndpointServiceDep,
    limit: PageLimit = DEFAULT_PAGE_SIZE,
    offset: PageOffset = 0,
) -> WebhookEndpointListResponse:
    """Retrieve registered webhook endpoints with pagination."""

    items, total = await service.list_webhook_endpoints(
        limit=limit,
        offset=offset,
    )

    return WebhookEndpointListResponse(
        items=[
            WebhookEndpointResponse.model_validate(item)
            for item in items
        ],
        total=total,
        limit=limit,
        offset=offset,
    )


@router.get(
    "/{endpoint_id}",
    response_model=WebhookEndpointResponse,
    status_code=status.HTTP_200_OK,
    summary="Retrieve a webhook endpoint",
    responses={
        404: WEBHOOK_ENDPOINT_NOT_FOUND_RESPONSE,
    },
)
async def get_webhook_endpoint(
    endpoint_id: UUID,
    service: WebhookEndpointServiceDep,
) -> WebhookEndpointResponse:
    """Retrieve a registered webhook endpoint by its UUID."""

    endpoint = await service.get_webhook_endpoint(endpoint_id)

    return WebhookEndpointResponse.model_validate(endpoint)
