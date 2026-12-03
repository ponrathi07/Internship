
import pytest

from fastapi.testclient import TestClient

from main import app
from database import get_db, create_tables


@pytest.fixture
def client(tmp_path):
    test_database = str(tmp_path / "test_students.db")
    create_tables(test_database)

    def override_get_db():
        import sqlite3

        connection = sqlite3.connect(test_database)
        connection.row_factory = sqlite3.Row

        try:
            yield connection
        finally:
            connection.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200


def test_add_student(client):
    response = client.post(
        "/students",
        json={
            "name": "Arun",
            "department": "CSE",
            "marks": 90
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Arun"


def test_get_students(client):
    client.post(
        "/students",
        json={
            "name": "Arun",
            "department": "CSE",
            "marks": 90
        }
    )

    response = client.get("/students")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_student_not_found(client):
    response = client.get("/students/999")

    assert response.status_code == 404


def test_invalid_marks(client):
    response = client.post(
        "/students",
        json={
            "name": "Arun",
            "department": "CSE",
            "marks": 150
        }
    )

    assert response.status_code == 422


def test_update_student(client):
    create_response = client.post(
        "/students",
        json={
            "name": "Arun",
            "department": "CSE",
            "marks": 90
        }
    )

    student_id = create_response.json()["id"]

    response = client.put(
        f"/students/{student_id}",
        json={
            "name": "Arun Kumar",
            "department": "AIML",
            "marks": 95
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Arun Kumar"


def test_delete_student(client):
    create_response = client.post(
        "/students",
        json={
            "name": "Arun",
            "department": "CSE",
            "marks": 90
        }
    )

    student_id = create_response.json()["id"]

    response = client.delete(f"/students/{student_id}")

    assert response.status_code == 200

    check_response = client.get(f"/students/{student_id}")
    assert check_response.status_code == 404


def test_save_chat_message(client):
    response = client.post(
        "/chat",
        json={"message": "Hello"}
    )

    assert response.status_code == 200
    assert response.json()["reply"] == "Hello! How can I help you?"
