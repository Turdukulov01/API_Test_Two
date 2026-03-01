from datetime import datetime
from typing import Literal

from pydantic import BaseModel


class WebhookAck(BaseModel):
    status: Literal["accepted"]
    event_id: str
    source: str
    agent_status: Literal["delivered", "skipped"]
    received_at: datetime

