from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_login_success():
    response = client.post(
        "/auth/login",
        json={
            "email": "Madushaperera64@gmail.com",
            "password": "MAdusha"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()


def test_login_fail():
    response = client.post(
        "/auth/login",
        json={
            "email": "wrong@gmail.com",
            "password": "wrong"
        }
    )

    assert response.status_code == 401