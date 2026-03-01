import json
import logging
from datetime import datetime, timezone
from typing import Any

from webhook_ai_bridge.domain.models import IncomingWebhookEvent
from webhook_ai_bridge.repositories.webhook_repository import InMemoryWebhookEventRepository
from webhook_ai_bridge.schemas.webhook import WebhookAck
from webhook_ai_bridge.services.ai_agent_client import AIAgentClient

logger = logging.getLogger(__name__)


class WebhookService:
    def __init__(
        self,
        repository: InMemoryWebhookEventRepository,
        ai_agent_client: AIAgentClient,
    ) -> None:
        self._repository = repository
        self._ai_agent_client = ai_agent_client

    async def handle_telegram_event(
        self,
        payload: dict[str, Any],
        headers: dict[str, str],
    ) -> WebhookAck:
        event = IncomingWebhookEvent(
            source="telegram",
            payload=payload,
            headers=headers,
            received_at=datetime.now(timezone.utc),
        )
        event_id = self._repository.save(event)

        logger.info(
            "Accepted telegram webhook event_id=%s payload=%s",
            event_id,
            json.dumps(payload, ensure_ascii=False),
        )

        delivered = await self._ai_agent_client.forward(event_id=event_id, event=event)

        return WebhookAck(
            status="accepted",
            event_id=event_id,
            source=event.source,
            agent_status="delivered" if delivered else "skipped",
            received_at=event.received_at,
        )

