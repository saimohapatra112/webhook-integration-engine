from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.models.event_type import EventType


class EventTypeRepository:
    """Data access operations for event types."""

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(
        self,
        *,
        name: str,
        description: str | None = None,
    ) -> EventType:
        """Create an event type without committing the transaction."""

        event_type = EventType(
            name=name,
            description=description,
        )

        self.session.add(event_type)

        await self.session.flush()
        await self.session.refresh(event_type)

        return event_type

    async def get_by_id(
        self,
        event_type_id: UUID,
    ) -> EventType | None:
        """Retrieve an event type by its primary key."""

        return await self.session.get(
            EventType,
            event_type_id,
        )

    async def get_by_name(
        self,
        name: str,
    ) -> EventType | None:
        """Retrieve an event type by its unique name."""

        statement = select(EventType).where(
            EventType.name == name
        )

        result = await self.session.execute(statement)

        return result.scalar_one_or_none()

    async def list_all(
        self,
        *,
        limit: int = 20,
        offset: int = 0,
    ) -> list[EventType]:
        """Retrieve a paginated list of event types."""

        statement = (
            select(EventType)
            .order_by(
                EventType.created_at.desc(),
                EventType.id.desc(),
            )
            .limit(limit)
            .offset(offset)
        )

        result = await self.session.execute(statement)

        return list(result.scalars().all())

    async def count(self) -> int:
        """Return the total number of registered event types."""

        statement = (
            select(func.count())
            .select_from(EventType)
        )

        result = await self.session.execute(statement)

        return result.scalar_one()