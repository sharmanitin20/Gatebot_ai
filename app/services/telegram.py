from __future__ import annotations

import httpx

from app.config import Settings


class TelegramClient:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    @property
    def _base_url(self) -> str:
        return f"https://api.telegram.org/bot{self.settings.telegram_bot_token}"

    async def send_message(self, chat_id: int, text: str) -> None:
        if not self.settings.telegram_bot_token:
            raise RuntimeError("TELEGRAM_BOT_TOKEN is not configured.")

        payload = {
            "chat_id": chat_id,
            "text": text,
        }
        async with httpx.AsyncClient(timeout=20.0) as client:
            response = await client.post(f"{self._base_url}/sendMessage", json=payload)
            response.raise_for_status()
