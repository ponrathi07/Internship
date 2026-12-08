
from contextlib import asynccontextmanager

import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

model = None

MODEL_VERSION = "1.0.0"


# Load model when application starts
@asynccontextmanager
async def lifespan(app: FastAPI):
    global model

    model = joblib.load("model.joblib")
    print("Machine Learning model loaded successfully")

    yield

    model = None


app = FastAPI(
    title="Student Performance Prediction API",
    description="Predict mathematics marks using reading and writing scores",
    version=MODEL_VERSION,
    lifespan=lifespan
)


# Input validation
class StudentInput(BaseModel):
    reading_score: float = Field(ge=0, le=100)
    writing_score: float = Field(ge=0, le=100)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Student Performance Prediction API is running",
        "model_version": MODEL_VERSION
    }


# Prediction endpoint
@app.post("/predict")
def predict(data: StudentInput):

    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model is not loaded"
        )

    input_data = pd.DataFrame(
        [[data.reading_score, data.writing_score]],
        columns=["reading score", "writing score"]
    )

    prediction = model.predict(input_data)[0]

    return {
        "predicted_math_score": round(float(prediction), 2),
        "model_version": MODEL_VERSION,
        "model_r2_score": 0.69
    }
