from fastapi import APIRouter, Request, HTTPException

from api.schemas import (
    PredictBatchRequest,
    PredictBatchResponse,
    PredictSingleRequest,
    PredictSingleResponse,
)

def _get_clasifier(request: Request):
    classifier = getattr(request.app.state, "classifier", None)
    if classifier is None:
        raise HTTPException(status_code=503, detail="Model is not loaded")
    return classifier

router = APIRouter(
    prefix="/predict"
)

@router.post("/single", response_model=PredictSingleResponse)
def predict_single(
        payload: PredictSingleRequest,
        request: Request
) -> PredictSingleResponse:
    classifier = _get_clasifier(request)

    sentiment, confidence = classifier.predict_single(payload.text)

    return PredictSingleResponse(
        sentiment=sentiment,
        confidence=confidence
    )


@router.post("/batch", response_model=PredictBatchResponse)
def predict_batch(
        payload: PredictBatchRequest,
        request: Request
) -> PredictBatchResponse:
    classifier = _get_clasifier(request)

    texts = [item.text for item in payload.texts]

    results = classifier.predict_batch(texts)

    sentiments = [PredictSingleResponse(sentiment=label, confidence=score) for label, score in results]
    return PredictBatchResponse(results=sentiments, count=len(sentiments))
