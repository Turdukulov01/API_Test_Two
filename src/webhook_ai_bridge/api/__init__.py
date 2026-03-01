from fastapi import APIRouter

from webhook_ai_bridge.api.routes.health import router as health_router
from webhook_ai_bridge.api.routes.webhook import router as webhook_router

api_router = APIRouter()
api_router.include_router(health_router)
api_router.include_router(webhook_router)

