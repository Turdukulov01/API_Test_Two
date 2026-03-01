import pytest

from webhook_ai_bridge.api.dependencies import get_ai_agent_client, get_repository
from webhook_ai_bridge.core.config import get_settings


@pytest.fixture(autouse=True)
def reset_singletons() -> None:
    get_settings.cache_clear()
    get_ai_agent_client.cache_clear()
    get_repository.cache_clear()
    yield
    get_settings.cache_clear()
    get_ai_agent_client.cache_clear()
    get_repository.cache_clear()

