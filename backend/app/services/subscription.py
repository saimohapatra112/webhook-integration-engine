
from uuid import UUID

from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.core.exceptions import (
    DuplicateSubscriptionError,
    EventTypeNotFoundError,
    InactiveEventTypeError,
    InactiveWebhookEndpointError,
    SubscriptionNotFoundError,
    WebhookEndpointNotFoundError,
)
from backend.app.models.subscription import Subscription
from backend.app.repositories.event_type import EventTypeRepository
from backend.app.repositories.subscription import (
    SubscriptionRepository,
)
from backend.app.repositories.webhook_endpoint import (
    WebhookEndpointRepository,
)
from backend.app.schemas.subscription import SubscriptionCreate


class SubscriptionService:
    """Business operations for webhook subscriptions."""

    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.repository = SubscriptionRepository(session)
        self.event_type_repository = EventTypeRepository(session)
        self.endpoint_repository = WebhookEndpointRepository(session)

    async def create_subscription(
        self,
        payload: SubscriptionCreate,
    ) -> Subscription:
        """Validate and register a webhook subscription."""

        try:
            async with self.session.begin():

                event_type = (
                    await self.event_type_repository.get_by_id(
                        payload.event_type_id
                    )
                )

                if event_type is None:
                    raise EventTypeNotFoundError(
                        payload.event_type_id
                    )

                if not event_type.is_active:
                    raise InactiveEventTypeError(
                        payload.event_type_id
                    )

                endpoint = (
                    await self.endpoint_repository.get_by_id(
                        payload.endpoint_id
                    )
                )

                if endpoint is None:
                    raise WebhookEndpointNotFoundError(
                        payload.endpoint_id
                    )

                if not endpoint.is_active:
                    raise InactiveWebhookEndpointError(
                        payload.endpoint_id
                    )

                existing_subscription = (
                    await self.repository.get_by_event_and_endpoint(
                        event_type_id=payload.event_type_id,
                        endpoint_id=payload.endpoint_id,
                    )
                )

                if existing_subscription is not None:
                    raise DuplicateSubscriptionError(
                        payload.event_type_id,
                        payload.endpoint_id,
                    )

                subscription = await self.repository.create(
                    event_type_id=payload.event_type_id,
                    endpoint_id=payload.endpoint_id,
                )

        except IntegrityError as exc:
            if self._is_duplicate_subscription_error(exc):
                raise DuplicateSubscriptionError(
                    payload.event_type_id,
                    payload.endpoint_id,
                ) from exc

            raise

        return subscription

    async def get_subscription(
        self,
        subscription_id: UUID,
    ) -> Subscription:
        """Retrieve a subscription or raise a not-found error."""

        subscription = await self.repository.get_by_id(
            subscription_id
        )

        if subscription is None:
            raise SubscriptionNotFoundError(subscription_id)

        return subscription

    async def list_subscriptions(
        self,
        *,
        limit: int = 20,
        offset: int = 0,
    ) -> tuple[list[Subscription], int]:
        """Retrieve paginated subscriptions and total count."""

        subscriptions = await self.repository.list_all(
            limit=limit,
            offset=offset,
        )

        total = await self.repository.count()

        return subscriptions, total

    @staticmethod
    def _is_duplicate_subscription_error(
        exc: IntegrityError,
    ) -> bool:
        """Identify PostgreSQL subscription uniqueness violations."""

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

        return (
            constraint_name
            == "uq_subscriptions_event_type_endpoint"
        )
