from functools import lru_cache

from app.config import get_settings
from app.services.bot import BotService
from app.services.cache import SemanticCache
from app.services.llm import LLMClient
from app.services.telegram import TelegramClient


@lru_cache(maxsize=1)
def get_cache() -> SemanticCache:
    settings = get_settings()
    return SemanticCache(
        similarity_threshold=settings.response_cache_similarity_threshold,
        max_entries=settings.response_cache_max_entries,
    )


@lru_cache(maxsize=1)
def get_llm_client() -> LLMClient:
    return LLMClient(get_settings())


@lru_cache(maxsize=1)
def get_telegram_client() -> TelegramClient:
    return TelegramClient(get_settings())


def get_bot_service() -> BotService:
    return BotService(
        settings=get_settings(),
        llm_client=get_llm_client(),
        telegram_client=get_telegram_client(),
        cache=get_cache(),
    )
