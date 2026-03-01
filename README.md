# Webhook AI Bridge (FastAPI PoC)

Микросервис для приема вебхуков от внешней системы (пример: Telegram), логирования входящих событий и передачи данных в AI-агента.

Проект сделан в рамках задания по системному проектированию (Вариант Б) и оформлен для публикации в GitHub.

## Что реализовано

- `POST /webhooks/telegram` для приема webhook-событий.
- Проверка заголовка секрета Telegram (`X-Telegram-Bot-Api-Secret-Token`) при включенной переменной окружения.
- Логирование входящего payload.
- Сервисный слой и репозиторий, разделенные по слоям.
- Абстракция клиента для отправки события в AI-агента (`AIAgentClient`).
- Архитектурное описание и схема обработки.
- Автотесты (`pytest`) на прием запроса и проверку секрета.

## Артефакты задания

- Архитектурное описание: [`docs/architecture.md`](docs/architecture.md)
- Схема архитектуры и потока: [`docs/architecture-diagram.svg`](docs/architecture-diagram.svg)
- PoC-код сервиса: директория [`src/webhook_ai_bridge`](src/webhook_ai_bridge)

## Технологии

- Python 3.12
- FastAPI
- Uvicorn
- Pydantic Settings
- uv (package/dependency manager)
- pytest

## Структура проекта

```text
src/webhook_ai_bridge/
  api/
    routes/
      health.py
      webhook.py
    dependencies.py
    __init__.py
  core/
    config.py
    logging.py
    __init__.py
  domain/
    models.py
    __init__.py
  repositories/
    webhook_repository.py
    __init__.py
  schemas/
    webhook.py
    __init__.py
  services/
    ai_agent_client.py
    webhook_service.py
    __init__.py
  app_factory.py
  main.py
  __init__.py

docs/
  architecture.md
  architecture-diagram.svg

tests/
  conftest.py
  test_webhook_endpoint.py
```

## Требования

- Установленный `uv`: <https://docs.astral.sh/uv/>
- Python 3.12+

## Быстрый старт

```bash
uv sync
uv run webhook-ai-bridge
```

Сервис поднимется на `http://127.0.0.1:8000`.

Альтернативный запуск (dev):

```bash
uv run uvicorn webhook_ai_bridge.app_factory:create_app --factory --reload
```

## Переменные окружения

Скопируй пример и при необходимости заполни значения:

```bash
cp .env.example .env
```

Ключевые переменные:

- `HOST` (по умолчанию `0.0.0.0`)
- `PORT` (по умолчанию `8000`)
- `LOG_LEVEL` (по умолчанию `INFO`)
- `TELEGRAM_SECRET_TOKEN` (опционально)
- `AI_AGENT_ENDPOINT` (опционально, URL AI-агента)
- `AI_AGENT_TIMEOUT_SECONDS` (по умолчанию `3.0`)

## API

### Healthcheck

```bash
curl http://127.0.0.1:8000/health
```

Ожидаемый ответ:

```json
{"status":"ok"}
```

### Telegram webhook

```bash
curl -X POST http://127.0.0.1:8000/webhooks/telegram \
  -H 'Content-Type: application/json' \
  -d '{"update_id":1,"message":{"text":"hello"}}'
```

Если задан `TELEGRAM_SECRET_TOKEN`, добавь заголовок:

```bash
curl -X POST http://127.0.0.1:8000/webhooks/telegram \
  -H 'Content-Type: application/json' \
  -H 'X-Telegram-Bot-Api-Secret-Token: expected-secret' \
  -d '{"update_id":2}'
```

Пример ответа:

```json
{
  "status": "accepted",
  "event_id": "<uuid>",
  "source": "telegram",
  "agent_status": "skipped",
  "received_at": "2026-03-02T00:00:00+00:00"
}
```

## Тесты

```bash
uv run pytest -q
```

## Подготовка к публикации в GitHub

1. Создай пустой репозиторий в GitHub.
2. В корне проекта выполни:

```bash
git add .
git commit -m "feat: add webhook ai bridge poc"
git branch -M main
git remote add origin <YOUR_GITHUB_REPO_URL>
git push -u origin main
```

3. В описание PR/README можно приложить:
- ссылку на `docs/architecture.md`
- ссылку на `docs/architecture-diagram.svg`
- ссылку на endpoint-код `src/webhook_ai_bridge/api/routes/webhook.py`

