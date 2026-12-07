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