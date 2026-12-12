
from fastapi.testclient import TestClient
from main import app
from routers import chat
from db import get_history, clear_history

client = TestClient(app)


def test_chat_success(monkeypatch):
    session_id = "pytest_chat_test"

    clear_history(session_id)

    def fake_retrieve(question, top_k=3):
        return [
            {
                "filename": "attendance.txt",
                "content": "Students must maintain at least 75% attendance.",
                "similarity": 0.90
            }
        ]

    def fake_generate_answer(question, documents):
        return "Students must maintain at least 75% attendance."

    monkeypatch.setattr(chat.retriever, "retrieve", fake_retrieve)
    monkeypatch.setattr(chat, "generate_answer", fake_generate_answer)

    response = client.post(
        "/chat",
        json={
            "session_id": session_id,
            "question": "What is the minimum attendance required?"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["session_id"] == session_id
    assert "75%" in data["answer"]
    assert "attendance.txt" in data["sources"]

    history = get_history(session_id)

    assert len(history) == 2
    assert history[0]["role"] == "user"
    assert history[1]["role"] == "assistant"

    clear_history(session_id)


def test_chat_empty_question():
    response = client.post(
        "/chat",
        json={
            "session_id": "pytest_empty_question",
            "question": ""
        }
    )

    assert response.status_code == 422


def test_chat_empty_session():
    response = client.post(
        "/chat",
        json={
            "session_id": "",
            "question": "Hello"
        }
    )

    assert response.status_code == 422
