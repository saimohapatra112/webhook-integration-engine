
from fastapi import APIRouter

from backend.app.api.v1.endpoints import (
    event_types,
    subscriptions,
    webhook_endpoints,
)


api_router = APIRouter(prefix="/api/v1")

api_router.include_router(event_types.router)
api_router.include_router(webhook_endpoints.router)
api_router.include_router(subscriptions.router)
