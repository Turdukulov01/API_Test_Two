from fastapi import FastAPI

from webhook_ai_bridge.api import api_router
from webhook_ai_bridge.core.config import get_settings
from webhook_ai_bridge.core.logging import setup_logging


def create_app() -> FastAPI:
    settings = get_settings()
    setup_logging(settings.log_level)

    app = FastAPI(
        title=settings.app_name,
        version="0.1.0",
        description="Service that receives webhooks and forwards them to AI agent",
    )
    app.include_router(api_router)
    return app

