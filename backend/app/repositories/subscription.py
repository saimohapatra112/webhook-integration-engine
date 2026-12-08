
from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.models.subscription import Subscription


class SubscriptionRepository:
    """Data access operations for webhook subscriptions."""

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(
        self,
        *,
        event_type_id: UUID,
        endpoint_id: UUID,
    ) -> Subscription:
        """Create a subscription without committing."""

        subscription = Subscription(
            event_type_id=event_type_id,
            endpoint_id=endpoint_id,
        )

        self.session.add(subscription)

        await self.session.flush()
        await self.session.refresh(subscription)

        return subscription

    async def get_by_id(
        self,
        subscription_id: UUID,
    ) -> Subscription | None:
        """Retrieve a subscription by its primary key."""

        return await self.session.get(
            Subscription,
            subscription_id,
        )

    async def get_by_event_and_endpoint(
        self,
        *,
        event_type_id: UUID,
        endpoint_id: UUID,
    ) -> Subscription | None:
        """Retrieve a subscription by event and endpoint."""

        statement = select(Subscription).where(
            Subscription.event_type_id == event_type_id,
            Subscription.endpoint_id == endpoint_id,
        )

        result = await self.session.execute(statement)

        return result.scalar_one_or_none()

    async def list_all(
        self,
        *,
        limit: int = 20,
        offset: int = 0,
    ) -> list[Subscription]:
        """Retrieve a paginated list of subscriptions."""

        statement = (
            select(Subscription)
            .order_by(
                Subscription.created_at.desc(),
                Subscription.id.desc(),
            )
            .limit(limit)
            .offset(offset)
        )

        result = await self.session.execute(statement)

        return list(result.scalars().all())

    async def count(self) -> int:
        """Return the total number of subscriptions."""

        statement = (
            select(func.count())
            .select_from(Subscription)
        )

        result = await self.session.execute(statement)

        return result.scalar_one()
