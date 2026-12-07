from backend.app.schemas.error import ErrorResponse


INTERNAL_SERVER_ERROR_RESPONSE = {
    "model": ErrorResponse,
    "description": "Unexpected application error.",
    "content": {
        "application/json": {
            "example": {
                "error": {
                    "code": "INTERNAL_SERVER_ERROR",
                    "message": "An unexpected error occurred.",
                }
            }
        }
    },
}


DUPLICATE_EVENT_TYPE_RESPONSE = {
    "model": ErrorResponse,
    "description": "Event type name already exists.",
    "content": {
        "application/json": {
            "example": {
                "error": {
                    "code": "EVENT_TYPE_ALREADY_EXISTS",
                    "message": (
                        "Event type 'order.created' already exists."
                    ),
                }
            }
        }
    },
}


EVENT_TYPE_NOT_FOUND_RESPONSE = {
    "model": ErrorResponse,
    "description": "Event type not found.",
    "content": {
        "application/json": {
            "example": {
                "error": {
                    "code": "EVENT_TYPE_NOT_FOUND",
                    "message": (
                        "Event type "
                        "'00000000-0000-0000-0000-000000000001' "
                        "was not found."
                    ),
                }
            }
        }
    },
}