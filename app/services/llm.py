from __future__ import annotations

from typing import Any

import httpx

from app.config import Settings


class LLMClient:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    @property
    def _headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {self.settings.groq_api_key}",
            "Content-Type": "application/json",
        }

    async def chat(self, user_message: str) -> dict[str, Any]:
        if not self.settings.groq_api_key:
            raise RuntimeError("GROQ_API_KEY is not configured.")

        payload = {
            "model": self.settings.groq_chat_model,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are GateBot AI, a concise and helpful assistant for Telegram users. "
                        "Answer clearly and keep responses practical."
                    ),
                },
                {"role": "user", "content": user_message},
            ],
            "temperature": 0.3,
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                f"{self.settings.groq_base_url}/chat/completions",
                headers=self._headers,
                json=payload,
            )
            response.raise_for_status()
            data = response.json()

        return {
            "content": data["choices"][0]["message"]["content"].strip(),
            "model": data.get("model", self.settings.groq_chat_model),
            "raw": data,
        }
