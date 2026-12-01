
from fastapi import FastAPI
from routers import students, chat

app = FastAPI(
    title="Day 5 Student Management and Chat API"
)

@app.get("/")
def home():
    return {"message": "Hello World! Welcome to FastAPI"}

@app.get("/health")
def health():
    return {"status": "API is running successfully"}

app.include_router(students.router)
app.include_router(chat.router)
