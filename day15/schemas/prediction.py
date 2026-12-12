
from pydantic import BaseModel, Field


class PredictionRequest(BaseModel):
    reading_score: float = Field(ge=0, le=100)
    writing_score: float = Field(ge=0, le=100)


class PredictionResponse(BaseModel):
    reading_score: float
    writing_score: float
    predicted_math_score: float
