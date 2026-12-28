import os
import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

DEFAULT_MODEL_NAME = "distilbert-base-uncased-finetuned-sst-2-english"
MAX_TOKEN_LENGTH = 512


class SentimentClassifier:
    def __init__(
            self,
            model_name: str | None = None,
            device: str | None = None
    ) -> None:
        self.model_name = model_name or os.getenv("MODEL_NAME", DEFAULT_MODEL_NAME)
        self.device = torch.device(
            device
            or os.getenv("DEVICE")
            or ("cuda" if torch.cuda.is_available() else "cpu")
        )

        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        self.model = AutoModelForSequenceClassification.from_pretrained(self.model_name)
        self.model.to(self.device)
        self.model.eval()
        self.id2label: dict[int, str] = {
            int(k): str(v).lower() for k, v in self.model.config.id2label.items()
        }

    def predict_batch(
            self,
            texts: list[str]
    ) -> list[tuple[str, float]]:
        if not texts:
            return []

        encoded = self.tokenizer(
            texts,
            padding=True,
            truncation=True,
            max_length=MAX_TOKEN_LENGTH,
            return_tensors="pt"
        )

        inputs = {k: v.to(self.device) for k, v in encoded.items()}

        with torch.inference_mode():
            outputs = self.model(**inputs)
            probs = torch.softmax(outputs.logits, dim=-1)
            confidence, indices = torch.max(probs, dim=-1)

        results = []

        for idx, conf in zip(indices.tolist(), confidence.tolist()):
            label = self.id2label.get(idx, str(idx))
            results.append((label, round(float(conf), 3)))

        return results

    def predict_single(
            self,
            text: str
    ) -> tuple[str, float]:
        return self.predict_batch([text])[0]
