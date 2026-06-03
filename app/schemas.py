from typing import Any

from pydantic import BaseModel, Field


class TelegramUser(BaseModel):
    id: int
    is_bot: bool | None = None
    first_name: str | None = None
    username: str | None = None


class TelegramChat(BaseModel):
    id: int
    type: str


class TelegramMessage(BaseModel):
    message_id: int
    from_user: TelegramUser | None = Field(default=None, alias="from")
    chat: TelegramChat
    text: str | None = None


class TelegramUpdate(BaseModel):
    update_id: int
    message: TelegramMessage | None = None


class LLMReply(BaseModel):
    content: str
    model: str
    from_cache: bool = False
    metadata: dict[str, Any] = Field(default_factory=dict)


class CacheEntry(BaseModel):
    prompt: str
    response: str
    embedding: list[float] | None = None
