from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def get_token():
    login_response = client.post(
        "/auth/login",
        json={
            "email": "test@example.com",
            "password": "password123"
        }
    )

    return login_response.json()["access_token"]


def test_weather():
    token = get_token()

    response = client.get(
        "/weather",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "city" in data
    assert "temperature" in data
    assert "weather_condition" in data