from types import SimpleNamespace

from fastapi.testclient import TestClient

import main


client = TestClient(main.app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "AI Application is running"}


def test_ask_question(monkeypatch):
    completion = SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(content="A test answer")
            )
        ]
    )

    class FakeCompletions:
        def create(self, **_kwargs):
            return completion

    fake_client = SimpleNamespace(
        chat=SimpleNamespace(completions=FakeCompletions())
    )
    monkeypatch.setattr(main, "client", fake_client)

    response = client.post("/ask", json={"question": "What is FastAPI?"})

    assert response.status_code == 200
    assert response.json() == {
        "question": "What is FastAPI?",
        "answer": "A test answer",
    }
