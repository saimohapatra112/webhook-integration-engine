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
    DUPLICATE_EVENT_TYPE_RESPONSE,
    EVENT_TYPE_NOT_FOUND_RESPONSE,
    INTERNAL_SERVER_ERROR_RESPONSE,
)
from backend.app.db.session import get_db
from backend.app.schemas.event_type import (
    EventTypeCreate,
    EventTypeListResponse,
    EventTypeResponse,
)
from backend.app.services.event_type import EventTypeService


router = APIRouter(
    prefix="/event-types",
    tags=["Event Types"],
    responses={
        500: INTERNAL_SERVER_ERROR_RESPONSE,
    },
)


def get_event_type_service(
    db: Annotated[AsyncSession, Depends(get_db)],
) -> EventTypeService:
    """Provide an event type service for the current request."""

    return EventTypeService(db)


EventTypeServiceDep = Annotated[
    EventTypeService,
    Depends(get_event_type_service),
]


@router.post(
    "",
    response_model=EventTypeResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register an event type",
    responses={
        409: DUPLICATE_EVENT_TYPE_RESPONSE,
    },
)
async def create_event_type(
    payload: EventTypeCreate,
    service: EventTypeServiceDep,
) -> EventTypeResponse:
    """Register a new event type in the webhook engine."""

    event_type = await service.create_event_type(payload)

    return EventTypeResponse.model_validate(event_type)


@router.get(
    "",
    response_model=EventTypeListResponse,
    status_code=status.HTTP_200_OK,
    summary="List registered event types",
)
async def list_event_types(
    service: EventTypeServiceDep,
    limit: PageLimit = DEFAULT_PAGE_SIZE,
    offset: PageOffset = 0,
) -> EventTypeListResponse:
    """Retrieve registered event types with pagination."""

    items, total = await service.list_event_types(
        limit=limit,
        offset=offset,
    )

    return EventTypeListResponse(
        items=[
            EventTypeResponse.model_validate(item)
            for item in items
        ],
        total=total,
        limit=limit,
        offset=offset,
    )


@router.get(
    "/{event_type_id}",
    response_model=EventTypeResponse,
    status_code=status.HTTP_200_OK,
    summary="Retrieve an event type",
    responses={
        404: EVENT_TYPE_NOT_FOUND_RESPONSE,
    },
)
async def get_event_type(
    event_type_id: UUID,
    service: EventTypeServiceDep,
) -> EventTypeResponse:
    """Retrieve a registered event type by its UUID."""

    event_type = await service.get_event_type(event_type_id)

    return EventTypeResponse.model_validate(event_type)