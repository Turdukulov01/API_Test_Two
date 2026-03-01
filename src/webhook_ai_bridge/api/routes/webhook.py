from typing import Any

from fastapi import APIRouter, Body, Depends, HTTPException, Request, status

from webhook_ai_bridge.api.dependencies import get_webhook_service
from webhook_ai_bridge.core.config import Settings, get_settings
from webhook_ai_bridge.schemas.webhook import WebhookAck
from webhook_ai_bridge.services.webhook_service import WebhookService

router = APIRouter(prefix="/webhooks", tags=["webhooks"])


@router.post(
    "/telegram",
    response_model=WebhookAck,
    status_code=status.HTTP_202_ACCEPTED,
    summary="Receive Telegram webhook and pass to AI agent",
)
async def ingest_telegram_webhook(
    request: Request,
    payload: dict[str, Any] = Body(..., description="Raw Telegram update payload"),
    settings: Settings = Depends(get_settings),
    service: WebhookService = Depends(get_webhook_service),
) -> WebhookAck:
    expected_token = settings.telegram_secret_token
    if expected_token:
        incoming_token = request.headers.get("X-Telegram-Bot-Api-Secret-Token")
        if incoming_token != expected_token:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Invalid webhook secret token",
            )

    return await service.handle_telegram_event(
        payload=payload,
        headers=dict(request.headers),
    )

