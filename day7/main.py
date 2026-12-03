
import logging

from fastapi import FastAPI

from database import create_tables
from routers import students, chat

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Day 7 - StudentConnect Database API",
    description="Student CRUD and Chat API using SQLite",
    version="1.0.0"
)


@app.on_event("startup")
def startup():
    create_tables()
    logger.info("Application started and database tables created")


@app.get("/")
def home():
    return {"message": "Welcome to Day 7 StudentConnect API"}


app.include_router(students.router)
app.include_router(chat.router)
