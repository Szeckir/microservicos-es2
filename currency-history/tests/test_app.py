import pytest
from app import app


@pytest.fixture
def client():
    app.testing = True
    with app.test_client() as client:
        yield client


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "UP"


def test_history_ok(client):
    resp = client.get("/history?from=USD&to=BRL")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["from"] == "USD"
    assert data["to"] == "BRL"
    assert isinstance(data["values"], list)
    assert len(data["values"]) > 0