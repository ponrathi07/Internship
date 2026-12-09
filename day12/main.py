
from contextlib import asynccontextmanager

import joblib

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


model = None

MODEL_VERSION = "1.0.0"


# Load model when FastAPI starts
@asynccontextmanager
async def lifespan(app: FastAPI):
    global model

    model = joblib.load("model.joblib")
    print("Spam detection model loaded successfully!")

    yield

    model = None


app = FastAPI(
    title="SpamShield - SMS Spam Detection API",
    description="Classifies SMS messages as Spam or Ham",
    version=MODEL_VERSION,
    lifespan=lifespan
)


# Input validation
class MessageInput(BaseModel):
    message: str = Field(min_length=1, max_length=5000)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "SpamShield API is running",
        "model_version": MODEL_VERSION
    }


# Text classification endpoint
@app.post("/classify-text")
def classify_text(data: MessageInput):

    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model is not loaded"
        )

    message = data.message.strip()

    if not message:
        raise HTTPException(
            status_code=422,
            detail="Message cannot be empty"
        )

    # Predict message category
    prediction = model.predict([message])[0]

    # Get prediction probabilities
    probabilities = model.predict_proba([message])[0]

    spam_probability = float(probabilities[1])

    category = "spam" if prediction == 1 else "ham"

    return {
        "message": message,
        "prediction": category,
        "spam_probability": round(spam_probability, 4),
        "model_version": MODEL_VERSION
    }
