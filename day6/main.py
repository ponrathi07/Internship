from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import chat, students
from config import APP_NAME

app = FastAPI(
    title=APP_NAME,
    description="Student Management and Chat API",
    version="1.0.0"
)

# Enable CORS for local frontend development
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/")
def home():
    return {
        "message": "Welcome to StudentConnect Day 6 API"
    }


@app.get("/health")
def health():
    return {
        "status": "API is running successfully"
    }


# Async function demonstration
@app.get("/async-demo")
async def async_demo():
    return {
        "message": "This is an asynchronous API endpoint"
    }


# Connect routers
app.include_router(chat.router)
app.include_router(students.router)