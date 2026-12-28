from fastapi.testclient import TestClient


def test_health_ready(client: TestClient) -> None:
    response = client.get("/health")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["model"] == "fake-distilbert-sst2"
    assert body["device"] == "cpu"


def test_health_not_ready(client_unready: TestClient) -> None:
    response = client_unready.get("/health")

    assert response.status_code == 503
    assert response.json() == {"status": "not_ready"}