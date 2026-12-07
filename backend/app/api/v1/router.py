from fastapi import APIRouter

from backend.app.api.v1.endpoints import event_types


api_router = APIRouter(
    prefix="/api/v1",
)

api_router.include_router(event_types.router)