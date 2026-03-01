from collections import deque
from collections.abc import Sequence
from uuid import uuid4

from webhook_ai_bridge.domain.models import IncomingWebhookEvent


class InMemoryWebhookEventRepository:
    def __init__(self, max_events: int = 1000) -> None:
        self._events: dict[str, IncomingWebhookEvent] = {}
        self._order = deque(maxlen=max_events)

    def save(self, event: IncomingWebhookEvent) -> str:
        event_id = str(uuid4())
        self._events[event_id] = event
        self._order.append(event_id)
        return event_id

    def list_recent_ids(self, limit: int = 20) -> Sequence[str]:
        return list(self._order)[-limit:]

