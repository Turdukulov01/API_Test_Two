from dataclasses import dataclass
from datetime import datetime
from typing import Any


@dataclass(slots=True)
class IncomingWebhookEvent:
    source: str
    payload: dict[str, Any]
    headers: dict[str, str]
    received_at: datetime

