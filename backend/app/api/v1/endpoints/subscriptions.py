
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
    SUBSCRIPTION_CONFLICT_RESPONSE,
    SUBSCRIPTION_NOT_FOUND_RESPONSE,
    SUBSCRIPTION_RESOURCE_NOT_FOUND_RESPONSE,
)
from backend.app.db.session import get_db
from backend.app.schemas.subscription import (
    SubscriptionCreate,
    SubscriptionListResponse,
    SubscriptionResponse,
)
from backend.app.services.subscription import SubscriptionService


router = APIRouter(
    prefix="/subscriptions",
    tags=["Subscriptions"],
    responses={
        500: INTERNAL_SERVER_ERROR_RESPONSE,
    },
)


def get_subscription_service(
    db: Annotated[AsyncSession, Depends(get_db)],
) -> SubscriptionService:
    """Provide a subscription service for the current request."""

    return SubscriptionService(db)


SubscriptionServiceDep = Annotated[
    SubscriptionService,
    Depends(get_subscription_service),
]


@router.post(
    "",
    response_model=SubscriptionResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a webhook subscription",
    responses={
        404: SUBSCRIPTION_RESOURCE_NOT_FOUND_RESPONSE,
        409: SUBSCRIPTION_CONFLICT_RESPONSE,
    },
)
async def create_subscription(
    payload: SubscriptionCreate,
    service: SubscriptionServiceDep,
) -> SubscriptionResponse:
    """Subscribe a webhook endpoint to a registered event type."""

    subscription = await service.create_subscription(payload)

    return SubscriptionResponse.model_validate(subscription)


@router.get(
    "",
    response_model=SubscriptionListResponse,
    status_code=status.HTTP_200_OK,
    summary="List webhook subscriptions",
)
async def list_subscriptions(
    service: SubscriptionServiceDep,
    limit: PageLimit = DEFAULT_PAGE_SIZE,
    offset: PageOffset = 0,
) -> SubscriptionListResponse:
    """Retrieve webhook subscriptions with pagination."""

    items, total = await service.list_subscriptions(
        limit=limit,
        offset=offset,
    )

    return SubscriptionListResponse(
        items=[
            SubscriptionResponse.model_validate(item)
            for item in items
        ],
        total=total,
        limit=limit,
        offset=offset,
    )


@router.get(
    "/{subscription_id}",
    response_model=SubscriptionResponse,
    status_code=status.HTTP_200_OK,
    summary="Retrieve a webhook subscription",
    responses={
        404: SUBSCRIPTION_NOT_FOUND_RESPONSE,
    },
)
async def get_subscription(
    subscription_id: UUID,
    service: SubscriptionServiceDep,
) -> SubscriptionResponse:
    """Retrieve a webhook subscription by its UUID."""

    subscription = await service.get_subscription(subscription_id)

    return SubscriptionResponse.model_validate(subscription)
