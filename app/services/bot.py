from __future__ import annotations

from app.config import Settings
from app.schemas import LLMReply
from app.services.cache import SemanticCache
from app.services.llm import LLMClient
from app.services.telegram import TelegramClient


class BotService:
    def __init__(
        self,
        settings: Settings,
        llm_client: LLMClient,
        telegram_client: TelegramClient,
        cache: SemanticCache,
    ) -> None:
        self.settings = settings
        self.llm_client = llm_client
        self.telegram_client = telegram_client
        self.cache = cache

    async def answer_text(self, text: str) -> LLMReply:
        command = text.strip().lower()
        if command in {"/start", "/help"}:
            return LLMReply(
                content=(
                    "GateBot AI is online. Send me a question and I will answer using Groq."
                ),
                model="command-router",
                from_cache=False,
                metadata={"command": command},
            )

        if self.settings.response_cache_enabled:
            cached = self.cache.lookup(text)
            if cached:
                return LLMReply(
                    content=cached.response,
                    model="response-cache",
                    from_cache=True,
                    metadata={"cache_hit": True},
                )

        llm_response = await self.llm_client.chat(text)
        content = llm_response["content"]

        if self.settings.response_cache_enabled:
            self.cache.store(text, content)

        return LLMReply(
            content=content,
            model=llm_response["model"],
            from_cache=False,
            metadata={"cache_hit": False},
        )

    async def handle_chat_message(self, chat_id: int, text: str) -> LLMReply:
        reply = await self.answer_text(text)
        await self.telegram_client.send_message(chat_id=chat_id, text=reply.content)
        return reply
