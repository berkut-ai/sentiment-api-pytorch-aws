from fastapi.testclient import TestClient


def test_predict_single_ok(client: TestClient) -> None:
    response = client.post("/predict/single", json={"text": "Great support experience"})

    assert response.status_code == 200
    body = response.json()
    assert body["sentiment"] == "positive"
    assert 0.0 <= body["confidence"] <= 1.0


def test_predict_single_empty_text(client: TestClient) -> None:
    response = client.post("/predict/single", json={"text": ""})

    assert response.status_code == 422


def test_predict_single_too_long(client: TestClient) -> None:
    response = client.post("/predict/single", json={"text": "a" * 2049})

    assert response.status_code == 422


def test_predict_single_not_ready(client_unready: TestClient) -> None:
    response = client_unready.post("/predict/single", json={"text": "Hello"})

    assert response.status_code == 503
    assert response.json()["detail"] == "Model is not loaded"