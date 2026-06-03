from fastapi import Depends, FastAPI, Header, HTTPException, status

from app.config import Settings, get_settings
from app.dependencies import get_bot_service
from app.schemas import TelegramUpdate
from app.services.bot import BotService


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title=settings.app_name)

    @app.get("/health")
    async def health_check(config: Settings = Depends(get_settings)) -> dict[str, str]:
        return {"status": "ok", "environment": config.app_env}

    @app.post("/webhooks/telegram")
    async def telegram_webhook(
        update: TelegramUpdate,
        x_telegram_bot_api_secret_token: str | None = Header(default=None),
        bot_service: BotService = Depends(get_bot_service),
        config: Settings = Depends(get_settings),
    ) -> dict[str, object]:
        expected_secret = config.telegram_webhook_secret
        if expected_secret and x_telegram_bot_api_secret_token != expected_secret:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid Telegram webhook secret.",
            )

        message = update.message
        if message is None or not message.text:
            return {"ok": True, "processed": False, "reason": "No text message"}

        reply = await bot_service.handle_chat_message(
            chat_id=message.chat.id,
            text=message.text,
        )
        return {"ok": True, "processed": True, "from_cache": reply.from_cache}

    return app


app = create_app()
