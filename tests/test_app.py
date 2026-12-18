from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_root_greeting():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Добро пожаловать в гостевую книгу!"}


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
