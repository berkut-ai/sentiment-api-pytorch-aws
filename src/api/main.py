from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from api.routers.predict_router import router as predict_router
from api.inference import SentimentClassifier

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.classifier = SentimentClassifier()
    try:
        yield
    finally:
        app.state.classifier = None


app = FastAPI(
    title="Sentiment Classification API",
    lifespan=lifespan
)

app.include_router(predict_router)

@app.get("/health")
async def check_health(
        request: Request
):
    classifier = getattr(request.app.state, "classifier", None)

    if classifier is None:
        return JSONResponse(
            status_code=503,
            content={"status": "not_ready"}
        )

    return {
        "status":"ok",
        "model": classifier.model_name,
        "device": str(classifier.device)
    }