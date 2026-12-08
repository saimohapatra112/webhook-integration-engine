
from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.models.webhook_endpoint import WebhookEndpoint


class WebhookEndpointRepository:
    """Data access operations for webhook endpoints."""

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(
        self,
        *,
        name: str,
        url: str,
    ) -> WebhookEndpoint:
        """Create a webhook endpoint without committing."""

        endpoint = WebhookEndpoint(
            name=name,
            url=url,
        )

        self.session.add(endpoint)

        await self.session.flush()
        await self.session.refresh(endpoint)

        return endpoint

    async def get_by_id(
        self,
        endpoint_id: UUID,
    ) -> WebhookEndpoint | None:
        """Retrieve a webhook endpoint by its primary key."""

        return await self.session.get(
            WebhookEndpoint,
            endpoint_id,
        )

    async def list_all(
        self,
        *,
        limit: int = 20,
        offset: int = 0,
    ) -> list[WebhookEndpoint]:
        """Retrieve a paginated list of webhook endpoints."""

        statement = (
            select(WebhookEndpoint)
            .order_by(
                WebhookEndpoint.created_at.desc(),
                WebhookEndpoint.id.desc(),
            )
            .limit(limit)
            .offset(offset)
        )

        result = await self.session.execute(statement)

        return list(result.scalars().all())

    async def count(self) -> int:
        """Return the total number of webhook endpoints."""

        statement = (
            select(func.count())
            .select_from(WebhookEndpoint)
        )

        result = await self.session.execute(statement)

        return result.scalar_one()
