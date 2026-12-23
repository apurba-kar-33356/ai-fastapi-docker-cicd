import os
from types import SimpleNamespace
from unittest.mock import MagicMock

os.environ.setdefault("OPENAI_API_KEY", "test-key")

from fastapi.testclient import TestClient

import main


client = TestClient(main.app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "AI Application is running"}


def test_ask_question(monkeypatch):
    mock_create = MagicMock(
        return_value=SimpleNamespace(
            choices=[
                SimpleNamespace(
                    message=SimpleNamespace(content="A mocked answer")
                )
            ]
        )
    )
    monkeypatch.setattr(main.client.chat.completions, "create", mock_create)

    response = client.post("/ask", json={"question": "What is FastAPI?"})

    assert response.status_code == 200
    assert response.json() == {
        "question": "What is FastAPI?",
        "answer": "A mocked answer",
    }
