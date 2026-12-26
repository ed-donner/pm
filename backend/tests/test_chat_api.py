from fastapi.testclient import TestClient

from app.main import app
from app.routes.auth import create_token

client = TestClient(app)


def test_chat_missing_api_key(monkeypatch) -> None:
    headers = {"Authorization": f"Bearer {create_token('testuser')}"}
    monkeypatch.setenv("OPENROUTER_API_KEY", "")
    response = client.post("/api/chat", json={"message": "2+2"}, headers=headers)
    assert response.status_code == 500
    assert response.json() == {"detail": "OPENROUTER_API_KEY not configured"}
