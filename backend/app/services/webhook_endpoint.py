
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.core.exceptions import (
    WebhookEndpointNotFoundError,
)
from backend.app.models.webhook_endpoint import WebhookEndpoint
from backend.app.repositories.webhook_endpoint import (
    WebhookEndpointRepository,
)
from backend.app.schemas.webhook_endpoint import (
    WebhookEndpointCreate,
)


class WebhookEndpointService:
    """Business operations for webhook endpoint registration."""

    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.repository = WebhookEndpointRepository(session)

    async def create_webhook_endpoint(
        self,
        payload: WebhookEndpointCreate,
    ) -> WebhookEndpoint:
        """Register and commit a new webhook endpoint."""

        async with self.session.begin():
            endpoint = await self.repository.create(
                name=payload.name,
                url=str(payload.url),
            )

        return endpoint

    async def get_webhook_endpoint(
        self,
        endpoint_id: UUID,
    ) -> WebhookEndpoint:
        """Retrieve an endpoint or raise a not-found error."""

        endpoint = await self.repository.get_by_id(
            endpoint_id
        )

        if endpoint is None:
            raise WebhookEndpointNotFoundError(endpoint_id)

        return endpoint

    async def list_webhook_endpoints(
        self,
        *,
        limit: int = 20,
        offset: int = 0,
    ) -> tuple[list[WebhookEndpoint], int]:
        """Retrieve paginated endpoints and total count."""

        endpoints = await self.repository.list_all(
            limit=limit,
            offset=offset,
        )

        total = await self.repository.count()

        return endpoints, total
