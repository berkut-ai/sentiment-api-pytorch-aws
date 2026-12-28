from fastapi.testclient import TestClient

from tests.conftest import FakeClassifier


def test_predict_batch_ok_and_preserves_order(
    client: TestClient,
    fake_classifier: FakeClassifier,
    monkeypatch,
) -> None:
    texts = ["Great", "Broken", "Great"]
    expected = [("positive", 0.98), ("negative", 0.91), ("positive", 0.97)]
    monkeypatch.setattr(fake_classifier, "predict_batch", lambda _: expected)

    response = client.post(
        "/predict/batch",
        json={"texts": [{"text": t} for t in texts]},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["count"] == 3
    assert body["results"] == [
        {"sentiment": "positive", "confidence": 0.98},
        {"sentiment": "negative", "confidence": 0.91},
        {"sentiment": "positive", "confidence": 0.97},
    ]


def test_predict_batch_empty_list(client: TestClient) -> None:
    response = client.post("/predict/batch", json={"texts": []})

    assert response.status_code == 422


def test_predict_batch_exceeds_max_size(client: TestClient) -> None:
    payload = {"texts": [{"text": "ok"} for _ in range(33)]}
    response = client.post("/predict/batch", json=payload)

    assert response.status_code == 422


def test_predict_batch_not_ready(client_unready: TestClient) -> None:
    response = client_unready.post("/predict/batch", json={"texts": [{"text": "ok"}]})

    assert response.status_code == 503
    assert response.json()["detail"] == "Model is not loaded"