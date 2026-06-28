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


def test_chat_rag():
    token = get_token()

    response = client.post(
        "/chat",
        headers={
            "Authorization": f"Bearer {token}"
        },
        json={
            "query": "How do I buy a domain name?"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["success"] is True
    assert data["intent"] == "rag"