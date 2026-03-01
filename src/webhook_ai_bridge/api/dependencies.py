from functools import lru_cache

from webhook_ai_bridge.core.config import get_settings
from webhook_ai_bridge.repositories.webhook_repository import InMemoryWebhookEventRepository
from webhook_ai_bridge.services.ai_agent_client import AIAgentClient
from webhook_ai_bridge.services.webhook_service import WebhookService


@lru_cache
def get_repository() -> InMemoryWebhookEventRepository:
    return InMemoryWebhookEventRepository()


@lru_cache
def get_ai_agent_client() -> AIAgentClient:
    settings = get_settings()
    return AIAgentClient(
        endpoint=settings.ai_agent_endpoint,
        timeout_seconds=settings.ai_agent_timeout_seconds,
    )


def get_webhook_service() -> WebhookService:
    return WebhookService(
        repository=get_repository(),
        ai_agent_client=get_ai_agent_client(),
    )

