import pytest
from fastapi.testclient import TestClient

from webhook_ai_bridge.app_factory import create_app


def test_telegram_webhook_accepts_payload_and_logs(capfd: pytest.CaptureFixture[str]) -> None:
    app = create_app()
    client = TestClient(app)
    payload = {"update_id": 1, "message": {"text": "Hello"}}

    response = client.post("/webhooks/telegram", json=payload)
    stderr = capfd.readouterr().err

    assert response.status_code == 202
    body = response.json()
    assert body["status"] == "accepted"
    assert body["source"] == "telegram"
    assert body["agent_status"] in {"delivered", "skipped"}
    assert body["event_id"]
    assert "Accepted telegram webhook" in stderr
    assert '"update_id": 1' in stderr


def test_telegram_webhook_rejects_invalid_secret(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("TELEGRAM_SECRET_TOKEN", "expected-secret")
    app = create_app()
    client = TestClient(app)

    response = client.post("/webhooks/telegram", json={"update_id": 2})
    assert response.status_code == 403
    assert response.json()["detail"] == "Invalid webhook secret token"

    success_response = client.post(
        "/webhooks/telegram",
        json={"update_id": 2},
        headers={"X-Telegram-Bot-Api-Secret-Token": "expected-secret"},
    )
    assert success_response.status_code == 202
