from uuid import UUID


class ApplicationError(Exception):
    """Base exception for application-level errors."""

    code = "APPLICATION_ERROR"

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


class ConflictError(ApplicationError):
    """Raised when an operation conflicts with existing data."""

    code = "CONFLICT"


class ResourceNotFoundError(ApplicationError):
    """Raised when a requested resource does not exist."""

    code = "RESOURCE_NOT_FOUND"


class DuplicateEventTypeError(ConflictError):
    """Raised when an event type name already exists."""

    code = "EVENT_TYPE_ALREADY_EXISTS"

    def __init__(self, name: str) -> None:
        self.name = name
        super().__init__(
            f"Event type '{name}' already exists."
        )


class EventTypeNotFoundError(ResourceNotFoundError):
    """Raised when an event type cannot be found."""

    code = "EVENT_TYPE_NOT_FOUND"

    def __init__(self, event_type_id: UUID) -> None:
        self.event_type_id = event_type_id
        super().__init__(
            f"Event type '{event_type_id}' was not found."
        )


class WebhookEndpointNotFoundError(ResourceNotFoundError):
    """Raised when a webhook endpoint cannot be found."""

    code = "WEBHOOK_ENDPOINT_NOT_FOUND"

    def __init__(self, endpoint_id: UUID) -> None:
        self.endpoint_id = endpoint_id

        super().__init__(
            f"Webhook endpoint '{endpoint_id}' was not found."
        )


class SubscriptionNotFoundError(ResourceNotFoundError):
    """Raised when a subscription cannot be found."""

    code = "SUBSCRIPTION_NOT_FOUND"

    def __init__(self, subscription_id: UUID) -> None:
        self.subscription_id = subscription_id

        super().__init__(
            f"Subscription '{subscription_id}' was not found."
        )


class DuplicateSubscriptionError(ConflictError):
    """Raised when an event and endpoint subscription already exists."""

    code = "SUBSCRIPTION_ALREADY_EXISTS"

    def __init__(
        self,
        event_type_id: UUID,
        endpoint_id: UUID,
    ) -> None:
        self.event_type_id = event_type_id
        self.endpoint_id = endpoint_id

        super().__init__(
            f"Webhook endpoint '{endpoint_id}' is already "
            f"subscribed to event type '{event_type_id}'."
        )


class InactiveEventTypeError(ConflictError):
    """Raised when an event type is inactive."""

    code = "EVENT_TYPE_INACTIVE"

    def __init__(self, event_type_id: UUID) -> None:
        self.event_type_id = event_type_id

        super().__init__(
            f"Event type '{event_type_id}' is inactive."
        )


class InactiveWebhookEndpointError(ConflictError):
    """Raised when a webhook endpoint is inactive."""

    code = "WEBHOOK_ENDPOINT_INACTIVE"

    def __init__(self, endpoint_id: UUID) -> None:
        self.endpoint_id = endpoint_id

        super().__init__(
            f"Webhook endpoint '{endpoint_id}' is inactive."
        )
