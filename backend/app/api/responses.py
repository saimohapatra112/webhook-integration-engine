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
WEBHOOK_ENDPOINT_NOT_FOUND_RESPONSE = {
    "model": ErrorResponse,
    "description": "Webhook endpoint not found.",
    "content": {
        "application/json": {
            "example": {
                "error": {
                    "code": "WEBHOOK_ENDPOINT_NOT_FOUND",
                    "message": (
                        "Webhook endpoint "
                        "'00000000-0000-0000-0000-000000000001' "
                        "was not found."
                    ),
                }
            }
        }
    },
}


SUBSCRIPTION_NOT_FOUND_RESPONSE = {
    "model": ErrorResponse,
    "description": "Subscription not found.",
    "content": {
        "application/json": {
            "example": {
                "error": {
                    "code": "SUBSCRIPTION_NOT_FOUND",
                    "message": (
                        "Subscription "
                        "'00000000-0000-0000-0000-000000000001' "
                        "was not found."
                    ),
                }
            }
        }
    },
}


SUBSCRIPTION_RESOURCE_NOT_FOUND_RESPONSE = {
    "model": ErrorResponse,
    "description": "Event type or webhook endpoint not found.",
    "content": {
        "application/json": {
            "examples": {
                "event_type_not_found": {
                    "summary": "Event type not found",
                    "value": {
                        "error": {
                            "code": "EVENT_TYPE_NOT_FOUND",
                            "message": (
                                "Event type "
                                "'00000000-0000-0000-0000-000000000001' "
                                "was not found."
                            ),
                        }
                    },
                },
                "endpoint_not_found": {
                    "summary": "Webhook endpoint not found",
                    "value": {
                        "error": {
                            "code": "WEBHOOK_ENDPOINT_NOT_FOUND",
                            "message": (
                                "Webhook endpoint "
                                "'00000000-0000-0000-0000-000000000002' "
                                "was not found."
                            ),
                        }
                    },
                },
            }
        }
    },
}


SUBSCRIPTION_CONFLICT_RESPONSE = {
    "model": ErrorResponse,
    "description": (
        "Subscription already exists or a required resource is inactive."
    ),
    "content": {
        "application/json": {
            "examples": {
                "duplicate_subscription": {
                    "summary": "Duplicate subscription",
                    "value": {
                        "error": {
                            "code": "SUBSCRIPTION_ALREADY_EXISTS",
                            "message": (
                                "Webhook endpoint "
                                "'00000000-0000-0000-0000-000000000002' "
                                "is already subscribed to event type "
                                "'00000000-0000-0000-0000-000000000001'."
                            ),
                        }
                    },
                },
                "inactive_event_type": {
                    "summary": "Inactive event type",
                    "value": {
                        "error": {
                            "code": "EVENT_TYPE_INACTIVE",
                            "message": (
                                "Event type "
                                "'00000000-0000-0000-0000-000000000001' "
                                "is inactive."
                            ),
                        }
                    },
                },
                "inactive_endpoint": {
                    "summary": "Inactive webhook endpoint",
                    "value": {
                        "error": {
                            "code": "WEBHOOK_ENDPOINT_INACTIVE",
                            "message": (
                                "Webhook endpoint "
                                "'00000000-0000-0000-0000-000000000002' "
                                "is inactive."
                            ),
                        }
                    },
                },
            }
        }
    },
}
