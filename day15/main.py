
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from db import initialize_database
from routers import chat, predict, history


BASE_DIR = Path(__file__).resolve().parent
STATIC_FOLDER = BASE_DIR / "static"

app = FastAPI(
    title="StudentAI API",
    description="AI-powered Student Assistant with RAG and ML Prediction",
    version="1.0.0"
)

# Connect frontend files
app.mount(
    "/static",
    StaticFiles(directory=str(STATIC_FOLDER)),
    name="static"
)

# Connect API routers
app.include_router(chat.router, tags=["Chat"])
app.include_router(predict.router, tags=["Prediction"])
app.include_router(history.router, tags=["Chat History"])


@app.on_event("startup")
def startup_event():
    initialize_database()
    print("StudentAI application started successfully!")


@app.get("/")
def home():
    return FileResponse(STATIC_FOLDER / "index.html")


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "StudentAI",
        "message": "API is running successfully"
    }
