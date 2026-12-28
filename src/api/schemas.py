from pydantic import BaseModel, Field


class PredictSingleRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2048)

class PredictSingleResponse(BaseModel):
    sentiment: str
    confidence: float = Field(ge=0.0, le=1.0)

class PredictBatchRequest(BaseModel):
    texts: list[PredictSingleRequest] = Field(min_length=1, max_length=32)

class PredictBatchResponse(BaseModel):
    results: list[PredictSingleResponse]
    count: int