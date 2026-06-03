from fastapi.testclient import TestClient

from app.dependencies import get_bot_service
from app.main import create_app
from app.schemas import LLMReply


class StubBotService:
    async def handle_chat_message(self, chat_id: int, text: str) -> LLMReply:
        assert chat_id == 42
        assert text == "hello"
        return LLMReply(content="hi", model="stub", from_cache=False)


def test_telegram_webhook_processes_text_message() -> None:
    app = create_app()
    app.dependency_overrides[get_bot_service] = lambda: StubBotService()
    client = TestClient(app)

    response = client.post(
        "/webhooks/telegram",
        json={
            "update_id": 1,
            "message": {
                "message_id": 2,
                "chat": {"id": 42, "type": "private"},
                "text": "hello",
            },
        },
    )

    assert response.status_code == 200
    assert response.json() == {"ok": True, "processed": True, "from_cache": False}


def test_telegram_webhook_ignores_non_text_messages() -> None:
    app = create_app()
    client = TestClient(app)

    response = client.post(
        "/webhooks/telegram",
        json={
            "update_id": 1,
            "message": {
                "message_id": 2,
                "chat": {"id": 42, "type": "private"},
            },
        },
    )

    assert response.status_code == 200
    assert response.json()["processed"] is False
