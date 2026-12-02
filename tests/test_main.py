from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_home_returns_message():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello from FastAPI"}


def test_health_returns_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_info_returns_default_env():
    response = client.get("/info")
    assert response.status_code == 200
    body = response.json()
    assert "hostname" in body
    assert "app_env" in body


def test_item_returns_the_number_we_send():
    response = client.get("/item/5")
    assert response.status_code == 200
    assert response.json() == {"item_id": 5}


def test_item_rejects_text_instead_of_number():
    response = client.get("/item/abc")
    assert response.status_code == 422
