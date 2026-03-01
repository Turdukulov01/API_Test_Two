import uvicorn

from webhook_ai_bridge.core.config import get_settings


def main() -> None:
    settings = get_settings()
    uvicorn.run(
        "webhook_ai_bridge.app_factory:create_app",
        factory=True,
        host=settings.host,
        port=settings.port,
        log_level=settings.log_level.lower(),
    )


if __name__ == "__main__":
    main()

