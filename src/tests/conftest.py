from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient

from api import main as api_main


class FakeClassifier:
    model_name = "fake-distilbert-sst2"
    device = "cpu"

    def predict_batch(self, texts: list[str]) -> list[tuple[str, float]]:
        return [("positive", 0.95) for _ in texts]

    def predict_single(self, text: str) -> tuple[str, float]:
        return self.predict_batch([text])[0]


@pytest.fixture
def fake_classifier() -> FakeClassifier:
    return FakeClassifier()


@pytest.fixture
def client(
    monkeypatch: pytest.MonkeyPatch,
    fake_classifier: FakeClassifier,
) -> Generator[TestClient, None, None]:
    monkeypatch.setattr(api_main, "SentimentClassifier", lambda: fake_classifier)
    with TestClient(api_main.app) as test_client:
        yield test_client


@pytest.fixture
def client_unready(client: TestClient) -> TestClient:
    client.app.state.classifier = None
    return client