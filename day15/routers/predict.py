
from fastapi import APIRouter, HTTPException

from schemas.prediction import (
    PredictionRequest,
    PredictionResponse
)
from services.ml import predict_math_score

router = APIRouter()


@router.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):

    try:
        result = predict_math_score(
            request.reading_score,
            request.writing_score
        )

        return PredictionResponse(**result)

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(error)}"
        )
