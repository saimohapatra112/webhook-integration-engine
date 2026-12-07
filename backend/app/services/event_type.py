from uuid import UUID

from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.core.exceptions import (
    DuplicateEventTypeError,
    EventTypeNotFoundError,
)
from backend.app.models.event_type import EventType
from backend.app.repositories.event_type import EventTypeRepository
from backend.app.schemas.event_type import EventTypeCreate


class EventTypeService:
    """Business operations for event type registration."""

    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.repository = EventTypeRepository(session)

    async def create_event_type(
        self,
        payload: EventTypeCreate,
    ) -> EventType:
        """Register and commit a new event type."""

        try:
            async with self.session.begin():
                event_type = await self.repository.create(
                    name=payload.name,
                    description=payload.description,
                )

        except IntegrityError as exc:
            if self._is_duplicate_name_error(exc):
                raise DuplicateEventTypeError(
                    payload.name
                ) from exc

            raise

        return event_type

    async def get_event_type(
        self,
        event_type_id: UUID,
    ) -> EventType:
        """Retrieve an event type or raise a not-found error."""

        event_type = await self.repository.get_by_id(
            event_type_id
        )

        if event_type is None:
            raise EventTypeNotFoundError(event_type_id)

        return event_type

    async def list_event_types(
        self,
        *,
        limit: int = 20,
        offset: int = 0,
    ) -> tuple[list[EventType], int]:
        """Retrieve paginated event types and total count."""

        event_types = await self.repository.list_all(
            limit=limit,
            offset=offset,
        )

        total = await self.repository.count()

        return event_types, total

    @staticmethod
    def _is_duplicate_name_error(
        exc: IntegrityError,
    ) -> bool:
        """Identify PostgreSQL event name uniqueness violations."""

        original = exc.orig

        sqlstate = (
            getattr(original, "sqlstate", None)
            or getattr(original, "pgcode", None)
        )

        if sqlstate != "23505":
            return False

        constraint_name = getattr(
            original,
            "constraint_name",
            None,
        )

        if constraint_name is None:
            cause = getattr(original, "__cause__", None)

            constraint_name = getattr(
                cause,
                "constraint_name",
                None,
            )

        return constraint_name == "uq_event_types_name"