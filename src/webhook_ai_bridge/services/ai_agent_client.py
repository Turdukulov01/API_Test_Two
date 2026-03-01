import logging
from typing import Any

import httpx

from webhook_ai_bridge.domain.models import IncomingWebhookEvent

logger = logging.getLogger(__name__)


class AIAgentClient:
    def __init__(
        self,
        endpoint: str | None,
        timeout_seconds: float = 3.0,
    ) -> None:
        self._endpoint = endpoint
        self._timeout_seconds = timeout_seconds

    async def forward(self, event_id: str, event: IncomingWebhookEvent) -> bool:
        if not self._endpoint:
            logger.info(
                "AI agent endpoint is not configured, skip forward event_id=%s", event_id
            )
            return False

        payload: dict[str, Any] = {
            "event_id": event_id,
            "source": event.source,
            "received_at": event.received_at.isoformat(),
            "payload": event.payload,
        }

        try:
            async with httpx.AsyncClient(timeout=self._timeout_seconds) as client:
                response = await client.post(self._endpoint, json=payload)
                response.raise_for_status()
                logger.info(
                    "Webhook forwarded to AI agent event_id=%s status_code=%s",
                    event_id,
                    response.status_code,
                )
                return True
        except httpx.HTTPError as exc:
            logger.warning("Failed to forward event_id=%s to AI agent: %s", event_id, exc)
            return False

