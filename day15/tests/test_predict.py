
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_prediction_success():
    response = client.post(
        "/predict",
        json={
            "reading_score": 80,
            "writing_score": 75
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["reading_score"] == 80
    assert data["writing_score"] == 75
    assert "predicted_math_score" in data


def test_prediction_invalid_score():
    response = client.post(
        "/predict",
        json={
            "reading_score": 120,
            "writing_score": 75
        }
    )

    assert response.status_code == 422


def test_prediction_negative_score():
    response = client.post(
        "/predict",
        json={
            "reading_score": -10,
            "writing_score": 75
        }
    )

    assert response.status_code == 422
