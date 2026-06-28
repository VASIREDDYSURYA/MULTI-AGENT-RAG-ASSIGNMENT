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


def test_add_task():
    token = get_token()

    response = client.post(
        "/todo/add",
        params={
            "task": "pytest task"
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200


def test_list_tasks():
    token = get_token()

    response = client.get(
        "/todo/list",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

    assert "tasks" in response.json()