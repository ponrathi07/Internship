
from fastapi.testclient import TestClient
from main import app
from db import initialize_database, save_message, clear_history

client = TestClient(app)


def test_get_chat_history():
    session_id = "pytest_history_test"

    initialize_database()
    clear_history(session_id)

    save_message(session_id, "user", "Hello StudentAI")
    save_message(session_id, "assistant", "Hello! How can I help you?")

    response = client.get(f"/history/{session_id}")

    assert response.status_code == 200

    data = response.json()

    assert data["session_id"] == session_id
    assert data["total_messages"] == 2
    assert data["history"][0]["message"] == "Hello StudentAI"
    assert data["history"][1]["message"] == "Hello! How can I help you?"

    clear_history(session_id)


def test_delete_chat_history():
    session_id = "pytest_delete_test"

    initialize_database()
    clear_history(session_id)

    save_message(session_id, "user", "Test message")

    response = client.delete(f"/history/{session_id}")

    assert response.status_code == 200
    assert response.json()["session_id"] == session_id

    history_response = client.get(f"/history/{session_id}")

    assert history_response.status_code == 200
    assert history_response.json()["total_messages"] == 0


def test_empty_chat_history():
    session_id = "pytest_empty_test"

    initialize_database()
    clear_history(session_id)

    response = client.get(f"/history/{session_id}")

    assert response.status_code == 200
    assert response.json()["total_messages"] == 0
